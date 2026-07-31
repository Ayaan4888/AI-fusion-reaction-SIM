from passlib.context import CryptContext
from sqlalchemy.orm import Session

from app.models.user import User
from app.schemas.user_schema import UserRegister

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def register_user(db: Session, user: UserRegister):

    # Check if email already exists
    existing_user = db.query(User).filter(User.email == user.email).first()

    if existing_user:
        return None

    # Hash the password
    hashed_password = pwd_context.hash(user.password)

   
    # Create User object
    new_user = User(
        full_name=user.full_name,
        email=user.email,
        password_hash=hashed_password,
        institution=user.institution
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user