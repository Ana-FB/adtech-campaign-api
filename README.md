cat > README.md <<'EOF'
# AdTech Campaign API

API REST de demostración para consultar campañas y métricas publicitarias. Desarrollada con FastAPI y protegida con API key.

## Endpoints

| Método | Ruta | Descripción | Autenticación |
|---|---|---|---|
| GET | `/` | Estado de la API | No |
| GET | `/campaigns` | Lista de campañas | Sí |
| GET | `/metrics` | Métricas diarias | Sí |
| GET | `/docs` | Documentación interactiva | No |

Las rutas protegidas requieren el encabezado `X-API-Key`.

## Tecnologías

- Python
- FastAPI
- Uvicorn
- Docker

## Ejecución local

Instalá las dependencias con `python3 -m pip install -r requirements.txt`. Configurá `ADTECH_API_KEY` en `.env` y cargala en la terminal antes de iniciar la API con `uvicorn main:app --reload`.

## Docker

La API escucha en el puerto `8000` dentro del contenedor. La clave se proporciona al contenedor en tiempo de ejecución; no está incluida en la imagen.

