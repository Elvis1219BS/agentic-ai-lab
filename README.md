# Portfolio Agents

Colección de agentes de IA construidos con [Strands Agents](https://strandsagents.com/) y modelos de Google Gemini, organizados por nivel de complejidad.

## Contenido

### `01-basic-agents/`

| Archivo | Descripción |
|---|---|
| `basic_agent.py` | Agente mínimo experto en geografía que responde preguntas sobre capitales de países. |
| `weather_agent.py` | Agente que consulta información de un país y su clima actual mediante la herramienta `http_request`, con la hora UTC inyectada como contexto. |
| `calculator_agent.py` | Agente interactivo que usa herramientas de un servidor **MCP** (suma, resta, multiplicación y división) expuesto por Streamable HTTP. |

## Requisitos

- Python 3.10 o superior
- Una clave de API de Google Gemini ([obtener aquí](https://aistudio.google.com/apikey))

## Instalación

```bash
git clone https://github.com/Elvis1219BS/portfolio_agents.git
cd portfolio_agents

python -m venv .venv
source .venv/bin/activate      # En Windows: .venv\Scripts\activate

pip install -r requirements.txt
```

Copia el archivo de ejemplo y completa tus claves:

```bash
cp .env.example .env
```

## Uso

```bash
python 01-basic-agents/basic_agent.py
python 01-basic-agents/weather_agent.py
python 01-basic-agents/calculator_agent.py   # interactivo; escribe "exit" para salir
```

El agente calculadora levanta un servidor MCP local en `http://localhost:8000`, así que ese puerto debe estar libre.

## Tecnologías

- [Strands Agents](https://github.com/strands-agents/sdk-python)
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)
- Google Gemini
