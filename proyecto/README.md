# Caso guía · Auditoría de calidad y madurez del Sistema de Ventas

El **Equipo Faro** (ficticio) audita el Sistema de Ventas del *Minimarket El Puente* (ficticio). El sistema auditado es real:
su código está en [`sistema-auditado/`](../sistema-auditado/ORIGEN.md), su historial de construcción en el repositorio de LP2
y su gestión en el repositorio de SW1.

Cada rama `semana-NN` deja esta carpeta tal como queda al final de esa sesión. Compara dos semanas con
`git diff semana-01 semana-02 -- proyecto/`.

## Estado en esta rama

| Semana | Carpeta | Artefacto |
|:---:|---|---|
| 1 | [`00-equipo/`](00-equipo/acta-equipo.md) | Acta de conformación del equipo auditor |
| 1 | [`01-procesos/`](01-procesos/mapa-procesos-12207.md) | Mapa de procesos del ciclo de vida según la NTP-ISO/IEC 12207:2016 |
| 2 | [`01-procesos/metricas-proceso/`](01-procesos/metricas-proceso/fichas-metricas.md) | Fichas de métricas de proceso, datos del historial de LP2 y [reporte](01-procesos/metricas-proceso/reporte-metricas-proceso.md) |
| 2 | [`01-procesos/aseguramiento/`](01-procesos/aseguramiento/checklist-aseguramiento.md) | Checklist de aseguramiento, [acta de revisión RV-01](01-procesos/aseguramiento/acta-revision-01.md) y [acta de inspección IN-01](01-procesos/aseguramiento/acta-inspeccion-01.md) |
| 2 | [`00-equipo/problema-auditoria.md`](00-equipo/problema-auditoria.md) | Problema que resuelve la auditoría |
| 3 | [`02-gestion-29110/`](02-gestion-29110/enunciado-trabajo.md) | Enunciado de trabajo, [plan del proyecto](02-gestion-29110/plan-proyecto.md) (PM.1) y [registro de seguimiento](02-gestion-29110/seguimiento.md) (PM.2–PM.3) |
| 4 | [`02-gestion-29110/proceso-implementacion-si.md`](02-gestion-29110/proceso-implementacion-si.md) | Proceso de Implementación de Software (SI.1–SI.6) aplicado a los dos equipos |
| 4 | [`03-charter/`](03-charter/project-charter.md) | Project Charter de la auditoría con [matriz de calidad](03-charter/matriz-calidad.csv) |
| 5 | [`03-charter/observaciones-u1.md`](03-charter/observaciones-u1.md) | Observaciones de la Unidad I, Charter v1.1 y [guion de sustentación](03-charter/guion-sustentacion-u1.md) |
| 6 | [`04-calidad-25010/`](04-calidad-25010/modelo-calidad.md) | Modelo de calidad 25010 con [priorización por pares](04-calidad-25010/comparacion-pares.csv) (script `herramientas/calidad/priorizar.py`) |
| 7 | [`05-codigo/`](05-codigo/niveles-medicion.md) | Niveles de medición, [medición «antes»](05-codigo/reporte-medicion-antes.md) e [inventario de code smells](05-codigo/inventario-code-smells.md) |
| 8 | [`05-codigo/refactorizaciones.md`](05-codigo/refactorizaciones.md) | [Criterios de valoración](05-codigo/criterios-valoracion.md), refactorizaciones RF-01 a RF-03, [comparación antes/después](05-codigo/comparacion-antes-despues.md) y [deuda técnica](05-codigo/deuda-tecnica.md) |
| 9 | [`06-valoracion/`](06-valoracion/resultados-valoracion.md) | Valoración por característica y subcaracterística (script `herramientas/calidad/valorar.py`) y resultados |
| 10 | [`07-avance/`](07-avance/reporte-avance-u2.md) | Reporte integrado de avance de la Unidad II y [guion de exposición](07-avance/guion-exposicion-u2.md) |
| 11 | [`08-madurez-cmmi/`](08-madurez-cmmi/mapeo-cmmi.md) | Mapeo del proyecto a CMMI-DEV v1.3 (niveles 2 e Ingeniería) con equivalencias a V3.0 |
| 12 | [`09-auditoria/`](09-auditoria/plan-auditoria.md) | Plan de auditoría (SCAMPI clase C), [checklist de gestión](09-auditoria/checklist-gestion.md) (48 prácticas CMMI + 12 criterios 29110 PM) y [entrevista](09-auditoria/entrevista-gestion.md) |
| 13 | [`09-auditoria/`](09-auditoria/checklist-ingenieria.md) | [Checklist de ingeniería](09-auditoria/checklist-ingenieria.md) (40 prácticas CMMI + 12 criterios 29110 SI) y [entrevista](09-auditoria/entrevista-ingenieria.md) |
| 14 | [`10-producto/`](10-producto/checklist-producto.md) | [Checklist del producto](10-producto/checklist-producto.md) (20 criterios 25010, backend y frontend), reproducción de IN-01-D1 y evidencia del frontend |
| 15 | [`11-hallazgos/`](11-hallazgos/hallazgos.md) | [Registro de hallazgos](11-hallazgos/hallazgos.md) (H-01 a H-09, observaciones, estado de la matriz) y [plan de acción](11-hallazgos/plan-accion.md) |
| 16 | [`12-cierre/`](12-cierre/acta-aceptacion.md) | [Guion de sustentación final](12-cierre/guion-sustentacion-final.md), [acta de aceptación](12-cierre/acta-aceptacion.md) y [lecciones aprendidas](12-cierre/lecciones-aprendidas.md); informe APA en `docs/plantillas/informe/` de `main` |
