# schemas/posts.py
from pydantic import BaseModel, validator


class CreatePostSchema(BaseModel):
    authorId: int
    title: str
    content: str

    @validator("title")
    def validate_title(cls, title):
        if len(title) < 3:
            raise ValueError("Заголовок должен быть не менее 3 символов")
        if len(title) > 100:
            raise ValueError("Заголовок должен быть не более 100 символов")
        return title

    @validator("content")
    def validate_content(cls, content):
        if len(content) < 10:
            raise ValueError("Текст поста должен быть не менее 10 символов")
        return content


class UpdatePostSchema(BaseModel):
    title: str
    content: str
