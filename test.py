import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from logistica.models import Cliente, Vehiculo, Envio
from datetime import date

cliente1 = Cliente.objects.create(
    nombre="Juan Perez",
    telefono="6641234567",
    correo="juan@email.com",
    direccion="Tijuana Centro"
)

vehiculo1 = Vehiculo.objects.create(
    placa="ABC123",
    modelo="Nissan 2020",
    capacidad=1000
)

Envio.objects.create(
    origen="Tijuana",
    destino="Mexicali",
    peso=200,
    fecha_envio=date.today(),
    estado="Pendiente",
    cliente=cliente1,
    vehiculo=vehiculo1
)
print("✅ Datos insertados")¿