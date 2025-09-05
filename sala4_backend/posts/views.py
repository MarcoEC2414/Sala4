from django.shortcuts import render
from rest_framework import viewsets
from django.http import JsonResponse
from .models import Post
from .serializers import PostSerializer


class PostViewSet(viewsets.ModelViewSet):
    queryset = Post.objects.all().order_by('-created_at')
    serializer_class = PostSerializer


# 👇 Vista de prueba
def hello_world(request):
    return JsonResponse({"message": "Hola desde Django!"})


