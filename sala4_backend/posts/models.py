from django.db import models
from django.contrib.auth.models import User 

class Post(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=255, null=True, blank=True)  # Nuevo campo
    content = models.TextField()
    image_url = models.CharField(max_length=500, null=True, blank=True)  # Nuevo campo
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)  # Para actualizar al editar

    def __str__(self):
        return self.title if self.title else f"{self.user.username} - {self.content[:30]}"

# 🚀 NUEVO MODELO PARA MYSQL
class Transaccion(models.Model):
    usuario = models.CharField(max_length=100)
    monto = models.DecimalField(max_digits=10, decimal_places=2)
    tipo = models.CharField(
        max_length=10,
        choices=[('ingreso', 'Ingreso'), ('gasto', 'Gasto')]
    )
    descripcion = models.TextField(blank=True, null=True)
    fecha = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.usuario} - {self.tipo} - {self.monto}"