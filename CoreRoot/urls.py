from django.contrib import admin
from django.urls import path

from django.conf import settings
from django.conf.urls.static import static

from core.routers import router, posts_router

urlpatterns = [
    path('admin/', admin.site.urls),
    *router.urls,
    *posts_router.urls,
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
