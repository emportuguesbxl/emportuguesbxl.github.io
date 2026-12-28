"""
Nombre de la cuenta, colores y logo. Se cambian en marca.json y en la carpeta marca/, sin tocar código:

  marca/simbolo.svg   el logo redondo
  marca/aves.svg      el gallo y el sabiá, cortados por abajo para que se apoyen en una línea
  marca/letras.svg    "bxl". Usa currentColor: cada tarjeta le da su color
  marca/icono.svg     el icono de la página web

color_casa es el color de la web y del resumen de noticias. Los de cada público (color_pt, color_br, color_todos)
los usa publico.py.
Con "solo_cola" en true, el bot publica la cola de cola.json, el resumen de noticias y lo que se le mande por
Telegram, pero no propone avisos. El resumen se apaga con "activo": false en resumen.json.
Mientras "activo" sea false, el bot no lee fuentes, no escribe por Telegram y no publica.
"""
import json, pathlib, sys

import requests

CONFIG = json.loads(pathlib.Path("marca.json").read_text(encoding="utf-8"))
SOLO_COLA = CONFIG.get("solo_cola", False)
CUENTA = CONFIG["cuenta"] or "@(nome por decidir)"
COLOR_CASA = CONFIG["color_casa"]


def poner(plantilla):
    """Pone el nombre, los colores y el logo en una plantilla de tarjeta o de story."""
    for marca, valor in {"__LOGO__": pathlib.Path("marca/simbolo.svg").read_text(encoding="utf-8"),
                         "__BIRDS__": pathlib.Path("marca/aves.svg").read_text(encoding="utf-8"),
                         "__LETTERS__": pathlib.Path("marca/letras.svg").read_text(encoding="utf-8"),
                         "__ACCOUNT__": CUENTA, "__HOME__": COLOR_CASA,
                         "__INK__": CONFIG["color_tinta"], "__LIGHT__": CONFIG["color_claro"],
                         "__PT__": CONFIG["color_pt"], "__BR__": CONFIG["color_br"], "__ALL__": CONFIG["color_todos"]}.items():
        plantilla = plantilla.replace(marca, valor)
    return plantilla


def comprobar():
    """Para el bot si la cuenta no está lista."""
    if not CONFIG["activo"] or not CONFIG["cuenta"]:
        sys.exit('La cuenta no está en marcha: falta "cuenta" o "activo" en marca.json.')


def usuario_instagram(token):
    """Identificador de la cuenta a la que pertenece la clave. Se para si es de otra, para no publicar donde no toca.
    El error nunca lleva la clave: el registro es público."""
    try:
        r = requests.get("https://graph.instagram.com/v22.0/me",
                         params={"fields": "user_id,username", "access_token": token}, timeout=30).json()
    except (requests.RequestException, ValueError) as e:
        raise RuntimeError(f"no se pudo hablar con Instagram ({type(e).__name__})") from None
    if "error" in r:
        raise RuntimeError(f"Instagram no acepta la clave, código {r['error'].get('code')}")
    me = r["data"][0] if r.get("data") else r
    if "@" + str(me.get("username", "")).lower() != CUENTA.lower():
        raise RuntimeError(f"la clave no es de {CUENTA}, es de otra cuenta de Instagram")
    return str(me["user_id"])
