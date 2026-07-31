from sqlalchemy.orm import Session

from app.models.user import User
from app.schemas.login_schema import LoginRequest
from app.security.auth import (
    verify_password,
    create_access_token
)


def login_user(db: Session, login_data: LoginRequest):

    user = db.query(User).filter(
        User.email == login_data.email
    ).first()

    if not user:
        return None

    if not verify_password(
        login_data.password,
        user.password_hash
    ):
        return None

    token = create_access_token(
        data={
            "sub": user.email,
            "user_id": user.user_id
        }
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }