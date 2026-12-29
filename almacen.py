"""Guarda y lee los datos de la app en un archivo JSON.

Es un cuaderno de una sola persona y todo queda en tu computadora, en
`datos/datos.json`. Para las pruebas se puede usar otro archivo con la
variable de entorno PROPOSITO_DATOS.
"""

import json
import os
import tempfile
from datetime import date, datetime, timedelta
from pathlib import Path

RUTA_POR_DEFECTO = Path(__file__).resolve().parent / "datos" / "datos.json"


class ErrorDeLectura(Exception):
    """El archivo de datos existe pero no se pudo leer."""


def ruta_datos() -> Path:
    """Archivo de datos: el de siempre, o el de la variable PROPOSITO_DATOS."""
    indicado = os.environ.get("PROPOSITO_DATOS")
    return Path(indicado) if indicado else RUTA_POR_DEFECTO


def datos_vacios() -> dict:
    """Estructura completa de un cuaderno recién abierto."""
    return {
        "version": 1,
        "perfil": {
            "nombre": "",
            "nacimiento": None,
            "valores": [],
            "valor_propio": "",
            "por_que": {},
            "fortalezas": "",
            "personas": [],  # [{"id", "nombre", "tipo", "principio"}]
            "epitafio": "",
            "servicio": "",
            "metas": {rol: "" for rol in ("personal", "familia", "trabajo", "comunidad")},
            "proposito": "",
            "proposito_trabajo": "",
            "validacion": {"mas_grande": None, "trato": None},
            "compromisos": {"publicar": False, "recitar": False, "compartir": False},
            "donde_publicar": "",
            "metas_ser": [],  # [{"id", "ser", "hacer", "acciones"}]
        },
        "versiones_proposito": [],  # [{"fecha", "texto"}]
        "registros": {},  # {"AAAA-MM-DD": {...}}
    }


def registro_vacio() -> dict:
    """Estructura de un día del registro diario."""
    return {
        "energia": None,
        "entusiasmado": False,
        "duro_todo_el_dia": False,
        "energia_correcta": False,
        "sueno": None,
        "presencia": None,
        "actividad": None,
        "creatividad": None,
        "alimentacion": None,
        "horas_sueno": None,
        "minutos_actividad": None,
        "minutos_presencia": None,
        "alineacion": None,
        "roles_avanzados": [],
        "revision": "",
        "acciones_hechas": [],
        "valores_vividos": [],
        "tormenta": None,  # {"que", "como", "cambiar", "persistir"}
        "nota": "",
    }


def _fusionar(base: dict, guardado: dict) -> dict:
    """Rellena con lo guardado una estructura completa.

    Así un archivo escrito por una versión vieja de la app no provoca
    claves faltantes. Los diccionarios que funcionan como lista (los días
    del registro, el «por qué» de cada valor) conservan todas sus claves.
    """
    resultado = dict(base)
    for clave, valor in guardado.items():
        if isinstance(valor, dict) and isinstance(base.get(clave), dict):
            resultado[clave] = _fusionar(base[clave], valor)
        else:
            resultado[clave] = valor
    return resultado


def cargar(ruta: Path | None = None) -> dict:
    """Lee el cuaderno. Si el archivo no existe, devuelve uno vacío."""
    ruta = Path(ruta) if ruta else ruta_datos()
    if not ruta.exists():
        return datos_vacios()
    try:
        with open(ruta, encoding="utf-8") as archivo:
            guardado = json.load(archivo)
    except (json.JSONDecodeError, UnicodeDecodeError) as exc:
        raise ErrorDeLectura(
            f"No se pudo leer el archivo de datos ({ruta.name}). "
            "Puede estar dañado; ábrelo para revisarlo o cámbialo de nombre "
            "para empezar un cuaderno nuevo."
        ) from exc
    if not isinstance(guardado, dict):
        raise ErrorDeLectura(f"El archivo de datos ({ruta.name}) no tiene el formato esperado.")
    return _fusionar(datos_vacios(), guardado)


def guardar(datos: dict, ruta: Path | None = None) -> None:
    """Escribe el cuaderno sin riesgo de dejarlo a medias.

    Escribe primero en un archivo temporal junto al definitivo y al final
    lo reemplaza de un solo golpe.
    """
    ruta = Path(ruta) if ruta else ruta_datos()
    ruta.parent.mkdir(parents=True, exist_ok=True)
    texto = json.dumps(datos, ensure_ascii=False, indent=2, default=_a_texto)
    descriptor, temporal = tempfile.mkstemp(dir=str(ruta.parent), prefix=".datos-", suffix=".tmp")
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8") as archivo:
            archivo.write(texto)
        os.replace(temporal, ruta)
    except BaseException:
        Path(temporal).unlink(missing_ok=True)
        raise


def _a_texto(valor):
    if isinstance(valor, (date, datetime)):
        return valor.isoformat()
    raise TypeError(f"No sé guardar un valor de tipo {type(valor).__name__}")


# ---------------------------------------------------------------------------
# Operaciones de uso común
# ---------------------------------------------------------------------------
def registrar_version_proposito(datos: dict, texto: str) -> bool:
    """Anota una versión nueva del propósito si el texto cambió.

    Devuelve True si la versión es nueva (la primera cuenta).
    """
    texto = texto.strip()
    versiones = datos.setdefault("versiones_proposito", [])
    if versiones and versiones[-1]["texto"] == texto:
        return False
    versiones.append({"fecha": datetime.now().isoformat(timespec="minutes"), "texto": texto})
    return True


def acciones_concretas(datos: dict) -> list[str]:
    """Todas las metas de acción del paso 7, sin repetir, en orden."""
    vistas, resultado = set(), []
    for meta in datos["perfil"].get("metas_ser", []):
        for accion in meta.get("acciones", []):
            accion = accion.strip()
            if accion and accion not in vistas:
                vistas.add(accion)
                resultado.append(accion)
    return resultado


def valores_de(datos: dict) -> list[str]:
    """Los valores elegidos en el paso 1, incluido el propio si lo hay."""
    propios = [v for v in datos["perfil"]["valores"] if v]
    propio = datos["perfil"]["valor_propio"].strip()
    return propios + [propio] if propio else propios


def roles_con_meta(datos: dict) -> list[str]:
    """Los roles del paso 4 que ya tienen una meta escrita."""
    return [rol for rol, meta in datos["perfil"]["metas"].items() if meta.strip()]


def completado_pasos(datos: dict) -> dict[int, bool]:
    """Qué pasos ya tienen contenido."""
    perfil = datos["perfil"]
    return {
        1: bool(perfil["valores"] or perfil["valor_propio"].strip()),
        2: any(persona.get("nombre", "").strip() for persona in perfil["personas"]),
        3: bool(perfil["epitafio"].strip()),
        4: bool(roles_con_meta(datos)),
        5: bool(perfil["proposito"].strip()),
        6: any(perfil["compromisos"].values()),
        7: any(meta.get("ser", "").strip() for meta in perfil["metas_ser"]),
    }


def guardar_registro(datos: dict, dia: date, registro: dict) -> None:
    """Guarda (o reemplaza) el registro de un día."""
    datos["registros"][dia.isoformat()] = registro


def en_dias(cuantos: int) -> str:
    """«1 día» o «5 días», para que no se vea raro en pantalla."""
    return f"{cuantos} día" if cuantos == 1 else f"{cuantos} días"


def tabla_registros(datos: dict):
    """Los registros como tabla de pandas, una fila por día, en orden de fecha."""
    import pandas as pd

    filas = {}
    for dia, registro in sorted(datos["registros"].items()):
        space = [registro.get(k) for k in ("sueno", "presencia", "actividad", "creatividad", "alimentacion")]
        space_validos = [v for v in space if v is not None]
        filas[dia] = {
            "Energia": registro.get("energia"),
            "Alineacion": registro.get("alineacion"),
            "Sueno": registro.get("sueno"),
            "Presencia": registro.get("presencia"),
            "Actividad": registro.get("actividad"),
            "Creatividad": registro.get("creatividad"),
            "Alimentacion": registro.get("alimentacion"),
            "SPACE": round(sum(space_validos) / len(space_validos), 2) if space_validos else None,
            "HorasSueno": registro.get("horas_sueno"),
            "MinutosActividad": registro.get("minutos_actividad"),
            "MinutosPresencia": registro.get("minutos_presencia"),
            "Acciones": len(registro.get("acciones_hechas", [])),
            "Tormenta": bool(registro.get("tormenta")),
            "Nota": registro.get("nota", ""),
        }
    return pd.DataFrame.from_dict(filas, orient="index").rename_axis("Fecha")


def racha(datos: dict, hoy: date | None = None) -> int:
    """Días seguidos registrados hasta hoy (o hasta ayer si hoy aún no)."""
    dias = {date.fromisoformat(d) for d in datos["registros"]}
    if not dias:
        return 0
    dia = hoy or date.today()
    if dia not in dias:
        dia -= timedelta(days=1)
    contador = 0
    while dia in dias:
        contador += 1
        dia -= timedelta(days=1)
    return contador
