from rest_framework import serializers
from rest_framework.exceptions import ValidationError

from core.abstract.serializers import AbstractSerializer
from core.user.serializers import UserSerializer

from core.user.models import User
from core.post.models import Post

class PostSerializer(AbstractSerializer):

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

    # Извлечение объекта текущего пользователя при помощи public_id
    def to_representation(self, instance):
        rep = super().to_representation(instance)
        author = User.objects.get_object_by_public_id(rep["author"])

        # Замена public_id в ответе на объект пользователя
        rep["author"] = UserSerializer(author).data

        return rep

    # Установка значения True для поля edited при отправке POST запроса для некоторого объекта класса Post
    def update(self, instance, validated_data):
        if not instance.edited:
            validated_data["edited"] = True

        return super().update(instance, validated_data)

    class Meta:
        model = Post
        fields = ["id", "title", "author", "body", "edited", "created", "updated"]
        read_only_fields = ["edited"]