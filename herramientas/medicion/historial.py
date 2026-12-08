#!/usr/bin/env python3
"""Métricas de proceso (semana 2) a partir del historial de git del sistema auditado.

El Sistema de Ventas se construyó en el repositorio de LP2 con una rama por semana (semana-01 ... semana-16).
Este script lee ese historial (solo lectura) y calcula, por semana del plan de LP2:
  - commits y su tipo (funcionalidad, corrección, pruebas, documentación, gestión),
  - cycle time: del primer al último commit de la semana (tiempo de trabajo activo),
  - lead time: desde la entrega anterior (punta de la rama semana-(N-1)) hasta la entrega de la semana N,
  - correcciones (commits que corrigen un defecto) y densidad de defectos por KLOC.

Uso (desde la raíz del repositorio):
  python3 herramientas/medicion/historial.py <carpeta-de-salida> [--repo RUTA_O_URL]

  --repo  por defecto clona en una carpeta temporal https://github.com/upeu271/271-LP2-corp-sales.git
          (repositorio público); también acepta la ruta de un clon local.

Escribe historial-commits.csv (un commit por fila), metricas-proceso.csv (una semana por fila) y
resumen-proceso.csv (las cifras del proyecto).
Las reglas para clasificar cada commit están en clasificacion-commits.json: son explícitas para que
cualquiera pueda revisarlas y discutirlas (una métrica vale lo que vale su regla de conteo).
"""
import csv
import json
import re
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path

REPO_POR_DEFECTO = "https://github.com/upeu271/271-LP2-corp-sales.git"
AQUI = Path(__file__).parent
REGLAS = json.loads((AQUI / "clasificacion-commits.json").read_text(encoding="utf-8"))


def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, text=True).stdout


def preparar_repo(origen, tmp):
    if Path(origen).is_dir():
        return Path(origen)
    destino = Path(tmp) / "lp2.git"
    subprocess.run(["git", "clone", "--quiet", "--bare", origen, str(destino)], check=True)
    return destino


def ref(repo, rama):
    """La rama local si existe; si no, la de origin (un clon normal solo tiene main en local)."""
    for r in (rama, f"origin/{rama}"):
        if subprocess.run(["git", "-C", str(repo), "rev-parse", "--verify", "--quiet", r],
                          capture_output=True).returncode == 0:
            return r
    raise SystemExit(f"No existe la rama {rama} en {repo}")


def clasificar(mensaje):
    for regla in REGLAS["reglas"]:
        if re.search(regla["patron"], mensaje):
            return regla["tipo"]
    return REGLAS["por_defecto"]


def minutos(a, b):
    return round((b - a).total_seconds() / 60, 1)


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        sys.exit(2)
    salida = Path(args[0])
    salida.mkdir(parents=True, exist_ok=True)
    origen = args[args.index("--repo") + 1] if "--repo" in args else REPO_POR_DEFECTO

    with tempfile.TemporaryDirectory() as tmp:
        repo = preparar_repo(origen, tmp)
        commits, semanas = [], []
        anterior = None
        for n in range(1, 17):
            rama = ref(repo, f"semana-{n:02d}")
            rango = f"{anterior}..{rama}" if anterior else rama
            log = git(repo, "log", "--reverse", "--no-merges", "--format=%H%x1f%cI%x1f%s", "--numstat", rango)
            propios = []
            actual = None
            for linea in log.splitlines():
                if "\x1f" in linea:
                    h, fecha, msg = linea.split("\x1f")
                    actual = {"semana": n, "commit": h[:7], "fecha": fecha, "mensaje": msg,
                              "tipo": clasificar(msg), "archivos": 0, "lineas_agregadas": 0, "lineas_borradas": 0}
                    propios.append(actual)
                elif linea.strip() and actual:
                    a, b, _ = linea.split("\t", 2)
                    actual["archivos"] += 1
                    actual["lineas_agregadas"] += int(a) if a.isdigit() else 0
                    actual["lineas_borradas"] += int(b) if b.isdigit() else 0
            punta = datetime.fromisoformat(git(repo, "log", "-1", "--format=%cI", rama).strip())
            fila = {"semana": n, "rama": f"semana-{n:02d}", "commits": len(propios)}
            for t in REGLAS["tipos"]:
                fila[t] = sum(1 for c in propios if c["tipo"] == t)
            if propios:
                inicio = datetime.fromisoformat(propios[0]["fecha"])
                fin = datetime.fromisoformat(propios[-1]["fecha"])
                fila["inicio"] = propios[0]["fecha"]
                fila["fin"] = propios[-1]["fecha"]
                fila["cycle_time_min"] = minutos(inicio, fin)
            else:
                fila["inicio"] = fila["fin"] = ""
                fila["cycle_time_min"] = ""
            fila["lead_time_min"] = minutos(entrega_anterior, punta) if anterior else ""
            fila["lineas_agregadas"] = sum(c["lineas_agregadas"] for c in propios)
            fila["lineas_borradas"] = sum(c["lineas_borradas"] for c in propios)
            semanas.append(fila)
            commits.extend(propios)
            anterior, entrega_anterior = rama, punta

        # Tamaño del producto final (código fuente sin pruebas) para la densidad de defectos.
        final = ref(repo, "semana-16")
        archivos = git(repo, "ls-tree", "-r", "--name-only", final).splitlines()
        fuentes = [a for a in archivos if re.search(r"^sales-(backend/src/main/java/.*\.java|frontend/src/app/.*\.(ts|html))$", a)
                   and not a.endswith(".spec.ts")]
        loc = 0
        for a in fuentes:
            loc += sum(1 for l in git(repo, "show", f"{final}:{a}").splitlines() if l.strip())

    campos_c = ["semana", "commit", "fecha", "tipo", "archivos", "lineas_agregadas", "lineas_borradas", "mensaje"]
    with open(salida / "historial-commits.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=campos_c, lineterminator="\n")
        w.writeheader()
        w.writerows(commits)
    campos_s = ["semana", "rama", "commits", *REGLAS["tipos"], "inicio", "fin", "cycle_time_min", "lead_time_min",
                "lineas_agregadas", "lineas_borradas"]
    with open(salida / "metricas-proceso.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=campos_s, lineterminator="\n")
        w.writeheader()
        w.writerows(semanas)

    correcciones = sum(1 for c in commits if c["tipo"] == "correccion")
    primera = datetime.fromisoformat(commits[0]["fecha"])
    ultima = datetime.fromisoformat(commits[-1]["fecha"])
    ct = [s["cycle_time_min"] for s in semanas if s["cycle_time_min"] != ""]
    lt = [s["lead_time_min"] for s in semanas if s["lead_time_min"] != ""]
    resumen = [
        ("commits", len(commits), "commits", "semana-01 a semana-16, sin merges"),
        ("semanas_con_commits", sum(1 for s in semanas if s["commits"]), "semanas", "de 16"),
        ("duracion_total_historial_h", round((ultima - primera).total_seconds() / 3600, 2), "horas", "primer a último commit"),
        ("cycle_time_promedio_min", round(sum(ct) / len(ct), 1), "minutos", "semanas con commits"),
        ("cycle_time_maximo_min", max(ct), "minutos", ""),
        ("lead_time_promedio_min", round(sum(lt) / len(lt), 1), "minutos", "semanas 2 a 16"),
        ("lead_time_maximo_min", max(lt), "minutos", ""),
        ("correcciones", correcciones, "commits", "clasificacion-commits.json"),
        ("kloc_producto", round(loc / 1000, 2), "KLOC", "backend .java + frontend .ts/.html sin pruebas, líneas no vacías"),
        ("densidad_defectos_kloc", round(correcciones / (loc / 1000), 2), "correcciones/KLOC", ""),
    ]
    with open(salida / "resumen-proceso.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["metrica", "valor", "unidad", "nota"])
        w.writerows(resumen)
    for fila in resumen:
        print(f"   {fila[0]:30} {fila[1]} {fila[2]}")


if __name__ == "__main__":
    main()
