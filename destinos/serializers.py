from rest_framework import serializers

from .models import Destino


class DestinoSerializer(serializers.ModelSerializer):
    """Serializador para convertir objetos Destino a JSON y validar entradas."""

    class Meta:
        model = Destino
        fields = [
            'id',
            'nombre',
            'descripcion',
            'zona',
            'categoria',
            'autor',
            'comentario',
            'calificacion',
            'created',
            'updated',
        ]
        read_only_fields = ['id', 'created', 'updated']
