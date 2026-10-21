import os
from dotenv import load_dotenv

from strands import Agent
from strands.models.gemini import GeminiModel

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("No se encontró GOOGLE_API_KEY en el archivo .env")

model = GeminiModel(
    client_args={
        "api_key": api_key,
    },
    model_id="gemini-3.8-flash",
    params={
        "max_output_tokens": 2048,
    },
)

geography_agent = Agent(
    model=model,
    name="basic_agent",
    system_prompt="""
    Eres un experto en geografía, y tu tarea es ayudar a los usuarios a resolver problemas relacionados con
    las capitales de países. Tus respuestas deben ser claras y concisas.
    """,
)

if __name__ == "__main__":
    query = "¿Cuál es la capital de Perú?"
    geography_agent(query)
