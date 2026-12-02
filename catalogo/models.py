from django.core.validators import MinValueValidator
from django.db import models
from django.urls import reverse

class Categoria(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    def __str__(self):
        return self.nombre
    class Meta:
        ordering = ['nombre']

class Producto(models.Model):
    nombre = models.CharField(max_length=150)
    descripcion = models.TextField(blank=True)
    categoria = models.ForeignKey(Categoria, on_delete=models.PROTECT, related_name='productos')
    precio = models.PositiveIntegerField(validators=[MinValueValidator(1)], help_text='Precio en pesos chilenos')
    stock = models.PositiveIntegerField(default=0)
    sku = models.CharField(max_length=40, unique=True, verbose_name='Código SKU')
    activo = models.BooleanField(default=True)
    creado = models.DateTimeField(auto_now_add=True)
    actualizado = models.DateTimeField(auto_now=True)
    def __str__(self):
        return f'{self.sku} - {self.nombre}'
    def get_absolute_url(self):
        return reverse('producto_detalle', kwargs={'pk':self.pk})
    class Meta:
        ordering = ['nombre']
