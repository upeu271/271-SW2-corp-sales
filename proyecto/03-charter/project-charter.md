# Project Charter · Auditoría de calidad y madurez del Sistema de Ventas

| Campo | Valor |
|---|---|
| Proyecto | Auditoría de calidad y madurez del Sistema de Ventas del Minimarket El Puente |
| Patrocinadora | Rosa, gerente del Minimarket El Puente |
| Equipo | Equipo Faro: Fernanda (auditora líder y gerente del proyecto), Gabriel, Helena, Iván, Julia |
| Base | [Enunciado de trabajo](../02-gestion-29110/enunciado-trabajo.md) · [Plan del proyecto](../02-gestion-29110/plan-proyecto.md) · [Problema](../00-equipo/problema-auditoria.md) |
| Fecha | 14/04/2027 (semana 5) · Versión 1.1 — levanta las [observaciones de la Unidad I](observaciones-u1.md); la v1.0 es del 07/04/2027 |

## 1. Propósito y justificación

Rosa debe decidir si lleva el Sistema de Ventas a una segunda tienda. Una auditoría con normas reconocidas le da una base objetiva
y le dice qué corregir primero. Para el Equipo Puente, el informe es una ruta de mejora de su proceso.

## 2. Objetivos

| ID | Objetivo | Indicador de éxito |
|---|---|---|
| OA-1 | Determinar qué procesos del ciclo de vida se ejecutaron con evidencia | Mapa 12207 y checklists 29110 con el 100 % de los procesos valorados y cada valoración enlazada a su evidencia |
| OA-2 | Evaluar la calidad del producto con la ISO/IEC 25010:2023 | Las 8 filas de producto (MC-05 a MC-12) de la [matriz de calidad](matriz-calidad.csv) medidas y reproducibles |
| OA-3 | Estimar el nivel de madurez del proceso con CMMI | Caracterización con la escala SCAMPI de las prácticas específicas de las áreas fijadas en MC-13 y MC-15 |
| OA-4 | Entregar hallazgos accionables | 100 % de los hallazgos con criterio, evidencia, impacto, riesgo y acción recomendada |

## 3. Alcance

Ver el [enunciado de trabajo](../02-gestion-29110/enunciado-trabajo.md) §3. Resumen: procesos (12207 y 29110), producto (25010, mediciones del backend),
madurez (CMMI-DEV v1.3) y auditoría estilo SCAMPI clase C. **Fuera del alcance:** certificación, *appraisal* oficial, métricas del frontend,
pruebas de carga y de penetración.

## 4. Entregables e hitos

| ID | Entregable | Hito | Fecha |
|---|---|---|---|
| E-01 | Este Charter con la matriz de calidad | Sustentación de la Unidad I | 12/04/2027 |
| E-02 | Evaluación de calidad del producto | Control de la Unidad II | 17/05/2027 |
| E-03 | Checklists de auditoría llenos | Fin de la recolección de evidencias | 20/06/2027 |
| E-04 | Registro de hallazgos y plan de acción | Comité de hallazgos | 24/06/2027 |
| E-05 | Informe final y sustentación | Sustentación final | 30/06/2027 |

## 5. Criterios de auditoría (las normas)

| Objeto | Norma o modelo | Qué se usa |
|---|---|---|
| Procesos del ciclo de vida | NTP-ISO/IEC 12207:2016 | Los 43 procesos (7 grupos) como mapa de referencia |
| Gestión e implementación | ISO/IEC 29110-5-1-2:2025, perfil Básico | Actividades PM.1–PM.4 y SI.1–SI.6 y sus productos de trabajo |
| Producto | ISO/IEC 25010:2023 | 9 características; se priorizan en la semana 6 |
| Madurez | CMMI-DEV v1.3 (con equivalencias a CMMI V3.0) | Áreas de proceso de nivel 2 y de Ingeniería (RD, TS, PI, VER, VAL) |
| Método de auditoría | SCAMPI v1.3, inspirado en la clase C | Plan, recolección de evidencias, caracterización FI/LI/PI/NI/NY, reporte |

## 6. Matriz de calidad

La matriz traduce cada criterio en **algo que se puede medir o verificar**, con una meta y un instrumento. Es el contrato de calidad de la
auditoría: Rosa la aprobó y el informe final responderá fila por fila. Versión en CSV: [`matriz-calidad.csv`](matriz-calidad.csv).

| ID | Objeto | Atributo | Métrica o evidencia | Meta | Instrumento | Sem. |
|---|---|---|---|---|---|:---:|
| MC-01 | Proceso | Cobertura de procesos (12207) | % de procesos aplicables con evidencia completa | ≥ 70 % | Mapa de procesos | 1, 12 |
| MC-02 | Proceso | Validez de las métricas (12207 6.3.7) | Fichas con fórmula y umbral; datos reproducibles | 4 fichas | `historial.py` | 2 |
| MC-03 | Proceso | Gestión del proyecto (29110 PM) | % de tareas PM con evidencia | ≥ 80 % | Checklist de gestión | 12 |
| MC-04 | Proceso | Implementación (29110 SI) | % de tareas SI con evidencia | ≥ 80 % | Checklist de ingeniería | 13 |
| MC-05 | Producto | Mantenibilidad: complejidad | Métodos con complejidad ciclomática > 10 | 0 | `medir.sh` (PMD) | 7, 14 |
| MC-06 | Producto | Mantenibilidad: modularidad | Clases con CBO > 20 | ≤ 2 | `medir.sh` (CK) | 7, 14 |
| MC-07 | Producto | Mantenibilidad: reusabilidad | Densidad de código duplicado | < 3 % | `medir.sh` (CPD) | 7, 14 |
| MC-08 | Producto | Mantenibilidad: capacidad de prueba | Cobertura de líneas / ramas | ≥ 80 % / ≥ 70 % | `medir.sh` (JaCoCo) | 7, 14 |
| MC-09 | Producto | Fiabilidad: ausencia de fallos | Pruebas automatizadas que fallan | 0 | `medir.sh` (Maven) | 7, 14 |
| MC-10 | Producto | Adecuación funcional: corrección | Defectos mayores abiertos en reglas de negocio | 0 | Inspección y pruebas | 2, 14 |
| MC-11 | Producto | Seguridad: confidencialidad | Secretos versionados en el repositorio | 0 | Revisión del repositorio | 14 |
| MC-12 | Producto | Seguridad: integridad | Advertencias SpotBugs de prioridad alta | 0 | `medir.sh` (SpotBugs) | 7, 14 |
| MC-13 | Madurez | Gestión de nivel 2 (CMMI): REQM, PP, PMC, CM, PPQA, MA | Prácticas específicas caracterizadas FI o LI | ≥ 70 % | Checklists + SCAMPI C | 11–13 |
| MC-15 | Madurez | Ingeniería de nivel 3 (CMMI): RD, TS, PI, VER, VAL | Prácticas específicas caracterizadas FI o LI | ≥ 70 % | Checklists + SCAMPI C | 11, 13, 14 |
| MC-14 | Auditoría | Calidad del informe | Hallazgos completos (criterio, evidencia, impacto, riesgo) | 100 % | Revisión cruzada | 15, 16 |

> Las metas de MC-05 a MC-08 vienen de [`niveles.json`](../../herramientas/medicion/niveles.json), donde cada umbral cita su origen.
> Ya sabemos que **dos metas no se cumplen hoy**: MC-01 (el mapa de la semana 1 da 53 % de procesos con evidencia completa, la meta es 70 %)
> y MC-10 (IN-01-D1, semana 2, es un defecto mayor abierto). La matriz no se ajusta al resultado:
> el resultado se compara con la matriz.

## 7. Riesgos principales

Ver el [plan del proyecto](../02-gestion-29110/plan-proyecto.md) §6 (RA-01 a RA-05), más **RA-06** (v1.1): quien refactoriza valora su propia refactorización
(probabilidad 3, impacto 4, exposición 12), que empata con ellos; respuesta: la valoración de la semana 9 la hace Gabriel, no Iván. Los de mayor exposición son **RA-01** (el Equipo Puente no
entrega evidencias a tiempo) y **RA-05** (falta de tiempo en semanas de evaluación), ambos con exposición 12.

## 8. Supuestos y restricciones

- El código auditado es la copia de LP2 `semana-16` (commit `c74c651`) en [`sistema-auditado/`](../../sistema-auditado/ORIGEN.md).
- La independencia del auditor: el Equipo Faro no corrige el sistema del Equipo Puente; la refactorización de la semana 8 es demostrativa.
- Las mediciones se ejecutan con las versiones fijadas de las herramientas; un cambio de versión se registra.

## 9. Esfuerzo

400 horas-persona en 16 semanas (detalle en el [plan del proyecto](../02-gestion-29110/plan-proyecto.md) §5). Sin costo monetario: las herramientas son libres.

## 10. Interesados y comunicación

| Interesado | Qué necesita saber | Medio | Frecuencia |
|---|---|---|---|
| Rosa (patrocinadora) | Avance, hallazgos críticos apenas se confirmen, informe final | Reunión de 15 min y correo | Quincenal y en cada hito |
| Equipo Puente (auditado) | Solicitudes de evidencia, entrevistas, hallazgos preliminares para validar | Correo y reunión | Semanas 11 a 15 |
| Docente del curso | Productos de cada unidad | Repositorio y sustentación | Semanas 5, 10, 15 y 16 |
| Equipo Faro | Tareas, bloqueos, decisiones | Reunión de seguimiento y registro de avance | Semanal (miércoles) |

## 11. Aprobación

| Rol | Nombre | Firma | Fecha |
|---|---|---|---|
| Patrocinadora | Rosa | Rosa | 09/04/2027 (v1.0) · 15/04/2027 (v1.1) |
| Auditora líder | Fernanda | Fernanda | 07/04/2027 |
| Docente del curso | Aprobado con observaciones en la sustentación de la Unidad I | — | 12/04/2027 |
