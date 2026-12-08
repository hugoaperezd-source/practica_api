from django.urls import path

from .views import DestinoDetailAPIView, DestinoListCreateAPIView

urlpatterns = [
    path('destinos/', DestinoListCreateAPIView.as_view(), name='destino-list-create'),
    path('destinos/<int:pk>/', DestinoDetailAPIView.as_view(), name='destino-detail'),
]
