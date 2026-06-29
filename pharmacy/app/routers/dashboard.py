from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import datetime, timedelta, timezone

from app.database import get_db
from app.models.medicine import Medicine
from app.models.user import User
from app.models.sale import Sale
from app.models.role import Role
from app.schemas.dashboard import DashboardResponse, DashboardStats, LowStockMedicine, SalesReport, UserStats
from app.auth import get_current_user, RoleChecker

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])

# Only admin and pharmacist can view dashboard
can_view_dashboard = RoleChecker(["admin", "pharmacist"])


@router.get("/stats", response_model=DashboardStats)
def get_dashboard_stats(
    db: Session = Depends(get_db),
    user=Depends(can_view_dashboard),
):
    """Get main dashboard statistics"""

    # Total medicines
    total_medicines = db.query(func.count(Medicine.id)).filter(Medicine.is_active == True).scalar() or 0

    # Total users
    total_users = db.query(func.count(User.id)).filter(User.is_active == True).scalar() or 0

    # Low stock medicines (quantity < 10)
    low_stock = db.query(func.count(Medicine.id)).filter(
        Medicine.is_active == True,
        Medicine.quantity < 10
    ).scalar() or 0

    # Today's sales
    today = datetime.now(timezone.utc).date()
    today_sales = db.query(func.sum(Sale.total_price)).filter(
        func.date(Sale.sale_date) == today,
        Sale.is_cancelled == False
    ).scalar() or 0

    # This month's sales
    month_start = datetime.now(timezone.utc).replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    month_sales = db.query(func.sum(Sale.total_price)).filter(
        Sale.sale_date >= month_start,
        Sale.is_cancelled == False
    ).scalar() or 0

    # Total quantity sold
    total_qty = db.query(func.sum(Sale.quantity_sold)).filter(
        Sale.is_cancelled == False
    ).scalar() or 0

    return DashboardStats(
        total_medicines=total_medicines,
        total_users=total_users,
        low_stock_medicines=low_stock,
        total_sales_today=float(today_sales),
        total_sales_month=float(month_sales),
        total_quantity_sold=total_qty or 0
    )


@router.get("/low-stock", response_model=list[LowStockMedicine])
def get_low_stock_medicines(
    db: Session = Depends(get_db),
    user=Depends(can_view_dashboard),
):
    """Get medicines with low stock (< 10 units)"""

    medicines = db.query(Medicine).filter(
        Medicine.is_active == True,
        Medicine.quantity < 10
    ).all()

    return medicines


@router.get("/sales-report", response_model=SalesReport)
def get_sales_report(
    db: Session = Depends(get_db),
    user=Depends(can_view_dashboard),
):
    """Get sales report statistics"""

    # Total sales
    total_sales = db.query(func.sum(Sale.total_price)).filter(
        Sale.is_cancelled == False
    ).scalar() or 0

    # Total transactions
    total_transactions = db.query(func.count(Sale.id)).filter(
        Sale.is_cancelled == False
    ).scalar() or 0

    # Average transaction
    average = float(total_sales / total_transactions) if total_transactions > 0 else 0

    # Total quantity sold
    medicines_sold = db.query(func.sum(Sale.quantity_sold)).filter(
        Sale.is_cancelled == False
    ).scalar() or 0

    return SalesReport(
        total_sales=float(total_sales),
        total_transactions=total_transactions,
        average_transaction=average,
        medicines_sold=medicines_sold or 0,
        date_range="All time"
    )


@router.get("/user-stats", response_model=UserStats)
def get_user_statistics(
    db: Session = Depends(get_db),
    user=Depends(can_view_dashboard),
):
    """Get user statistics by role"""

    admin_role = db.query(Role).filter(Role.name == "admin").first()
    pharmacist_role = db.query(Role).filter(Role.name == "pharmacist").first()
    cashier_role = db.query(Role).filter(Role.name == "cashier").first()

    admin_count = 0
    pharmacist_count = 0
    cashier_count = 0

    if admin_role:
        admin_count = len(admin_role.permissions)
    if pharmacist_role:
        pharmacist_count = len(pharmacist_role.permissions)
    if cashier_role:
        cashier_count = len(cashier_role.permissions)

    # Better query for role counts
    admin_users = db.query(func.count(User.id)).join(User.roles).filter(
        Role.name == "admin",
        User.is_active == True
    ).scalar() or 0

    pharmacist_users = db.query(func.count(User.id)).join(User.roles).filter(
        Role.name == "pharmacist",
        User.is_active == True
    ).scalar() or 0

    cashier_users = db.query(func.count(User.id)).join(User.roles).filter(
        Role.name == "cashier",
        User.is_active == True
    ).scalar() or 0

    active_users = db.query(func.count(User.id)).filter(User.is_active == True).scalar() or 0
    inactive_users = db.query(func.count(User.id)).filter(User.is_active == False).scalar() or 0

    return UserStats(
        total_admins=admin_users,
        total_pharmacists=pharmacist_users,
        total_cashiers=cashier_users,
        total_active_users=active_users,
        total_inactive_users=inactive_users
    )


@router.get("/full", response_model=DashboardResponse)
def get_full_dashboard(
    db: Session = Depends(get_db),
    user=Depends(can_view_dashboard),
):
    """Get complete dashboard with all statistics and reports"""

    stats = get_dashboard_stats(db=db, user=user)
    low_stock = get_low_stock_medicines(db=db, user=user)
    sales_report = get_sales_report(db=db, user=user)
    user_stats = get_user_statistics(db=db, user=user)

    return DashboardResponse(
        stats=stats,
        low_stock=low_stock,
        sales_report=sales_report,
        user_stats=user_stats
    )
