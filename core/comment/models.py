from django.db import models

from core.abstract.models import AbstractManager, AbstractModel
from core.user.models import User
from core.post.models import Post


class CommentManager(AbstractManager):
    pass

class Comment(AbstractModel):
    author = models.ForeignKey(User, on_delete=models.PROTECT)
    post = models.ForeignKey(Post, on_delete=models.PROTECT)
    body = models.TextField()
    edited = models.BooleanField(default=False)

    objects = CommentManager()

    def __str__(self):
        return f"Comment by {self.author.username}"
