from rest_framework import status
from rest_framework.response import Response
# from rest_framework.permissions import AllowAny, IsAuthenticated, IsAuthenticatedOrReadOnly
from rest_framework.decorators import action

from core.abstract.viewsets import AbstractViewSet
from core.post.serializers import PostSerializer
from core.post.models import Post
from core.auth.permissions import UserPermission


class PostViewSet(AbstractViewSet):
    http_method_names = ("get", "post", "put", "delete")
    serializer_class = PostSerializer
    permission_classes = (UserPermission,)

    # Проверка прав доступа
    # Создание объекта класса Post доступно лишь для авторизованного пользователя
    #def get_permissions(self):
    #    if self.action == "create":
    #        permission_classes = (IsAuthenticated,)
    #    else:
    #        permission_classes = (AllowAny,)

    #    return [permission() for permission in permission_classes]

    def get_queryset(self):
        return Post.objects.all()
    
    # Извлечение конкретного объекта класса Post при помощи public_id, представленного в URL
    def get_object(self):
        obj = Post.objects.get_object_by_public_id(self.kwargs["pk"])
        self.check_object_permissions(self.request, obj)
        
        return obj

    # Метод create исполняется при отправке POST запроса на конечную точку, сязанную с данным пердставлением
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    # Метод для сохранения текущей публикации пользователем
    # Параметр detail=True указывает на то, что действие направлено на единичный объект
    @action(methods=["post"], detail=True)
    def save_post(self, request, *args, **kwargs):
        post = self.get_object()
        user = self.request.user

        user.save_post(post)

        serializer = self.serializer_class(post)

        return Response(serializer.data, status=status.HTTP_200_OK)

    # Метод для удаления публикации из числа сохранённых
    @action(methods=["post"], detail=True)
    def remove_saved_post(self, request, *args, **kwargs):
        post = self.get_object()
        user = self.request.user

        user.remove_from_saved(post)

        serializer = self.serializer_class(post)

        return Response(serializer.data, status=status.HTTP_200_OK)
