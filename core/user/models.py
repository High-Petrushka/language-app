from django.contrib.auth.models import AbstractUser, BaseUserManager, PermissionsMixin
from django.db import models

from core.abstract.models import AbstractManager, AbstractModel
from core.post.models import Post


class UserManager(BaseUserManager, AbstractManager):

    def create_user(self, username, email, password=None, **kwargs):
        if username is None:
            raise TypeError('Users must have an username.')
        if email is None:
            raise TypeError('Users must have an email.')
        if password is None:
            raise TypeError('Users must have a password.')

        user = self.model(
            username=username,
            email=self.normalize_email(email),
            **kwargs
        )
        user.set_password(password)
        user.save(using=self._db)

        return user

    def create_superuser(self, username, email, password=None, **kwargs):
        if password is None:
            raise TypeError('Superusers must have a password.')
        if email is None:
            raise TypeError('Superusers must have an email.')
        if username is None:
            raise TypeError('Superusers must have an username.')

        user = self.create_user(
            username, email, password, **kwargs
        )
        user.is_superuser = True
        user.save(self._db)

        return user



class User(AbstractUser, PermissionsMixin, AbstractModel):
    username = models.CharField(
        db_index=True, max_length=255, unique=True
    )
    first_name = models.CharField(max_length=255)
    last_name = models.CharField(max_length=255)
    email = models.EmailField(
        db_index=True, unique=True
    )
    avatar = models.ImageField(upload_to='media/', null=True, blank=True)
    bio = models.TextField(null=True, blank=True)
    posts_saved = models.ManyToManyField(Post, related_name="saved_by")
    is_active = models.BooleanField(default=True)
    is_superuser = models.BooleanField(default=False)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    objects = UserManager()

    def __str__(self):
        return f"{self.email}"

    @property
    def name(self):
        return f"{self.first_name} {self.last_name}"

    def save_post(self, post):
        return self.posts_saved.add(post)

    def remove_from_saved(self, post):
        return self.posts_saved.remove(post)

    def has_saved(self, post):
        return self.posts_saved.filter(pk=post.pk).exists()

