"""Elige el modelo de lenguaje según el fichero .env.

Cambiar de proveedor solo exige tocar .env (PROVEEDOR y, si quieres, MODELO);
el código de los ejercicios no cambia.
"""
import os

from dotenv import load_dotenv
from langchain.chat_models import init_chat_model

from agencia.rutas import RAIZ

load_dotenv(RAIZ / ".env")

# Nombres de modelo comprobados en diciembre de 2026. Los proveedores los cambian a menudo:
# confírmalos la semana del taller y, si hace falta, pon otro en MODELO dentro de .env.
MODELOS_POR_DEFECTO = {
    "groq": "groq:openai/gpt-oss-120b",           # necesita GROQ_API_KEY
    "gemini": "google_genai:gemini-3.5-flash",    # necesita GOOGLE_API_KEY
    "ollama": "ollama:qwen3:4b",                  # sin clave; Ollama en marcha en el equipo
    "openai": "openai:gpt-5-mini",                # necesita OPENAI_API_KEY (de pago)
}


def nombre_modelo() -> str:
    """Devuelve el identificador «proveedor:modelo» que se va a usar."""
    proveedor = os.getenv("PROVEEDOR", "groq").strip().lower()
    if proveedor not in MODELOS_POR_DEFECTO:
        raise ValueError(f"PROVEEDOR={proveedor!r} no válido. Usa uno de: {', '.join(MODELOS_POR_DEFECTO)}")
    modelo = os.getenv("MODELO", "").strip()
    if not modelo:
        return MODELOS_POR_DEFECTO[proveedor]
    prefijo = MODELOS_POR_DEFECTO[proveedor].split(":", 1)[0]
    return modelo if modelo.startswith(prefijo + ":") else f"{prefijo}:{modelo}"


def obtener_modelo(temperature: float = 0, **kwargs):
    """Crea el modelo de chat con init_chat_model (LangChain 1.x)."""
    kwargs.setdefault("max_retries", 3)   # reintenta si el proveedor limita peticiones
    return init_chat_model(nombre_modelo(), temperature=temperature, **kwargs)
