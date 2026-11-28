"""Modelos de respuesta del servicio AI Email Responder."""
from pydantic import BaseModel, Field


class EmailResponse(BaseModel):
    """Respuesta del endpoint principal."""

    email: str = Field(..., description="Correo generado por el modelo.")
