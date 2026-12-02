from django.contrib import admin
from .models import Categoria, Producto
@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    search_fields = ['nombre']
@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ['sku','nombre','categoria','precio','stock','activo']
    list_filter = ['activo','categoria']
    search_fields = ['sku','nombre']
