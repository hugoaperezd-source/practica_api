# Practica API - Evaluación Final

API REST desarrollada con Django y Django REST Framework, basada en el modelo `Destino` de `practica`.

## Endpoints
- `GET /api/destinos/` — Lista todos los destinos.
- `POST /api/destinos/` — Crea un nuevo destino.
- `GET /api/destinos/<id>/` — Obtiene un destino por su ID.
- `PUT /api/destinos/<id>/` — Actualiza un destino existente.
- `DELETE /api/destinos/<id>/` — Elimina un destino.

Todos los endpoints requieren **Autenticación Básica HTTP**.

## Ejecución local
```powershell
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed_api
python manage.py runserver 8001
```

Usuario por defecto para Basic Auth:
- Usuario: `api_user`
- Contraseña: `api_password123`
