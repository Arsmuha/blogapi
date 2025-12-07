# schemas/users.py
from pydantic import BaseModel, validator


class CreateUserSchema(BaseModel):
    email: str
    login: str
    password: str

    @validator("email")
    def validate_email(cls, email):
        if "@" not in email:
            raise ValueError("Email должен содержать @")
        return email

    @validator("password")
    def validate_password(cls, password):
        if len(password) < 6:
            raise ValueError("Пароль должен быть не менее 6 символов")
        return password

    @validator("login")
    def validate_login(cls, login):
        if len(login) < 3:
            raise ValueError("Логин должен быть не менее 3 символов")
        return login


class UpdateUserSchema(BaseModel):
    email: str
    login: str
    password: str
