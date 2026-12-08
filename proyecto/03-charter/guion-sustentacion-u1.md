# Guion de sustentación · Unidad I

| Campo | Valor |
|---|---|
| Producto sustentado | Project Charter de la auditoría con matriz de calidad (E-01) y sus bases (mapa 12207, métricas de proceso, aseguramiento, plan 29110) |
| Fecha | 12/04/2027 (semana 5) · 15 minutos + 10 de preguntas |
| Preparado por | Fernanda y Julia |

| Min | Quién | Qué se dice | Qué se muestra |
|:---:|---|---|---|
| 0–1 | Fernanda | El problema: Rosa quiere una segunda tienda y no sabe si el sistema y el equipo están listos | [Problema de la auditoría](../00-equipo/problema-auditoria.md) §2 |
| 1–3 | Helena | Mapa 12207: 32 procesos aplicables, 17 con evidencia completa (53 %); vacío en aseguramiento (7.2.3) y resolución de problemas solo parcial (7.2.8) | [Mapa de procesos](../01-procesos/mapa-procesos-12207.md), diagrama de grupos |
| 3–6 | Gabriel | Métricas de proceso: 5 correcciones, 0.85 por KLOC; **advertencia**: el lead time de 18.1 min no es válido porque los 57 commits ocurren en 8.6 h (OBS-01) | [Reporte de métricas](../01-procesos/metricas-proceso/reporte-metricas-proceso.md) §1 y §4 |
| 6–9 | Iván | Aseguramiento: la revisión del Charter de SW1 halló 2 inconsistencias; la inspección halló una venta concurrente que deja vender dos veces la última unidad (IN-01-D1) | [Acta RV-01](../01-procesos/aseguramiento/acta-revision-01.md), [acta IN-01](../01-procesos/aseguramiento/acta-inspeccion-01.md) |
| 9–12 | Fernanda | Plan 29110 y Charter: objetivos OA-1 a OA-4, criterios, entregables E-01 a E-05 | [Plan](../02-gestion-29110/plan-proyecto.md), [Charter](project-charter.md) §2–§5 |
| 12–14 | Julia | Matriz de calidad: 14 filas, cada una con métrica, meta e instrumento; MC-10 ya está en rojo | [Matriz de calidad](matriz-calidad.csv) |
| 14–15 | Fernanda | Cierre: qué viene en la Unidad II (medir el producto con la 25010) | Cronograma del plan |

## Preguntas que preparamos

| Pregunta probable | Respuesta corta | Quién |
|---|---|---|
| ¿Por qué usan la 12207:2008 si existe la 2017? | La NTP vigente adopta la de 2008; incluimos la equivalencia con la 2017 en el mapa | Helena |
| ¿Cómo saben que la inspección tiene razón sin una prueba? | El razonamiento es verificable línea por línea y no existe `@Version` ni `@Lock`; la confirmaremos con una prueba en la Unidad II | Iván |
| ¿Por qué no hay métricas del frontend? | Limitación declarada en el alcance: las herramientas fijadas miden Java; se audita el frontend con checklist | Gabriel |
| ¿Qué pasa si una meta de la matriz no se cumple? | Se informa como hallazgo; la matriz no se ajusta al resultado | Julia |
