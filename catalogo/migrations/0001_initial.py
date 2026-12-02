from django.db import migrations, models
import django.db.models.deletion
import django.core.validators
class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name='Categoria',
            fields=[('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),('nombre',models.CharField(max_length=100,unique=True))],
            options={'ordering':['nombre']},
        ),
        migrations.CreateModel(
            name='Producto',
            fields=[
                ('id',models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name='ID')),
                ('nombre',models.CharField(max_length=150)),
                ('descripcion',models.TextField(blank=True)),
                ('precio',models.PositiveIntegerField(help_text='Precio en pesos chilenos',validators=[django.core.validators.MinValueValidator(1)])),
                ('stock',models.PositiveIntegerField(default=0)),
                ('sku',models.CharField(max_length=40,unique=True,verbose_name='Código SKU')),
                ('activo',models.BooleanField(default=True)),
                ('creado',models.DateTimeField(auto_now_add=True)),
                ('actualizado',models.DateTimeField(auto_now=True)),
                ('categoria',models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,related_name='productos',to='catalogo.categoria')),
            ],
            options={'ordering':['nombre']},
        ),
    ]
