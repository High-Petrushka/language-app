from rest_framework import viewsets
from rest_framework import filters

class AbstractViewSet(viewsets.ModelViewSet):
    # Устанавливает порядок фильтрации поумолчанию
    filter_backends = [filters.OrderingFilter]
    # Поля, которые могут быть использованы в качестве параметров упорядочения при отправке запроса
    ordering_fields = ['updated', 'created']
    # Устанавливает, в каком порядке отравлять множество объектов в качестве ответа
    ordering = ['-updated']