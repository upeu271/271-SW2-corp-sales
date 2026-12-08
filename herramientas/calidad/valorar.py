#!/usr/bin/env python3
"""Valora la calidad del producto (ISO/IEC 25010:2023) con los criterios de la semana 8.

Uso: python3 herramientas/calidad/valorar.py <medicion> <evidencias.csv> <prioridad.csv> <salida>

<medicion>      carpeta de medir.sh (resumen.csv, clases.csv, metodos.csv)
<evidencias>    evidencias que no salen de una herramienta (conteos con su fuente)
<prioridad>     prioridad-caracteristicas.csv de priorizar.py (pesos)
<salida>        carpeta donde se escriben valoracion-metricas.csv y valoracion-caracteristicas.csv

Funciones de valoración (0 a 10), umbrales de herramientas/medicion/niveles.json:
  proporcion: 10 * cumplen / total
  menos:      10 si v <= B; 10 - 4 (v - B) / (A - B) si v <= A; 6 A / v si v > A
  mas:        10 si v >= B; 6 + 4 (v - A) / (B - A) si v >= A; 6 v / A si v < A
  cero:       10 si v == 0, si no 0
Característica = promedio de subcaracterísticas; subcaracterística = promedio de sus métricas.
Veto: si una métrica «cero» de corrección funcional o confidencialidad falla, la característica queda en 6.9 como máximo.
"""
import csv
import json
import os
import sys
from collections import OrderedDict

RAIZ = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
VETO = {"Corrección funcional", "Confidencialidad"}


def leer(ruta):
    with open(ruta, encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def menos(v, b, a):
    if v <= b:
        return 10.0
    if v <= a:
        return 10 - 4 * (v - b) / (a - b)
    return 6 * a / v


def mas(v, b, a):
    if v >= b:
        return 10.0
    if v >= a:
        return 6 + 4 * (v - a) / (b - a)
    return 6 * v / a


def main(medicion, evidencias_csv, prioridad_csv, salida):
    u = json.load(open(os.path.join(RAIZ, "herramientas/medicion/niveles.json"), encoding="utf-8"))["umbrales"]
    res = {r["metrica"]: float(r["valor"]) for r in leer(os.path.join(medicion, "resumen.csv"))}
    clases = leer(os.path.join(medicion, "clases.csv"))
    metodos = leer(os.path.join(medicion, "metodos.csv"))
    ev = {r["id"]: (float(r["valor"]), r["fuente"]) for r in leer(evidencias_csv)}

    def prop(filas, campo, limite):
        # Solo los elementos que la herramienta pudo medir (p. ej. CK no da líneas de algunos métodos de PMD)
        medidos = [f for f in filas if f[campo] not in ("", None)]
        ok = sum(1 for f in medidos if float(f[campo]) <= limite)
        return ok, len(medidos)

    filas = []

    def agregar(car, sub, nombre, valor, puntaje, tipo, fuente):
        filas.append(OrderedDict(caracteristica=car, subcaracteristica=sub, metrica=nombre, valor=valor,
                                 puntaje=round(puntaje, 2), tipo=tipo, fuente=fuente))

    def proporcion(car, sub, nombre, filas_, campo, limite, fuente):
        ok, n = prop(filas_, campo, limite)
        agregar(car, sub, nombre, f"{ok}/{n}", 10 * ok / n, "proporcion", fuente)

    def cero(car, sub, nombre, clave):
        v, fuente = ev[clave]
        agregar(car, sub, nombre, f"{v:g}", 10.0 if v == 0 else 0.0, "cero", fuente)

    # Adecuación funcional
    cero("Adecuación funcional", "Corrección funcional", "Defectos mayores abiertos", "defectos_mayores_abiertos")
    ok, f1 = ev["requisitos_must_con_prueba_que_pasa"]
    n, _ = ev["requisitos_must"]
    agregar("Adecuación funcional", "Completitud funcional", "Requisitos Must con prueba que pasa",
            f"{ok:g}/{n:g}", 10 * ok / n, "proporcion", f1)
    # Seguridad
    cero("Seguridad", "Confidencialidad", "Secretos versionados", "secretos_versionados")
    agregar("Seguridad", "Integridad", "Avisos SpotBugs de prioridad alta", f"{res['avisos_spotbugs_prioridad_alta']:g}",
            10.0 if res["avisos_spotbugs_prioridad_alta"] == 0 else 0.0, "cero", "spotbugs.csv")
    cero("Seguridad", "Responsabilidad", "Operaciones sensibles sin registro de usuario y motivo",
         "operaciones_sensibles_sin_registro")
    # Fiabilidad
    agregar("Fiabilidad", "Ausencia de fallos", "Pruebas que fallan", f"{res['pruebas_fallidas']:g}",
            10.0 if res["pruebas_fallidas"] == 0 else 0.0, "cero", "pruebas.csv")
    cero("Fiabilidad", "Ausencia de fallos", "Escenarios críticos sin prueba", "escenarios_criticos_sin_prueba")
    v, f2 = ev["pruebas_rollback"]
    agregar("Fiabilidad", "Tolerancia a fallos", "Pruebas de recuperación a mitad de una venta", f"{v:g}",
            10.0 if v > 0 else 0.0, "existe", f2)
    # Mantenibilidad
    cc, cog, lin = u["complejidad_ciclomatica"], u["complejidad_cognitiva"], u["lineas_metodo"]
    proporcion("Mantenibilidad", "Modificabilidad", f"Métodos con CC <= {cc['aceptable']}", metodos,
               "complejidad_ciclomatica", cc["aceptable"], "metodos.csv")
    proporcion("Mantenibilidad", "Modificabilidad", f"Métodos con complejidad cognitiva <= {cog['aceptable']}", metodos,
               "complejidad_cognitiva", cog["aceptable"], "metodos.csv")
    proporcion("Mantenibilidad", "Modificabilidad", f"Métodos con <= {lin['aceptable']} líneas", metodos,
               "lineas", lin["aceptable"], "metodos.csv")
    proporcion("Mantenibilidad", "Modularidad", f"Clases con CBO <= {u['cbo']['aceptable']}", clases,
               "cbo", u["cbo"]["aceptable"], "clases.csv")
    d = u["densidad_duplicacion"]
    agregar("Mantenibilidad", "Reusabilidad", "Densidad de duplicación (%)", f"{res['densidad_duplicacion']:g}",
            menos(res["densidad_duplicacion"], d["bueno"], d["aceptable"]), "menos", "resumen.csv (CPD)")
    cl, cr = u["cobertura_lineas"], u["cobertura_ramas"]
    agregar("Mantenibilidad", "Capacidad de prueba", "Cobertura de líneas (%)", f"{res['cobertura_lineas']:g}",
            mas(res["cobertura_lineas"], cl["bueno"], cl["aceptable"]), "mas", "resumen.csv (JaCoCo)")
    agregar("Mantenibilidad", "Capacidad de prueba", "Cobertura de ramas (%)", f"{res['cobertura_ramas']:g}",
            mas(res["cobertura_ramas"], cr["bueno"], cr["aceptable"]), "mas", "resumen.csv (JaCoCo)")
    proporcion("Mantenibilidad", "Analizabilidad", f"Clases con WMC <= {u['wmc']['aceptable']}", clases,
               "wmc", u["wmc"]["aceptable"], "clases.csv")
    proporcion("Mantenibilidad", "Analizabilidad", f"Clases con LCOM <= {u['lcom']['aceptable']}", clases,
               "lcom", u["lcom"]["aceptable"], "clases.csv")

    os.makedirs(salida, exist_ok=True)
    with open(os.path.join(salida, "valoracion-metricas.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(filas[0].keys()))
        w.writeheader()
        w.writerows(filas)

    # Agregación
    subs = OrderedDict()
    for fl in filas:
        subs.setdefault((fl["caracteristica"], fl["subcaracteristica"]), []).append(fl)
    cars = OrderedDict()
    for (car, sub), fs in subs.items():
        cars.setdefault(car, []).append((sub, sum(x["puntaje"] for x in fs) / len(fs), fs))
    pesos = {r["caracteristica"]: float(r["peso_pct"]) for r in leer(prioridad_csv)}
    total_peso = sum(pesos[c] for c in cars)

    def nivel(p):
        return ("Excelente" if p >= 9 else "Satisfactorio" if p >= 7 else
                "Mínimamente aceptable" if p >= 5 else "Inaceptable")

    global_ = 0.0
    with open(os.path.join(salida, "valoracion-caracteristicas.csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["caracteristica", "subcaracteristica", "puntaje", "nivel", "peso_pct", "aporte", "veto"])
        for car, ss in cars.items():
            for sub, p, _ in ss:
                w.writerow([car, sub, f"{p:.2f}", nivel(p), "", "", ""])
            p = sum(x[1] for x in ss) / len(ss)
            veto = any(x["tipo"] == "cero" and x["puntaje"] == 0 and sub in VETO for sub, _, fs in ss for x in fs)
            if veto:
                p = min(p, 6.9)
            peso = 100 * pesos[car] / total_peso
            global_ += p * peso / 100
            w.writerow([car, "(característica)", f"{p:.2f}", nivel(p), f"{peso:.1f}", f"{p * peso / 100:.2f}",
                        "sí" if veto else "no"])
            print(f"{car:24s} {p:5.2f} {nivel(p):22s} peso {peso:4.1f} %{'  (veto)' if veto else ''}")
        w.writerow(["Calidad global", "(ponderada)", f"{global_:.2f}", nivel(global_), "100.0", f"{global_:.2f}", ""])
    print(f"{'Calidad global':24s} {global_:5.2f} {nivel(global_)}")


if __name__ == "__main__":
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    main(*sys.argv[1:])
