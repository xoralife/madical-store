from pydantic import BaseModel, Field
from datetime import date, datetime


class MedicineCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    description: str | None = Field(None, max_length=500)
    price: float = Field(..., gt=0)
    quantity: int = Field(default=0, ge=0)
    batch_number: str | None = Field(None, max_length=100)
    expiry_date: date | None = None

    class Config:
        from_attributes = True


class MedicineUpdate(BaseModel):
    name: str | None = Field(None, min_length=2, max_length=100)
    description: str | None = Field(None, max_length=500)
    price: float | None = Field(None, gt=0)
    quantity: int | None = Field(None, ge=0)
    batch_number: str | None = Field(None, max_length=100)
    expiry_date: date | None = None
    is_active: bool | None = None

    class Config:
        from_attributes = True


class MedicineResponse(BaseModel):
    id: int
    name: str
    description: str | None
    price: float
    quantity: int
    batch_number: str | None
    expiry_date: date | None
    is_active: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class MedicineDetailResponse(MedicineResponse):
    """Detailed medicine response with additional info"""
    pass