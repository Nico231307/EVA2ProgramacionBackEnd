from django.db import models

# Create your models here.
# CORREGIDO
class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    precio = models.PositiveIntegerField()
    stock = models.PositiveIntegerField()
    description = models.TextField()
    imagenes = models.CharField(max_length=355)
    categoria = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre  # ← Faltaba indentación