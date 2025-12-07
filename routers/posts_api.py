# Роутер для API endpoints постов
from fastapi import APIRouter, HTTPException
from schemas.posts import CreatePostSchema, UpdatePostSchema
from services.post_service import PostService

# Создаем роутер с префиксом /api/posts и тегом для документации
router = APIRouter(prefix="/api/posts", tags=["posts"])


# POST /api/posts/ - создание нового поста
@router.post("/")
async def create_new_post(post_data: CreatePostSchema):
    try:
        # Вызываем сервис для создания поста
        # Сервис сам проверит существование автора
        post = PostService.create_post(post_data)

        # Возвращаем данные поста в JSON формате
        return {
            "id": post.id,
            "authorId": post.authorId,
            "title": post.title,
            "content": post.content,
            "createdAt": post.createdAt.isoformat(),
            "updatedAt": post.updatedAt.isoformat(),
            "likes": post.likes,  # Добавляем счетчики реакций
            "dislikes": post.dislikes,
        }
    except Exception as error:
        # Обрабатываем ошибки (например, "Автор не найден")
        raise HTTPException(status_code=400, detail=str(error))


# GET /api/posts/ - получение всех постов
@router.get("/")
async def get_all_posts():
    # Получаем все посты через сервис
    posts = PostService.get_all_posts()

    # Преобразуем каждый пост в словарь для JSON
    posts_list = []
    for post in posts:
        posts_list.append(
            {
                "id": post.id,
                "authorId": post.authorId,
                "title": post.title,
                "content": post.content,
                "createdAt": post.createdAt.isoformat(),
                "updatedAt": post.updatedAt.isoformat(),
                "likes": post.likes,
                "dislikes": post.dislikes,
            }
        )

    return posts_list


# GET /api/posts/{post_id} - получение поста по ID
@router.get("/{post_id}")
async def get_post_by_id(post_id: int):
    # Ищем пост через сервис
    post = PostService.get_post_by_id(post_id)

    # Если пост не найден - возвращаем 404
    if post is None:
        raise HTTPException(status_code=404, detail="Пост не найден")

    # Возвращаем данные поста
    return {
        "id": post.id,
        "authorId": post.authorId,
        "title": post.title,
        "content": post.content,
        "createdAt": post.createdAt.isoformat(),
        "updatedAt": post.updatedAt.isoformat(),
        "likes": post.likes,
        "dislikes": post.dislikes,
    }


# GET /api/posts/author/{author_id} - получение постов автора
@router.get("/author/{author_id}")
async def get_posts_by_author(author_id: int):
    try:
        # Получаем посты автора через сервис
        # Сервис сам проверит существование автора
        posts = PostService.get_posts_by_author(author_id)

        # Преобразуем посты в словари для JSON
        posts_list = []
        for post in posts:
            posts_list.append(
                {
                    "id": post.id,
                    "authorId": post.authorId,
                    "title": post.title,
                    "content": post.content,
                    "createdAt": post.createdAt.isoformat(),
                    "updatedAt": post.updatedAt.isoformat(),
                    "likes": post.likes,
                    "dislikes": post.dislikes,
                }
            )

        return posts_list
    except Exception as error:
        # Обрабатываем ошибку "Автор не найден"
        raise HTTPException(status_code=404, detail=str(error))


# PUT /api/posts/{post_id} - обновление поста
@router.put("/{post_id}")
async def update_post_data(post_id: int, post_data: UpdatePostSchema):
    # Обновляем пост через сервис
    post = PostService.update_post(post_id, post_data)

    # Если пост не найден - возвращаем 404
    if post is None:
        raise HTTPException(status_code=404, detail="Пост не найден")

    # Возвращаем обновленные данные
    return {
        "id": post.id,
        "authorId": post.authorId,
        "title": post.title,
        "content": post.content,
        "createdAt": post.createdAt.isoformat(),
        "updatedAt": post.updatedAt.isoformat(),
        "likes": post.likes,
        "dislikes": post.dislikes,
    }


# DELETE /api/posts/{post_id} - удаление поста
@router.delete("/{post_id}")
async def delete_post_by_id(post_id: int):
    # Удаляем пост через сервис
    success = PostService.delete_post(post_id)

    # Если пост не найден - возвращаем 404
    if not success:
        raise HTTPException(status_code=404, detail="Пост не найден")

    # Возвращаем сообщение об успехе
    return {"message": "Пост успешно удален"}
