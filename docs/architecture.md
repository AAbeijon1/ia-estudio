# Arquitectura

`ia-estudio` es un harness liviano para prototipar aplicaciones de IA con una experiencia inspirada en Google AI Studio.

## Componentes

1. **Interfaz Streamlit** (`streamlit_app.py`)
   - Formulario para describir la app, tipo, fuente de datos y configuración del modelo.
   - Catálogo de plantillas y exportación de la especificación en JSON.
   - Generación de un esqueleto de código Streamlit.

2. **Backend FastAPI** (`backend/main.py`)
   - `GET /health`: chequeo de salud.
   - `GET /templates`: devuelve las plantillas disponibles.
   - `POST /chat`: respuesta simulada para pruebas de integración.
   - `POST /generate`: generación simulada a partir de un prompt.

3. **Plantillas y prompts**
   - `templates/app_templates.json`: configuraciones base de aplicaciones.
   - `prompts/prompt_patterns.md`: patrones de prompting reutilizables.

## Flujo

```text
Usuario -> Streamlit -> especificación JSON -> código base / exportación
                       |
                       +-> (opcional) FastAPI -> proveedor de IA
```

## Próximos pasos

- Conectar proveedores reales (OpenRouter, OpenAI, Anthropic, Google AI).
- Persistir aplicaciones creadas en una base de datos.
- Agregar pruebas automatizadas y autenticación para el backend.
