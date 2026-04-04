from fastapi import FastAPI
from fastapi.responses import JSONResponse

from app1.users import fastapi_users, auth_backend
from app1.db import User


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""
    app = FastAPI(
        title="FastAPI Users Example",
        description="Minimal scaffolding with FastAPI-Users and JWT",
        version="1.0.0",
    )

    # Include authentication routes
    # POST /auth/register - Register a new user
    # POST /auth/jwt/login - Login and get JWT token
    # GET /users/me - Get current user info
    # PATCH /users/me - Update current user
    app.include_router(
        fastapi_users.get_auth_router(auth_backend),
        prefix="/auth/jwt",
        tags=["auth"],
    )

    # Include user routes for user management
    # GET /users/{id} - Get user by ID
    # PATCH /users/{id} - Update user by ID
    # DELETE /users/{id} - Delete user by ID
    app.include_router(
        fastapi_users.get_users_router(),
        prefix="/users",
        tags=["users"],
    )

    # Include registration router
    # POST /auth/register - Register a new user (alternative endpoint)
    app.include_router(
        fastapi_users.get_register_router(),
        prefix="/auth",
        tags=["auth"],
    )

    # Health check endpoint
    @app.get("/health", tags=["health"])
    async def health_check():
        return JSONResponse(
            status_code=200,
            content={"status": "healthy", "message": "API is running"}
        )

    return app
