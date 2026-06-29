from pydantic import BaseModel
from datetime import datetime


class DashboardStats(BaseModel):
    total_medicines: int
    total_users: int
    low_stock_medicines: int
    total_sales_today: float
    total_sales_month: float
    total_quantity_sold: int

    class Config:
        from_attributes = True


class LowStockMedicine(BaseModel):
    id: int
    name: str
    quantity: int
    price: float

    class Config:
        from_attributes = True


class SalesReport(BaseModel):
    total_sales: float
    total_transactions: int
    average_transaction: float
    medicines_sold: int
    date_range: str

    class Config:
        from_attributes = True


class UserStats(BaseModel):
    total_admins: int
    total_pharmacists: int
    total_cashiers: int
    total_active_users: int
    total_inactive_users: int

    class Config:
        from_attributes = True


class DashboardResponse(BaseModel):
    stats: DashboardStats
    low_stock: list[LowStockMedicine]
    sales_report: SalesReport
    user_stats: UserStats

    class Config:
        from_attributes = True
