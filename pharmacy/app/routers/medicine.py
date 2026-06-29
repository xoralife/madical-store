from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.medicine import Medicine
from app.models.activity_log import ActivityLog
from app.schemas.medicine import MedicineCreate, MedicineUpdate, MedicineResponse
from app.auth import get_current_user, RoleChecker
from datetime import datetime, timezone

router = APIRouter(prefix="/medicines", tags=["Medicines"])

can_manage = RoleChecker(["admin", "pharmacist"])
can_delete = RoleChecker(["admin"])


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


@router.post("/", response_model=MedicineResponse, status_code=status.HTTP_201_CREATED)
def add_medicine(
    medicine_data: MedicineCreate,
    db: Session = Depends(get_db),
    user=Depends(can_manage),
):
    """Add a new medicine (Admin/Pharmacist only)"""

    existing = db.query(Medicine).filter(Medicine.name == medicine_data.name).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Medicine '{medicine_data.name}' already exists"
        )

    new_medicine = Medicine(**medicine_data.model_dump())
    db.add(new_medicine)
    db.commit()
    db.refresh(new_medicine)

    # Log activity
    log_activity(
        db, user.id, "add_medicine", "medicine", new_medicine.id,
        f"Added medicine: {medicine_data.name}"
    )

    return new_medicine


@router.get("/", response_model=list[MedicineResponse])
def get_all_medicines(
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
    search: str = Query(None),
):
    """Get all medicines with optional search and pagination"""

    query = db.query(Medicine).filter(Medicine.is_active == True)

    if search:
        query = query.filter(Medicine.name.ilike(f"%{search}%"))

    medicines = query.offset(skip).limit(limit).all()
    return medicines


@router.get("/{medicine_id}", response_model=MedicineResponse)
def get_medicine(
    medicine_id: int,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
):
    """Get medicine by ID"""

    medicine = db.get(Medicine, medicine_id)
    if not medicine or not medicine.is_active:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Medicine not found"
        )
    return medicine


@router.put("/{medicine_id}", response_model=MedicineResponse)
def update_medicine(
    medicine_id: int,
    medicine_data: MedicineUpdate,
    db: Session = Depends(get_db),
    user=Depends(can_manage),
):
    """Update medicine (Admin/Pharmacist only)"""

    medicine = db.get(Medicine, medicine_id)
    if not medicine:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Medicine not found"
        )

    # Check if new name already exists (if being updated)
    if medicine_data.name and medicine_data.name != medicine.name:
        existing = db.query(Medicine).filter(Medicine.name == medicine_data.name).first()
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Medicine '{medicine_data.name}' already exists"
            )

    update_fields = medicine_data.model_dump(exclude_unset=True)
    for key, value in update_fields.items():
        setattr(medicine, key, value)

    medicine.updated_at = datetime.now(timezone.utc)
    db.commit()
    db.refresh(medicine)

    # Log activity
    log_activity(
        db, user.id, "edit_medicine", "medicine", medicine.id,
        f"Updated medicine: {medicine.name}"
    )

    return medicine


@router.delete("/{medicine_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_medicine(
    medicine_id: int,
    db: Session = Depends(get_db),
    user=Depends(can_delete),
):
    """Delete medicine - Soft delete (Admin only)"""

    medicine = db.get(Medicine, medicine_id)
    if not medicine:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Medicine not found"
        )

    # Soft delete - mark as inactive
    medicine.is_active = False
    medicine.updated_at = datetime.now(timezone.utc)
    db.commit()

    # Log activity
    log_activity(
        db, user.id, "delete_medicine", "medicine", medicine.id,
        f"Deleted medicine: {medicine.name}"
    )


@router.get("/low-stock/alert", response_model=list[MedicineResponse])
def get_low_stock_medicines(
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
    threshold: int = Query(10),
):
    """Get medicines with low stock (configurable threshold)"""

    medicines = db.query(Medicine).filter(
        Medicine.is_active == True,
        Medicine.quantity < threshold
    ).all()

    return medicines




