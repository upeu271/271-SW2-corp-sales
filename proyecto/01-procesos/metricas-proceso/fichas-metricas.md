# Fichas de métricas de proceso

| Campo | Valor |
|---|---|
| Proceso evaluado | Construcción del Sistema de Ventas (NTP-ISO/IEC 12207:2016 → ISO/IEC 12207:2008, 7.1 Implementación del software) |
| Procesos de la norma que se apoyan en estas métricas | 6.3.7 Medición · 6.3.2 Evaluación y control del proyecto · 7.2.8 Resolución de problemas del software |
| Fuente de datos | Historial de git de [`upeu271/271-LP2-corp-sales`](https://github.com/upeu271/271-LP2-corp-sales), ramas `semana-01` a `semana-16` |
| Script | [`herramientas/medicion/historial.py`](../../../herramientas/medicion/historial.py) con las reglas de [`clasificacion-commits.json`](../../../herramientas/medicion/clasificacion-commits.json) |
| Elaborado por | Gabriel (métricas), revisado por Helena (procesos) |
| Fecha | 24/03/2027 (semana 2) · Versión 1.0 |

> Una métrica sin ficha es solo un número. La ficha dice **para qué** se mide, **cómo** se calcula exactamente y **qué valor** es bueno.
> Si dos personas calculan la misma métrica con la misma ficha, deben obtener el mismo valor.

## MP-01 · Correcciones (defectos corregidos)

| Campo | Definición |
|---|---|
| Propósito | Saber cuántos defectos se escaparon a una entrega y tuvieron que corregirse después |
| Pregunta que responde | ¿Cuántas veces el equipo tuvo que volver sobre algo que ya había entregado? |
| Fórmula | Número de commits cuyo mensaje empieza con un verbo de corrección (`Corrige`, `Uniformiza los errores`, `Responde 400 claro`, `Traduce a 409`, `Muestra "Página no encontrada"`) |
| Unidad | commits de corrección |
| Fuente de datos | `git log --no-merges` de cada rama `semana-NN` de LP2 |
| Frecuencia | Por semana y acumulado del proyecto |
| Umbrales | 🟢 ≤ 1 por entrega · 🟡 2 · 🔴 ≥ 3 en la misma entrega (decisión del equipo auditor) |
| Limitación | Depende de cómo se redactó el mensaje: un commit de corrección con otro verbo no se cuenta (por eso las reglas son públicas y discutibles) |

## MP-02 · Densidad de defectos

| Campo | Definición |
|---|---|
| Propósito | Comparar la cantidad de defectos con el tamaño del producto |
| Pregunta que responde | ¿Muchos defectos para un sistema pequeño, o pocos para uno grande? |
| Fórmula | `MP-01 / KLOC`, con KLOC = miles de líneas no vacías de `sales-backend/src/main/java/**/*.java` + `sales-frontend/src/app/**/*.{ts,html}` sin `*.spec.ts`, en `semana-16` |
| Unidad | correcciones por KLOC |
| Fuente de datos | MP-01 y `git ls-tree` + `git show` de `semana-16` |
| Frecuencia | Al cierre de cada unidad |
| Umbrales | 🟢 < 1 · 🟡 1–3 · 🔴 > 3 correcciones/KLOC (decisión del equipo auditor; no hay un umbral universal) |
| Limitación | Solo cuenta defectos **corregidos en el historial**; los defectos que nadie detectó no aparecen (una densidad baja puede significar pocas pruebas) |

## MP-03 · Cycle time (tiempo de ciclo)

| Campo | Definición |
|---|---|
| Propósito | Medir cuánto tiempo de **trabajo activo** toma producir el incremento de una semana |
| Pregunta que responde | Desde que el equipo empieza a trabajar en una entrega, ¿cuánto tarda en terminarla? |
| Fórmula | `fecha del último commit de la semana − fecha del primer commit de la semana` (fecha del *committer*) |
| Unidad | minutos |
| Fuente de datos | `git log --format=%cI` del rango `semana-(N−1)..semana-N` |
| Frecuencia | Por semana |
| Umbrales | Coherente con el plan: una entrega semanal debería mostrar trabajo distribuido en **días**, no en minutos (🔴 si es 0 con varios commits: indica commits hechos en lote) |
| Limitación | Mide el tiempo entre commits, no el tiempo real de trabajo; si se hace un solo commit al final, el cycle time es 0 |

## MP-04 · Lead time (tiempo de entrega)

| Campo | Definición |
|---|---|
| Propósito | Medir cada cuánto el equipo entrega valor |
| Pregunta que responde | Desde la entrega anterior, ¿cuánto tarda en llegar la siguiente? |
| Fórmula | `fecha de la punta de semana-N − fecha de la punta de semana-(N−1)` |
| Unidad | minutos (se compara con el plan de LP2: 7 días = 10 080 minutos por entrega) |
| Fuente de datos | `git log -1 --format=%cI semana-NN` |
| Frecuencia | Por semana |
| Umbrales | 🟢 dentro de ±20 % del plan (8 064 a 12 096 min) · 🔴 fuera de ese rango |
| Limitación | En un proyecto real el lead time se mide desde que **se pide** el cambio (una historia o un ticket); LP2 no tiene gestor de incidencias, así que se usa la entrega anterior como inicio |

## Cómo se reproducen

```bash
python3 herramientas/medicion/historial.py proyecto/01-procesos/metricas-proceso/datos
```

Los resultados quedan en [`datos/`](datos/): `historial-commits.csv` (un commit por fila), `metricas-proceso.csv` (una semana por fila)
y `resumen-proceso.csv` (las cifras del proyecto). El análisis está en [`reporte-metricas-proceso.md`](reporte-metricas-proceso.md).
