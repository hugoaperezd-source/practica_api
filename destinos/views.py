from rest_framework import generics
from rest_framework.authentication import BasicAuthentication
from rest_framework.permissions import IsAuthenticated

from .models import Destino
from .serializers import DestinoSerializer


class DestinoListCreateAPIView(generics.ListCreateAPIView):
    """
    1er Endpoint: /api/destinos/
    - GET: Lista todos los destinos turísticos.
    - POST: Agrega un nuevo destino turístico.
    Requiere Autenticación Básica HTTP.
    """

    queryset = Destino.objects.all()
    serializer_class = DestinoSerializer
    authentication_classes = [BasicAuthentication]
    permission_classes = [IsAuthenticated]
    http_method_names = ['get', 'post', 'head', 'options']


class DestinoDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    """
    2do Endpoint: /api/destinos/<int:pk>/
    - GET: Obtiene un destino específico por su ID.
    - PUT: Actualiza completamente un destino existente.
    - DELETE: Elimina un destino existente.
    Requiere Autenticación Básica HTTP.
    """

    queryset = Destino.objects.all()
    serializer_class = DestinoSerializer
    authentication_classes = [BasicAuthentication]
    permission_classes = [IsAuthenticated]
    http_method_names = ['get', 'put', 'delete', 'head', 'options']
