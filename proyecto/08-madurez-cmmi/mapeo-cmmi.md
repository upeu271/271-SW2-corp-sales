# Mapeo del proyecto a CMMI-DEV v1.3

| Campo | Valor |
|---|---|
| Modelo | CMMI for Development v1.3 (CMU/SEI-2010-TR-033): 22 áreas de proceso, niveles de madurez 1 a 5 ([fuentes verificadas](https://github.com/upeu271/271-SW2-corp-sales/blob/main/docs/curso/fuentes.md)) |
| Alcance (matriz de calidad v1.1) | MC-13: gestión de nivel 2 (REQM, PP, PMC, CM, PPQA, MA) · MC-15: Ingeniería de nivel 3 (RD, TS, PI, VER, VAL) |
| Objeto | Proyecto Sistema de Ventas del Equipo Puente: gestión en SW1, construcción en LP2 |
| Elaborado por | Helena · revisado por Fernanda |
| Fecha | 26/05/2027 (semana 11) · Versión 1.0 |

> Este mapeo es una **estimación preliminar por área de proceso**, con la evidencia que ya conocemos. La caracterización formal
> se hace **por práctica** en las auditorías de las semanas 12 a 14, con la escala de SCAMPI (FI, LI, PI, NI, NY).
> Un equipo auditor sin un líder certificado no puede emitir un nivel oficial: SCAMPI clase C no admite *ratings*.

## 1. Niveles de madurez y dónde podría estar el Equipo Puente

```mermaid
flowchart LR
    N1["1 Inicial<br/>procesos improvisados"] --> N2["2 Gestionado<br/>proyectos planificados,<br/>seguidos y controlados"]
    N2 --> N3["3 Definido<br/>procesos estándar<br/>de la organización"]
    N3 --> N4["4 Gestionado<br/>cuantitativamente"]
    N4 --> N5["5 En optimización"]
    EP(["Equipo Puente:<br/>¿cumple el 2?"]) -.-> N2
```

Para el **nivel 2** se exige que las 7 áreas de nivel 2 alcancen sus metas. SAM (gestión de acuerdos con proveedores) **no aplica**:
el proyecto no tiene proveedores: el Equipo Puente no contrató ni adquirió componentes a terceros (enunciado de trabajo de SW1). Para el **nivel 3** harían falta además 11 áreas más, entre ellas las 5 de Ingeniería,
y procesos **de la organización** (OPD, OPF, OT…), que una organización de un solo proyecto no tiene. Por eso el nivel 3 queda fuera del
alcance como objetivo; Ingeniería se evalúa porque describe cómo se construyó el producto.

## 2. Áreas de nivel 2 (Gestión de Proyectos y Soporte)

| Área | Categoría | Qué busca (con nuestras palabras) | Evidencia conocida del Equipo Puente | Estimación |
|---|---|---|---|:---:|
| REQM Gestión de Requerimientos | Gestión de Proyectos | Que los requerimientos estén entendidos, aprobados, con cambios controlados y trazados | [Matriz de requerimientos](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/02-requerimientos/matriz-requerimientos.md) con trazabilidad a necesidad, historia y caso de prueba; [registro de cambios](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/03-configuracion/registro-cambios.csv) SC-001 a SC-003 | 🟢 Alta |
| PP Planificación del Proyecto | Gestión de Proyectos | Estimaciones, plan y compromiso de los involucrados | [Charter](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/04-charter/project-charter.md) con EDT, hitos, presupuesto y riesgos; [plan OpenUP](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/06-openup/plan-proyecto.md); planning poker | 🟢 Alta, con la inconsistencia RV-01-O2 (presupuesto de nube) |
| PMC Monitoreo y Control | Gestión de Proyectos | Comparar avance real con el plan y actuar ante desviaciones | [Métricas de Sprint](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/05-scrum/sprint-01/metricas.md) con burndown y velocidad; retrospectivas; [riesgos](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/04-charter/riesgos.csv) con estado | 🟡 Media: los riesgos se cerraron, pero el registro no guarda el historial de revisiones con fecha |
| CM Gestión de Configuración | Soporte | Líneas base, control de cambios, integridad | [Líneas base](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/03-configuracion/lineas-base.md), [plan de GCS](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/03-configuracion/plan-gcs.md), [auditoría de configuración](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/06-openup/auditoria-configuracion.md) AC-01 a AC-16; Git en LP2 | 🟢 Alta |
| PPQA Aseguramiento de la Calidad del Proceso y del Producto | Soporte | Evaluación **objetiva** (independiente) de procesos y productos, con no conformidades resueltas | Ninguna revisión independiente (mapa 12207: 7.2.3 sin evidencia) | 🔴 Baja |
| MA Medición y Análisis | Soporte | Objetivos de medición, indicadores definidos, datos recolectados y analizados | Velocidad y burndown en SW1; ninguna ficha de métrica; el historial de LP2 no sirve para medir tiempos (OBS-01) | 🟡 Media-baja |
| SAM Gestión de Acuerdos con Proveedores | Gestión de Proyectos | — | El proyecto no tiene proveedores | ➖ No aplica |

## 3. Áreas de Ingeniería (nivel 3)

| Área | Qué busca | Evidencia conocida | Estimación |
|---|---|---|:---:|
| RD Desarrollo de Requerimientos | Obtener necesidades, convertirlas en requerimientos del producto y validarlos | [Entrevista](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/02-requerimientos/entrevista-01.md), [problema](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/02-requerimientos/problema.md), [matriz](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/02-requerimientos/matriz-requerimientos.md) con criterios de aceptación | 🟢 Alta |
| TS Solución Técnica | Elegir, diseñar e implementar la solución | [Documento de arquitectura](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/07-arquitectura/documento-arquitectura.md) con decisiones DA-xx y alternativas; código de LP2 | 🟡 Media: el diseño detallado se documentó después de construir (mapa 12207, 7.1.4) |
| PI Integración de Producto | Integrar componentes y verificar interfaces | Docker Compose, CI de LP2, pruebas de integración (20 *IT*) | 🟢 Alta |
| VER Verificación | Revisiones entre pares y pruebas contra los requerimientos | 104 pruebas unitarias y 20 de integración; plantilla de pull request en SW1; **sin** registros de revisión del código de LP2 | 🟡 Media |
| VAL Validación | Demostrar que el producto sirve en su entorno real | Sprint Review con la patrocinadora; [reporte de pruebas](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/08-pruebas/reporte-ejecucion.md) en tableta; [acta de aceptación](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/10-integrador/acta-aceptacion.md) | 🟢 Alta |

## 4. Equivalencias con CMMI V3.0

El sílabo cita CMMI V3.0 (ISACA, 2023) como fuente, pero usa la nomenclatura de la v1.3. Las áreas evaluadas se corresponden así:

| v1.3 (este mapeo) | V3.0 | Nota |
|---|---|---|
| REQM + RD | RDM Desarrollo y Gestión de Requerimientos | En V3.0 son una sola área de práctica |
| TS | TS Solución Técnica | |
| PI | PI Integración de Producto | |
| VER + VAL | VV Verificación y Validación; PR Revisiones entre pares | La revisión entre pares se separa de VER |
| Niveles 1 a 5 | Niveles 0 a 5 | V3.0 agrega el nivel 0 Incompleto |
| SCAMPI A, B, C | CMMI Appraisal Method: Benchmark, Sustainment, Evaluation, Action Plan Reappraisal | Desde 2024 solo se aceptan *appraisals* oficiales con V3.0 |

PENDIENTE: la correspondencia exacta de PP, PMC, CM, PPQA y MA con las áreas de práctica de V3.0 requiere la guía oficial de ISACA (de pago).

## 5. Conclusión preliminar

El Equipo Puente muestra prácticas de nivel 2 **fuertes en requerimientos, planificación y configuración**, y **débiles en
aseguramiento de la calidad (PPQA) y medición (MA)**. Con una sola área claramente débil, el nivel 2 no se alcanzaría: en CMMI
el nivel lo limita el área más débil, no el promedio. Las semanas 12 a 14 confirman o corrigen esta estimación práctica por práctica.
