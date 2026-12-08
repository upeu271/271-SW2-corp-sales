#!/usr/bin/env bash
# Revisa una página interactiva con Google Chrome sin interfaz: errores de consola y capturas
# en celular (375 px) y escritorio (1280 px), en tema claro y oscuro.
# Uso: herramientas/verificar/revisar-html.sh docs/interactivo/semana-01/index.html [carpeta-capturas]
set -uo pipefail
PAGINA="$(cd "$(dirname "$1")" && pwd)/$(basename "$1")"
SALIDA="${2:-${TMPDIR:-/tmp}/revision-html}"
mkdir -p "$SALIDA"
CHROME="${CHROME:-/Applications/Google Chrome.app/Contents/MacOS/Google Chrome}"
nombre="$(basename "$(dirname "$PAGINA")")"
errores=0
for modo in claro oscuro; do
  extra=(--no-first-run); [ "$modo" = oscuro ] && extra+=(--force-dark-mode --blink-settings=preferredColorScheme=0)
  for ancho in 375 1280; do
    url="file://$PAGINA"
    if [ "$ancho" -lt 500 ]; then
      # Chrome sin interfaz no baja de 500 px de ventana: se envuelve la página en un iframe del ancho pedido.
      envoltura="$SALIDA/.envoltura-$ancho.html"
      printf '<!DOCTYPE html><html><body style="margin:0"><iframe src="%s" style="width:%spx;height:2400px;border:0"></iframe></body></html>' "$url" "$ancho" > "$envoltura"
      url="file://$envoltura"
    fi
    log="$("$CHROME" --headless=new --disable-gpu --hide-scrollbars --enable-logging=stderr --v=0 \
      --user-data-dir="$(mktemp -d)" --virtual-time-budget=4000 --window-size=$([ "$ancho" -lt 500 ] && echo 500 || echo "$ancho"),2400 "${extra[@]}" \
      --screenshot="$SALIDA/$nombre-$modo-$ancho.png" "$url" 2>&1)"
    con="$(printf '%s\n' "$log" | grep -E 'CONSOLE|Uncaught' || true)"
    if [ -n "$con" ]; then errores=1; echo "[$modo $ancho] $con"; fi
  done
done
[ $errores -eq 0 ] && echo "OK: sin mensajes de consola en $nombre. Capturas en $SALIDA"
exit $errores
