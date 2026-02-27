from core.abstract.viewsets import AbstractViewSet
from core.auth.permissions import UserPermission
from core.comment.models import Comment
from core.comment.serializers import CommentSerializer


class CommentViewSet(AbstractViewSet):
    http_method_names = ("get", "post", "put", "delete")
    permission_classes = UserPermission
    serializer_class = CommentSerializer