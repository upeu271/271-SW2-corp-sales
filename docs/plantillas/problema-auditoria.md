# Plantilla · Problema que resuelve la auditoría (o el desarrollo)

**Para qué sirve y cuándo se llena (semana 2).** Es el planteamiento del problema del proyecto del semestre: qué situación vive la
organización, qué le falta para tomar una decisión, qué síntomas lo muestran (con evidencia) y qué preguntas responderá el trabajo.
Es la actividad autónoma de la semana 2 y la primera sección del Project Charter de la semana 3. En la **ruta de auditoría** el problema
es la falta de una evaluación objetiva del proyecto auditado; en la **ruta de desarrollo**, la necesidad de la organización que usará el
sistema que construirás.

## Instrucciones

1. Copia la plantilla a `proyecto/00-equipo/problema-auditoria.md` (en la ruta de desarrollo puedes llamarlo `problema-desarrollo.md`).
2. Escribe la **situación** con la organización, quién decide y qué decisión debe tomar.
3. Redacta el **problema** en un solo párrafo: lo que **falta**, no la solución que quieren construir.
4. Cada **síntoma** lleva un enlace a su evidencia (mapa de procesos, reporte de métricas, acta de revisión o inspección, entrevista).
   Mínimo cuatro.
5. Escribe una **pregunta** por unidad del curso (procesos, producto, madurez) y una de **decisión**.
6. Cierra con lo que **no** es el problema: al menos dos límites de alcance.

## Plantilla

```markdown
# Problema que resuelve <la auditoría / el desarrollo>

| Campo | Valor |
|---|---|
| Elaborado por | <nombre (rol)>, con aportes de <quiénes> |
| Fuente | <conversación con el patrocinador (fecha) y hallazgos de las semanas 1 y 2> |
| Fecha | <dd/mm/aaaa> (semana 2, actividad autónoma) · Versión <1.0> |

## 1. Situación

<organización, contexto, quién decide y qué decisión debe tomar>

## 2. Problema

> <un párrafo: qué le falta a la organización para tomar esa decisión>

## 3. Síntomas que ya tenemos (con evidencia)

| Síntoma | Evidencia | Semana |
|---|---|:---:|
| <hecho observado> | [<artefacto>](<enlace>) <sección o ID> | <N> |

## 4. Preguntas <de la auditoría / del desarrollo>

1. **Procesos:** <pregunta sobre la 12207 y la 29110>
2. **Producto:** <pregunta sobre la ISO/IEC 25010>
3. **Madurez:** <pregunta sobre CMMI>
4. **Decisión:** <qué debe hacerse, en qué orden y con qué riesgo>

## 5. Qué NO es este problema

- <límite de alcance 1>
- <límite de alcance 2>
```

## Ejemplo lleno: caso guía

Resumen fiel del [problema del Equipo Faro](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-02/proyecto/00-equipo/problema-auditoria.md)
(rama `semana-02`), elaborado por Fernanda con aportes de todo el equipo, a partir de una conversación con Rosa (22/03/2027).

- **Situación:** el Minimarket El Puente usa el Sistema de Ventas en una tienda con tres cajas y Rosa quiere abrir una segunda tienda a fines
  de 2027 con el mismo sistema. Necesita saber si el producto es confiable y mantenible, y si el equipo trabaja con un proceso repetible.
- **Problema:** la patrocinadora no tiene una evaluación objetiva, basada en normas y con evidencia, de la calidad del sistema ni de la madurez
  del proceso con que se construyó, y debe decidir si lo amplía.
- **Síntomas (5):** aseguramiento de la calidad sin registros y resolución de problemas solo al final (mapa de procesos, semana 1); tres de cinco
  correcciones del historial son del manejo de errores; las marcas de tiempo no permiten medir el ritmo (OBS-01); el Charter tiene cifras y
  costos que no coinciden con otros artefactos (RV-01); el objetivo «0 ventas con stock insuficiente» puede fallar con ventas simultáneas (IN-01-D1).
- **Preguntas:** procesos (12207 y 29110), producto (25010: mantenibilidad, fiabilidad y seguridad), madurez (CMMI, gestión e ingeniería) y decisión
  (qué corregir antes de la segunda tienda, en qué orden y con qué riesgo).
- **No es:** rehacer el sistema, evaluar a las personas del Equipo Puente ni una certificación.
