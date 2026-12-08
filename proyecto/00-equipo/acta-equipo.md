# Acta de conformación del equipo auditor

| Campo | Valor |
|---|---|
| Proyecto integrador | Auditoría de calidad y madurez del Sistema de Ventas del Minimarket El Puente |
| Ruta del proyecto | **Auditoría** (la otra ruta, desarrollo, construye un sistema aplicando las normas) |
| Equipo | **Equipo Faro** |
| Curso | Ingeniería de Software II · UPeU · Semestre 2027-1 |
| Fecha de conformación | 15/03/2027 (semana 1) |
| Repositorio del equipo | `upeu271/271-SW2-corp-sales` (caso guía) |
| Versión | 1.0 |

> El minimarket, la patrocinadora y los integrantes son **ficticios**: es el caso guía del curso.
> El sistema auditado, en cambio, es **real**: es el código de [`sistema-auditado/`](../../sistema-auditado/ORIGEN.md).

## 1. Qué vamos a auditar

| Elemento | Dónde está la evidencia |
|---|---|
| **Producto**: el Sistema de Ventas (backend Spring Boot, frontend Angular, despliegue con Docker) | `sistema-auditado/` (instantánea de LP2, rama `semana-16`, commit `c74c651`) |
| **Proceso de construcción**: cómo se programó, semana a semana | Historial de git de [`upeu271/271-LP2-corp-sales`](https://github.com/upeu271/271-LP2-corp-sales) (ramas `semana-01` a `semana-16`) |
| **Gestión del proyecto**: Charter, requerimientos, cambios, Scrum, OpenUP, pruebas | Artefactos del Equipo Puente en [`upeu271/271-SW1-corp-sales`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-16/proyecto) (rama `semana-16`) |

El **equipo auditado** es el Equipo Puente (Ana, Bruno, Carla, Diego y Elena), que gestionó el proyecto en Ingeniería de Software I.
La **patrocinadora de la auditoría** es Rosa, gerente del minimarket, que quiere saber si puede confiar en el sistema y en el equipo
antes de ampliarlo a una segunda tienda.

## 2. Integrantes, fortalezas y rol en la auditoría

| Integrante | Fortaleza declarada | Quiere aprender | Rol en la auditoría |
|---|---|---|---|
| Fernanda | Organización y comunicación con el cliente | Dirigir entrevistas de auditoría | **Auditora líder**: plan, entrevistas, informe |
| Gabriel | Java y herramientas de construcción (Maven) | Interpretar métricas de código | **Responsable de métricas y herramientas**: `medir.sh`, reportes |
| Helena | Lectura de normas y modelado de procesos | Evaluar la madurez con CMMI | **Responsable de procesos**: 12207 y 29110 |
| Iván | Pruebas y revisión de código | Refactorizar con seguridad | **Responsable del producto**: 25010, code smells y refactorización |
| Julia | Redacción y formato | Escribir un informe técnico en APA 7 | **Responsable de la documentación** y del registro de evidencias |

## 3. Propósito del equipo

Evaluar con evidencia —no con opiniones— la calidad de los procesos, la calidad del producto y la madurez del proyecto
Sistema de Ventas, aplicando la NTP ISO/IEC 12207, la ISO/IEC 29110, la ISO/IEC 25010 y CMMI, y entregar a la patrocinadora
un informe de auditoría con hallazgos, riesgos y un plan de acción que pueda ejecutar.

## 4. Acuerdos de trabajo

1. **Reunión semanal** de 30 minutos, los miércoles a las 19:00 (virtual), además de la sesión de clase.
2. **Toda afirmación lleva su evidencia**: un enlace a un archivo, un commit o un reporte guardado en `proyecto/`. Sin evidencia, no se escribe.
3. **Las cifras salen de un script**: ninguna métrica se escribe a mano; se copia del reporte que generó `medir.sh` o `historial.py`.
4. **Entregas internas**: cada artefacto se sube a más tardar el sábado a las 20:00 para que otro integrante lo revise.
5. **Revisión cruzada**: ningún artefacto se da por terminado sin la revisión de otro integrante (pull request aprobado).
6. **Independencia**: quien construyó o refactorizó algo no audita ese mismo elemento.
7. **Desacuerdos**: se discuten con datos; si no hay consenso en 10 minutos, decide la auditora líder y se anota en el acta.
8. **Confidencialidad y respeto**: los hallazgos describen hechos del proceso o del producto, nunca juicios sobre personas.

## 5. Herramientas

| Necesidad | Herramienta |
|---|---|
| Repositorio y revisión | GitHub (ramas y pull requests) |
| Documentos y registros | Markdown y CSV en el repositorio; Word para el informe APA 7 |
| Medición de código | PMD, CPD, Checkstyle, SpotBugs, CK y JaCoCo (con `herramientas/medicion/medir.sh`) |
| Métricas de proceso | Historial de git (con `herramientas/medicion/historial.py`) |
| Diagramas | Mermaid (como código, en el repositorio) |

## 6. Firmas de conformidad

| Integrante | Conforme | Fecha |
|---|:---:|---|
| Fernanda | ✔ | 15/03/2027 |
| Gabriel | ✔ | 15/03/2027 |
| Helena | ✔ | 15/03/2027 |
| Iván | ✔ | 15/03/2027 |
| Julia | ✔ | 15/03/2027 |
