
from django.urls import path

from . import views
from . import api

urlpatterns = [
    # Catálogo web existente
    path(
        '',
        views.producto_lista,
        name='producto_lista'
    ),

    # Crear producto
    path(
        'producto/nuevo/',
        views.producto_crear,
        name='producto_crear'
    ),

    # Ver detalle
    path(
        'producto/<int:pk>/',
        views.producto_detalle,
        name='producto_detalle'
    ),

    # Editar producto
    path(
        'producto/<int:pk>/editar/',
        views.producto_editar,
        name='producto_editar'
    ),

    # Desactivar producto
    path(
        'producto/<int:pk>/eliminar/',
        views.producto_eliminar,
        name='producto_eliminar'
    ),

    # API REST de consulta para Ionic
    path(
        'api/productos/',
        api.api_productos,
        name='api_productos'
    ),
]
