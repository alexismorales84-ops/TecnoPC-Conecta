from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Producto
from .forms import ProductoForm

def staff_required(user):
    return user.is_authenticated and user.is_staff

@login_required
def producto_lista(request):
    q = request.GET.get('q','').strip()
    productos = Producto.objects.filter(activo=True).select_related('categoria')
    if q:
        productos = productos.filter(nombre__icontains=q)
    return render(request, 'catalogo/lista.html', {'productos':productos,'q':q})

@login_required
def producto_detalle(request, pk):
    producto = get_object_or_404(Producto.objects.filter(activo=True).select_related('categoria'), pk=pk)
    return render(request, 'catalogo/detalle.html', {'producto':producto})

@user_passes_test(staff_required, login_url='login')
def producto_crear(request):
    form = ProductoForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        obj = form.save()
        messages.success(request, 'Producto creado correctamente.')
        return redirect(obj.get_absolute_url())
    return render(request, 'catalogo/formulario.html', {'form':form,'titulo':'Nuevo producto'})

@user_passes_test(staff_required, login_url='login')
def producto_editar(request, pk):
    obj = get_object_or_404(Producto, pk=pk)
    form = ProductoForm(request.POST or None, instance=obj)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Producto actualizado correctamente.')
        return redirect(obj.get_absolute_url())
    return render(request, 'catalogo/formulario.html', {'form':form,'titulo':'Editar producto'})

@user_passes_test(staff_required, login_url='login')
def producto_eliminar(request, pk):
    obj = get_object_or_404(Producto, pk=pk, activo=True)
    if request.method == 'POST':
        obj.activo = False
        obj.save(update_fields=['activo'])
        messages.success(request, 'Producto desactivado correctamente.')
        return redirect('producto_lista')
    return render(request, 'catalogo/eliminar.html', {'producto':obj})
