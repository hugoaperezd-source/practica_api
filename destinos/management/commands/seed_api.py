from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from destinos.models import Destino

User = get_user_model()


class Command(BaseCommand):
    help = 'Crea el usuario para Autenticación Básica y destinos iniciales de ejemplo.'

    def handle(self, *args, **options):
        if not User.objects.filter(username='api_user').exists():
            User.objects.create_user(username='api_user', password='api_password123')
            self.stdout.write(self.style.SUCCESS('Usuario api_user creado (clave: api_password123).'))
        else:
            self.stdout.write('Usuario api_user ya existe.')

        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser(username='admin', email='admin@example.com', password='admin123')
            self.stdout.write(self.style.SUCCESS('Superusuario admin creado (clave: admin123).'))

        if not Destino.objects.exists():
            ejemplos = [
                {
                    'nombre': 'Torres del Paine',
                    'descripcion': 'Parque nacional emblemático de la Patagonia chilena con glaciares, lagos turquesa y macizos graníticos.',
                    'zona': 'Zona Austral',
                    'categoria': 'Montaña',
                    'autor': 'Camila Rojas',
                    'comentario': 'Senderos espectaculares y vistas inolvidables al amanecer.',
                    'calificacion': 4.9,
                },
                {
                    'nombre': 'Valle de la Luna',
                    'descripcion': 'Paisaje desértico de formaciones salinas y dunas en pleno Desierto de Atacama.',
                    'zona': 'Zona Norte',
                    'categoria': 'Desierto',
                    'autor': 'Matías Soto',
                    'comentario': 'El atardecer sobre las dunas parece de otro planeta.',
                    'calificacion': 4.8,
                },
                {
                    'nombre': 'Isla Grande de Chiloé',
                    'descripcion': 'Archipiélago reconocido por sus palafitos, iglesias patrimoniales y rica gastronomía.',
                    'zona': 'Zona Sur',
                    'categoria': 'Cultural',
                    'autor': 'Valentina Muñoz',
                    'comentario': 'Gente muy amable y curanto inolvidable.',
                    'calificacion': 4.7,
                },
            ]
            for item in ejemplos:
                Destino.objects.create(**item)
            self.stdout.write(self.style.SUCCESS(f'Se crearon {len(ejemplos)} destinos iniciales.'))
        else:
            self.stdout.write('Ya existen destinos en la base de datos.')
