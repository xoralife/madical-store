from pydantic import BaseModel, Field
from datetime import datetime


class SaleCreate(BaseModel):
    medicine_id: int = Field(..., gt=0)
    quantity_sold: int = Field(..., gt=0)

    class Config:
        from_attributes = True


class SaleCancel(BaseModel):
    cancellation_reason: str = Field(..., min_length=5, max_length=255)

    class Config:
        from_attributes = True


class SaleResponse(BaseModel):
    id: int
    medicine_id: int
    user_id: int
    quantity_sold: int
    total_price: float
    is_cancelled: bool
    cancellation_reason: str | None
    sale_date: datetime
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class SaleDetailResponse(SaleResponse):
    """Detailed sale with medicine and user info"""
    medicine_name: str | None = None
    medicine_price: float | None = None
    user_name: str | None = None

    class Config:
        from_attributes = True