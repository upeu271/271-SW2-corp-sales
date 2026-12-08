#!/usr/bin/env bash
# Evidencia reproducible del frontend (Angular) para la auditoría del producto (semana 14).
#
# Uso (desde la raíz del repositorio, con Node 22 y npm):
#   herramientas/auditoria/frontend.sh <carpeta-de-salida>
#
# Instala las dependencias exactas (npm ci), ejecuta las pruebas unitarias, compila para producción,
# revisa el formato con Prettier y consulta npm audit. Deja los registros y un resumen-frontend.csv.
# npm audit depende de la fecha: la base de vulnerabilidades cambia, por eso el CSV guarda la fecha.
set -uo pipefail
RAIZ="$(cd "$(dirname "$0")/../.." && pwd)"
SALIDA="${1:?Indica la carpeta de salida}"
mkdir -p "$SALIDA"; SALIDA="$(cd "$SALIDA" && pwd)"
cd "$RAIZ/sistema-auditado/sales-frontend"
limpiar() { sed -E 's/\x1b\[[0-9;]*m//g' | sed "s|$RAIZ/||g"; }
npm ci --no-audit --no-fund 2>&1 | limpiar > "$SALIDA/npm-ci.log"
npm run test:ci 2>&1 | limpiar > "$SALIDA/pruebas.log"; PRUEBAS=${PIPESTATUS[0]}
npm run build 2>&1 | limpiar > "$SALIDA/build.log"; BUILD=${PIPESTATUS[0]}
npx prettier --check src e2e playwright.config.ts 2>&1 | limpiar > "$SALIDA/prettier.log"; FORMATO=${PIPESTATUS[0]}
npm audit --json > "$SALIDA/npm-audit.json" 2>/dev/null
python3 - "$SALIDA" "$PRUEBAS" "$BUILD" "$FORMATO" <<'PY'
import csv, json, re, sys, datetime
s, pr, bu, fo = sys.argv[1], *map(int, sys.argv[2:])
t = open(f"{s}/pruebas.log").read(); b = open(f"{s}/build.log").read()
arch = re.search(r"Test Files\s+(\d+) passed", t); tests = re.search(r"Tests\s+(\d+) passed", t)
fall = re.search(r"Tests\s+(\d+) failed", t); ini = re.search(r"Initial total\s*\|\s*([\d.]+) kB\s*\|\s*([\d.]+) kB", b)
v = json.load(open(f"{s}/npm-audit.json"))["metadata"]["vulnerabilities"]
filas = [
    ("archivos_de_prueba", arch.group(1) if arch else "", "archivos", "Vitest (ng test)"),
    ("pruebas_unitarias_frontend", tests.group(1) if tests else "", "pruebas", "Vitest (ng test)"),
    ("pruebas_fallidas_frontend", fall.group(1) if fall else ("0" if pr == 0 else ""), "pruebas", "Vitest (ng test)"),
    ("compilacion_produccion", "correcta" if bu == 0 else "falla", "", "ng build"),
    ("bundle_inicial", ini.group(1) if ini else "", "kB", "ng build (presupuesto: aviso 400 kB, error 500 kB)"),
    ("bundle_inicial_transferido", ini.group(2) if ini else "", "kB", "ng build (estimado con compresión)"),
    ("formato_prettier", "correcto" if fo == 0 else "con diferencias", "", "prettier --check"),
    ("vulnerabilidades_altas_o_criticas", v["high"] + v["critical"], "avisos", f"npm audit ({datetime.date.today().isoformat()})"),
    ("vulnerabilidades_total", v["total"], "avisos", f"npm audit ({datetime.date.today().isoformat()})"),
]
with open(f"{s}/resumen-frontend.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(["metrica", "valor", "unidad", "fuente"]); w.writerows(filas)
for fl in filas: print(f"   {fl[0]:36s} {fl[1]} {fl[2]}")
PY
