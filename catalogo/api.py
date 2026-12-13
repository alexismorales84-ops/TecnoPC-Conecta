
from django.http import JsonResponse
from django.utils.cache import patch_vary_headers
from django.views.decorators.http import require_GET

from .models import Producto


@require_GET
def api_productos(request):
    productos = (
        Producto.objects
        .filter(activo=True)
        .select_related("categoria")
        .order_by("nombre")
    )

    datos = [
        {
            "id": producto.id,
            "nombre": producto.nombre,
            "descripcion": producto.descripcion,
            "categoria": producto.categoria.nombre,
            "precio": producto.precio,
            "stock": producto.stock,
        }
        for producto in productos
    ]

    respuesta = JsonResponse({
        "productos": datos
    })

    origenes_permitidos = {
        "https://glowing-creponne-0d2d06.netlify.app",
        "http://localhost:8100",
        "http://localhost",
        "https://localhost",
        "capacitor://localhost",
    }

    origen = request.headers.get("Origin")

    if origen in origenes_permitidos:
        respuesta["Access-Control-Allow-Origin"] = origen
        patch_vary_headers(respuesta, ["Origin"])

    return respuesta
