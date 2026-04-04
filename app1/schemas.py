from datetime import datetime
from typing import Optional
from fastapi_users import schemas


class UserCreate(schemas.BaseUserCreate):
    """Schema for user registration."""
    username: str
    email: str
    password: str


class UserUpdate(schemas.BaseUserUpdate):
    """Schema for updating user information."""
    username: Optional[str] = None
    password: Optional[str] = None


class UserRead(schemas.BaseUser[int]):
    """Schema for reading user data (API responses)."""
    id: int
    username: str
    email: str
    is_active: bool
    is_verified: bool
    created_at: datetime
