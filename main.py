# main.py - используем абсолютные импорты
from fastapi import FastAPI
from fastapi.templating import Jinja2Templates
from models.storage import storage
from routers.users_api import router as users_router
from routers.posts_api import router as posts_router
from routers.html_routes import router as html_router
import uvicorn

# Создаем основное приложение FastAPI
app = FastAPI(
    title="Blog API",
    description="REST API для блога с пользователями и постами",
    version="1.0.0",
)

# Настраиваем шаблоны HTML
templates = Jinja2Templates(directory="templates")

# Подключаем роутеры API
app.include_router(users_router)
app.include_router(posts_router)
app.include_router(html_router)


def create_test_user():
    """Создает тестового пользователя при первом запуске"""
    users = storage.get_all_users()
    if not users:
        user = storage.create_user("test@mail.ru", "testuser", "123456")
        print(f"✅ Создан тестовый пользователь: ID {user.id}")
        return user.id
    else:
        print(f"✅ Пользователи уже есть. ID первого: {users[0].id}")
        return users[0].id


# Загружаем данные при запуске приложения
@app.on_event("startup")
async def startup_event():
    storage.load_users_from_file()
    storage.load_posts_from_file()
    user_id = create_test_user()
    print("✅ Данные загружены из файлов")
    print(f"🎯 Тестовый пользователь ID: {user_id}")
    print("✅ Сервер запущен: http://localhost:8000")
    print("✅ Документация API: http://localhost:8000/docs")


# Запуск сервера
if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)