# Роутер для API endpoints пользователей
from fastapi import APIRouter, HTTPException
from schemas.users import CreateUserSchema, UpdateUserSchema
from services.user_service import UserService

# Создаем роутер с префиксом /api/users и тегом для документации
router = APIRouter(prefix="/api/users", tags=["users"])


# POST /api/users/ - создание нового пользователя
@router.post("/")
async def create_new_user(user_data: CreateUserSchema):
    try:
        # Вызываем сервис для создания пользователя
        user = UserService.create_user(user_data)

        # Возвращаем данные пользователя в JSON формате
        return {
            "id": user.id,
            "email": user.email,
            "login": user.login,
            "createdAt": user.createdAt.isoformat(),  # Преобразуем datetime в строку
            "updatedAt": user.updatedAt.isoformat(),
        }
    except Exception as error:
        # Если ошибка - возвращаем 400 статус с сообщением
        raise HTTPException(status_code=400, detail=str(error))


# GET /api/users/ - получение всех пользователей
@router.get("/")
async def get_all_users():
    # Получаем всех пользователей через сервис
    users = UserService.get_all_users()

    # Преобразуем каждого пользователя в словарь для JSON
    users_list = []
    for user in users:
        users_list.append(
            {
                "id": user.id,
                "email": user.email,
                "login": user.login,
                "createdAt": user.createdAt.isoformat(),
                "updatedAt": user.updatedAt.isoformat(),
            }
        )

    return users_list


# GET /api/users/{user_id} - получение пользователя по ID
@router.get("/{user_id}")
async def get_user_by_id(user_id: int):
    # Ищем пользователя через сервис
    user = UserService.get_user_by_id(user_id)

    # Если пользователь не найден - возвращаем 404
    if user is None:
        raise HTTPException(status_code=404, detail="Пользователь не найден")

    # Возвращаем данные пользователя
    return {
        "id": user.id,
        "email": user.email,
        "login": user.login,
        "createdAt": user.createdAt.isoformat(),
        "updatedAt": user.updatedAt.isoformat(),
    }


# PUT /api/users/{user_id} - обновление пользователя
@router.put("/{user_id}")
async def update_user_data(user_id: int, user_data: UpdateUserSchema):
    # Обновляем пользователя через сервис
    user = UserService.update_user(user_id, user_data)

    # Если пользователь не найден - возвращаем 404
    if user is None:
        raise HTTPException(status_code=404, detail="Пользователь не найден")

    # Возвращаем обновленные данные
    return {
        "id": user.id,
        "email": user.email,
        "login": user.login,
        "createdAt": user.createdAt.isoformat(),
        "updatedAt": user.updatedAt.isoformat(),
    }


# DELETE /api/users/{user_id} - удаление пользователя
@router.delete("/{user_id}")
async def delete_user_by_id(user_id: int):
    # Удаляем пользователя через сервис
    success = UserService.delete_user(user_id)

    # Если пользователь не найден - возвращаем 404
    if not success:
        raise HTTPException(status_code=404, detail="Пользователь не найден")

    # Возвращаем сообщение об успехе
    return {"message": "Пользователь успешно удален"}
