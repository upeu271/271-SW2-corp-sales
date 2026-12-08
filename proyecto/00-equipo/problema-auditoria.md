# Problema que resuelve la auditoría

| Campo | Valor |
|---|---|
| Elaborado por | Fernanda (auditora líder), con aportes de todo el equipo |
| Fuente | Conversación con Rosa, gerente del Minimarket El Puente (patrocinadora), 22/03/2027, y hallazgos preliminares de las semanas 1 y 2 |
| Fecha | 27/03/2027 (semana 2, actividad autónoma) · Versión 1.0 |

## 1. Situación

El Minimarket El Puente usa el Sistema de Ventas en una tienda con **tres cajas**. Rosa quiere abrir una **segunda tienda** a fines de 2027 y
usar el mismo sistema. Antes de invertir necesita saber dos cosas: si el **producto** es confiable y fácil de mantener, y si el **equipo**
que lo hizo trabaja con un proceso que pueda repetir en un proyecto más grande.

## 2. Problema

> La patrocinadora no tiene una evaluación objetiva —basada en normas y con evidencia— de la calidad del Sistema de Ventas ni de la madurez
> del proceso con que se construyó, y debe decidir si lo amplía a una segunda tienda.

## 3. Síntomas que ya tenemos (con evidencia)

| Síntoma | Evidencia | Semana |
|---|---|:---:|
| El aseguramiento de la calidad no tiene ningún registro y la resolución de problemas solo se registró al final de las pruebas | [Mapa de procesos 12207](../01-procesos/mapa-procesos-12207.md): 7.2.3 «Sin evidencia», 7.2.8 «Parcial» | 1 |
| Tres de las cinco correcciones del historial son del manejo de errores | [Reporte de métricas de proceso](../01-procesos/metricas-proceso/reporte-metricas-proceso.md) §3 | 2 |
| Las marcas de tiempo del repositorio no permiten medir el ritmo del proceso | [Reporte de métricas de proceso](../01-procesos/metricas-proceso/reporte-metricas-proceso.md) §4, OBS-01 | 2 |
| El Charter tiene cifras y costos que ya no coinciden con otros artefactos | [Acta de revisión RV-01](../01-procesos/aseguramiento/acta-revision-01.md) | 2 |
| El objetivo «0 ventas con stock insuficiente» puede fallar con ventas simultáneas | [Acta de inspección IN-01](../01-procesos/aseguramiento/acta-inspeccion-01.md), defecto IN-01-D1 | 2 |

## 4. Preguntas de la auditoría

1. **Procesos:** ¿qué procesos del ciclo de vida (NTP-ISO/IEC 12207, ISO/IEC 29110) se ejecutaron y con qué evidencia?
2. **Producto:** ¿qué nivel de calidad tiene el sistema según la ISO/IEC 25010, en especial en mantenibilidad, fiabilidad y seguridad?
3. **Madurez:** ¿a qué nivel de madurez de CMMI se acerca el proceso del equipo, en gestión e ingeniería?
4. **Decisión:** ¿qué debe corregirse antes de llevar el sistema a una segunda tienda, en qué orden y con qué riesgo si no se corrige?

## 5. Qué NO es este problema

- No es rehacer el sistema ni agregarle funcionalidades.
- No es evaluar a las personas del Equipo Puente, sino su proceso y su producto.
- No es una certificación: el resultado es un informe de auditoría con recomendaciones, no un sello.
