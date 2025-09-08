from django.contrib import admin
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from posts.views import PostViewSet, TransaccionViewSet, hello_world  # 👈 ahora sí importamos TransaccionViewSet

router = DefaultRouter()
router.register(r'posts', PostViewSet)
router.register(r'transacciones', TransaccionViewSet)   # 👈 registrada la ruta

urlpatterns = [
    path('', hello_world),
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]
