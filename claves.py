"""Comprueba las claves una por una y dice cuáles faltan. No publica nada.

El registro es público: aquí no se imprime ninguna clave, ningún identificador ni ninguna respuesta.
Si falta TG_CHAT_ID, el bot le dice a quien le haya escrito cuál es el suyo, por Telegram.
"""
import os, subprocess, sys, time

import requests

import marca

WAIT_MINUTES = 25
env = lambda name: os.environ.get(name, "").strip()


def telegram(method, **params):
    r = requests.post(f"https://api.telegram.org/bot{env('TG_TOKEN')}/{method}", json=params, timeout=30).json()
    if not r.get("ok"):
        raise RuntimeError(f"Telegram responde con el error {r.get('error_code')}")
    return r["result"]


def check_telegram():
    telegram("getMe")
    return "bien"


def check_chat():
    if env("TG_CHAT_ID"):
        telegram("sendMessage", chat_id=env("TG_CHAT_ID"), text="Prueba del bot en portugués: este chat funciona.")
        return "bien, hay un mensaje de prueba en Telegram"
    chats, end = set(), time.time() + WAIT_MINUTES * 60
    while not chats and time.time() < end:   # espera a que alguien escriba al bot
        chats = {u["message"]["chat"]["id"] for u in telegram("getUpdates", timeout=20)
                 if u.get("message", {}).get("chat", {}).get("type") == "private"}
    for chat in chats:
        telegram("sendMessage", chat_id=chat, text="Este es tu número. Guárdalo en GitHub con el nombre TG_CHAT_ID:")
        telegram("sendMessage", chat_id=chat, text=str(chat))
    return "falta. " + ("El bot ha mandado el número por Telegram" if chats else "Nadie ha escrito todavía al bot")


def check_instagram():
    marca.usuario_instagram(env("IG_TOKEN"))
    return f"bien, es la de {marca.CUENTA}"


def check_deepl():
    import traductor
    out = traductor.deepl("The train drivers' strike has been cancelled.", "en")
    if not out:
        raise RuntimeError("DeepL no ha traducido")
    return f"bien: {out}"


def check_github():
    ok = subprocess.run(["gh", "api", f"repos/{os.environ['GH_REPO']}/actions/secrets/public-key"],
                        capture_output=True).returncode == 0
    if not ok:
        raise RuntimeError("GitHub no la acepta o no tiene el permiso Secrets")
    return "bien"


CHECKS = [("TG_TOKEN", check_telegram), ("IG_TOKEN", check_instagram), ("DEEPL_KEY", check_deepl),
          ("GH_TOKEN", check_github), ("TG_CHAT_ID", check_chat)]   # la última puede tardar
failed = False
for name, check in CHECKS:
    shown = "CLAVE_SECRETOS" if name == "GH_TOKEN" else name
    if not env(name) and not (name == "TG_CHAT_ID" and env("TG_TOKEN")):
        print(f"{shown}: falta")
        continue
    try:
        print(f"{shown}: {check()}")
    except requests.RequestException as e:   # el texto del error puede llevar la clave
        failed = True
        print(f"{shown}: no se pudo comprobar ({type(e).__name__})")
    except (RuntimeError, ValueError) as e:
        failed = True
        print(f"{shown}: MAL. {e}")
sys.exit(1 if failed else 0)
