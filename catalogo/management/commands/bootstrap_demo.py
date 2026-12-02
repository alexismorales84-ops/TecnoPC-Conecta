"""Inicialización idempotente de datos ficticios para demostración en Render."""
import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from catalogo.models import Categoria, Producto


class Command(BaseCommand):
    help = 'Crea categoría y producto ficticio. Opcionalmente configura administrador desde variables privadas.'

    def handle(self, *args, **options):
        categoria, _ = Categoria.objects.get_or_create(nombre='Procesadores')
        producto, creado = Producto.objects.get_or_create(
            sku='CPU-DEMO-001',
            defaults={
                'nombre': 'Procesador de demostración',
                'descripcion': 'Registro ficticio para comprobar el catálogo web.',
                'categoria': categoria,
                'precio': 129990,
                'stock': 8,
                'activo': True,
            },
        )
        self.stdout.write(
            self.style.SUCCESS('Producto ficticio disponible' if creado else 'Producto ficticio ya existente')
        )
        username = os.getenv('DJANGO_ADMIN_USERNAME', '').strip()
        password = os.getenv('DJANGO_ADMIN_PASSWORD', '')
        if not username or not password:
            self.stdout.write('Administrador no configurado: defina credenciales privadas en Render.')
            return
        if len(password) < 12:
            raise RuntimeError('DJANGO_ADMIN_PASSWORD debe tener al menos 12 caracteres')
        User = get_user_model()
        user, created = User.objects.get_or_create(username=username)
        if created:
            user.set_password(password)
            user.is_staff = True
            user.is_superuser = True
            user.is_active = True
            user.save()
            self.stdout.write(self.style.SUCCESS('Administrador de demostración creado'))
        else:
            self.stdout.write('Administrador existente: no se cambió la contraseña.')
