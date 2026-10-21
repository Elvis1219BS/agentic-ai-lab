import os
import threading
import time

from strands import Agent
from strands.models.gemini import GeminiModel

from mcp.client.streamable_http import streamable_http_client
from mcp.server.fastmcp import FastMCP
from strands.tools.mcp.mcp_client import MCPClient

from dotenv import load_dotenv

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
        # Algunos parámetros de configuración del modelo
        "temperature": 0.3,
        "max_output_tokens": 2048
    }
)


def start_calculator_server():
    """
    Inicializa e inicia un servidor MCP de calculadora.

    Esta función crea una instancia de FastMCP que proporciona herramientas
    para realizar operaciones aritméticas básicas. El servidor utiliza
    el transporte Streamable HTTP para la comunicación.
    """
    # Crear un servidor MCP con un nombre descriptivo
    mcp = FastMCP("Calculator Server")

    # Definir una herramienta para sumar dos números
    @mcp.tool(description="Suma dos números")
    def add(x: int, y: int) -> int:
        """Suma dos números y devuelve el resultado.

        Args:
            x: Primer número.
            y: Segundo número.

        Returns:
            La suma de ambos números.
        """
        return x + y

    # Definir una herramienta para restar dos números
    @mcp.tool(description="Resta un número de otro")
    def subtract(x: int, y: int) -> int:
        """Resta y a x.

        Args:
            x: Número del que se resta.
            y: Número que se resta.

        Returns:
            La diferencia (x - y).
        """
        return x - y

    # Definir una herramienta para multiplicar dos números
    @mcp.tool(description="Multiplica dos números")
    def multiply(x: int, y: int) -> int:
        """Multiplica dos números y devuelve el resultado.

        Args:
            x: Primer número.
            y: Segundo número.

        Returns:
            El producto de ambos números.
        """
        return x * y

    # Definir una herramienta para dividir dos números
    @mcp.tool(description="Divide un número por otro")
    def divide(x: float, y: float) -> float:
        """Divide x entre y.

        Args:
            x: Numerador.
            y: Denominador (no debe ser cero).

        Returns:
            El cociente (x / y).

        Raises:
            ValueError: Si y es cero.
        """
        if y == 0:
            raise ValueError("No se puede dividir entre cero")
        return x / y

    # Ejecutar el servidor con transporte Streamable HTTP en el puerto 8000
    print("Iniciando servidor MCP de calculadora en http://localhost:8000")
    mcp.run(transport="streamable-http")


def main():
    """
    Función principal que inicia el servidor MCP en un hilo secundario
    y crea un agente Strands que utiliza las herramientas MCP.
    """
    # Iniciar el servidor de calculadora en un hilo independiente
    # (daemon=True para que el programa termine al escribir "exit")
    server_thread = threading.Thread(target=start_calculator_server, daemon=True)
    server_thread.start()

    # Esperar a que el servidor termine de iniciarse
    print("Esperando a que el servidor MCP se inicie...")
    time.sleep(2)

    # Conectarse al servidor MCP mediante el transporte Streamable HTTP
    print("Conectando al servidor MCP...")

    def create_streamable_http_transport():
        return streamable_http_client("http://localhost:8000/mcp/")

    streamable_http_mcp_client = MCPClient(
        create_streamable_http_transport
    )

    system_prompt = """
    Eres una calculadora experta en matemáticas y programación.
    Tu función es ayudar a los usuarios a resolver problemas de manera
    clara y concisa.

    Tienes acceso a las siguientes herramientas:
    1. add: Suma dos números.
    2. subtract: Resta un número de otro.
    3. multiply: Multiplica dos números.
    4. divide: Divide un número entre otro.
    """

    with streamable_http_mcp_client:
        tools = streamable_http_mcp_client.list_tools_sync()

        print(
            f"Herramientas MCP disponibles: "
            f"{[tool.tool_name for tool in tools]}"
        )

        calculator_agent = Agent(
            model=model,
            system_prompt=system_prompt,
            tools=tools
        )

        print(
            "\n¡El agente calculadora está listo! "
            "Escribe 'exit' para salir.\n"
        )

        while True:
            # Obtener la entrada del usuario
            user_input = input("Pregunta: ")

            # Comprobar si el usuario desea salir
            if user_input.lower() in ["exit", "quit"]:
                break

            # Procesar la solicitud del usuario
            print("\nPensando...\n")
            response = calculator_agent(user_input)

            # Mostrar la respuesta del agente
            print(f"Respuesta: {response}\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nSaliendo...")
