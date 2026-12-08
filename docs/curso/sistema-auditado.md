# Sistema auditado y mediciones reproducibles

El caso guía audita un sistema **real**: el Sistema de Ventas de Lenguaje de Programación II, copiado a
[`sistema-auditado/`](https://github.com/upeu271/271-SW2-corp-sales/tree/main/sistema-auditado) desde la rama `semana-16` de LP2
(commit `c74c651`). El detalle de qué se copió y qué se cambió está en
[`sistema-auditado/ORIGEN.md`](https://github.com/upeu271/271-SW2-corp-sales/blob/main/sistema-auditado/ORIGEN.md).

## Regla de oro: ninguna cifra a mano

Toda cifra del caso guía (complejidad, acoplamiento, cobertura, defectos, lead time…) sale de un **script** que cualquiera puede volver a
ejecutar, y el reporte que la produjo queda guardado en `proyecto/`. Si una guía cita un número, debe coincidir con el CSV de la rama de esa semana.

| Script | Qué mide | Herramientas | Semana |
|---|---|---|:---:|
| [`herramientas/medicion/historial.py`](https://github.com/upeu271/271-SW2-corp-sales/blob/main/herramientas/medicion/historial.py) | Métricas de **proceso** desde el historial de git de LP2: commits por tipo, correcciones, cycle time, lead time, densidad de defectos | git | 2 |
| [`herramientas/medicion/medir.sh`](https://github.com/upeu271/271-SW2-corp-sales/blob/main/herramientas/medicion/medir.sh) | Métricas de **código** del backend: tamaño, complejidad, duplicación, acoplamiento, cohesión, defectos probables, cobertura | PMD 7 + CPD, Checkstyle, SpotBugs, CK, JaCoCo | 7, 8, 9, 14 |

Los umbrales («niveles») de las métricas de código están en
[`herramientas/medicion/niveles.json`](https://github.com/upeu271/271-SW2-corp-sales/blob/main/herramientas/medicion/niveles.json),
cada uno con su origen. Las reglas para clasificar los commits están en
[`clasificacion-commits.json`](https://github.com/upeu271/271-SW2-corp-sales/blob/main/herramientas/medicion/clasificacion-commits.json).

## Cómo reproducir las mediciones

```bash
# Desde la raíz del repositorio
herramientas/medicion/preparar-claves.sh                         # genera las claves de desarrollo (no se versionan)
python3 herramientas/medicion/historial.py /tmp/proceso           # clona LP2 (público) y calcula las métricas de proceso
herramientas/medicion/medir.sh /tmp/codigo                        # solo pruebas unitarias (sin base de datos)
herramientas/medicion/medir.sh /tmp/codigo --integracion          # + pruebas de integración con un Oracle desechable (Docker)
```

**Requisitos:** JDK 21 (lo busca solo en macOS; en otro sistema define `JAVA21`), un JDK 25 o superior para CK (`JAVA_CK`),
Python 3, Docker para `--integracion` e internet la primera vez (Maven descarga las herramientas con versiones fijas).

| Archivo de salida | Contenido |
|---|---|
| `resumen.csv` | Una fila por métrica del sistema: es lo que se cita en el caso guía |
| `clases.csv` · `metodos.csv` | Métricas por clase (CK, JaCoCo) y por método (PMD, CK) |
| `smells.csv` | Code smells detectados con los umbrales de `niveles.json` |
| `pruebas.csv` · `pruebas.log` | Resultado de cada clase de prueba |
| `pmd.xml` · `cpd.xml` · `checkstyle.xml` · `spotbugs.xml` · `jacoco.csv` · `ck-*.csv` | Reportes crudos de cada herramienta |

> [!NOTE]
> Los reportes crudos llevan la fecha de ejecución; los CSV del resumen no. Por eso, al medir dos veces el mismo código,
> `resumen.csv`, `clases.csv`, `metodos.csv` y `smells.csv` salen **idénticos**: así se comprueba que una cifra es reproducible.

## Alcance y limitaciones

- Las métricas de código se toman sobre `sales-backend` (Java). El frontend Angular solo entra en el tamaño del producto.
- SonarQube no se usa (requiere un servidor); las cinco herramientas cubren lo que pide el sílabo: duplicación, complejidad, acoplamiento y cohesión.
- CK reporta TCC = 0 en todas las clases: la cohesión se mide con LCOM (Chidamber y Kemerer) y LCOM\* (Henderson-Sellers).
