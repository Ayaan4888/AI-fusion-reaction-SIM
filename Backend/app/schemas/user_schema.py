from pydantic import BaseModel, EmailStr


class UserRegister(BaseModel):
    full_name: str
    email: EmailStr
    password: str
    institution: str


class UserResponse(BaseModel):
    user_id: int
    full_name: str
    email: str
    institution: str

    class Config:
        from_attributes = True