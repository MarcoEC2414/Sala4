from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from posts.views import PostViewSet, hello_world  # 👈 importamos la vista

router = DefaultRouter()
router.register(r'posts', PostViewSet)

urlpatterns = [
    path('', hello_world),   # 👈 cuando abras http://127.0.0.1:8000/ mostrará el mensaje
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]
