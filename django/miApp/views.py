
from django.shortcuts import render, get_object_or_404  # ← añadir get_object_or_404
from .models import Producto

def pagina_principal(request):
    context = {}
    producto_total = Producto.objects.all()
    context['producto_total'] = producto_total  # ← sintaxis corregida
    return render(request, 'pagina_principal.html', context)

def categoria(request, categoria_id):
    context = {}
    categoria_lower = categoria_id.lower()
    producto = Producto.objects.filter(categoria__iexact=categoria_lower)
    context['producto'] = producto
    context['categoria_id'] = categoria_id
    return render(request, 'categoria.html', context)

def detalle_producto(request, producto_id):
    context = {}
    producto = get_object_or_404(Producto, id=producto_id)  # ← método más seguro
    context['producto'] = producto  # ← sintaxis corregida
    return render(request, 'detalle.html', context)