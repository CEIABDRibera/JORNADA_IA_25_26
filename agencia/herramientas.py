"""Herramientas de solo lectura de los detectives.

Son la solución del notebook 02; los notebooks 03 a 05 las importan de aquí.
"""
import csv
import json
import re
import sqlite3

from langchain.tools import tool

from agencia.rutas import BD_INVENTARIO, EXPEDIENTE

LOGS = {"web01_auth": "web01_auth.log", "firewall": "firewall.log", "dhcp": "dhcp.log"}
_HORA = re.compile(r"(\d{2}):(\d{2}):\d{2}")
_FECHA_LOG = re.compile(r"(?:Nov (\d{2})|2026-11-(\d{2}))")
MAX_CARACTERES = 4000   # tope de texto que devuelve una herramienta al modelo


def _recortar(texto: str) -> str:
    if len(texto) <= MAX_CARACTERES:
        return texto
    return texto[:MAX_CARACTERES] + "\n[... resultado recortado: afina la búsqueda ...]"


def preparar_bd() -> None:
    """Crea inventario.db a partir de expediente/inventario.sql si no existe."""
    if BD_INVENTARIO.exists():
        return
    con = sqlite3.connect(BD_INVENTARIO)
    con.executescript((EXPEDIENTE / "inventario.sql").read_text(encoding="utf-8"))
    con.commit()
    con.close()


# ---------- Forense de sistemas (ASIR) ----------

@tool
def leer_log(nombre: str, dia: int = 13, desde: str = "00:00", hasta: str = "23:59") -> str:
    """Devuelve las líneas de un log del expediente entre dos horas de un día de noviembre de 2026.

    Args:
        nombre: log que se quiere leer: "web01_auth", "firewall" o "dhcp".
        dia: día de noviembre de 2026 (por ejemplo 13 para el viernes 13).
        desde: hora inicial en formato HH:MM.
        hasta: hora final en formato HH:MM (incluida).
    """
    if nombre not in LOGS:
        return f"Error: no existe el log {nombre!r}. Logs disponibles: {', '.join(LOGS)}."
    lineas = []
    for linea in (EXPEDIENTE / "logs" / LOGS[nombre]).read_text(encoding="utf-8").splitlines():
        f, h = _FECHA_LOG.search(linea), _HORA.search(linea)
        if not f or not h or int(f.group(1) or f.group(2)) != dia:
            continue
        if desde <= f"{h.group(1)}:{h.group(2)}" <= hasta:
            lineas.append(linea)
    return _recortar("\n".join(lineas)) or "No hay líneas en ese intervalo."


@tool
def leer_esquema_red() -> str:
    """Devuelve el esquema de red del instituto: VLAN, rangos de IP y reglas del cortafuegos."""
    return (EXPEDIENTE / "red.md").read_text(encoding="utf-8")


# ---------- Detective de datos (DAM) ----------

@tool
def consultar_bd(sql: str) -> str:
    """Ejecuta una consulta SELECT de solo lectura en la base de datos del inventario.

    Tablas: personas(id, nombre, rol, empresa, usuario_sistema);
    tarjetas(codigo, persona_id, estado, puertas, fecha_alta, fecha_baja_solicitada, fecha_desactivacion);
    equipos(id, nombre, modelo, num_serie, ubicacion, ip, estado);
    movimientos(id, equipo_id, fecha_hora, usuario, accion, detalle).

    Args:
        sql: una única consulta SELECT de SQLite.
    """
    consulta = sql.strip().rstrip(";")
    if not consulta.lower().startswith(("select", "with")) or ";" in consulta:
        return "Error: solo se permite una consulta SELECT."
    preparar_bd()
    con = sqlite3.connect(f"file:{BD_INVENTARIO}?mode=ro", uri=True)   # solo lectura
    try:
        cur = con.execute(consulta)
        columnas = [c[0] for c in cur.description]
        filas = cur.fetchmany(50)
    except sqlite3.Error as e:
        return f"Error de SQL: {e}"
    finally:
        con.close()
    if not filas:
        return "La consulta no devuelve filas."
    texto = " | ".join(columnas) + "\n" + "\n".join(" | ".join(str(v) for v in fila) for fila in filas)
    return _recortar(texto)


@tool
def leer_fichajes(desde: str = "2026-11-13 00:00", hasta: str = "2026-11-14 23:59",
                  tarjeta: str | None = None, puerta: str | None = None) -> str:
    """Devuelve los pasos de tarjeta por las puertas del centro (fichajes.csv) en un intervalo.

    Cada fila es: fecha_hora, tarjeta, puerta, sentido. Para saber de quién es una tarjeta,
    consulta la tabla tarjetas con consultar_bd.

    Args:
        desde: inicio del intervalo, "AAAA-MM-DD HH:MM".
        hasta: fin del intervalo, "AAAA-MM-DD HH:MM" (incluido).
        tarjeta: opcional, código de tarjeta, por ejemplo "T-0117".
        puerta: opcional, nombre de la puerta: principal, muelle, CPD, edificio B o aula 2.4.
    """
    with open(EXPEDIENTE / "fichajes.csv", encoding="utf-8") as fh:
        filas = [
            f for f in csv.DictReader(fh)
            if desde <= f["fecha_hora"] <= hasta
            and (tarjeta is None or f["tarjeta"] == tarjeta)
            and (puerta is None or f["puerta"].lower() == puerta.lower())
        ]
    if not filas:
        return "No hay fichajes con esos filtros."
    return "\n".join(f"{f['fecha_hora']}, {f['tarjeta']}, {f['puerta']}, {f['sentido']}" for f in filas)


# ---------- Detective web (DAW) ----------

def _cabecera(texto: str) -> str:
    return " · ".join(l for l in texto.splitlines()[:6] if l.startswith(("De:", "Fecha:", "Asunto:")))


@tool
def listar_correos() -> str:
    """Lista los correos del expediente con su número, remitente, fecha y asunto."""
    lineas = []
    for f in sorted((EXPEDIENTE / "correos").glob("*.txt")):
        lineas.append(f"{f.stem}: {_cabecera(f.read_text(encoding='utf-8'))}")
    return "\n".join(lineas)


@tool
def leer_correo(numero: int) -> str:
    """Devuelve el texto completo de un correo del expediente.

    Args:
        numero: número del correo, del 1 al 12.
    """
    fichero = EXPEDIENTE / "correos" / f"{int(numero):02d}.txt"
    if not fichero.exists():
        return f"Error: no existe el correo {numero}. Usa listar_correos para ver los disponibles."
    return fichero.read_text(encoding="utf-8")


@tool
def consultar_portal(ruta: str) -> str:
    """Hace una petición GET a la API (simulada) del portal del centro.

    Args:
        ruta: una de "/estado", "/visitas", "/avisos" o "/personal". En /visitas se puede
            filtrar por fecha: "/visitas?fecha=2026-11-13".
    """
    api = json.loads((EXPEDIENTE / "portal" / "api.json").read_text(encoding="utf-8"))
    base, _, query = ruta.partition("?")
    if base not in api:
        return f"404: la ruta {base!r} no existe. Rutas: {', '.join(api)}."
    datos = api[base]
    if query.startswith("fecha=") and isinstance(datos, list):
        datos = [d for d in datos if d.get("fecha") == query.removeprefix("fecha=")]
    return json.dumps(datos, ensure_ascii=False, indent=1)


HERRAMIENTAS_FORENSE = [leer_log, leer_esquema_red]
HERRAMIENTAS_DATOS = [consultar_bd, leer_fichajes]
HERRAMIENTAS_WEB = [listar_correos, leer_correo, consultar_portal]
TODAS = HERRAMIENTAS_FORENSE + HERRAMIENTAS_DATOS + HERRAMIENTAS_WEB
