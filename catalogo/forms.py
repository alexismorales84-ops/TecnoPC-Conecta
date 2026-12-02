from django import forms
from .models import Producto

class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = ['sku','nombre','descripcion','categoria','precio','stock','activo']
        widgets = {'descripcion':forms.Textarea(attrs={'rows':3})}
