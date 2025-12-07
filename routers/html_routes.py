# Роутер для HTML страниц
from fastapi import APIRouter, Request, Form, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from models.storage import storage
from services.post_service import PostService
from services.user_service import UserService

router = APIRouter(tags=["html"])
templates = Jinja2Templates(directory="templates")


# Главная страница
@router.get("/", response_class=HTMLResponse)
async def home_page(request: Request):
    posts = storage.get_all_posts()
    return templates.TemplateResponse("index.html", {"request": request, "posts": posts})


# Страница создания пользователя
@router.get("/users/create", response_class=HTMLResponse)
async def create_user_page(request: Request):
    return templates.TemplateResponse("create_user.html", {"request": request})


@router.post("/users/create", response_class=HTMLResponse)
async def create_user_handler(
    request: Request, email: str = Form(...), login: str = Form(...), password: str = Form(...)
):
    try:
        from schemas.users import CreateUserSchema

        user_data = CreateUserSchema(email=email, login=login, password=password)
        user = UserService.create_user(user_data)

        posts = storage.get_all_posts()
        return templates.TemplateResponse(
            "index.html",
            {
                "request": request,
                "posts": posts,
                "message": f"Пользователь '{login}' успешно создан! ID: {user.id}",
            },
        )
    except Exception as error:
        return templates.TemplateResponse(
            "create_user.html", {"request": request, "error": str(error)}
        )


# Страница создания поста
@router.get("/posts/create", response_class=HTMLResponse)
async def create_post_page(request: Request):
    users = storage.get_all_users()
    return templates.TemplateResponse("create_post.html", {"request": request, "users": users})


@router.post("/posts/create", response_class=HTMLResponse)
async def create_post_handler(
    request: Request, authorId: int = Form(...), title: str = Form(...), content: str = Form(...)
):
    try:
        from schemas.posts import CreatePostSchema

        post_data = CreatePostSchema(authorId=authorId, title=title, content=content)
        PostService.create_post(post_data)

        posts = storage.get_all_posts()
        return templates.TemplateResponse(
            "index.html",
            {"request": request, "posts": posts, "message": f"Пост '{title}' успешно создан!"},
        )
    except Exception as error:
        users = storage.get_all_users()
        return templates.TemplateResponse(
            "create_post.html", {"request": request, "users": users, "error": str(error)}
        )


# Страница просмотра поста
@router.get("/posts/{post_id}", response_class=HTMLResponse)
async def view_post_page(request: Request, post_id: int):
    post = storage.get_post_by_id(post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Пост не найден")

    return templates.TemplateResponse("post.html", {"request": request, "post": post})


# Страница редактирования поста
@router.get("/posts/{post_id}/edit", response_class=HTMLResponse)
async def edit_post_page(request: Request, post_id: int):
    post = storage.get_post_by_id(post_id)
    if not post:
        raise HTTPException(status_code=404, detail="Пост не найден")

    return templates.TemplateResponse("edit_post.html", {"request": request, "post": post})


@router.post("/posts/{post_id}/edit", response_class=HTMLResponse)
async def edit_post_handler(
    request: Request, post_id: int, title: str = Form(...), content: str = Form(...)
):
    from schemas.posts import UpdatePostSchema

    post_data = UpdatePostSchema(title=title, content=content)
    post = PostService.update_post(post_id, post_data)

    if not post:
        raise HTTPException(status_code=404, detail="Пост не найден")

    posts = storage.get_all_posts()
    return templates.TemplateResponse(
        "index.html", {"request": request, "posts": posts, "message": "Пост успешно обновлен!"}
    )


# Удаление поста
@router.post("/posts/{post_id}/delete")
async def delete_post_handler(post_id: int):
    success = PostService.delete_post(post_id)
    if not success:
        raise HTTPException(status_code=404, detail="Пост не найден")

    return RedirectResponse(url="/", status_code=303)


# Лайк поста
@router.post("/posts/{post_id}/like")
async def like_post_handler(post_id: int):
    success = PostService.like_post(post_id)
    if not success:
        raise HTTPException(status_code=404, detail="Пост не найден")

    return RedirectResponse(url=f"/posts/{post_id}", status_code=303)


# Дизлайк поста
@router.post("/posts/{post_id}/dislike")
async def dislike_post_handler(post_id: int):
    success = PostService.dislike_post(post_id)
    if not success:
        raise HTTPException(status_code=404, detail="Пост не найден")

    return RedirectResponse(url=f"/posts/{post_id}", status_code=303)
