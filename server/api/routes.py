"""Rutas HTTP del servicio AI Email Responder.

Expone la página de inicio y el endpoint ``/email/``. La comunicación
con Ollama se delega en :class:`server.services.email_responder.EmailResponderService`,
inyectado por FastAPI.
"""
import logging
from typing import Annotated

from fastapi import APIRouter, Form, HTTPException
from fastapi.responses import FileResponse

from server.config import get_settings
from server.dependencies import EmailResponderServiceDep
from server.schemas.responses import EmailResponse
from server.services.ollama import OllamaRequestError, OllamaResponseError

logger = logging.getLogger(__name__)

router = APIRouter()
"""Enrutador con los endpoints públicos del servicio."""


@router.get("/", response_class=FileResponse, summary="Sirve la interfaz web")
def serve_homepage() -> FileResponse:
    """Devuelve el archivo ``static/index.html``.

    :returns: Respuesta con el HTML de la aplicación.
    :rtype: fastapi.responses.FileResponse
    """
    settings = get_settings()
    return FileResponse(settings.static_dir / "index.html")


@router.post("/email/", response_model=EmailResponse, summary="Genera una respuesta de correo")
def generate_email(
    service: EmailResponderServiceDep,
    email_content: Annotated[str, Form(description="Contenido del correo que se responderá.")],
    tone: Annotated[str, Form(description="Tono de la respuesta.")] = "Formal",
) -> EmailResponse:
    """Genera una respuesta de correo.

    :param service: Servicio de dominio inyectado por FastAPI.
    :returns: Resultado generado por el modelo.
    :rtype: server.schemas.responses.EmailResponse
    :raises fastapi.HTTPException: ``500`` si la comunicación con Ollama falla.
    """
    try:
        result = service.generate(email_content, tone)
    except OllamaRequestError as exc:
        logger.error("Fallo al contactar con Ollama: %s", exc)
        raise HTTPException(
            status_code=500,
            detail=f"Request to Ollama failed: {exc}",
        ) from exc
    except OllamaResponseError as exc:
        logger.error("Respuesta inválida de Ollama: %s", exc)
        raise HTTPException(status_code=500, detail=str(exc)) from exc

    return EmailResponse(email=result)
