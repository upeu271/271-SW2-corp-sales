# Enunciado de trabajo · Auditoría de calidad y madurez del Sistema de Ventas

| Campo | Valor |
|---|---|
| Producto de trabajo (ISO/IEC 29110-5-1-2) | Enunciado de trabajo (*Statement of Work*): entrada del proceso de Gestión del Proyecto (PM.1) |
| Cliente | Rosa, gerente del Minimarket El Puente |
| Proveedor | Equipo Faro (auditores) |
| Recolectado por | Fernanda y Julia, con la información base del [problema de la auditoría](../00-equipo/problema-auditoria.md) |
| Fecha | 31/03/2027 (semana 3) · Versión 1.0 |

## 1. Descripción del producto a entregar

Un **informe de auditoría de calidad y madurez** del Sistema de Ventas, en formato APA 7 (Word y PDF), con hallazgos sustentados en evidencia,
análisis de impacto y riesgo y un **plan de acción** priorizado, más su sustentación oral ante la patrocinadora.

## 2. Objetivo

Que la patrocinadora decida, con información objetiva, si amplía el Sistema de Ventas a una segunda tienda y qué debe corregirse antes.

## 3. Alcance

| Incluye | No incluye |
|---|---|
| Procesos del ciclo de vida del proyecto (NTP-ISO/IEC 12207:2016) | Procesos de la organización fuera del proyecto (compras, recursos humanos) |
| Gestión del proyecto e implementación de software (ISO/IEC 29110-5-1-2:2025, perfil Básico) | Certificación formal en la ISO/IEC 29110 |
| Calidad del producto (ISO/IEC 25010:2023), con mediciones del **backend** | Métricas de código del frontend Angular (limitación declarada) |
| Madurez estimada con CMMI-DEV v1.3 (Ingeniería y Gestión de Proyectos) | Un *appraisal* oficial con calificación (requiere un líder certificado: SCAMPI clase A) |
| Auditoría con un método inspirado en SCAMPI **clase C** | Pruebas de carga y de penetración |
| Refactorización demostrativa de hasta 3 code smells priorizados | Corrección de todos los defectos encontrados (es responsabilidad del Equipo Puente) |

## 4. Fuentes de información base (recolectadas)

| Fuente | Qué aporta | Acceso |
|---|---|---|
| Código del sistema | Producto a medir | [`sistema-auditado/`](../../sistema-auditado/ORIGEN.md) |
| Historial de git de LP2 | Proceso de construcción (57 commits) | [upeu271/271-LP2-corp-sales](https://github.com/upeu271/271-LP2-corp-sales) |
| Artefactos de gestión de SW1 | Charter, requerimientos, cambios, Scrum, OpenUP, pruebas | [upeu271/271-SW1-corp-sales](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-16/proyecto) |
| Entrevistas | Afirmaciones del Equipo Puente y de la patrocinadora | Se programan en la Unidad 3 |

## 5. Entregables

| ID | Entregable | Semana | Criterio de aceptación |
|---|---|:---:|---|
| E-01 | Project Charter de la auditoría con matriz de calidad | 4 (corregido en 5) | Aprobado por la patrocinadora y el docente |
| E-02 | Evaluación de calidad del producto (modelo, mediciones, code smells, refactorización, valoración) | 9 (control en 10) | Cada cifra reproducible con `medir.sh` |
| E-03 | Checklists de auditoría de gestión, ingeniería y producto, llenos con evidencias | 12–14 | Cada valoración con su evidencia enlazada |
| E-04 | Registro de hallazgos con impacto, riesgo y plan de acción | 15 | Cada hallazgo con criterio incumplido y evidencia |
| E-05 | Informe final de auditoría (APA 7, Word y PDF) y sustentación | 16 | Cumple la rúbrica del curso y APA 7 |

## 6. Restricciones y supuestos

- **Tiempo:** 16 semanas (15/03/2027 a 04/07/2027); 4 h de clase + 1 h autónoma por integrante y semana, más 2 h de trabajo de equipo.
- **Independencia:** el equipo auditor no modifica los artefactos del Equipo Puente; la refactorización se hace sobre la copia `sistema-auditado/`.
- **Confidencialidad:** los hallazgos describen procesos y productos, no personas.
- **Supuesto:** el Equipo Puente responderá las entrevistas y solicitudes de evidencia en un plazo de 3 días hábiles.
