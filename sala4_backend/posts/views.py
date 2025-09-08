from rest_framework import viewsets
from django.http import JsonResponse
from .models import Post, Transaccion
from .serializers import PostSerializer, TransaccionSerializer


class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all().order_by('-created_at')
    serializer_class = PostSerializer


class TransaccionViewSet(viewsets.ModelViewSet):
    queryset = Transaccion.objects.all().order_by('-fecha')
    serializer_class = TransaccionSerializer


# 👇 Vista de prueba
def hello_world(request):
    return JsonResponse({"message": "Hola desde Django!"})
