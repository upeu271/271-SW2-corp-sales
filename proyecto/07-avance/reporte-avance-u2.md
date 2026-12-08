# Reporte integrado de avance · Unidad II

| Campo | Valor |
|---|---|
| Producto evaluado | E-02 Evaluación de calidad del producto (modelo, mediciones, smells, refactorización, valoración) |
| Base de gestión | [Plan del proyecto](../02-gestion-29110/plan-proyecto.md) y [registro de seguimiento](../02-gestion-29110/registro-seguimiento.csv) (PM.2–PM.3 de la ISO/IEC 29110) |
| Preparado por | Fernanda (gerente del proyecto), con Julia |
| Fecha | 17/05/2027 (semana 10) · Versión 1.0 |

## 1. Estado del plan

| Indicador | Valor |
|---|---|
| Tareas terminadas | 9 de 16 (T-01 a T-09); T-10 es este reporte |
| Entregables cerrados | E-01 Charter (v1.1, semana 5) · E-02 Evaluación de calidad (semana 9) |
| Horas planificadas a la fecha (T-01 a T-09) | 225 |
| Horas reales a la fecha | 244 |
| Desviación acumulada del esfuerzo | **+19 h (+8.4 %)**, dentro del 10 % que el equipo acepta sin replanificar |
| Mayor desviación | T-08 refactorización (+6 h): la medición «después» obligó a una corrección adicional |

```mermaid
xychart-beta
    title "Horas planificadas y reales por tarea"
    x-axis ["T-01", "T-02", "T-03", "T-04", "T-05", "T-06", "T-07", "T-08", "T-09"]
    y-axis "horas" 0 --> 35
    bar [27, 30, 24, 28, 22, 26, 29, 31, 27]
    line [25, 25, 25, 25, 25, 25, 25, 25, 25]
```

**Evaluación (PM.3):** el equipo trabaja de forma sostenida un poco por encima del plan. Riesgo: la desviación crece en las semanas
técnicas (T-07, T-08). **Acción:** para la Unidad III las entrevistas se preparan una semana antes (respuesta al riesgo RA-01).

## 2. Resultados de la Unidad II

| Paso | Semana | Producto | Resultado principal |
|---|:---:|---|---|
| Modelo de calidad | 6 | [modelo-calidad.md](../04-calidad-25010/modelo-calidad.md) | 4 características priorizadas por pares: adecuación funcional, seguridad, fiabilidad y mantenibilidad |
| Medición «antes» e inventario | 7 | [reporte](../05-codigo/reporte-medicion-antes.md), [inventario](../05-codigo/inventario-code-smells.md) | 11 code smells; complejidad baja (CC máx. 7), acoplamiento alto (6 clases con CBO > 20) |
| Refactorización | 8 | [fichas RF](../05-codigo/refactorizaciones.md), [comparación](../05-codigo/comparacion-antes-despues.md) | 11 → 6 smells, duplicación 0 %, 124 pruebas en verde antes y después |
| Valoración | 9 | [resultados](../06-valoracion/resultados-valoracion.md) | Calidad global **6.05 (mínimamente aceptable)**; seguridad 3.33 (inaceptable) |

## 3. Candidatos a hallazgo acumulados

| ID provisional | Descripción | Origen | Unidad III |
|---|---|---|---|
| CH-01 | Sin aseguramiento de la calidad independiente (12207 7.2.3) | Mapa de procesos, semana 1 | Auditoría de gestión (S12) |
| CH-02 | El historial de git no sirve para medir el ritmo del proceso (OBS-01) | Métricas de proceso, semana 2 | Auditoría de gestión (S12) |
| CH-03 | El Charter de SW1 no refleja la decisión del servidor local ni los 13 RF | Revisión RV-01, semana 2 | Auditoría de gestión (S12) |
| CH-04 | Venta concurrente de la última unidad (IN-01-D1) sin prueba que lo detecte (IN-01-D2) | Inspección IN-01, semana 2 | Auditoría de ingeniería y de producto (S13–S14) |
| CH-05 | Clave privada y contraseña versionadas | Valoración, semana 9 | Auditoría de producto (S14) |
| CH-06 | Las anulaciones no registran usuario ni motivo (OE-4 de SW1) | Valoración, semana 9 | Auditoría de producto (S14) |
| CH-07 | Cobertura de ramas 60.3 % frente a la meta de 70 % | Medición, semana 7 | Auditoría de producto (S14) |

## 4. Riesgos del proyecto de auditoría

| ID | Estado | Comentario |
|---|---|---|
| RA-01 Evidencias tardías | Abierto | Todavía no se ha pedido evidencia al Equipo Puente: la Unidad III depende de ello |
| RA-02 Herramienta no ejecutable | **Ocurrió y se resolvió** | CK exigía JDK 25+ (semana 7); documentado en `medir.sh` |
| RA-03 Sesgo del auditor | Controlado | Cada candidato a hallazgo tiene evidencia enlazada |
| RA-04 La refactorización rompe el sistema | No ocurrió | 124 pruebas en verde antes y después |
| RA-05 Falta de tiempo | Vigilado | Desviación +8.4 % |
| RA-06 Autoevaluar la refactorización | Controlado | Valoró Gabriel, no Iván |

## 5. Qué sigue

Unidad III: mapeo a CMMI (S11), auditorías de gestión, ingeniería y producto con checklists y método SCAMPI clase C (S12–S14),
consolidación de hallazgos (S15) e informe final (S16).
