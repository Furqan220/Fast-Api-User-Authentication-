from pydantic import BaseModel, EmailStr


class UserCreateSchema(BaseModel):
    name: str
    email: EmailStr
    password: str


class UserReadSchema(BaseModel):
    id: int
    name: str
    email: EmailStr


class UserUpdateSchema(BaseModel):
    name: str | None = None
    email: EmailStr | None = None
    password: str | None = None


class UserLoginSchema(BaseModel):
    email: EmailStr
    password: str


class UserWithTokenSchema(BaseModel):
    token: str
