import os
from dotenv import load_dotenv
from fastapi import FastAPI
from database import create_tables
from routes import book, user

load_dotenv()

app = FastAPI(
    title="Book Exchange API",
    description="An API for managing book exchanges.",
    version="1.0.0",
)

@app.on_event("startup")
def on_startup():
    create_tables()

app.include_router(book.router, prefix="/books", tags=["Books"])
app.include_router(user.router, prefix="/users", tags=["Users"])


@app.get("/")
def home():
    return {"message": "Welcome to the Book Exchange API!"}