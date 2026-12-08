#!/usr/bin/env python3
"""Resume un checklist de auditoría caracterizado con la escala de SCAMPI (FI, LI, PI, NI, NY).

Uso: python3 herramientas/calidad/caracterizar.py <checklist.csv> [salida.csv]

El CSV necesita las columnas area y caracterizacion. Por área se cuenta cada caracterización y se resume
con la regla del plan de auditoría (§5): todas FI → satisfecha; solo FI y LI → satisfecha con debilidades;
alguna PI o NI → no satisfecha. El porcentaje FI+LI es el que piden las filas MC-13 y MC-15 de la matriz.
"""
import csv
import sys
from collections import Counter, OrderedDict

ESCALA = ["FI", "LI", "PI", "NI", "NY"]


def estado(c):
    if c["PI"] or c["NI"]:
        return "no satisfecha"
    if c["LI"]:
        return "satisfecha con debilidades"
    if c["FI"]:
        return "satisfecha"
    return "aún no"


def main(entrada, salida=None):
    with open(entrada, encoding="utf-8-sig") as f:
        filas = list(csv.DictReader(f))
    areas = OrderedDict()
    for fl in filas:
        c = fl["caracterizacion"].strip()
        if c not in ESCALA:
            sys.exit(f"Caracterización inválida '{c}' en {fl}")
        areas.setdefault(fl["area"], Counter())[c] += 1
    total = Counter()
    resumen = []
    for a, c in areas.items():
        total.update(c)
        n = sum(c.values()) - c["NY"]
        pct = 100 * (c["FI"] + c["LI"]) / n if n else 0
        resumen.append([a] + [c[e] for e in ESCALA] + [f"{pct:.0f}", estado(c)])
    n = sum(total.values()) - total["NY"]
    pct_total = 100 * (total["FI"] + total["LI"]) / n if n else 0
    resumen.append(["Total"] + [total[e] for e in ESCALA] + [f"{pct_total:.0f}", ""])
    cab = ["area"] + ESCALA + ["pct_FI_LI", "estado"]
    print(" ".join(f"{h:>10s}" for h in cab))
    for r in resumen:
        print(" ".join(f"{str(x):>10s}" for x in r))
    if salida:
        with open(salida, "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f)
            w.writerow(cab)
            w.writerows(resumen)


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    main(*sys.argv[1:])
