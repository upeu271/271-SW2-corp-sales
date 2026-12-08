# Plantilla · Ficha de métrica de proceso

**Para qué sirve y cuándo se llena (semana 2).** La ficha convierte un número en una métrica: dice para qué se mide, cómo se calcula
exactamente, de dónde salen los datos, qué valor es bueno y cuándo el número engaña. Su prueba: dos personas que la apliquen a los mismos
datos obtienen el mismo valor. En la **ruta de auditoría** describe cómo mediste el proceso que ya ocurrió (por ejemplo, el historial de git);
en la **ruta de desarrollo** describe cómo vas a medir tu propio proceso desde ahora. Se llena en la semana 2 y se revisa cada vez que una
medición muestre que la ficha no sirve (como la OBS-01 del caso guía).

## Instrucciones

1. Copia la plantilla a `proyecto/01-procesos/metricas-proceso/fichas-metricas.md` y llena el encabezado una sola vez.
2. Repite la sección `MP-NN` por cada métrica. Mínimo: una de defectos, una de densidad, una de *cycle time* y una de *lead time*.
3. Escribe la **fórmula** con nombres de columnas, comandos o campos exactos: si alguien tiene que adivinar, la fórmula está incompleta.
4. Justifica el **umbral** (plan, meta del Charter o línea base medida). «Decisión del equipo» es válido si lo dices.
5. No dejes vacía la **limitación**: es lo que protege a quien lee el número.
6. Si los datos salen de un script, escribe el comando exacto en «Cómo se reproducen».

## Plantilla

```markdown
# Fichas de métricas de proceso

| Campo | Valor |
|---|---|
| Proceso evaluado | <proceso de la NTP-ISO/IEC 12207:2016 → ISO/IEC 12207:2008, por ejemplo 7.1 Implementación del software> |
| Procesos de la norma que se apoyan en estas métricas | 6.3.7 Medición · <otros> |
| Fuente de datos | <repositorio, rama, gestor de incidencias, hoja de cálculo> |
| Script o procedimiento | <ruta del script o pasos manuales> |
| Elaborado por | <nombre (rol)>, revisado por <nombre (rol)> |
| Fecha | <dd/mm/aaaa> (semana 2) · Versión <1.0> |

## MP-<NN> · <Nombre de la métrica>

| Campo | Definición |
|---|---|
| Propósito | <para qué la queremos> |
| Pregunta que responde | <qué decisión ayuda a tomar, en forma de pregunta> |
| Fórmula | <cálculo exacto, con campos o comandos> |
| Unidad | <minutos, commits, defectos/KLOC, %> |
| Fuente de datos | <de dónde sale cada término de la fórmula> |
| Frecuencia | <por semana, por entrega, por unidad> |
| Umbrales | 🟢 <valor> · 🟡 <valor> · 🔴 <valor> (<base del umbral: plan, meta o línea base>) |
| Limitación | <cuándo el número engaña o qué no cuenta> |

## Cómo se reproducen

<comando o procedimiento, y dónde quedan los datos>
```

## Ejemplo lleno: caso guía

Resumen fiel de las [fichas de métricas del Equipo Faro](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-02/proyecto/01-procesos/metricas-proceso/fichas-metricas.md)
(rama `semana-02`), elaboradas por Gabriel y revisadas por Helena. Miden la construcción del Sistema de Ventas (7.1 Implementación del software)
con el historial de git de LP2 y se apoyan en 6.3.7 Medición, 6.3.2 Evaluación y control del proyecto y 7.2.8 Resolución de problemas.

| Ficha | Fórmula | Umbral | Limitación | Resultado (reporte) |
|---|---|---|---|---:|
| MP-01 Correcciones | Commits cuyo mensaje empieza con un verbo de corrección (`clasificacion-commits.json`) | 🟢 ≤ 1 por entrega · 🟡 2 · 🔴 ≥ 3 | Depende de cómo se redactó el mensaje | 5 |
| MP-02 Densidad de defectos | MP-01 / KLOC del código de `semana-16` sin pruebas | 🟢 < 1 · 🟡 1–3 · 🔴 > 3 correcciones/KLOC | Solo cuenta defectos corregidos | 0.85 (5 / 5.88) |
| MP-03 *Cycle time* | Último commit − primer commit de la semana (fecha del *committer*) | Trabajo distribuido en días; 🔴 si es 0 con varios commits | Mide tiempo entre commits, no trabajo real | 19.1 min promedio |
| MP-04 *Lead time* | Punta de `semana-N` − punta de `semana-(N−1)` | 🟢 8 064 a 12 096 min (7 días ± 20 %) · 🔴 fuera | Debería empezar cuando se pide el cambio | 18.1 min promedio |

Se reproducen con `python3 herramientas/medicion/historial.py proyecto/01-procesos/metricas-proceso/datos`. El
[reporte](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-02/proyecto/01-procesos/metricas-proceso/reporte-metricas-proceso.md)
concluye que MP-01 y MP-02 son útiles con cautela, y que MP-03 y MP-04 **no son válidas** porque los 57 commits ocurrieron en 8.6 horas (OBS-01).
