from contextlib import asynccontextmanager
from fastapi import FastAPI
from database import create_tables
from routes.reviews import router as reviewsrouter


@asynccontextmanager
async def lifespan(app: FastAPI):
    create_tables()
    print("Database tables created")
    yield
    # When Shutdown is happening
    print("Shutting Down the app")


app = FastAPI(
    title="Rangmanch Review API",
    description="Theatre reviews API for Pune Rangemanch",
    lifespan=lifespan,
)


@app.get("/")
def root():
    return {"message": "Server Up and running"}


# Routes
app.include_router(reviewsrouter)
