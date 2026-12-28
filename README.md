# Bot de avisos en portugués

Cuenta de Instagram no oficial para las comunidades portuguesa y brasileña en Bélgica. Está en preparación y apagada: mientras `"activo"` sea `false` en `marca.json`, el bot no lee fuentes, no escribe por Telegram y no publica.

## Qué hace

- Revisa las fuentes de `sources.json` y manda cada novedad a Telegram. Lo que no se descarte en 2 horas se publica solo, en el feed y en las stories.
- A las 21:00 publica un resumen de noticias de Bélgica (`resumen.json`). De noche solo salen las emergencias del Centro de Crisis.
- Traduce al portugués de Portugal con DeepL. Para pasar al de Brasil, cambia `DEST` en `traductor.py`.
- `index.html` es la página de enlaces de la bio.
- `muestra.yml` hace tarjetas de ejemplo con las fuentes reales y no publica nada.

La Embajada de Portugal está apagada en `sources.json` porque su web rechaza las visitas desde GitHub.

## A quién va cada aviso

Cada fuente de `sources.json` y cada publicación de `cola.json` lleva `"publico"`: `pt` (comunidad portuguesa), `br` (comunidad brasileña) o `todos`. De ahí salen el color, el ave y la frase con la que empieza el texto. Está en `publico.py`.

## Cambiar el nombre, los colores o el logo

El nombre y los colores están en `marca.json`. El logo está en la carpeta `marca/`. No hay que tocar código.

## Ponerlo en marcha

1. Crear los secretos `TG_TOKEN`, `TG_CHAT_ID`, `IG_TOKEN` y `DEEPL_KEY`. El bot de Telegram tiene que ser nuevo: dos programas no pueden leer el mismo. `claves.yml` dice cuáles faltan o fallan.
2. Activar GitHub Pages desde la rama `main`.
3. Crear el entorno `espera` con un temporizador de 20 minutos (Settings > Environments). Marca el ritmo del bot en `reloj.yml`.
4. Crear el secreto `CLAVE_SECRETOS`, una clave de GitHub limitada a este repositorio con el permiso Secrets de lectura y escritura. La usa `renovar-token.yml` para renovar `IG_TOKEN` cada lunes.
5. Poner `"activo": true` en `marca.json` y lanzar `bot.yml` a mano. Con `"solo_cola": true` publica las publicaciones preparadas de `cola.json` y el resumen de noticias, que se apaga en `resumen.json`. Con `false` hace también los avisos.
6. Crear el secreto `WEIR_KEY` para leer las cuentas de X de `sources.json`. Sin él, el bot se las salta.

## Cuentas de X

La fuente `x-cuentas` lee dos veces al día los ministerios de Exteriores de Portugal y Brasil. `"solo_avisos"` deja pasar solo los avisos a ciudadanos (`is_notice` en `bot.py`). `"con_solo_cola"` hace que se lea aunque `"solo_cola"` sea `true`; en ese caso, los tweets esperan en Telegram y solo salen al pulsar Publicar.

La primera vez, el bot memoriza lo que ya hay en cada web sin proponerlo. Solo la STIB propone sus avisos vigentes desde el principio.
