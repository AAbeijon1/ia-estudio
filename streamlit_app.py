#!/usr/bin/env python3
"""IA Studio Builder — interfaz Streamlit para diseñar aplicaciones de IA."""

import json
import os
import time
from pathlib import Path

import streamlit as st

BASE_DIR = Path(__file__).resolve().parent
TEMPLATES_PATH = BASE_DIR / "templates" / "app_templates.json"

st.set_page_config(
    page_title="IA Studio Builder",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
        .block-container { padding-top: 2rem; }
        .stButton > button { width: 100%; }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_data
def load_templates():
    if TEMPLATES_PATH.exists():
        return json.loads(TEMPLATES_PATH.read_text(encoding="utf-8"))
    return []


def build_code(spec):
    """Genera un esqueleto de aplicación Streamlit a partir de una especificación."""
    return f'''"""Aplicación generada por IA Studio Builder."""

import os
import streamlit as st

APP_NAME = {spec["name"]!r}
APP_TYPE = {spec["app_type"]!r}
PROVIDER = {spec["provider"]!r}
MODEL = {spec["model"]!r}
TEMPERATURE = {spec["temperature"]}
MAX_TOKENS = {spec["max_tokens"]}

st.set_page_config(page_title=APP_NAME, page_icon="🤖")
st.title(APP_NAME)

prompt = st.text_area("¿Qué querés preguntar?", height=120)

if st.button("Enviar") and prompt:
    api_key = os.getenv("OPENROUTER_API_KEY") or os.getenv("OPENAI_API_KEY")
    if not api_key:
        st.warning("Configurá una API key en .env antes de consultar al modelo.")
    else:
        st.info(f"Modelo configurado: {{MODEL}} ({{PROVIDER}})")
        st.write("Integrá aquí la llamada al proveedor elegido.")
'''


templates = load_templates()

with st.sidebar:
    st.header("⚙️ Configuración")
    provider = st.selectbox(
        "Proveedor de IA",
        ["OpenRouter", "OpenAI", "Anthropic", "Google AI"],
    )
    model = st.selectbox(
        "Modelo",
        ["gpt-4o", "gpt-4o-mini", "claude-3-5-sonnet", "gemini-1.5-pro"],
    )
    api_key = st.text_input(
        "API Key",
        type="password",
        help="Se mantiene solo en esta sesión y no se guarda en disco.",
    )
    use_api = st.checkbox("Usar API Key", value=True)
    st.divider()
    temperature = st.slider("Temperatura", 0.0, 1.0, 0.7, 0.05)
    max_tokens = st.slider("Max tokens", 64, 4096, 1024, 64)

    if st.button("🆕 Reiniciar diseño"):
        st.session_state.pop("app_spec", None)
        st.rerun()

st.title("🧠 IA Studio Builder")
st.caption("Diseñá, configurá y prototipá aplicaciones de IA en minutos.")

tabs = st.tabs(["🚀 Diseñar app", "📚 Plantillas", "📤 Exportar"])

with tabs[0]:
    with st.form("app_builder"):
        col_a, col_b = st.columns(2)
        with col_a:
            app_name = st.text_input("Nombre de la app", value="Mi App IA")
            app_type = st.selectbox(
                "Tipo de aplicación",
                [
                    "Chatbot general",
                    "Asistente de documentación (RAG)",
                    "Analizador de sentimientos",
                    "Generador de contenido",
                    "Clasificador de textos",
                    "Extractor de entidades",
                    "Agente con memoria",
                    "Otro",
                ],
            )
        with col_b:
            data_source = st.selectbox(
                "Fuente de datos",
                [
                    "Ninguna (solo prompts)",
                    "Cargar documento",
                    "Base de datos",
                    "API externa",
                    "URL web",
                ],
            )
            uploaded_file = st.file_uploader(
                "Cargar ejemplo de datos (opcional)",
                type=["txt", "pdf", "csv", "json", "md"],
            )

        description = st.text_area(
            "Descripción de la app",
            placeholder="Ej.: Un asistente que responde preguntas sobre manuales técnicos usando RAG.",
            height=120,
        )
        submitted = st.form_submit_button("🚀 Crear especificación", type="primary")

    if submitted:
        if not description.strip():
            st.error("Describí la aplicación antes de continuar.")
        elif use_api and not api_key:
            st.error("Ingresá una API Key o desmarcá «Usar API Key».")
        else:
            with st.status("Construyendo la especificación...", expanded=True) as status:
                time.sleep(0.8)
                st.write("Analizando objetivo y tipo de aplicación")
                time.sleep(0.5)
                status.update(label="Especificación lista", state="complete")

            spec = {
                "name": app_name.strip() or "Mi App IA",
                "app_type": app_type,
                "description": description.strip(),
                "provider": provider,
                "model": model,
                "temperature": temperature,
                "max_tokens": max_tokens,
                "data_source": data_source,
                "data_file": uploaded_file.name if uploaded_file else None,
                "api_key_configured": bool(api_key),
            }
            st.session_state["app_spec"] = spec
            st.success("Aplicación creada correctamente.")
            st.balloons()

    spec = st.session_state.get("app_spec")
    if spec:
        st.divider()
        st.subheader("Resumen")
        st.json(spec)
        st.subheader("Código base sugerido")
        st.code(build_code(spec), language="python")

with tabs[1]:
    st.subheader("Plantillas disponibles")
    if templates:
        for index, template in enumerate(templates):
            with st.expander(f"{index + 1}. {template['name']}"):
                st.write(template["description"])
                st.caption(f"Tipo: {template['app_type']} · Datos: {template['data_source']}")
                st.markdown(f"**Prompt sugerido:** {template['prompt']}")
    else:
        st.info("No se encontraron plantillas en templates/app_templates.json.")

with tabs[2]:
    st.subheader("Exportar configuración")
    spec = st.session_state.get("app_spec")
    if spec:
        st.download_button(
            "Descargar JSON",
            data=json.dumps(spec, indent=2, ensure_ascii=False),
            file_name="ia-studio-config.json",
            mime="application/json",
        )
    else:
        st.info("Primero generá una especificación en la pestaña «Diseñar app».")

st.divider()
st.caption("IA Studio Builder · v0.1.0 · Proyecto de demostración")
