from django.db import models
from django.db import models
from django.contrib.auth.models import User


class Cliente(models.Model):
    nombre = models.CharField(max_length=255)
    telefono = models.CharField(max_length=20)
    correo = models.EmailField()
    direccion = models.TextField()
    fecha_registro = models.DateTimeField(auto_now_add=True)
    datos_extra = models.JSONField(blank=True, null=True)

class Conductor(models.Model):
    nombre = models.CharField(max_length=255)
    telefono = models.CharField(max_length=20)
    licencia = models.CharField(max_length=50)
    fecha_registro = models.DateTimeField(auto_now_add=True)
    datos_extra = models.JSONField(blank=True, null=True)

class Vehiculo(models.Model):
    placa = models.CharField(max_length=20)
    modelo = models.CharField(max_length=50)
    capacidad = models.FloatField()
    fecha_registro = models.DateTimeField(auto_now_add=True)

class Envio(models.Model):
    ESTADOS = [
        ('Pendiente', 'Pendiente'),
        ('En Ruta', 'En Ruta'),
        ('Entregado', 'Entregado'),
    ]

    origen = models.CharField(max_length=100)
    destino = models.CharField(max_length=100)
    peso = models.FloatField()

    fecha_envio = models.DateField()

    estado = models.CharField(
        max_length=20,
        choices=ESTADOS
    )

    cliente = models.ForeignKey(
        Cliente,
        on_delete=models.CASCADE
    )

    vehiculo = models.ForeignKey(
        Vehiculo,
        on_delete=models.CASCADE
    )
