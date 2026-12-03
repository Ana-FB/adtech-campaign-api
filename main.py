from datetime import date, timedelta
import os
import random
import secrets
from typing import Optional

from fastapi import Depends, FastAPI, Header, HTTPException


app = FastAPI(
    title="AdTech Campaign API",
    summary="Consulta campañas y métricas publicitarias simuladas.",
    description="""
API de demostración para consultar campañas y métricas.

Los datos son simulados por la aplicación; no provienen de una base de datos
ni representan resultados reales.
    """,
    version="1.0.0",
    openapi_tags=[
        {"name": "Estado", "description": "Disponibilidad de la API."},
        {"name": "Campañas", "description": "Consulta campañas simuladas."},
        {"name": "Métricas", "description": "Consulta métricas diarias simuladas."},
    ],
)


API_KEY = os.getenv("ADTECH_API_KEY")


def validate_api_key(
    x_api_key: Optional[str] = Header(default=None, alias="X-API-Key")
):
    if not API_KEY:
        raise HTTPException(
            status_code=500,
            detail="API key no configurada en el servidor",
        )

    if not x_api_key or not secrets.compare_digest(x_api_key, API_KEY):
        raise HTTPException(
            status_code=401,
            detail="API key inválida o ausente",
        )


campaigns = [
    {
        "campaign_id": campaign_id,
        "campaign_name": f"Campaña {campaign_id}",
        "status": "active" if campaign_id % 3 != 0 else "paused",
        "objective": ["traffic", "conversions", "awareness"][campaign_id % 3],
        "daily_budget": 300 + campaign_id * 50,
    }
    for campaign_id in range(101, 111)
]


def generate_metrics():
    rng = random.Random(42)
    records = []
    today = date.today()

    for days_ago in range(29, -1, -1):
        metric_date = today - timedelta(days=days_ago)

        for campaign in campaigns:
            impressions = rng.randint(1_000, 20_000)
            clicks = rng.randint(20, min(800, impressions))
            spend = round(clicks * rng.uniform(0.20, 1.50), 2)
            errors = rng.randint(0, 8)

            records.append(
                {
                    "metric_date": metric_date.isoformat(),
                    "campaign_id": campaign["campaign_id"],
                    "impressions": impressions,
                    "clicks": clicks,
                    "spend": spend,
                    "error_count": errors,
                }
            )

    return records


metrics = generate_metrics()


@app.get(
    "/",
    tags=["Estado"],
    summary="Estado de la API",
)
def home():
    return {"message": "AdTech Campaign API activa"}


@app.get(
    "/campaigns",
    tags=["Campañas"],
    summary="Listar campañas",
    dependencies=[Depends(validate_api_key)],
)
def get_campaigns():
    return campaigns


@app.get(
    "/metrics",
    tags=["Métricas"],
    summary="Consultar métricas",
    dependencies=[Depends(validate_api_key)],
)
def get_metrics():
    return metrics
