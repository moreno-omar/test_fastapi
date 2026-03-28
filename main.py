from fastapi import FastAPI, HTTPException
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy import text
import os

# test newsapi
import requests

from dotenv import load_dotenv

# Load variables from .env into os.environ
load_dotenv()

app = FastAPI()

# Retrieve credentials from environment variables
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
NEWSAPI_KEY = os.getenv("NEWSAPI_KEY")

# Construct the async connection string
DATABASE_URL = f"postgresql+asyncpg://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

engine = create_async_engine(DATABASE_URL, echo=True)

@app.get("/test-db")
async def test_db_connection():
    try:
        async with engine.connect() as conn:
            # Simple query to verify connection and get PG version
            result = await conn.execute(text("SELECT version();"))
            version = result.scalar()
            return {
                "status": "success",
                "message": "Connected to PostgreSQL!",
                "version": version
            }
    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail=f"Connection failed: {str(e)}"
        )

@app.get("/test-newsapi")
async def test_newsapi():
    url = "https://newsapi.org/v2/top-headlines"
    params = {
        "country": "us",
        "apiKey": NEWSAPI_KEY
    }
    response = requests.get(url, params=params)
    if response.status_code == 200:
        return response.json()
    else:
        raise HTTPException(
            status_code=response.status_code,
            detail=f"Failed to fetch news: {response.text}"
        )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
