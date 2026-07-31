from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.schemas.user_schema import UserRegister, UserResponse
from app.schemas.login_schema import LoginRequest, TokenResponse
from app.services.user_service import register_user
from app.services.login_service import login_user

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


# -------------------------
# Register User
# -------------------------
@router.post("/register", response_model=UserResponse)
def register(
    user: UserRegister,
    db: Session = Depends(get_db)
):
    new_user = register_user(db, user)

    if new_user is None:
        raise HTTPException(
            status_code=400,
            detail="Email already registered."
        )

    return new_user


# -------------------------
# Login User
# -------------------------
@router.post("/login", response_model=TokenResponse)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    login_data = LoginRequest(
        email=form_data.username,
        password=form_data.password
    )

    token = login_user(db, login_data)

    if token is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid email or password."
        )

    return token