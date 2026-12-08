import base64

from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Destino

User = get_user_model()


class DestinoAPITests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='testpassword123')
        token = base64.b64encode(b'testuser:testpassword123').decode('utf-8')
        self.auth_header = f'Basic {token}'
        self.destino = Destino.objects.create(
            nombre='Lago Llanquihue',
            descripcion='Hermoso lago en la Región de Los Lagos.',
            zona='Zona Sur',
            categoria='Lago',
            autor='Prueba',
            comentario='Muy tranquilo.',
            calificacion='4.5',
        )

    def test_requiere_autenticacion_basica(self):
        url_list = reverse('destino-list-create')
        url_detail = reverse('destino-detail', args=[self.destino.id])
        self.assertEqual(self.client.get(url_list).status_code, status.HTTP_401_UNAUTHORIZED)
        self.assertEqual(self.client.post(url_list, {}).status_code, status.HTTP_401_UNAUTHORIZED)
        self.assertEqual(self.client.get(url_detail).status_code, status.HTTP_401_UNAUTHORIZED)
        self.assertEqual(self.client.put(url_detail, {}).status_code, status.HTTP_401_UNAUTHORIZED)
        self.assertEqual(self.client.delete(url_detail).status_code, status.HTTP_401_UNAUTHORIZED)

    def test_crud_completo_con_basic_auth(self):
        self.client.credentials(HTTP_AUTHORIZATION=self.auth_header)

        # 1. GET lista
        url_list = reverse('destino-list-create')
        resp_get = self.client.get(url_list)
        self.assertEqual(resp_get.status_code, status.HTTP_200_OK)
        self.assertEqual(len(resp_get.data), 1)

        # 2. POST crear
        payload = {
            'nombre': 'San Pedro de Atacama',
            'descripcion': 'Oasis en el desierto más árido del mundo.',
            'zona': 'Zona Norte',
            'categoria': 'Desierto',
            'autor': 'Ana',
            'comentario': 'Cielos increíbles.',
            'calificacion': '4.9',
        }
        resp_post = self.client.post(url_list, payload, format='json')
        self.assertEqual(resp_post.status_code, status.HTTP_201_CREATED)
        nuevo_id = resp_post.data['id']

        # 3. GET detalle (parámetro id)
        url_detail = reverse('destino-detail', args=[nuevo_id])
        resp_detail = self.client.get(url_detail)
        self.assertEqual(resp_detail.status_code, status.HTTP_200_OK)
        self.assertEqual(resp_detail.data['nombre'], 'San Pedro de Atacama')

        # 4. PUT actualizar
        payload['comentario'] = 'Cielos increíbles y salares únicos.'
        resp_put = self.client.put(url_detail, payload, format='json')
        self.assertEqual(resp_put.status_code, status.HTTP_200_OK)
        self.assertEqual(resp_put.data['comentario'], 'Cielos increíbles y salares únicos.')

        # 5. DELETE eliminar
        resp_del = self.client.delete(url_detail)
        self.assertEqual(resp_del.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Destino.objects.filter(id=nuevo_id).exists())
