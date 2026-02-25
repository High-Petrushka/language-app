from rest_framework import serializers
from rest_framework.exceptions import ValidationError

from core.abstract.serializers import AbstractSerializer

from core.user.models import User
from core.post.models import Post

class PostSerializer(serializers.ModelSerializer):
    # Указываем цель для формирования отношения 
    # В частности, public_id будет передан в тело запроса для идентификации пользователя
    author = serializers.SlugRelatedField(
        queryset=User.objects.all(), slug_field="public_id"
    )

    # Проверка соотношения текущего пользователя и значения, записанного в поле author
    def validate_author(self, value):
        # Словарь context доступен для каждого экземпляра класса ModelSerializer
        # Он содержит объект запроса (request), позволяя тем самым осуществлять некоторые проверки
        if self.context["request"].user != value:
            raise ValidationError("Вы не можете создать пост для другого пользователя!")
        return value

    class Meta:
        model = Post
        fields = ["id", "title", "author", "body", "edited", "created", "updated"]
        read_only_fields = ["edited"]