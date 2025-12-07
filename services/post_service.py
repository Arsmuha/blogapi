# services/post_service.py
from models.storage import storage
from schemas.posts import CreatePostSchema, UpdatePostSchema


class PostService:
    @staticmethod
    def create_post(post_data: CreatePostSchema):
        # Проверяем существование автора
        author = storage.get_user_by_id(post_data.authorId)
        if not author:
            raise ValueError("Автор не найден")

        return storage.create_post(
            authorId=post_data.authorId, title=post_data.title, content=post_data.content
        )

    @staticmethod
    def get_all_posts():
        return storage.get_all_posts()

    @staticmethod
    def get_post_by_id(post_id: int):
        return storage.get_post_by_id(post_id)

    @staticmethod
    def get_posts_by_author(author_id: int):
        author = storage.get_user_by_id(author_id)
        if not author:
            raise ValueError("Автор не найден")
        return storage.get_posts_by_author(author_id)

    @staticmethod
    def update_post(post_id: int, post_data: UpdatePostSchema):
        return storage.update_post(
            post_id=post_id, title=post_data.title, content=post_data.content
        )

    @staticmethod
    def delete_post(post_id: int):
        return storage.delete_post(post_id)

    @staticmethod
    def like_post(post_id: int):
        return storage.like_post(post_id)

    @staticmethod
    def dislike_post(post_id: int):
        return storage.dislike_post(post_id)
