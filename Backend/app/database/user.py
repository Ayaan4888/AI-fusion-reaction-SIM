from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from app.database.database import Base


class User(Base):
    __tablename__ = "users"

    user_id = Column(Integer, primary_key=True, index=True)

    full_name = Column(String(100), nullable=False)

    email = Column(String(100), unique=True, nullable=False, index=True)

    password_hash = Column(String(255), nullable=False)

    institution = Column(String(100), nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow)