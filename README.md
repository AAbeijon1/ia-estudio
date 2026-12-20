# ia-estudio

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](./LICENSE)

**IA Studio Builder** — un harness para diseñar y prototipar aplicaciones de IA al estilo de Google AI Studio.

Este repositorio contiene una interfaz Streamlit para describir una aplicación de IA, elegir proveedor/modelo y generar una especificación lista para exportar, junto con un backend FastAPI para gestión de chats, generación y catálogo de plantillas.

## Resultados

- **De idea a especificación ejecutable:** convierte una descripción funcional en una propuesta de app de IA con proveedor, modelo, parámetros y prompts.
- **Menos trabajo repetitivo:** plantillas y patrones reutilizables para chatbot, RAG, extracción y clasificación.
- **Prototipado rápido:** Streamlit + FastAPI + Docker para validar el concepto antes de invertir en desarrollo.
- **Salida portable:** exporta configuración y código base en JSON para continuar fuera del harness.

## Características

- Interfaz visual para diseñar aplicaciones de IA (Streamlit).
- Configuración de proveedor, modelo, temperatura y `max_tokens`.
- Plantillas de aplicaciones listas para usar (chatbot, RAG, extracción, clasificación).
- Biblioteca de patrones de prompts.
- Generación de código base y exportación de la configuración en JSON.
- Backend FastAPI con endpoints de salud, chat simulado, generación y plantillas.
- Dockerfile y `docker-compose.yml` listos para ejecutar en contenedor.

## Inicio rápido

```bash
git clone https://github.com/AAbeijon1/ia-estudio.git
cd ia-estudio

python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux/macOS
source .venv/bin/activate

pip install -r requirements.txt
streamlit run streamlit_app.py
```

Abrir `http://localhost:8501`.

## Backend FastAPI (opcional)

```bash
uvicorn backend.main:app --reload --port 8000
```

Documentación interactiva en `http://localhost:8000/docs`.

## Docker

```bash
docker compose up --build
```

La aplicación queda disponible en `http://localhost:8501`.

## Configuración

Copiar `.env.example` a `.env` y completar las claves de los proveedores que se vayan a usar. Las claves nunca se guardan en el repositorio.

Variables principales:

| Variable | Uso |
|---|---|
| `OPENROUTER_API_KEY` | Acceso a múltiples modelos vía OpenRouter |
| `OPENAI_API_KEY` | Modelos OpenAI |
| `ANTHROPIC_API_KEY` | Modelos Anthropic |
| `GOOGLE_AI_API_KEY` | Modelos Gemini / Google AI |
| `APP_NAME` | Nombre visible de la aplicación |
| `PORT` | Puerto de la interfaz Streamlit |

## Estructura

```text
ia-estudio/
├── streamlit_app.py          # Interfaz para diseñar apps de IA
├── backend/
│   ├── __init__.py
│   └── main.py               # API FastAPI
├── templates/
│   └── app_templates.json    # Plantillas de aplicaciones
├── prompts/
│   └── prompt_patterns.md    # Biblioteca de patrones de prompts
├── docs/
│   └── architecture.md       # Arquitectura y flujo de trabajo
├── .env.example
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Seguridad

- No incluir credenciales reales, tokens, IPs internas ni datos de clientes.
- Las claves se leen de variables de entorno o se ingresan en la interfaz y no se persisten en disco.
- `.env` está excluido por `.gitignore`.
- Los endpoints del backend son de demostración y no envían datos a servicios externos.

## Licencia

MIT © 2026 Alejandro Abeijón. Ver [`LICENSE`](./LICENSE).
