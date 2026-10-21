import os
from dotenv import load_dotenv
from datetime import datetime, timezone

from strands import Agent
from strands.models.gemini import GeminiModel
from strands.vended_plugins.context_injector import ContextInjector
from strands.vended_tools import http_request


load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise ValueError("No se encontró GOOGLE_API_KEY en el archivo .env")

model = GeminiModel(
    client_args={"api_key": api_key},
    model_id="gemini-3.8-flash",
    params={"max_output_tokens": 2048},
)

agent_weather = Agent(
    model=model,
    name="weather_agent",
    plugins=[
        ContextInjector(
            lambda context: (
                f"Hora actual UTC: "
                f"{datetime.now(timezone.utc).isoformat()}"
            )
        )
    ],
    system_prompt="""
    Eres un agente especializado en información de países y clima actual.
    Responde de forma clara y concisa.

    Herramienta disponible:
    - http_request: realiza solicitudes HTTP a fuentes externas.

    Instrucciones:
    - Consulta información del país solicitado.
    - Utiliza una API meteorológica para obtener el clima actual.
    - Usa la hora UTC del contexto y determina la hora local
    según la zona horaria de la ciudad consultada.
    - No inventes datos. Si una consulta falla, indícalo.
    - Si no se especifica un país, solicita una aclaración.
    - Si no se indica ciudad, utiliza la capital como referencia.

    Formato:
    - Datos del país: información relevante y capital.
    - Clima actual: temperatura y condiciones meteorológicas.
    - Hora actual: hora local, zona horaria y hora UTC.
    """,
    tools=[http_request]
)

if __name__ == "__main__":
    query = "Dame información de Brasil y su clima actual."
    agent_weather(query)
