"""Home Agent Gateway — FastAPI application."""

import logging

from fastapi import FastAPI

from .routes import alexa, health, profiles

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(name)s %(levelname)s %(message)s")

app = FastAPI(title="Home Agent Gateway", version="0.1.0")

app.include_router(health.router)
app.include_router(alexa.router)
app.include_router(profiles.router)
