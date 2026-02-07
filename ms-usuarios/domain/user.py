from pydantic import BaseModel, EmailStr

class User(BaseModel):
    idusuario: int
    nombre: str
    email: EmailStr

class UserCreate(BaseModel):
    nombre: str
    email: EmailStr

class UserUpdate(BaseModel):
    nombre: str | None = None
    email: EmailStr | None = None
