import asyncio
import uvicorn
from app1.app1 import create_app
from app1.db import create_db_and_tables


async def init_db():
    """Initialize database and tables."""
    await create_db_and_tables()
    print("Database tables created successfully!")


if __name__ == "__main__":
    # Initialize database
    asyncio.run(init_db())

    # Create and run the app
    app = create_app()
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        reload=True,
    )
