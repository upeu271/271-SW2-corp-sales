#!/usr/bin/env bash
# Reproduce IN-01-D1 (ventas simultáneas del mismo producto) contra un Oracle desechable.
#
# Uso (desde la raíz del repositorio, con JDK 21 y Docker):
#   herramientas/auditoria/concurrencia.sh <archivo-csv-de-salida>
#
# Levanta el Oracle de medición (puerto 1522), ejecuta solo la prueba de auditoría
# VentaConcurrenciaAuditoria, guarda una fila por ronda en el CSV y apaga el contenedor.
# La prueba FALLA mientras el defecto exista: el script no se detiene por eso, porque el fallo es la evidencia.
set -uo pipefail
RAIZ="$(cd "$(dirname "$0")/../.." && pwd)"
SALIDA="${1:?Indica el archivo CSV de salida}"
mkdir -p "$(dirname "$SALIDA")"; SALIDA="$(cd "$(dirname "$SALIDA")" && pwd)/$(basename "$SALIDA")"
HERR="$RAIZ/herramientas/medicion"
APP="$RAIZ/sistema-auditado/sales-backend"
LOG="$(mktemp)"
if [ -z "${JAVA21:-}" ] && [ -x /usr/libexec/java_home ]; then
  JAVA21="$(/usr/libexec/java_home -v 21 2>/dev/null || true)"
fi
[ -x "${JAVA21:-}/bin/java" ] || { echo "Define JAVA21 con la carpeta de un JDK 21." >&2; exit 1; }
export JAVA_HOME="$JAVA21"
"$HERR/preparar-claves.sh" >/dev/null 2>&1 || true
docker compose -f "$HERR/oracle-medicion.yml" up -d --wait >/dev/null 2>&1
cd "$APP"
SPRING_DATASOURCE_URL="jdbc:oracle:thin:@localhost:1522/FREEPDB1" SPRING_DATA_REDIS_PORT=6390 \
  ./mvnw -B test-compile failsafe:integration-test -Dit.test=VentaConcurrenciaAuditoria \
  -Dfailsafe.failIfNoSpecifiedTests=false > "$LOG" 2>&1
docker compose -f "$HERR/oracle-medicion.yml" down >/dev/null 2>&1
echo "ronda,stock_inicial,cajas,exitosas,rechazadas,stock_final,unidades_sin_descontar" > "$SALIDA"
grep -ho 'AUDITORIA;.*' "$LOG" | sed 's/^AUDITORIA;//' | sort -u -t';' -k1,1 -V \
  | sed -E 's/[a-z_]+=//g; s/;/,/g' >> "$SALIDA"
if grep -q "Tests run:.*Failures: [1-9]" "$LOG"; then
  echo "La prueba FALLA: el defecto se reprodujo (ver $SALIDA)."
elif grep -q "Tests run:.*Failures: 0, Errors: 0" "$LOG"; then
  echo "La prueba PASA: no se reprodujo el defecto en estas rondas (ver $SALIDA)."
else
  tail -40 "$LOG"; exit 1
fi
rm -f "$LOG"
