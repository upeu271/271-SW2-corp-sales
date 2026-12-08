#!/usr/bin/env python3
"""Convierte los reportes crudos de medir.sh en CSV legibles y deterministas.

Uso: python3 resumir.py <carpeta-salida> <carpeta-temporal-con-TEST-xml> <ruta-sales-backend>

Escribe en <carpeta-salida>:
  resumen.csv   una fila por métrica del sistema (lo que se cita en el caso guía)
  clases.csv    métricas por clase (CK + PMD + JaCoCo)
  metodos.csv   métricas por método (complejidad ciclomática y cognitiva de PMD, líneas de CK)
  smells.csv    code smells detectados con los umbrales de niveles.json
  pruebas.csv   resultado de cada clase de prueba (Surefire y Failsafe)
Los reportes crudos (pmd.xml, cpd.xml, ...) llevan fecha de ejecución; estos CSV no, así que dos
mediciones del mismo código producen CSV idénticos.
"""
import csv
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

SALIDA, TMP, APP = (Path(a) for a in sys.argv[1:4])
NIVELES = json.loads((Path(__file__).parent / "niveles.json").read_text(encoding="utf-8"))
U = NIVELES["umbrales"]
GENERADO = re.compile(r"MapperImpl$")   # código generado por MapStruct: no se mide


def local(tag):
    return tag.rsplit("}", 1)[-1]


def corto(nombre):
    return nombre.split(".")[-1]


def ruta_a_clase(path):
    p = str(path).split("src/main/java/")[-1]
    return p.removesuffix(".java").replace("/", ".")


def escribir(nombre, filas, campos):
    with open(SALIDA / nombre, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=campos, lineterminator="\n")
        w.writeheader()
        w.writerows(filas)


# ---------------- Tamaño (líneas de código sin blancos ni comentarios) ----------------
def lineas_codigo(archivo):
    n, en_comentario = 0, False
    for linea in archivo.read_text(encoding="utf-8").splitlines():
        s = linea.strip()
        if en_comentario:
            if "*/" in s:
                en_comentario = False
                s = s.split("*/", 1)[1].strip()
            else:
                continue
        if s.startswith("/*"):
            if "*/" not in s:
                en_comentario = True
            continue
        if not s or s.startswith("//"):
            continue
        n += 1
    return n


fuentes = sorted((APP / "src/main/java").rglob("*.java"))
pruebas_fuente = sorted((APP / "src/test/java").rglob("*.java"))
loc_por_clase = {ruta_a_clase(f): lineas_codigo(f) for f in fuentes}
loc_total = sum(loc_por_clase.values())
loc_pruebas = sum(lineas_codigo(f) for f in pruebas_fuente)

# ---------------- PMD ----------------
pmd = ET.parse(SALIDA / "pmd.xml").getroot()
metodos, por_clase_pmd = [], {}
patron_cc = re.compile(r"The method '([^']+)' has a cyclomatic complexity of (\d+)")
patron_cog = re.compile(r"The method '([^']+)' has a cognitive complexity of (\d+)")
patron_cbo = re.compile(r"degree of coupling \(.*?(\d+)\)|coupling.*?(\d+)", re.I)
patron_ncss_m = re.compile(r"The method '([^']+)' has a NCSS line count of (\d+)")
cognitiva = {}
for f in pmd:
    if local(f.tag) != "file":
        continue
    clase = ruta_a_clase(f.get("name"))
    for v in f:
        regla, msg = v.get("rule"), (v.text or "").strip()
        d = por_clase_pmd.setdefault(clase, {})
        if regla == "CyclomaticComplexity":
            m = patron_cc.search(msg)
            if m:
                metodos.append({"clase": corto(clase), "metodo": m.group(1), "linea": int(v.get("beginline")),
                                "complejidad_ciclomatica": int(m.group(2))})
        elif regla == "CognitiveComplexity":
            m = patron_cog.search(msg)
            if m:
                cognitiva[(corto(clase), m.group(1), int(v.get("beginline")))] = int(m.group(2))
        elif regla == "CouplingBetweenObjects":
            m = re.search(r"(\d+)\)?\s*$", msg) or re.search(r"(\d+)", msg)
            d["cbo_pmd"] = int(m.group(1))
        else:
            d[regla] = d.get(regla, 0) + 1

# ---------------- CK ----------------
ck_clases, ck_metodos = {}, {}
if (SALIDA / "ck-clases.csv").exists():
    for r in csv.DictReader(open(SALIDA / "ck-clases.csv", encoding="utf-8")):
        ck_clases[r["class"]] = r
    for r in csv.DictReader(open(SALIDA / "ck-metodos.csv", encoding="utf-8")):
        nombre = r["method"].split("/")[0]
        ck_metodos[(corto(r["class"]), nombre, int(r["line"]))] = r

for m in metodos:
    k = (m["clase"], m["metodo"], m["linea"])
    m["complejidad_cognitiva"] = cognitiva.get(k, 0)
    nombre = m["metodo"].split("(")[0]   # PMD: "crear(VentaRequest, String)"; CK: "crear/2"
    ck = min((v for (c, n, l), v in ck_metodos.items() if c == m["clase"] and n == nombre and abs(l - m["linea"]) <= 5),
             key=lambda v: abs(int(v["line"]) - m["linea"]), default=None)
    m["lineas"] = int(ck["loc"]) if ck else ""
    m["parametros"] = int(ck["parametersQty"]) if ck else ""
metodos.sort(key=lambda m: (m["clase"], m["linea"]))
escribir("metodos.csv", metodos, ["clase", "metodo", "linea", "lineas", "parametros",
                                  "complejidad_ciclomatica", "complejidad_cognitiva"])

# ---------------- JaCoCo ----------------
cobertura = {}
tot = {"LINE_COVERED": 0, "LINE_MISSED": 0, "BRANCH_COVERED": 0, "BRANCH_MISSED": 0}
for r in csv.DictReader(open(SALIDA / "jacoco.csv", encoding="utf-8")):
    nombre = f'{r["PACKAGE"]}.{r["CLASS"]}'
    if GENERADO.search(r["CLASS"]):
        continue
    for k in tot:
        tot[k] += int(r[k])
    externa = nombre.split("$")[0]
    c = cobertura.setdefault(externa, [0, 0])
    c[0] += int(r["LINE_COVERED"])
    c[1] += int(r["LINE_COVERED"]) + int(r["LINE_MISSED"])


def pct(a, b):
    return round(100 * a / b, 1) if b else ""


# ---------------- Clases ----------------
clases = []
for nombre in sorted(loc_por_clase):
    ck = ck_clases.get(nombre, {})
    pm = por_clase_pmd.get(nombre, {})
    cov = cobertura.get(nombre)
    clases.append({
        "clase": corto(nombre), "paquete": nombre.rsplit(".", 1)[0].removeprefix("pe.edu.upeu.sales").lstrip(".") or "(raíz)",
        "tipo": ck.get("type", ""), "lineas_codigo": loc_por_clase[nombre],
        "metodos": ck.get("totalMethodsQty", ""), "wmc": ck.get("wmc", ""), "cbo": ck.get("cbo", ""),
        "fan_out": ck.get("fanout", ""), "rfc": ck.get("rfc", ""), "lcom": ck.get("lcom", ""),
        "lcom_hs": (round(float(ck["lcom*"]), 2) if ck.get("lcom*") not in (None, "", "NaN") else ""),
        "cobertura_lineas": pct(*cov) if cov else "",
    })
escribir("clases.csv", clases, ["clase", "paquete", "tipo", "lineas_codigo", "metodos", "wmc", "cbo",
                                "fan_out", "rfc", "lcom", "lcom_hs", "cobertura_lineas"])

# ---------------- Duplicación (CPD) ----------------
cpd = ET.parse(SALIDA / "cpd.xml").getroot()
duplicados = []
for d in cpd.iter():
    if local(d.tag) == "duplication":
        archivos = [f for f in d if local(f.tag) == "file"]
        duplicados.append({"lineas": int(d.get("lines")), "tokens": int(d.get("tokens")),
                           "ubicaciones": [(corto(ruta_a_clase(f.get("path"))), int(f.get("line")),
                                            int(f.get("endline"))) for f in archivos]})
lineas_dup = sum(d["lineas"] * (len(d["ubicaciones"]) - 1) for d in duplicados)

# ---------------- Checkstyle y SpotBugs ----------------
cs = ET.parse(SALIDA / "checkstyle.xml").getroot()
checkstyle = []
for f in cs:
    for e in f:
        checkstyle.append({"clase": corto(ruta_a_clase(f.get("name"))), "linea": int(e.get("line")),
                           "regla": e.get("source").rsplit(".", 1)[-1].removesuffix("Check"),
                           "mensaje": e.get("message")})
sb = ET.parse(SALIDA / "spotbugs.xml").getroot()
spotbugs = []
for b in sb.iter("BugInstance"):
    m = b.find("Method")
    spotbugs.append({"clase": corto(b.find("Class").get("classname")), "tipo": b.get("type"),
                     "prioridad": int(b.get("priority")), "categoria": b.get("category"),
                     "metodo": m.get("name") if m is not None else ""})

# ---------------- Pruebas ----------------
pruebas = []
for x in sorted(TMP.glob("TEST-*.xml")):
    r = ET.parse(x).getroot()
    pruebas.append({"clase": corto(r.get("name")), "tipo": "integracion" if r.get("name").endswith("IT") else "unitaria",
                    "pruebas": int(r.get("tests")), "fallos": int(r.get("failures")),
                    "errores": int(r.get("errors")), "omitidas": int(r.get("skipped"))})
escribir("pruebas.csv", pruebas, ["clase", "tipo", "pruebas", "fallos", "errores", "omitidas"])

# ---------------- Code smells con los umbrales de niveles.json ----------------
smells = []


def smell(tipo, ubicacion, metrica, valor, umbral, herramienta):
    smells.append({"tipo": tipo, "ubicacion": ubicacion, "metrica": metrica, "valor": valor,
                   "umbral": umbral, "herramienta": herramienta})


for m in metodos:
    if m["lineas"] != "" and m["lineas"] > U["lineas_metodo"]["aceptable"]:
        smell("Método largo", f'{m["clase"]}.{m["metodo"]}', "líneas del método", m["lineas"],
              f'> {U["lineas_metodo"]["aceptable"]}', "CK")
    if m["complejidad_ciclomatica"] > U["complejidad_ciclomatica"]["aceptable"]:
        smell("Alta complejidad", f'{m["clase"]}.{m["metodo"]}', "complejidad ciclomática",
              m["complejidad_ciclomatica"], f'> {U["complejidad_ciclomatica"]["aceptable"]}', "PMD")
    if m["complejidad_cognitiva"] > U["complejidad_cognitiva"]["aceptable"]:
        smell("Alta complejidad", f'{m["clase"]}.{m["metodo"]}', "complejidad cognitiva",
              m["complejidad_cognitiva"], f'> {U["complejidad_cognitiva"]["aceptable"]}', "PMD")
for c in clases:
    if c["cbo"] != "" and int(c["cbo"]) > U["cbo"]["aceptable"]:
        smell("Alto acoplamiento", c["clase"], "CBO", int(c["cbo"]), f'> {U["cbo"]["aceptable"]}', "CK")
    if c["wmc"] != "" and int(c["wmc"]) > U["wmc"]["aceptable"]:
        smell("Clase grande", c["clase"], "WMC", int(c["wmc"]), f'> {U["wmc"]["aceptable"]}', "CK")
    if (c["tipo"] == "class" and c["lcom"] != "" and int(c["lcom"]) > U["lcom"]["aceptable"]):
        smell("Baja cohesión", c["clase"], "LCOM (pares de métodos sin atributos en común)", int(c["lcom"]),
              f'> {U["lcom"]["aceptable"]}', "CK")
for d in duplicados:
    ubic = " y ".join(f"{c}:{a}-{b}" for c, a, b in d["ubicaciones"])
    smell("Código duplicado", ubic, "tokens repetidos", d["tokens"], f'>= {U["duplicacion_tokens"]}', "CPD")
smells.sort(key=lambda s: (s["tipo"], s["ubicacion"]))
for i, s in enumerate(smells, 1):
    s["id"] = f"CS-{i:02d}"
escribir("smells.csv", smells, ["id", "tipo", "ubicacion", "metrica", "valor", "umbral", "herramienta"])

# ---------------- Resumen ----------------
cc = [m["complejidad_ciclomatica"] for m in metodos]
clases_ck = [c for c in clases if c["cbo"] != ""]
resumen = [
    ("clases_java", len(loc_por_clase), "clases", "archivos .java de src/main/java"),
    ("lineas_codigo", loc_total, "LOC", "sin líneas en blanco ni comentarios"),
    ("lineas_codigo_pruebas", loc_pruebas, "LOC", "src/test/java"),
    ("metodos_medidos", len(cc), "métodos", "PMD"),
    ("complejidad_ciclomatica_promedio", round(sum(cc) / len(cc), 2) if cc else 0, "por método", "PMD"),
    ("complejidad_ciclomatica_maxima", max(cc) if cc else 0, "por método", "PMD"),
    ("metodos_complejidad_mayor_10", sum(1 for x in cc if x > 10), "métodos", "PMD"),
    ("metodos_mas_de_20_lineas", sum(1 for m in metodos if m["lineas"] != "" and m["lineas"] > 20), "métodos", "CK"),
    ("cbo_maximo", max((int(c["cbo"]) for c in clases_ck), default=0), "por clase", "CK"),
    ("clases_cbo_mayor_20", sum(1 for c in clases_ck if int(c["cbo"]) > 20), "clases", "CK"),
    ("wmc_maximo", max((int(c["wmc"]) for c in clases_ck), default=0), "por clase", "CK"),
    ("bloques_duplicados", len(duplicados), "bloques", "CPD, 50 tokens o más"),
    ("lineas_duplicadas", lineas_dup, "LOC", "CPD"),
    ("densidad_duplicacion", round(100 * lineas_dup / loc_total, 2), "%", "CPD"),
    ("avisos_checkstyle", len(checkstyle), "avisos", "Checkstyle"),
    ("avisos_checkstyle_numero_magico", sum(1 for c in checkstyle if c["regla"] == "MagicNumber"), "avisos", "Checkstyle"),
    ("avisos_spotbugs", len(spotbugs), "avisos", "SpotBugs"),
    ("avisos_spotbugs_prioridad_alta", sum(1 for b in spotbugs if b["prioridad"] == 1), "avisos", "SpotBugs"),
    ("code_smells", len(smells), "smells", "umbrales de niveles.json"),
    ("pruebas_unitarias", sum(p["pruebas"] for p in pruebas if p["tipo"] == "unitaria"), "pruebas", "Surefire"),
    ("pruebas_integracion", sum(p["pruebas"] for p in pruebas if p["tipo"] == "integracion"), "pruebas", "Failsafe"),
    ("pruebas_fallidas", sum(p["fallos"] + p["errores"] for p in pruebas), "pruebas", "Surefire y Failsafe"),
    ("cobertura_lineas", pct(tot["LINE_COVERED"], tot["LINE_COVERED"] + tot["LINE_MISSED"]), "%", "JaCoCo"),
    ("cobertura_ramas", pct(tot["BRANCH_COVERED"], tot["BRANCH_COVERED"] + tot["BRANCH_MISSED"]), "%", "JaCoCo"),
]
escribir("resumen.csv", [{"metrica": a, "valor": b, "unidad": c, "fuente": d} for a, b, c, d in resumen],
         ["metrica", "valor", "unidad", "fuente"])
escribir("checkstyle.csv", sorted(checkstyle, key=lambda x: (x["clase"], x["linea"])), ["clase", "linea", "regla", "mensaje"])
escribir("spotbugs.csv", sorted(spotbugs, key=lambda x: (x["clase"], x["tipo"], x["metodo"])),
         ["clase", "tipo", "prioridad", "categoria", "metodo"])
for a, b, c, d in resumen:
    print(f"   {a:36} {b} {c}")
