from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse
from .models import Categoria, Producto

class CrudTests(TestCase):
    def setUp(self):
        self.cat = Categoria.objects.create(nombre='Procesadores')
        self.staff = get_user_model().objects.create_user('operador', password='clave-prueba-123', is_staff=True)
        self.client.force_login(self.staff)
        self.data = {
            'sku':'CPU-001', 'nombre':'Procesador Demo', 'descripcion':'Demo',
            'categoria':self.cat.pk, 'precio':150000, 'stock':7, 'activo':'on',
        }

    def test_crear_y_listar(self):
        response = self.client.post(reverse('producto_crear'), self.data)
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Producto.objects.filter(sku='CPU-001').exists())
        self.assertContains(self.client.get(reverse('producto_lista')), 'Procesador Demo')

    def test_sku_duplicado(self):
        self.client.post(reverse('producto_crear'), self.data)
        response = self.client.post(reverse('producto_crear'), self.data)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Producto.objects.filter(sku='CPU-001').count(), 1)

    def test_editar(self):
        obj = Producto.objects.create(sku='CPU-1', nombre='Viejo', categoria=self.cat, precio=100, stock=1)
        new_data = dict(self.data, nombre='Nuevo', sku='CPU-1')
        self.client.post(reverse('producto_editar', args=[obj.pk]), new_data)
        obj.refresh_from_db()
        self.assertEqual(obj.nombre, 'Nuevo')

    def test_baja_logica_unicamente_post(self):
        obj = Producto.objects.create(sku='CPU-2', nombre='Baja', categoria=self.cat, precio=100, stock=1)
        ruta = reverse('producto_eliminar', args=[obj.pk])
        self.assertEqual(self.client.get(ruta).status_code, 200)
        obj.refresh_from_db()
        self.assertTrue(obj.activo)
        self.assertEqual(self.client.post(ruta).status_code, 302)
        obj.refresh_from_db()
        self.assertFalse(obj.activo)
        self.assertNotContains(self.client.get(reverse('producto_lista')), 'Baja')

    def test_restriccion_no_staff(self):
        self.client.logout()
        regular = get_user_model().objects.create_user('cliente', password='clave-prueba-123')
        self.client.force_login(regular)
        self.assertEqual(self.client.get(reverse('producto_crear')).status_code, 302)
        obj = Producto.objects.create(sku='CPU-3', nombre='Restringido', categoria=self.cat, precio=100, stock=1)
        self.assertEqual(self.client.get(reverse('producto_editar', args=[obj.pk])).status_code, 302)
        self.assertEqual(self.client.get(reverse('producto_eliminar', args=[obj.pk])).status_code, 302)

    def test_rechazar_stock_negativo(self):
        response = self.client.post(reverse('producto_crear'), dict(self.data, stock=-5))
        self.assertEqual(response.status_code, 200)
        self.assertFalse(Producto.objects.filter(sku='CPU-001').exists())
