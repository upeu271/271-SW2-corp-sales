#!/usr/bin/env python3
"""Prioriza características de calidad por comparación por pares.

Uso: python3 herramientas/calidad/priorizar.py <pares.csv> <salida.csv>

pares.csv: columnas a,b,ganador,razon. ganador es a, b o "empate".
Cada comparación reparte 1 punto: 1 al ganador o 0.5 a cada uno si empatan.
peso = puntos / número de comparaciones; se ordena de mayor a menor peso.
"""
import csv
import sys
from itertools import combinations


def main(pares_csv, salida_csv):
    with open(pares_csv, encoding="utf-8-sig") as f:
        pares = list(csv.DictReader(f))
    nombres = []
    for p in pares:
        for n in (p["a"], p["b"]):
            if n not in nombres:
                nombres.append(n)
    esperadas = {frozenset(c) for c in combinations(nombres, 2)}
    vistas = [frozenset((p["a"], p["b"])) for p in pares]
    if len(vistas) != len(set(vistas)) or set(vistas) != esperadas:
        sys.exit(f"Faltan o se repiten comparaciones: hay {len(vistas)}, se esperan {len(esperadas)}")
    puntos = {n: 0.0 for n in nombres}
    for p in pares:
        g = p["ganador"].strip()
        if g == "empate":
            puntos[p["a"]] += 0.5
            puntos[p["b"]] += 0.5
        elif g in (p["a"], p["b"]):
            puntos[g] += 1
        else:
            sys.exit(f"Ganador inválido en {p['a']} vs {p['b']}: {g}")
    total = len(pares)
    orden = sorted(nombres, key=lambda n: (-puntos[n], nombres.index(n)))
    acumulado = 0.0
    with open(salida_csv, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["posicion", "caracteristica", "puntos", "peso_pct", "acumulado_pct"])
        for i, n in enumerate(orden, 1):
            peso = 100 * puntos[n] / total
            acumulado += peso
            w.writerow([i, n, f"{puntos[n]:g}", f"{peso:.1f}", f"{acumulado:.1f}"])
            print(f"{i}. {n:28s} {puntos[n]:4g} pts  {peso:5.1f} %  acum {acumulado:5.1f} %")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
