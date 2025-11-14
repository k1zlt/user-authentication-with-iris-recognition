from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field


class UserModel(BaseModel):
    """User model for MongoDB."""
    username: str
    email: str
    full_name: Optional[str] = None
    hashed_password: str
    is_active: bool = True
    created_at: datetime = Field(default_factory=datetime.utcnow)
    iris_template: Optional[bytes] = None
    has_iris_template: bool = False


class IrisTemplateModel(BaseModel):
    """Iris template model for MongoDB."""
    user_id: str
    template_data: bytes
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
