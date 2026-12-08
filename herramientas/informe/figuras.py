"""Genera las figuras del informe a partir de los CSV del caso guía (rama semana-16).

Uso (desde la raíz del repositorio):
    python3 herramientas/informe/figuras.py

Escribe PNG de 300 ppp en herramientas/informe/figuras/. Los datos se leen con `git show semana-16:<ruta>`,
así las figuras no se desincronizan del caso aunque se ejecute desde main.
Paleta: azul y naranja (par divergente validado) y gris neutro para lo «antes»; texto siempre en gris oscuro.
"""
import csv
import io
import subprocess
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
RAMA = "semana-16"
SALIDA = AQUI / "figuras"

AZUL, AZUL_CLARO, NARANJA, NARANJA_OSCURO = "#257de0", "#9dc8f7", "#f47230", "#c2410c"
GRIS, TEXTO, TEXTO_2, REJILLA = "#b8b8b8", "#191919", "#666666", "#e5e5e5"

plt.rcParams.update({
    "font.family": "serif", "font.serif": ["Times New Roman", "Times", "DejaVu Serif"],
    "font.size": 11, "axes.edgecolor": TEXTO_2, "axes.labelcolor": TEXTO, "xtick.color": TEXTO_2,
    "ytick.color": TEXTO_2, "text.color": TEXTO, "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": REJILLA, "grid.linewidth": 0.8, "axes.axisbelow": True,
    "savefig.dpi": 300, "savefig.bbox": "tight", "legend.frameon": False,
})


def leer(ruta):
    return subprocess.run(["git", "-C", str(RAIZ), "show", f"{RAMA}:{ruta}"],
                          capture_output=True, text=True, check=True).stdout.lstrip("﻿")


def filas(ruta):
    return list(csv.DictReader(io.StringIO(leer(ruta))))


def guardar(fig, nombre):
    SALIDA.mkdir(exist_ok=True)
    fig.savefig(SALIDA / f"{nombre}.png", facecolor="white")
    plt.close(fig)
    print("figura:", (SALIDA / f"{nombre}.png").relative_to(RAIZ))


def valoracion():
    """Radar: puntaje 0-10 de las cuatro características antes y después de la refactorización."""
    def puntajes(carpeta):
        return {r["caracteristica"]: float(r["puntaje"]) for r in filas(f"proyecto/06-valoracion/{carpeta}/valoracion-caracteristicas.csv")
                if r["subcaracteristica"] == "(característica)"}
    antes, despues = puntajes("antes"), puntajes("despues")
    nombres = list(despues)
    ang = np.linspace(0, 2 * np.pi, len(nombres), endpoint=False).tolist()
    fig, ax = plt.subplots(figsize=(6.2, 5.2), subplot_kw={"polar": True})
    for datos, color, etiqueta, estilo in [(antes, GRIS, "Antes (semana 7)", "--"), (despues, AZUL, "Después (semana 8)", "-")]:
        v = [datos[n] for n in nombres]
        ax.plot(ang + ang[:1], v + v[:1], color=color, linewidth=2, linestyle=estilo, label=etiqueta)
        ax.scatter(ang, v, color=color, s=36, zorder=3, edgecolor="white", linewidth=1.5)
    ax.fill(ang + ang[:1], [despues[n] for n in nombres] + [despues[nombres[0]]], color=AZUL, alpha=0.08)
    ax.plot(np.linspace(0, 2 * np.pi, 200), [7] * 200, color=NARANJA, linewidth=1, linestyle=":")
    ax.set_theta_offset(np.pi / 4)
    ax.set_xticks(ang)
    ax.set_xticklabels([f"{n}\n{despues[n]:.2f}" for n in nombres])
    ax.tick_params(axis="x", pad=14)
    ax.set_rlabel_position(45)
    ax.set_ylim(0, 10)
    ax.set_yticks([2, 4, 6, 8, 10])
    ax.set_yticklabels(["2", "4", "6", "8", "10"], color=TEXTO_2, fontsize=9)
    ax.legend(loc="upper right", bbox_to_anchor=(1.32, 1.12))
    ax.text(np.pi * 0.75, 7.4, "7 = satisfactorio", color=NARANJA_OSCURO, fontsize=9, ha="center")
    guardar(fig, "valoracion-caracteristicas")


def antes_despues():
    """Small multiples: cada métrica en su propia escala (nunca dos ejes en un gráfico)."""
    def resumen(carpeta):
        return {r["metrica"]: float(r["valor"]) for r in filas(f"proyecto/05-codigo/{carpeta}/resumen.csv")}
    a, d = resumen("medicion-antes"), resumen("medicion-despues")
    metricas = [("code_smells", "Code smells", ""), ("clases_cbo_mayor_20", "Clases con CBO > 20", ""),
                ("wmc_maximo", "WMC máximo por clase", ""), ("densidad_duplicacion", "Duplicación", " %"),
                ("cobertura_lineas", "Cobertura de líneas", " %"), ("cobertura_ramas", "Cobertura de ramas", " %")]
    fig, ejes = plt.subplots(2, 3, figsize=(7.5, 4.6))
    for ax, (k, titulo, u) in zip(ejes.flat, metricas):
        vals = [a[k], d[k]]
        barras = ax.bar([0, 1], vals, color=[GRIS, AZUL], width=0.55, edgecolor="white", linewidth=2)
        for b, v in zip(barras, vals):
            ax.annotate(f"{v:g}{u}", (b.get_x() + b.get_width() / 2, v), xytext=(0, 3), textcoords="offset points",
                        ha="center", fontsize=10)
        ax.set_xticks([0, 1], ["Antes", "Después"])
        ax.set_title(titulo, fontsize=11)
        ax.set_ylim(0, max(vals) * 1.25 if max(vals) else 1)
        ax.grid(axis="x", visible=False)
        ax.tick_params(axis="y", labelsize=9)
    fig.tight_layout()
    guardar(fig, "antes-despues")


def madurez():
    """Barras apiladas al 100 %: caracterización de las prácticas específicas por área (escala ordinal FI → NI)."""
    datos = [r for f in ("resumen-gestion-cmmi.csv", "resumen-ingenieria-cmmi.csv")
             for r in filas(f"proyecto/09-auditoria/{f}") if r["area"] != "Total"]
    escala = [("FI", AZUL), ("LI", AZUL_CLARO), ("PI", "#fbbf9a"), ("NI", NARANJA_OSCURO)]
    fig, ax = plt.subplots(figsize=(7.5, 4.8))
    y = np.arange(len(datos))[::-1]
    izq = np.zeros(len(datos))
    for k, color in escala:
        v = np.array([int(r[k]) / sum(int(r[e]) for e, _ in escala) * 100 for r in datos])
        ax.barh(y, v, left=izq, color=color, edgecolor="white", linewidth=2, height=0.62, label=k)
        izq += v
    for yi, r in zip(y, datos):
        ax.text(101.5, yi, f"{r['pct_FI_LI']} % FI+LI · {r['estado']}", va="center", fontsize=9, color=TEXTO_2)
    ax.axvline(70, color=TEXTO, linewidth=1, linestyle=":")
    ax.text(70.8, len(datos) - 0.45, "meta 70 %", ha="left", fontsize=9)
    ax.set_yticks(y, [r["area"] for r in datos])
    ax.set_xlim(0, 100)
    ax.set_xlabel("Prácticas específicas (%)")
    ax.grid(axis="y", visible=False)
    ax.axhline(y[5] - 0.5, color=TEXTO_2, linewidth=0.8)
    ax.legend(ncol=4, loc="upper left", bbox_to_anchor=(0, 1.1))
    guardar(fig, "madurez-areas")


def cumplimiento():
    """Barras horizontales: cumplimiento de cada checklist con su meta marcada."""
    m = {r["id"]: r for r in filas("proyecto/11-hallazgos/estado-matriz.csv")}
    pct = lambda s: float(s.split("%")[0].strip())  # noqa: E731
    prod = filas("proyecto/10-producto/checklist-producto.csv")
    datos = [("Procesos 12207 (MC-01)", pct(m["MC-01"]["resultado"]), 70),
             ("Gestión 29110 PM (MC-03)", pct(m["MC-03"]["resultado"]), 80),
             ("Implementación 29110 SI (MC-04)", pct(m["MC-04"]["resultado"]), 80),
             ("Gestión CMMI nivel 2 (MC-13)", pct(m["MC-13"]["resultado"]), 70),
             ("Ingeniería CMMI (MC-15)", pct(m["MC-15"]["resultado"]), 70),
             ("Producto 25010 (checklist S14)", 100 * sum(r["cumple"] == "Sí" for r in prod) / len(prod), None)]
    fig, ax = plt.subplots(figsize=(7.5, 3.9))
    y = np.arange(len(datos))[::-1]
    for yi, (nombre, v, meta) in zip(y, datos):
        color = AZUL if meta is None or v >= meta else NARANJA
        ax.barh(yi, v, color=color, height=0.6, edgecolor="white", linewidth=2)
        txt = f"{v:.0f} %" + ("" if meta is None else (" · cumple" if v >= meta else " · no cumple") + f" (meta {meta} %)")
        ax.text(max(v, meta or 0) + 1.5, yi, txt, va="center", fontsize=10)
        if meta:
            ax.plot([meta, meta], [yi - 0.38, yi + 0.38], color=TEXTO, linewidth=2)
    ax.set_yticks(y, [d[0] for d in datos])
    ax.set_xlim(0, 125)
    ax.set_xticks([0, 20, 40, 60, 80, 100])
    ax.set_xlabel("Cumplimiento (%) · la raya negra marca la meta de la matriz de calidad")
    ax.grid(axis="y", visible=False)
    guardar(fig, "cumplimiento-checklists")


def riesgo():
    """Matriz probabilidad × impacto con los hallazgos (el nivel se escribe, no solo se colorea)."""
    h = filas("proyecto/11-hallazgos/hallazgos.csv")
    fig, ax = plt.subplots(figsize=(6.2, 5.0))
    for p in range(1, 6):
        for i in range(1, 6):
            e = p * i
            tono = "#fde2d3" if e >= 15 else "#fdeee5" if e >= 10 else "#f5f5f5" if e >= 5 else "white"
            ax.add_patch(plt.Rectangle((p - 0.5, i - 0.5), 1, 1, facecolor=tono, edgecolor="white", linewidth=2))
    celdas = {}
    for r in h:
        celdas.setdefault((int(r["probabilidad"]), int(r["impacto_nivel"])), []).append(r["id"])
    for (p, i), ids in celdas.items():
        ax.scatter([p], [i], s=260, color=NARANJA if p * i >= 10 else AZUL, edgecolor="white", linewidth=2, zorder=3)
        ax.text(p, i - 0.36, ", ".join(ids), ha="center", va="top", fontsize=9)
    ax.set_xlim(0.5, 5.5)
    ax.set_ylim(0.5, 5.5)
    ax.set_xticks(range(1, 6))
    ax.set_yticks(range(1, 6))
    ax.set_xlabel("Probabilidad (1–5)")
    ax.set_ylabel("Impacto (1–5)")
    ax.grid(False)
    ax.text(5.45, 5.45, "crítico ≥ 15", ha="right", va="top", fontsize=9, color=NARANJA_OSCURO)
    ax.text(0.55, 0.55, "bajo ≤ 4", ha="left", va="bottom", fontsize=9, color=TEXTO_2)
    guardar(fig, "matriz-riesgo")


def concurrencia():
    """Ventas registradas frente al stock disponible en cada ronda de la prueba de concurrencia."""
    r = filas("proyecto/10-producto/concurrencia-in01d1.csv")
    x = np.arange(len(r))
    fig, ax = plt.subplots(figsize=(6.5, 3.6))
    ax.bar(x - 0.18, [int(f["stock_inicial"]) for f in r], width=0.34, color=GRIS, edgecolor="white", linewidth=2,
           label="Stock disponible")
    ax.bar(x + 0.18, [int(f["exitosas"]) for f in r], width=0.34, color=NARANJA, edgecolor="white", linewidth=2,
           label="Ventas registradas")
    ax.set_xticks(x, [f"Ronda {f['ronda']}" for f in r])
    ax.set_ylabel("Unidades")
    ax.set_ylim(0, 10)
    ax.grid(axis="x", visible=False)
    ax.legend(ncol=2, loc="upper left")
    guardar(fig, "concurrencia")


if __name__ == "__main__":
    valoracion()
    antes_despues()
    madurez()
    cumplimiento()
    riesgo()
    concurrencia()
