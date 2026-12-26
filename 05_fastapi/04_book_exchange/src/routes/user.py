from fastapi import Depends, APIRouter, HTTPException
from sqlmodel import Session, select
from database import get_session
from models.user import User, UserCreate, UserRead
from middleware.auth import verify_api_key

router = APIRouter(prefix="/api/v1/users", tags=["users"])

@router.post("/", response_model=UserRead)
def register_user(user: UserCreate, session: Session = Depends(get_session), api_key: str = Depends(verify_api_key)):
    """Register a new user."""

    # Check if the user already exists
    existing_user = session.exec(select(User).where(User.email == user.email)).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    # Create a new user
    user = User.model_validate(**user)
    session.add(user)
    session.commit()
    session.refresh(user)
    
    return user


@router.get("/", response_model=list[UserRead])
def get_users(session: Session = Depends(get_session)):
    """Get a list of all users."""
    users = session.exec(select(User)).all()
    return users