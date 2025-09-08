from rest_framework import serializers
from .models import Post, Transaccion   # 👈 importamos también Transaccion


class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = ['id', 'user', 'title', 'content', 'image_url', 'created_at', 'updated_at']


class TransaccionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transaccion
        fields = ['id', 'usuario', 'monto', 'tipo', 'descripcion', 'fecha']
