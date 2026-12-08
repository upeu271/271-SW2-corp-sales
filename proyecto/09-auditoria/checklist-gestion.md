# Checklist de auditoría de gestión · CMMI nivel 2 e ISO/IEC 29110 PM

| Campo | Valor |
|---|---|
| Plan | [Plan de auditoría](plan-auditoria.md) (SCAMPI clase C) |
| Criterios | CMMI-DEV v1.3: REQM, PP, PMC, CM, PPQA, MA (48 prácticas específicas) · ISO/IEC 29110-5-1-2 PM.1–PM.4 |
| Evidencia | Artefactos de SW1 (`upeu271/271-SW1-corp-sales`, rama `semana-16`, carpeta `proyecto/`) y entrevistas del 02/06/2027 ([acta](entrevista-gestion.md)) |
| Datos | [`checklist-gestion-cmmi.csv`](checklist-gestion-cmmi.csv) · [`checklist-gestion-29110.csv`](checklist-gestion-29110.csv) · resumen con `python3 herramientas/calidad/caracterizar.py proyecto/09-auditoria/checklist-gestion-cmmi.csv proyecto/09-auditoria/resumen-gestion-cmmi.csv` |
| Auditores | Fernanda y Helena · revisó Julia |
| Fecha | 04/06/2027 (semana 12) · Versión 1.0 |

> Los títulos de las prácticas son una traducción del curso de los títulos oficiales en inglés ([fuentes §4(d)](https://github.com/upeu271/271-SW2-corp-sales/blob/main/docs/curso/fuentes.md)).
> Las rutas de evidencia son relativas a `proyecto/` del repositorio de SW1.

## 1. Resumen por área (CMMI)

| Área | FI | LI | PI | NI | % FI+LI | Estado |
|---|:---:|:---:|:---:|:---:|:---:|---|
| REQM | 3 | 1 | 1 | 0 | 80 % | no satisfecha |
| PP | 10 | 3 | 1 | 0 | 93 % | no satisfecha |
| PMC | 6 | 3 | 1 | 0 | 90 % | no satisfecha |
| CM | 6 | 1 | 0 | 0 | 100 % | satisfecha con debilidades |
| PPQA | 0 | 0 | 2 | 2 | 0 % | no satisfecha |
| MA | 1 | 4 | 3 | 0 | 62 % | no satisfecha |
| **Total** | **26** | **12** | **8** | **2** | **79 %** | |

**Meta MC-13 (≥ 70 % de prácticas FI o LI): 79 % → ✅ se cumple.** Pero el porcentaje global esconde lo importante:
**cinco de las seis áreas tienen al menos una práctica PI o NI**, y PPQA no tiene ninguna práctica implementada. Con la regla de agregación,
solo CM queda satisfecha (con debilidades). Un *appraisal* de nivel 2 no se aprobaría mientras PPQA siga así.

```mermaid
xychart-beta
    title "Prácticas FI o LI por área (%)"
    x-axis [REQM, PP, PMC, CM, PPQA, MA]
    y-axis "%" 0 --> 100
    bar [80, 93, 90, 100, 0, 62]
```

## 2. Detalle por práctica


### REQM

| Práctica | Título (curso) | Caract. | Evidencia | Debilidad |
|---|---|:---:|---|---|
| SP 1.1 | Entender los requerimientos | 🟢 FI | 02-requerimientos/matriz-requerimientos.md (criterio de aceptación por requerimiento); entrevista-01.md | — |
| SP 1.2 | Obtener el compromiso con los requerimientos | 🟢 FI | 03-configuracion/lineas-base.md (LB-01 aprobada por la patrocinadora y el equipo) | — |
| SP 1.3 | Gestionar los cambios a los requerimientos | 🟢 FI | 03-configuracion/registro-cambios.csv SC-001 a SC-003 con decisión del comité | — |
| SP 1.4 | Mantener la trazabilidad bidireccional | 🟡 LI | matriz-requerimientos.csv: necesidad → RF → historia → caso de prueba | La traza termina en el caso de prueba: ningún requerimiento se enlaza al código o a los commits de LP2 |
| SP 1.5 | Asegurar la alineación del trabajo con los requerimientos | 🟠 PI | Acta RV-01 (semana 2) | Evidencia contradictoria: el Charter v1.3 cita 12 RF cuando la línea base vigente tiene 13, y presupuesta un servidor en la nube que DA-05 descartó |

### PP

| Práctica | Título (curso) | Caract. | Evidencia | Debilidad |
|---|---|:---:|---|---|
| SP 1.1 | Estimar el alcance del proyecto | 🟢 FI | 04-charter/edt.md con diccionario | — |
| SP 1.2 | Estimar los atributos de productos y tareas | 🟢 FI | 05-scrum/estimacion-planning-poker.md (puntos de historia) | — |
| SP 1.3 | Definir las fases del ciclo de vida | 🟢 FI | 06-openup/plan-proyecto.md (fases e iteraciones) y 05-scrum/proceso-scrum.md | — |
| SP 1.4 | Estimar esfuerzo y costo | 🟡 LI | 04-charter/project-charter.md §9 (390 h-persona y presupuesto) | El costo incluye un servidor en la nube que el proyecto no usará (DA-05) |
| SP 2.1 | Establecer presupuesto y cronograma | 🟢 FI | Charter §6 hitos y §16.4 calendario de Sprints (corregido en v1.3) | — |
| SP 2.2 | Identificar los riesgos del proyecto | 🟢 FI | 04-charter/riesgos.csv R-01 a R-08 con probabilidad, impacto y respuesta | — |
| SP 2.3 | Planificar la gestión de datos | 🟡 LI | 03-configuracion/plan-gcs.md (elementos de configuración y repositorio) | No hay un plan de qué datos del proyecto se guardan, dónde y con qué privacidad; solo cubre la configuración |
| SP 2.4 | Planificar los recursos del proyecto | 🟢 FI | Charter §7 equipo y §9 recursos | — |
| SP 2.5 | Planificar los conocimientos y habilidades | 🟠 PI | 00-equipo/acta-equipo.md (competencias de cada integrante) | Se registran las competencias, pero no cómo se cubrirán las que faltan (capacitación del equipo) |
| SP 2.6 | Planificar la participación de los interesados | 🟢 FI | Charter §8 interesados y §15 plan de comunicación | — |
| SP 2.7 | Establecer el plan del proyecto | 🟢 FI | Charter v1.3 y 06-openup/plan-proyecto.md | — |
| SP 3.1 | Revisar los planes que afectan al proyecto | 🟡 LI | Charter §6 hitos alineados al calendario del curso y de LP2 | No hay registro de una revisión conjunta del plan de SW1 con el de LP2 (por eso el historial de LP2 no sigue el calendario: OBS-01) |
| SP 3.2 | Conciliar el trabajo con los recursos | 🟢 FI | 05-scrum/sprint-01/metricas.md: el pronóstico del Sprint 2 se ajusta con la velocidad real (13 de 15 puntos) | — |
| SP 3.3 | Obtener el compromiso con el plan | 🟢 FI | Firmas del acta del equipo y aprobación del Charter por la patrocinadora | — |

### PMC

| Práctica | Título (curso) | Caract. | Evidencia | Debilidad |
|---|---|:---:|---|---|
| SP 1.1 | Monitorear los parámetros de planificación | 🟢 FI | burndown.csv y metricas.md de cada Sprint; 10-integrador/horas-por-persona.md (388 h reales frente a 390) | — |
| SP 1.2 | Monitorear los compromisos | 🟢 FI | 05-scrum/sprint-01/dailies.md | — |
| SP 1.3 | Monitorear los riesgos | 🟡 LI | riesgos.csv con estado final de los 8 riesgos | Solo se guarda el estado final; no hay historial de revisiones con fecha |
| SP 1.4 | Monitorear la gestión de datos | 🟡 LI | 06-openup/auditoria-configuracion.md | Se audita la configuración, no los datos del proyecto (no detectó la clave privada versionada en LP2) |
| SP 1.5 | Monitorear la participación de los interesados | 🟢 FI | Sprint Review con la patrocinadora (sprint-01/sprint-review.md); R-01 cerrado: validó todas las Reviews | — |
| SP 1.6 | Realizar revisiones de avance | 🟢 FI | Sprint Reviews y retrospectivas de cada Sprint (05-scrum/sprint-01/sprint-review.md, retrospectiva.md) | — |
| SP 1.7 | Realizar revisiones de hito | 🟢 FI | 06-openup/evaluacion-iteracion-c2.md y evaluacion-iteracion-t1.md | — |
| SP 2.1 | Analizar los problemas | 🟢 FI | Retrospectivas e impedimentos de las dailies | — |
| SP 2.2 | Tomar acciones correctivas | 🟡 LI | Acciones de mejora de la retrospectiva del Sprint 1 | Las acciones se acuerdan, pero sin responsable ni fecha en un registro |
| SP 2.3 | Gestionar las acciones correctivas hasta su cierre | 🟠 PI | Retrospectiva del Sprint 2 (eventos.md) | No hay evidencia sistemática de que cada acción se cerró; la afirmación de la entrevista (02/06) no la respaldó un artefacto |

### CM

| Práctica | Título (curso) | Caract. | Evidencia | Debilidad |
|---|---|:---:|---|---|
| SP 1.1 | Identificar los elementos de configuración | 🟢 FI | 03-configuracion/plan-gcs.md §2 | — |
| SP 1.2 | Establecer un sistema de gestión de configuración | 🟢 FI | Git con ramas semana-NN; plan-gcs.md §4 | — |
| SP 1.3 | Crear o liberar líneas base | 🟢 FI | 03-configuracion/lineas-base.md (LB-01 a LB-01.2) | — |
| SP 2.1 | Seguir las solicitudes de cambio | 🟢 FI | registro-cambios.csv y solicitudes/SC-001 a SC-003 | — |
| SP 2.2 | Controlar los elementos de configuración | 🟢 FI | plan-gcs.md §6 comité de control de cambios y flujo | — |
| SP 3.1 | Establecer registros de gestión de configuración | 🟢 FI | registro-cambios.csv con estado; plan-gcs.md §7 | — |
| SP 3.2 | Realizar auditorías de configuración | 🟡 LI | 06-openup/auditoria-configuracion.md AC-01 a AC-16 | La auditoría no revisó el contenido de los elementos: la clave privada dev-private.pem sigue versionada en el repositorio público de LP2 |

### PPQA

| Práctica | Título (curso) | Caract. | Evidencia | Debilidad |
|---|---|:---:|---|---|
| SP 1.1 | Evaluar objetivamente los procesos | 🔴 NI | — (mapa 12207: 7.2.3 sin evidencia) | Nadie independiente del equipo evaluó si los procesos se siguieron |
| SP 1.2 | Evaluar objetivamente los productos de trabajo | 🟠 PI | Auditoría de configuración y pruebas de Elena | Las revisiones las hace el mismo equipo que produjo el trabajo; no hay criterios de evaluación independientes |
| SP 2.1 | Comunicar y resolver las no conformidades | 🔴 NI | — | No existe un registro de no conformidades del proceso |
| SP 2.2 | Establecer registros | 🟠 PI | auditoria-configuracion.md (registro de una sola actividad de aseguramiento) | Solo hay registros de la auditoría de configuración |

### MA

| Práctica | Título (curso) | Caract. | Evidencia | Debilidad |
|---|---|:---:|---|---|
| SP 1.1 | Establecer los objetivos de medición | 🟡 LI | Charter §3: indicadores de OE-1 a OE-5 | Los objetivos existen, pero no se derivaron de ellos medidas para el proceso |
| SP 1.2 | Especificar las medidas | 🟠 PI | sprint-01/metricas.md (velocidad, burndown) | Sin fichas: no se define fórmula, fuente ni umbral de cada medida |
| SP 1.3 | Especificar la recolección y el almacenamiento de datos | 🟠 PI | burndown.csv | No hay procedimiento escrito; el historial de LP2 no sirve para medir tiempos (OBS-01) |
| SP 1.4 | Especificar los procedimientos de análisis | 🟠 PI | Sección «Lectura» de metricas.md | El análisis existe, pero no hay un procedimiento definido de antemano |
| SP 2.1 | Obtener los datos de medición | 🟡 LI | burndown.csv de los Sprints; horas-por-persona.md | Los indicadores del Charter (p. ej. venta en ≤ 1 min) no tienen datos recolectados |
| SP 2.2 | Analizar los datos de medición | 🟡 LI | metricas.md de cada Sprint | Solo se analizan velocidad y burndown |
| SP 2.3 | Almacenar datos y resultados | 🟢 FI | CSV versionados en el repositorio de SW1 | — |
| SP 2.4 | Comunicar los resultados | 🟡 LI | Sprint Review | No hay evidencia de que los resultados se comunicaran a la patrocinadora fuera de las Reviews |

## 3. ISO/IEC 29110 · Gestión del Proyecto (PM)

| ID | Actividad | Criterio | Cumple | Evidencia |
|---|:---:|---|:---:|---|
| PM-01 | PM.1 | Existe un enunciado de trabajo que inicia el proyecto | Sí | 02-requerimientos/enunciado-trabajo.md |
| PM-02 | PM.1 | El plan del proyecto se elaboró a partir del enunciado y el cliente lo revisó y aceptó | Sí | Charter aprobado por la patrocinadora; plan OpenUP |
| PM-03 | PM.1 | El plan define tareas, duración, recursos, riesgos y estrategia de control de versiones | Sí | Charter §5–§10, EDT, riesgos.csv, plan-gcs.md |
| PM-04 | PM.1 | El equipo se comprometió con el plan (SI.1) | Sí | Firmas del acta del equipo |
| PM-05 | PM.2 | El avance se registra en un registro del estado de avance | Sí | burndown.csv, metricas.md, horas-por-persona.md |
| PM-06 | PM.2 | Las solicitudes de cambio se reciben, analizan y deciden | Sí | registro-cambios.csv SC-001 a SC-003 |
| PM-07 | PM.2 | Hay reuniones de revisión con el equipo y con el cliente, con registro | Sí | dailies.md, sprint-review.md |
| PM-08 | PM.3 | El avance se evalúa contra el plan y se toman acciones correctivas | Parcial | Retrospectivas; acciones sin responsable ni fecha de cierre (PMC SP 2.2–2.3) |
| PM-09 | PM.3 | Los riesgos se siguen durante el proyecto | Parcial | riesgos.csv solo con el estado final (PMC SP 1.3) |
| PM-10 | PM.3 | Los productos de trabajo se mantienen consistentes entre sí | No | RV-01: el Charter v1.3 contradice la matriz (13 RF) y la decisión DA-05 (REQM SP 1.5) |
| PM-11 | PM.4 | El producto se entrega con su configuración y documentación | Sí | 09-entrega/manual-tecnico.md, manual-usuario.md, rama semana-16 |
| PM-12 | PM.4 | El cliente acepta formalmente el producto | Sí | 10-integrador/acta-aceptacion.md |

**Meta MC-03 (≥ 80 % de criterios PM con evidencia): 9 de 12 = 75 % → ❌ no se cumple** (2 parciales y 1 sin evidencia).
Los incumplimientos están en **PM.3 Evaluación y control**: el Equipo Puente registra muy bien el avance, pero no cierra el ciclo de
las acciones correctivas ni mantiene consistentes sus documentos.

## 4. Hallazgos preliminares de gestión (para validar)

| ID | Hallazgo preliminar | Criterio | Evidencia | Validado en entrevista |
|---|---|---|---|:---:|
| HP-G1 | No hay aseguramiento de la calidad independiente de procesos ni de productos | CMMI PPQA SP 1.1, 1.2, 2.1; 12207 7.2.3 | Ningún registro; mapa 12207 | ✅ Bruno confirmó que «la calidad la revisaba cada uno» |
| HP-G2 | La medición no tiene objetivos, fichas ni procedimientos; los indicadores del Charter no se midieron | CMMI MA SP 1.2–1.4, 2.1 | metricas.md sin fichas; OBS-01 | ✅ |
| HP-G3 | Los documentos de gestión no se mantienen alineados con los requerimientos y decisiones vigentes | CMMI REQM SP 1.5; 29110 PM.3 | RV-01-O1 y RV-01-O2 | ✅ Ana reconoció que el Charter no se actualizó tras DA-05 |
| HP-G4 | Las acciones correctivas no se siguen hasta su cierre | CMMI PMC SP 2.2–2.3 | Retrospectivas sin responsable ni fecha | 🟡 Bruno afirma que se cerraron; no hay artefacto |
| HP-G5 | La auditoría de configuración no revisa el contenido: hay una clave privada versionada | CMMI CM SP 3.2 | LP2 `sales-backend/src/main/resources/keys/dev-private.pem` | ✅ Carla lo desconocía |

