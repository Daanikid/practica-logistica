from rest_framework import serializers
from .models import Cliente, Conductor, Vehiculo, Envio


class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = '__all__'


class ConductorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Conductor
        fields = '__all__'


class VehiculoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vehiculo
        fields = '__all__'


class EnvioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Envio
        fields = '__all__'
        
class EnvioDetailSerializer(serializers.ModelSerializer):
    cliente = ClienteSerializer(read_only=True)
    vehiculo = VehiculoSerializer(read_only=True)

    class Meta:
        model = Envio
        fields = '__all__'