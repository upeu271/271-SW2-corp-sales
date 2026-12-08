#!/usr/bin/env bash
# Mide la calidad del código de sistema-auditado/sales-backend (ISO/IEC 25010, mantenibilidad) y
# guarda los reportes crudos y un resumen en CSV. Es la fuente de TODAS las cifras del caso guía.
#
# Uso (desde la raíz del repositorio):
#   herramientas/medicion/medir.sh <carpeta-de-salida> [--integracion]
#
#   <carpeta-de-salida>  p. ej. proyecto/05-codigo/medicion-antes
#   --integracion        además levanta un Oracle desechable (puerto 1522, Docker) y corre las
#                        pruebas de integración (*IT): la cobertura sale de unitarias + integración.
#                        Sin esta opción solo corren las pruebas unitarias (no necesitan base de datos).
#
# Requisitos: JDK 21 (compila y prueba el sistema), JDK 25 o superior (solo para CK), Python 3 e
# internet la primera vez (Maven descarga las herramientas con las versiones fijadas en pom.xml).
#   JAVA21       JDK 21 (si no se define, se busca con /usr/libexec/java_home -v 21; el JAVA_HOME
#                del entorno no se usa porque suele apuntar a otra versión)
#   JAVA_CK      java de un JDK 25+ para CK (si no se define, se busca con /usr/libexec/java_home -v 25+)
#
# Herramientas: PMD 7 (tamaño, complejidad, acoplamiento) y CPD (duplicación), Checkstyle (umbrales),
# SpotBugs (defectos probables), CK (CBO, WMC, LCOM, TCC por clase) y JaCoCo (cobertura).
set -euo pipefail

if [ $# -lt 1 ]; then
  sed -n '2,12p' "$0"; exit 2
fi
RAIZ="$(cd "$(dirname "$0")/../.." && pwd)"
HERR="$RAIZ/herramientas/medicion"
APP="$RAIZ/sistema-auditado/sales-backend"
SALIDA="$(mkdir -p "$1" && cd "$1" && pwd)"
INTEGRACION="${2:-}"

if [ -z "${JAVA21:-}" ] && [ -x /usr/libexec/java_home ]; then
  JAVA21="$(/usr/libexec/java_home -v 21 2>/dev/null || true)"
fi
[ -x "${JAVA21:-}/bin/java" ] || { echo "Define JAVA21 con la carpeta de un JDK 21." >&2; exit 1; }
export JAVA_HOME="$JAVA21"
JAVA="$JAVA_HOME/bin/java"
if [ -z "${JAVA_CK:-}" ] && [ -x /usr/libexec/java_home ]; then
  JAVA_CK="$(/usr/libexec/java_home -v 25+ 2>/dev/null || true)/bin/java"
fi
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

echo "== 1. Claves de desarrollo (no se versionan: se generan si faltan)"
"$HERR/preparar-claves.sh"

echo "== 2. Classpath de las herramientas (versiones fijas en herramientas/medicion/pom.xml)"
for p in pmd checkstyle spotbugs jacoco ck; do
  "$APP/mvnw" -B -q -f "$HERR/pom.xml" -P "$p" dependency:build-classpath -Dmdep.outputFile="$TMP/cp-$p.txt" >/dev/null
done

echo "== 3. Compilación y pruebas"
cd "$APP"
rm -f target/jacoco.exec
if [ "$INTEGRACION" = "--integracion" ]; then
  docker compose -f "$HERR/oracle-medicion.yml" up -d --wait
  SPRING_DATASOURCE_URL="jdbc:oracle:thin:@localhost:1522/FREEPDB1" SPRING_DATA_REDIS_PORT=6390 \
    ./mvnw -B -q verify > "$SALIDA/pruebas.log" 2>&1 || { tail -40 "$SALIDA/pruebas.log"; exit 1; }
  docker compose -f "$HERR/oracle-medicion.yml" down
else
  ./mvnw -B -q test > "$SALIDA/pruebas.log" 2>&1 || { tail -40 "$SALIDA/pruebas.log"; exit 1; }
fi
./mvnw -B -q dependency:build-classpath -Dmdep.outputFile="$TMP/cp-app.txt" >/dev/null

echo "== 4. PMD (complejidad, tamaño, acoplamiento) y CPD (duplicación)"
"$JAVA" -cp "$(cat "$TMP/cp-pmd.txt")" net.sourceforge.pmd.cli.PmdCli check -d src/main/java \
  -R "$HERR/pmd-reglas.xml" -f xml --aux-classpath "target/classes:$(cat "$TMP/cp-app.txt")" \
  --use-version java-21 -r "$SALIDA/pmd.xml" --no-cache --no-progress || [ $? -eq 4 ]   # 4 = hay violaciones
"$JAVA" -cp "$(cat "$TMP/cp-pmd.txt")" net.sourceforge.pmd.cli.PmdCli cpd -d src/main/java \
  --minimum-tokens 50 -f xml -l java > "$SALIDA/cpd.xml" || [ $? -eq 4 ]

echo "== 5. Checkstyle (solo umbrales de tamaño y complejidad)"
"$JAVA" -cp "$(cat "$TMP/cp-checkstyle.txt")" com.puppycrawl.tools.checkstyle.Main \
  -c "$HERR/checkstyle-reglas.xml" -f xml -o "$SALIDA/checkstyle.xml" src/main/java || true

echo "== 6. SpotBugs (defectos probables en el bytecode)"
"$JAVA" -cp "$(cat "$TMP/cp-spotbugs.txt")" edu.umd.cs.findbugs.FindBugs2 -effort:max -low \
  -exclude "$HERR/spotbugs-excluir.xml" -xml:withMessages="$SALIDA/spotbugs.xml" \
  -auxclasspath "$(cat "$TMP/cp-app.txt")" target/classes 2>/dev/null

echo "== 7. CK (CBO, WMC, LCOM, TCC por clase y métricas por método)"
if [ -x "${JAVA_CK:-}" ]; then
  "$JAVA_CK" -cp "$(cat "$TMP/cp-ck.txt")" com.github.mauricioaniche.ck.Runner src/main/java false 0 false "$TMP/ck-" >/dev/null 2>&1
  cp "$TMP/ck-class.csv" "$SALIDA/ck-clases.csv"
  cp "$TMP/ck-method.csv" "$SALIDA/ck-metodos.csv"
else
  echo "   AVISO: no hay un JDK 25+ para CK; se omiten ck-clases.csv y ck-metodos.csv" | tee "$SALIDA/ck-omitido.txt"
fi

echo "== 8. JaCoCo (cobertura de las pruebas ejecutadas en el paso 3)"
"$JAVA" -cp "$(cat "$TMP/cp-jacoco.txt")" org.jacoco.cli.internal.Main report target/jacoco.exec \
  --classfiles target/classes --sourcefiles src/main/java --csv "$SALIDA/jacoco.csv" --quiet
cp target/surefire-reports/TEST-*.xml "$TMP/" 2>/dev/null || true
cp target/failsafe-reports/TEST-*.xml "$TMP/" 2>/dev/null || true

echo "== 9. Resumen"
python3 "$HERR/resumir.py" "$SALIDA" "$TMP" "$APP"
# Los reportes crudos traen rutas absolutas de la máquina que midió (con el nombre de usuario):
# se dejan relativas a la raíz del repositorio para que no expongan datos personales y se puedan comparar.
for f in "$SALIDA"/*; do
  [ -f "$f" ] && python3 - "$f" "$RAIZ/" <<'PY'
import sys
ruta, raiz = sys.argv[1], sys.argv[2]
with open(ruta, encoding="utf-8", errors="surrogateescape") as fh:
    texto = fh.read()
import os
import getpass
limpio = (texto.replace(raiz, "").replace(os.path.expanduser("~"), "~")
          .replace("started by " + getpass.getuser() + " ", "started by usuario "))
if limpio != texto:
    with open(ruta, "w", encoding="utf-8", errors="surrogateescape") as fh:
        fh.write(limpio)
PY
done
echo "Listo: $SALIDA"
