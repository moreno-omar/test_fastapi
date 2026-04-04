from fastapi import Depends
from fastapi_users import FastAPIUsers, BaseUserManager
from fastapi_users.authentication import (
    AuthenticationBackend,
    BearerTransport,
    JWTStrategy,
)
from fastapi_users.db import BaseUserDatabase
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
import os
from dotenv import load_dotenv

from app1.db import User, get_async_session

load_dotenv()

# Configuration
JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "your-secret-key-change-this")
JWT_LIFETIME_SECONDS = int(os.getenv("JWT_LIFETIME_SECONDS", 3600))


class SQLModelUserDatabase(BaseUserDatabase[User, int]):
    """Custom SQLModel database adapter for fastapi-users."""
    
    async def get(self, id: int) -> User | None:
        statement = select(User).where(User.id == id)
        result = await self.session.execute(statement)
        return result.scalars().first()
    
    async def get_by_email(self, email: str) -> User | None:
        statement = select(User).where(User.email == email)
        result = await self.session.execute(statement)
        return result.scalars().first()
    
    async def get_by_username(self, username: str) -> User | None:
        statement = select(User).where(User.username == username)
        result = await self.session.execute(statement)
        return result.scalars().first()
    
    async def create(self, create_dict: dict) -> User:
        user = User(**create_dict)
        self.session.add(user)
        await self.session.commit()
        await self.session.refresh(user)
        return user
    
    async def update(self, user: User, update_dict: dict) -> User:
        for key, value in update_dict.items():
            setattr(user, key, value)
        self.session.add(user)
        await self.session.commit()
        await self.session.refresh(user)
        return user
    
    async def delete(self, user: User) -> None:
        await self.session.delete(user)
        await self.session.commit()


class UserManager(BaseUserManager[User, int]):
    """User manager for authentication operations."""
    reset_password_token_secret = JWT_SECRET_KEY
    verification_token_secret = JWT_SECRET_KEY


async def get_user_db(session: AsyncSession):
    """Dependency returning the user database instance."""
    yield SQLModelUserDatabase(session, User)


async def get_user_manager(user_db: SQLModelUserDatabase = Depends(get_user_db)):
    """Dependency returning the user manager instance."""
    yield UserManager(user_db)


# Bearer transport for JWT
bearer_transport = BearerTransport(tokenUrl="auth/jwt/login")


# JWT strategy
def get_jwt_strategy():
    return JWTStrategy(
        secret=JWT_SECRET_KEY,
        lifetime_seconds=JWT_LIFETIME_SECONDS,
        algorithm="HS256",
    )


# Authentication backend
auth_backend = AuthenticationBackend(
    name="jwt",
    transport=bearer_transport,
    get_strategy=get_jwt_strategy,
)


# FastAPI Users instance
fastapi_users = FastAPIUsers[User, int](
    get_user_manager,
    [auth_backend],
)


# Commonly used dependency for protected routes
current_active_user = fastapi_users.current_user(active=True)
