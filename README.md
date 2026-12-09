# Agencia de detectives IA · Taller de LangChain y LangGraph

Taller de 4 horas para 2.º de DAM, DAW y ASIR. Cada alumno construye una agencia de cinco agentes de IA
(un inspector jefe, tres detectives y un fiscal) que resuelve **«El caso del servidor desaparecido del
instituto»**, con la firma final del profesor.

## Contenido

| Carpeta o fichero | Qué es                                                                                     |
| ----------------- | ------------------------------------------------------------------------------------------ |
| `notebooks/`      | Los 6 notebooks del alumno, con teoría y huecos `# TODO`                                   |
| `expediente/`     | El caso: correos, logs, fichajes, inventario SQL, API simulada del portal y esquema de red |
| `agencia/`        | Código de apoyo: elección de modelo, herramientas y detectives                             |
| `.devcontainer/`  | Configuración del Codespace                                                                |

| Notebook                       | Bloque                                                   | Tiempo |
| ------------------------------ | -------------------------------------------------------- | ------ |
| `00_apertura_del_caso`         | Qué es un agente; flujo frente a agente; el expediente   | 20 min |
| `01_el_becario`                | Modelos de chat, prompts y salida estructurada           | 35 min |
| `02_el_primer_detective`       | Herramientas y bucle ReAct con `create_agent`            | 45 min |
| `03_el_tablon_de_la_comisaria` | `StateGraph` a mano; `ToolNode` y `tools_condition`      | 40 min |
| `04_la_agencia`                | Supervisor, especialistas, `Send` y `Command`            | 45 min |
| `05_el_juicio`                 | Checkpointer, fiscal verificador, `interrupt()` y cierre | 35 min |

## Puesta en marcha

### En un Codespace

Al crear el Codespace se instalan las dependencias, se crea `.env` y se prepara la base de datos.
Solo tienes que poner tu clave en `.env` (o como secreto del Codespace) y abrir `notebooks/00_apertura_del_caso.ipynb`.

### En tu equipo

```bash
python -m venv .venv
source .venv/bin/activate          # en Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env               # y rellena PROVEEDOR y la clave
jupyter lab                        # o abre la carpeta en VS Code
```

Hace falta Python 3.11 o superior.

## Modelos

| `PROVEEDOR` | Modelo por defecto    | Clave                                             | Notas                                          |
| ----------- | --------------------- | ------------------------------------------------- | ---------------------------------------------- |
| `groq`      | `openai/gpt-oss-120b` | `GROQ_API_KEY`, gratuita en console.groq.com      | Recomendado: rápido y buen uso de herramientas |
| `gemini`    | `gemini-3.5-flash`    | `GOOGLE_API_KEY`, gratuita en aistudio.google.com | Requiere cuenta de Google                      |
| `ollama`    | `qwen3:4b`            | Ninguna                                           | Local; lento sin GPU                           |
| `openai`    | `gpt-5-mini`          | `OPENAI_API_KEY`, de pago                         | Para una clave del centro                      |

Los nombres y los límites gratuitos cambian a menudo: compruébalos la semana del taller. Para usar otro modelo, ponlo en `MODELO` dentro de `.env`.

**GitHub Models ya no está disponible**: GitHub lo retiró el 30 de julio de 2026, así que no sirve como opción por defecto del Codespace.
