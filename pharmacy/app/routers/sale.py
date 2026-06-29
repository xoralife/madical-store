from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.sale import Sale
from app.models.medicine import Medicine
from app.models.activity_log import ActivityLog
from app.schemas.sale import SaleCreate, SaleResponse, SaleCancel, SaleDetailResponse
from app.auth import get_current_user, RoleChecker
from datetime import datetime, timezone

router = APIRouter(prefix="/sales", tags=["Sales"])

can_view_report = RoleChecker(["admin", "pharmacist"])
can_make_sale = RoleChecker(["admin", "pharmacist", "cashier"])


def log_activity(db, user_id: int, action: str, entity_type: str, entity_id: int, description: str = None):
    """Helper function to log user activities"""
    log = ActivityLog(
        user_id=user_id,
        action=action,
        description=description,
        entity_type=entity_type,
        entity_id=entity_id
    )
    db.add(log)
    db.commit()


@router.post("/", response_model=SaleResponse, status_code=status.HTTP_201_CREATED)
def make_sale(
    sale_data: SaleCreate,
    db: Session = Depends(get_db),
    user=Depends(can_make_sale),
):
    """Make a sale (all authenticated users)"""

    medicine = db.get(Medicine, sale_data.medicine_id)
    if not medicine:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Medicine not found"
        )

    if not medicine.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Medicine is no longer available"
        )

    if medicine.quantity < sale_data.quantity_sold:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Not enough stock. Available: {medicine.quantity}, Requested: {sale_data.quantity_sold}"
        )

    total_price = medicine.price * sale_data.quantity_sold

    # Deduct from stock
    medicine.quantity -= sale_data.quantity_sold
    medicine.updated_at = datetime.now(timezone.utc)

    new_sale = Sale(
        medicine_id=medicine.id,
        user_id=user.id,
        quantity_sold=sale_data.quantity_sold,
        total_price=total_price,
    )

    db.add(new_sale)
    db.commit()
    db.refresh(new_sale)

    # Log activity
    log_activity(
        db, user.id, "make_sale", "sale", new_sale.id,
        f"Sale: {medicine.name} x{sale_data.quantity_sold} = {total_price}"
    )

    return new_sale


@router.get("/", response_model=list[SaleResponse])
def get_all_sales(
    db: Session = Depends(get_db),
    user=Depends(can_view_report),
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
):
    """Get all sales (Admin/Pharmacist only)"""

    sales = db.query(Sale).filter(Sale.is_cancelled == False).offset(skip).limit(limit).all()
    return sales


@router.get("/my", response_model=list[SaleResponse])
def get_my_sales(
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
):
    """Get current user's sales"""

    sales = db.query(Sale).filter(
        Sale.user_id == user.id,
        Sale.is_cancelled == False
    ).offset(skip).limit(limit).all()

    return sales


@router.get("/{sale_id}", response_model=SaleResponse)
def get_sale(
    sale_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    """Get sale by ID"""

    sale = db.get(Sale, sale_id)
    if not sale:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sale not found"
        )

    # Users can only view their own sales, admin/pharmacist can view all
    if user.role_name != ["admin"] and user.role_name != ["pharmacist"] and sale.user_id != user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You can only view your own sales"
        )

    return sale


@router.post("/{sale_id}/cancel")
def cancel_sale(
    sale_id: int,
    cancel_data: SaleCancel,
    db: Session = Depends(get_db),
    user=Depends(can_view_report),
):
    """Cancel a sale and restore stock (Admin/Pharmacist only)"""

    sale = db.get(Sale, sale_id)
    if not sale:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sale not found"
        )

    if sale.is_cancelled:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Sale is already cancelled"
        )

    # Restore stock
    medicine = db.get(Medicine, sale.medicine_id)
    if medicine:
        medicine.quantity += sale.quantity_sold
        medicine.updated_at = datetime.now(timezone.utc)

    # Mark as cancelled
    sale.is_cancelled = True
    sale.cancellation_reason = cancel_data.cancellation_reason
    sale.updated_at = datetime.now(timezone.utc)

    db.commit()
    db.refresh(sale)

    # Log activity
    log_activity(
        db, user.id, "cancel_sale", "sale", sale.id,
        f"Cancelled sale: Reason: {cancel_data.cancellation_reason}"
    )

    return {
        "message": "Sale cancelled successfully",
        "sale_id": sale.id,
        "restored_quantity": sale.quantity_sold
    }


@router.get("/reports/daily")
def get_daily_sales_report(
    db: Session = Depends(get_db),
    user=Depends(can_view_report),
):
    """Get today's sales report"""

    from sqlalchemy import func
    from datetime import date

    today = date.today()

    result = db.query(
        func.count(Sale.id).label("total_transactions"),
        func.sum(Sale.total_price).label("total_amount"),
        func.sum(Sale.quantity_sold).label("total_quantity")
    ).filter(
        func.date(Sale.sale_date) == today,
        Sale.is_cancelled == False
    ).first()

    return {
        "date": today.isoformat(),
        "total_transactions": result.total_transactions or 0,
        "total_amount": float(result.total_amount) if result.total_amount else 0.0,
        "total_quantity": result.total_quantity or 0
    }


@router.get("/reports/monthly")
def get_monthly_sales_report(
    db: Session = Depends(get_db),
    user=Depends(can_view_report),
    month: int = Query(None, ge=1, le=12),
    year: int = Query(None),
):
    """Get monthly sales report"""

    from sqlalchemy import func
    from datetime import datetime, date

    today = date.today()
    month = month or today.month
    year = year or today.year

    # Create date range for the month
    if month == 12:
        month_start = date(year, month, 1)
        month_end = date(year + 1, 1, 1)
    else:
        month_start = date(year, month, 1)
        month_end = date(year, month + 1, 1)

    result = db.query(
        func.count(Sale.id).label("total_transactions"),
        func.sum(Sale.total_price).label("total_amount"),
        func.sum(Sale.quantity_sold).label("total_quantity")
    ).filter(
        Sale.sale_date >= datetime.combine(month_start, datetime.min.time()),
        Sale.sale_date < datetime.combine(month_end, datetime.min.time()),
        Sale.is_cancelled == False
    ).first()

    return {
        "month": month,
        "year": year,
        "total_transactions": result.total_transactions or 0,
        "total_amount": float(result.total_amount) if result.total_amount else 0.0,
        "total_quantity": result.total_quantity or 0
    }


@router.get("/reports/by-medicine")
def get_sales_by_medicine(
    db: Session = Depends(get_db),
    user=Depends(can_view_report),
    limit: int = Query(20, ge=1, le=100),
):
    """Get sales report grouped by medicine"""

    from sqlalchemy import func

    result = db.query(
        Medicine.id,
        Medicine.name,
        func.sum(Sale.quantity_sold).label("total_quantity"),
        func.sum(Sale.total_price).label("total_revenue"),
        func.count(Sale.id).label("transaction_count")
    ).join(Sale, Medicine.id == Sale.medicine_id).filter(
        Sale.is_cancelled == False
    ).group_by(Medicine.id, Medicine.name).order_by(
        func.sum(Sale.total_price).desc()
    ).limit(limit).all()

    return [
        {
            "medicine_id": r[0],
            "medicine_name": r[1],
            "total_quantity_sold": r[2] or 0,
            "total_revenue": float(r[3]) if r[3] else 0.0,
            "transaction_count": r[4]
        }
        for r in result
    ]
