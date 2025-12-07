# services/user_service.py
from models.storage import storage
from schemas.users import CreateUserSchema, UpdateUserSchema


class UserService:
    @staticmethod
    def create_user(user_data: CreateUserSchema):
        return storage.create_user(
            email=user_data.email, login=user_data.login, password=user_data.password
        )

    @staticmethod
    def get_all_users():
        return storage.get_all_users()

    @staticmethod
    def get_user_by_id(user_id: int):
        return storage.get_user_by_id(user_id)

    @staticmethod
    def update_user(user_id: int, user_data: UpdateUserSchema):
        return storage.update_user(
            user_id=user_id,
            email=user_data.email,
            login=user_data.login,
            password=user_data.password,
        )

    @staticmethod
    def delete_user(user_id: int):
        return storage.delete_user(user_id)
