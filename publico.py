"""
A quién va dirigido cada aviso y cómo se ve: una franja clara con las palabras y el ave, y debajo el color.

  pt      gallo y rojo, comunidad portuguesa
  br      sabiá y verde, comunidad brasileña
  todos   las dos aves y naranja, quien habla portugués, sea de donde sea

El valor va en "publico", en sources.json, cola.json y enlaces.json. Los colores se cambian en marca.json.
"""
import pathlib, re

import marca

ETIQUETA = {"pt": "Para a comunidade portuguesa", "br": "Para a comunidade brasileira",
            "todos": "Para quem fala português"}
# Instagram admite cinco por publicación
HASHTAGS = {"pt": "#comunidadeportuguesa #portuguesnabelgica #belgica #bruxelas #brussels",
            "br": "#comunidadebrasileira #portuguesnabelgica #belgica #bruxelas #brussels",
            "todos": "#portuguesnabelgica #belgica #bruxelas #bruxelles #brussels"}
TOPE = 2200   # caracteres que admite Instagram en el texto
AVES = pathlib.Path("marca/aves.svg").read_text(encoding="utf-8").replace('width="100%"', "", 1)
RECORTE = {"pt": "104 209 415 511", "br": "558 299 418 421", "todos": "104 209 872 511"}   # qué parte del dibujo se ve
TINTA = marca.CONFIG["color_tinta"]
FONDO = {k: marca.CONFIG[f"color_{k}"] for k in ETIQUETA}
LETRA = {"pt": "#FFFFFF", "br": "#FFFFFF", "todos": TINTA}

CSS = """* { box-sizing: border-box; margin: 0; padding: 0; }
body { width: 1080px; height: 1350px; display: flex; flex-direction: column; overflow: hidden;
  background: #FFFFFF; font: 500 38px/1.38 Archivo, 'DejaVu Sans', 'Noto Color Emoji', sans-serif; }
.franja { flex: none; height: 262px; background: __CLARO__; padding: 0 80px; display: flex; align-items: flex-end; justify-content: space-between; }
.franja p { align-self: center; font-size: 92px; line-height: .95; font-weight: 800; font-stretch: 88%; letter-spacing: -.02em; color: __ROTULO__; }
.franja span { display: block; font-size: 42px; letter-spacing: 0; font-weight: 700; color: __TINTA__; margin-bottom: 6px; }
.franja div { flex: none; height: 216px; } .franja svg { width: auto; }
.f { flex: 1; min-height: 0; padding: 56px 80px 52px; overflow: hidden; display: flex; flex-direction: column; gap: 36px;
  background: __FONDO__; color: __LETRA__; }
.t { font-weight: 800; font-stretch: 78%; letter-spacing: -.012em; line-height: 1; text-wrap: balance; overflow-wrap: break-word; }
.t p { font-size: .4em; line-height: 1.08; font-weight: 700; margin-top: .55em; }
.s:empty { display: none; }
.pie { flex: none; background: #FFFFFF; color: __TINTA__; padding: 44px 80px 40px; display: flex; flex-direction: column; gap: 34px; }
.fila { display: flex; align-items: flex-end; justify-content: space-between; gap: 48px; } .fila > div:first-child { min-width: 0; }
.src { font-size: 38px; line-height: 1.14; font-weight: 800; font-stretch: 80%; text-wrap: balance; }
.meta { font-size: 29px; line-height: 1.35; margin-top: 8px; }
.mk { font-size: 22px; line-height: 1.3; font-stretch: 88%; white-space: nowrap; color: #4A5669; }
.bxl { flex: none; width: 132px; height: 75px; }
.story { height: 1920px; } .story .franja { height: 560px; } .story .franja p { margin-top: 210px; } .story .franja div { height: 230px; }
.story .f { padding-top: 72px; padding-bottom: 72px; } .story .pie { padding-bottom: 250px; }"""


def con_hashtags(texto, publico):
    """Añade los hashtags al final. No los pone si el texto ya trae alguno o si no caben."""
    completo = f"{texto}\n\n{HASHTAGS[publico]}"
    return texto if re.search(r"(?<!\S)#\w", texto) or len(completo) > TOPE else completo


def sin_hashtags(texto):
    return re.sub(r"\n\n#\w+(?: #\w+)*\s*$", "", texto)


def pagina(publico, dentro, fuente, detalle, aviso, story=False, css=""):
    """HTML de una tarjeta o de una story. Todo lo que recibe ya es HTML, con el texto escapado."""
    pequeno, grande = ETIQUETA[publico].rsplit(" ", 1)
    estilo = CSS
    for hueco, valor in {"__CLARO__": marca.CONFIG["color_claro"], "__TINTA__": TINTA, "__FONDO__": FONDO[publico],
                         "__LETRA__": LETRA[publico], "__ROTULO__": TINTA if publico == "todos" else FONDO[publico]}.items():
        estilo = estilo.replace(hueco, valor)
    ave = AVES.replace(RECORTE["todos"], RECORTE[publico], 1)
    letras = pathlib.Path("marca/letras.svg").read_text(encoding="utf-8")
    return f"""<!doctype html><html lang="pt"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,100..900&display=swap" rel="stylesheet">
<style>{estilo}
{css}</style></head><body{' class="story"' if story else ''}>
<div class="franja"><p><span>{pequeno}</span>{grande}</p><div>{ave}</div></div>
<div class="f">{dentro}</div>
<div class="pie"><div class="fila"><div><p class="src">{fuente}</p><p class="meta">{detalle}</p></div><div class="bxl">{letras}</div></div>
<p class="mk">{aviso}</p></div>
</body></html>"""
