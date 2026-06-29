from pydantic import BaseModel, Field
from datetime import datetime


class ActivityLogResponse(BaseModel):
    id: int
    user_id: int
    action: str
    description: str | None
    entity_type: str
    entity_id: int | None
    created_at: datetime

    class Config:
        from_attributes = True


class ActivityLogDetailResponse(ActivityLogResponse):
    """Detailed activity log with user info"""
    user_name: str | None = None

    class Config:
        from_attributes = True
