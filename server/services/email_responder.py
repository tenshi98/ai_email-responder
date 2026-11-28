"""Lógica de dominio: Respondedor automático de correos asistido por IA local (DeepSeek)."""
from server.services.ollama import OllamaClient


class EmailResponderService:
    """Servicio que construye el prompt y delega la generación en Ollama."""

    FALLBACK = "No response generated."

    def __init__(self, client: OllamaClient) -> None:
        """Guarda el cliente de Ollama inyectado.

        :param client: Cliente configurado para el modelo local.
        :type client: server.services.ollama.OllamaClient
        """
        self._client = client

    def generate(self, email_content: str, tone: str = "Formal") -> str:
        """Construye el prompt de dominio y devuelve el texto generado.

        :returns: Respuesta del modelo o el texto de reserva.
        :rtype: str
        """
        full_prompt = (
            f"Generate an {tone} email as a response from the customer support "
            f"team to the customer for the following email:\n\n{email_content}\n\n"
            "Ensure the response is polite, clear, and professional."
        )
        return self._client.generate(full_prompt, self.FALLBACK)
