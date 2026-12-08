from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Destino(models.Model):
    """Modelo de destino turístico expuesto por la API REST (basado en practica/gallery)."""

    nombre = models.CharField(max_length=100, verbose_name='Nombre del destino')
    descripcion = models.TextField(verbose_name='Descripción del destino')
    zona = models.CharField(max_length=100, default='Zona Sur', verbose_name='Zona geográfica')
    categoria = models.CharField(max_length=100, default='Naturaleza', verbose_name='Categoría')
    autor = models.CharField(max_length=100, verbose_name='Autor de la reseña')
    comentario = models.TextField(verbose_name='Comentario del destino')
    calificacion = models.DecimalField(
        max_digits=2,
        decimal_places=1,
        validators=[MinValueValidator(0.0), MaxValueValidator(5.0)],
        verbose_name='Calificación del destino',
    )
    created = models.DateTimeField(auto_now_add=True, verbose_name='Fecha de creación')
    updated = models.DateTimeField(auto_now=True, verbose_name='Fecha de actualización')

    class Meta:
        verbose_name = 'Destino'
        verbose_name_plural = 'Destinos'
        ordering = ['-created']

    def __str__(self):
        return self.nombre
