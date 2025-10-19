# CORREGIDO
from django.urls import path  # ← "unis" no existe, es "urls"
from . import views

urlpatterns = [
    path('', views.pagina_principal, name="pagina_principal"),  # ← nombre corregido
    path('categoria/<str:categoria_id>/', views.categoria, name="categoria"),
    path('detalle_producto/<int:producto_id>/', views.detalle_producto, name="detalle_producto")
]  # ← faltaba cerrar corchete