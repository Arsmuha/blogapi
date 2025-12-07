# models/posts.py
from datetime import datetime


class Post:
    def __init__(self, id: int, authorId: int, title: str, content: str):
        self.id = id
        self.authorId = authorId
        self.title = title
        self.content = content
        self.createdAt = datetime.now()
        self.updatedAt = datetime.now()
        self.likes = 0
        self.dislikes = 0
