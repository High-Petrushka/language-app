from rest_framework import serializers
from rest_framework.exceptions import ValidationError

from core.abstract.serializers import AbstractSerializer
from core.user.serializers import UserSerializer
from core.comment.models import Comment
from core.user.models import User
from core.post.models import Post


class CommentSerializer(AbstractSerializer):
    # Представление автора комментария в ответе (в виде public_id объекта)
    author = serializers.SlugRelatedField(
        queryset=User.objects.all(), slug_field="public_id"
    )
    # Представление оригинальной публикации в ответе (в виде public_id объекта)
    post = serializers.SlugRelatedField(
        queryset=Post.objects.all(), slug_field="public_id"
    )

    def validate_comment(self, value):
        if self.context["request"].user != value:
            raise ValidationError("Вы не можете создать комментарий для другого пользователя!")

        return value

    def validate_post(self, value):
        if self.instance:
            return self.instance.post

        return value

    # Замена public_id автора комментария в ответе на полное представление объекта
    def to_representation(self, instance):
        rep = super().to_representation(instance)
        author = User.objects.get_object_by_public_id(rep["author"])
        rep["author"] = UserSerializer(author).data

        return rep

    def update(self, instance, validated_data):
        if not instance.edited:
            validated_data["edited"] = True

        return super().update(instance, validated_data)

    class Meta:
        model = Comment
        fields = ["id", "author", "post", "body", "edited", "created", "updated"]
        read_only_fields = ["edited"]
