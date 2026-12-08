from django.contrib import admin

from .models import Destino


@admin.register(Destino)
class DestinoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'zona', 'categoria', 'calificacion', 'autor', 'created')
    search_fields = ('nombre', 'zona', 'categoria', 'autor')
    list_filter = ('zona', 'categoria')
