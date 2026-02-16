import os

from fastapi import FastAPI, Header, HTTPException
from starlette import status

from ai.ai_controller import genAI
from stormglass.stormglass_controller import get_stormglass_data

app = FastAPI(
    title="Surf Conditions API",
    description="API pour analyser les conditions de surf par spot et par date",
    version="0.1"
)

API_PASSWORD = os.getenv('API_PASSWORD')


@app.get("/forecast/stormglass", summary="Récupère les conditions de surf depuis StormGlass")
async def get_stormglass_forecast(x_api_key: str = Header(...)):
    if x_api_key != API_PASSWORD:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Accès non autorisé"
        )
    return get_stormglass_data(-37.8667, 174.8667)


@app.get("/forecast/generate", summary="Génère le bulletin surf")
async def get_forecast(x_api_key: str = Header(...)):
    if x_api_key != API_PASSWORD:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Accès non autorisé"
        )
    return genAI()