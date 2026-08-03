from pydantic import BaseModel, EmailStr

class UserRegister(BaseModel):
    name: str
    dob: str
    email: EmailStr
    password: str
