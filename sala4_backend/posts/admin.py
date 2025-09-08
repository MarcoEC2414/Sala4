from django.contrib import admin
from .models import Post
from django.utils.html import format_html
from .models import Transaccion


class PostAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'title', 'created_at', 'show_image')

    def show_image(self, obj):
        if obj.image_url:
            return format_html('<img src="{}" width="100" />', obj.image_url)
        return "No Image"
    show_image.short_description = "Imagen"

admin.site.register(Post, PostAdmin)

class TransaccionAdmin(admin.ModelAdmin):
    list_display = ('id', 'usuario', 'monto', 'tipo', 'fecha')
    list_filter = ('tipo', 'fecha')
    search_fields = ('usuario', 'descripcion')


admin.site.register(Transaccion, TransaccionAdmin)