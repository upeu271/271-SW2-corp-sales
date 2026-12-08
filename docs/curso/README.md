# Ingeniería de Software II · Sistema de Ventas

<!-- Archivo generado por curso/generar.mjs a partir de curso/calendario.json. No lo edites a mano. -->

Curso de 16 semanas en el que **evalúas la calidad y la madurez** de un proyecto de software real:
sus procesos con la NTP ISO/IEC 12207 y la ISO/IEC 29110, su producto con la ISO/IEC 25010 y su madurez con CMMI,
hasta auditar su ciclo de vida con el método SCAMPI. El caso guía es el **Sistema de Ventas** que se programó en
Lenguaje de Programación II y se gestionó en Ingeniería de Software I; sus artefactos de auditoría crecen semana a semana.

| Dato | Valor |
|---|---|
| Semestre | 2027-1 (EP Ingeniería de Sistemas, ciclo 7) |
| Duración de cada sesión | **4 horas académicas** (2 h teoría + 2 h práctica) |
| Trabajo autónomo por semana | 1 h autónoma |
| Competencia general | Carácter y aprendizaje autónomo |
| Explicaciones interactivas | [Portada interactiva](https://upeu271.github.io/271-SW2-corp-sales/interactivo/) |
| Plantillas de artefactos | [Plantillas](../plantillas/README.md) |
| Meditaciones | [Las 16 meditaciones del curso](../meditaciones.md) |

> [!NOTE]
> Las fechas, la duración y la URL de Pages se cambian **solo** en `curso/calendario.json`.
> Después ejecuta `node curso/generar.mjs` desde la raíz para actualizar este índice, el README, la portada y las guías.

## Cómo se usa

1. Cada semana tiene una **rama** con los artefactos del caso guía tal como quedan al final de esa sesión. Las ramas son acumulativas.
2. Sigue la **guía** de la semana: primero trabajas sobre el caso guía y después aplicas lo mismo a **tu proyecto**.
3. Abre la **explicación interactiva** para recorrer la teoría con diagramas, simuladores y un mini-quiz.

```bash
git fetch origin
git switch semana-02            # artefactos del caso guía al final de la semana 2
git diff semana-02 semana-03    # qué artefactos se agregaron o cambiaron en la semana 3
```

## Calendario

| Sem | Unidad | Fechas | Tema | Rama | Guía | Explicación | Meditación |
|:---:|:---:|---|---|---|---|---|---|
| 1 | U1 | 15/03–21/03/2027 | NTP ISO/IEC 12207: modelamiento de procesos del ciclo de vida del software | [`semana-01`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-01) | [Guía](sesiones/semana-01-iso12207-modelamiento-procesos.md) | [Interactiva](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-01/) | [De corazón, aunque nadie revise](meditaciones/semana-01.md) |
| 2 | U1 | 22/03–28/03/2027 | NTP ISO/IEC 12207: métricas de proceso e instrumentos de aseguramiento de la calidad | [`semana-02`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-02) | [Guía](sesiones/semana-02-iso12207-metricas-aseguramiento.md) | [Interactiva](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-02/) | [Balanzas justas](meditaciones/semana-02.md) |
| 3 | U1 | 29/03–04/04/2027 | ISO/IEC 29110: Gestión del Proyecto | [`semana-03`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-03) | [Guía](sesiones/semana-03-iso29110-gestion-proyecto.md) | [Interactiva](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-03/) | [Calcular antes de construir](meditaciones/semana-03.md) |
| 4 | U1 | 05/04–11/04/2027 | ISO/IEC 29110: Implementación de Software (ingeniería) | [`semana-04`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-04) | [Guía](sesiones/semana-04-iso29110-implementacion-software.md) | [Interactiva](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-04/) | [Sobre la roca, antes de la lluvia](meditaciones/semana-04.md) |
| 5 | U1 | 12/04–18/04/2027 | **Evaluación de la Unidad I** | [`semana-05`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-05) | [Guía](sesiones/semana-05-evaluacion-unidad-1.md) | [Interactiva](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-05/) | [El oído que escucha la corrección](meditaciones/semana-05.md) |
| 6 | U2 | 19/04–25/04/2027 | ISO/IEC 25010: modelo de calidad, características internas y externas | [`semana-06`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-06) | [Guía](sesiones/semana-06-iso25010-modelo-calidad.md) | [Interactiva](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-06/) | [Lo primero, primero](meditaciones/semana-06.md) |
| 7 | U2 | 26/04–02/05/2027 | ISO/IEC 25010: métricas de código fuente y code smells | [`semana-07`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-07) | [Guía](sesiones/semana-07-iso25010-metricas-code-smells.md) | [Interactiva](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-07/) | [Examinar nuestros caminos](meditaciones/semana-07.md) |
| 8 | U2 | 03/05–09/05/2027 | ISO/IEC 25010: criterios de valoración y refactorización | [`semana-08`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-08) | [Guía](sesiones/semana-08-iso25010-valoracion-refactorizacion.md) | [Interactiva](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-08/) | [Renovar por dentro y comprobarlo](meditaciones/semana-08.md) |
| 9 | U2 | 10/05–16/05/2027 | ISO/IEC 25010: evaluación del software y documentación de resultados | [`semana-09`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-09) | [Guía](sesiones/semana-09-iso25010-evaluacion-resultados.md) | [Interactiva](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-09/) | [Hablar verdad con el prójimo](meditaciones/semana-09.md) |
| 10 | U2 | 17/05–23/05/2027 | **Evaluación de la Unidad II** | [`semana-10`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-10) | [Guía](sesiones/semana-10-evaluacion-unidad-2.md) | [Interactiva](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-10/) | [A mitad del camino](meditaciones/semana-10.md) |
| 11 | U3 | 24/05–30/05/2027 | CMMI: niveles de madurez y áreas de proceso de Ingeniería | [`semana-11`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-11) | [Guía](sesiones/semana-11-cmmi-niveles-ingenieria.md) | [Interactiva](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-11/) | [Avanzar hacia la madurez, un nivel a la vez](meditaciones/semana-11.md) |
| 12 | U3 | 31/05–06/06/2027 | SCAMPI: auditoría del ciclo de vida · gestión del proyecto | [`semana-12`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-12) | [Guía](sesiones/semana-12-scampi-auditoria-gestion.md) | [Interactiva](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-12/) | [Juzgar sin mirar a quién](meditaciones/semana-12.md) |
| 13 | U3 | 07/06–13/06/2027 | SCAMPI: auditoría del ciclo de vida · ingeniería | [`semana-13`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-13) | [Guía](sesiones/semana-13-scampi-auditoria-ingenieria.md) | [Interactiva](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-13/) | [Oír antes de responder](meditaciones/semana-13.md) |
| 14 | U3 | 14/06–20/06/2027 | SCAMPI: auditoría del software | [`semana-14`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-14) | [Guía](sesiones/semana-14-scampi-auditoria-software.md) | [Interactiva](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-14/) | [Pesas justas, inventario que cuadra](meditaciones/semana-14.md) |
| 15 | U3 | 21/06–27/06/2027 | **Evaluación de la Unidad III** | [`semana-15`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-15) | [Guía](sesiones/semana-15-evaluacion-unidad-3.md) | [Interactiva](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-15/) | [Las heridas del amigo fiel](meditaciones/semana-15.md) |
| 16 | U3 | 28/06–04/07/2027 | **Proyecto integrador: examen teórico y sustentación** | [`semana-16`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-16) | [Guía](sesiones/semana-16-proyecto-integrador-sustentacion.md) | [Interactiva](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-16/) | [Acabar la carrera](meditaciones/semana-16.md) |

Unidades: U1 Calidad en los procesos de desarrollo de software · U2 Calidad del software con ISO/IEC 25010 · U3 Modelo de madurez y desarrollo de la auditoría.

## Práctica y trabajo autónomo (sílabo)

| Sem | Contenido | Práctica | Actividad autónoma |
|:---:|---|---|---|
| 1 | NTP ISO/IEC 12207: modelamiento de procesos del ciclo de vida del software | Lectura del estándar y discusión | Organización del grupo de trabajo |
| 2 | NTP ISO/IEC 12207: métricas de proceso e instrumentos de aseguramiento de la calidad | Identificar métricas de proceso (defectos, lead time, cycle time) y elaborar revisiones, inspecciones y checklist | Determinar el problema a resolver |
| 3 | ISO/IEC 29110: Gestión del Proyecto | Formulación de un proyecto (Project Charter) | Recolección de la información base (enunciado de trabajo) |
| 4 | ISO/IEC 29110: Implementación de Software (ingeniería) | Diseño del proceso de desarrollo en base a la ISO/IEC 29110 | Elaborar el Project Charter del proyecto del semestre |
| 5 | **Evaluación de la Unidad I** | Examen teórico + exposición del Project Charter | Levantamiento de observaciones |
| 6 | ISO/IEC 25010: modelo de calidad, características internas y externas | Establecer un modelo y priorizar los atributos de calidad del caso | Desarrollo del proyecto del semestre |
| 7 | ISO/IEC 25010: métricas de código fuente y code smells | Establecer niveles y métricas; identificar code smells (duplicación, alta complejidad, acoplamiento y cohesión) asociados a la mantenibilidad | Desarrollo del proyecto del semestre |
| 8 | ISO/IEC 25010: criterios de valoración y refactorización | Establecer formatos y criterios de evaluación; priorizar la refactorización según su impacto en la deuda técnica | Desarrollo del proyecto del semestre |
| 9 | ISO/IEC 25010: evaluación del software y documentación de resultados | Tomar medidas y valorar los resultados del caso | Desarrollo del proyecto del semestre |
| 10 | **Evaluación de la Unidad II** | Examen teórico + control de avance del proyecto integrador | Levantamiento de observaciones |
| 11 | CMMI: niveles de madurez y áreas de proceso de Ingeniería | Lectura y discusión; identificar Solución Técnica (TS), Integración de Producto (PI) y Verificación (VER) | Desarrollo del proyecto del semestre |
| 12 | SCAMPI: auditoría del ciclo de vida · gestión del proyecto | Checklist de auditoría de gestión en base a la ISO/IEC 29110 | Desarrollo del proyecto del semestre |
| 13 | SCAMPI: auditoría del ciclo de vida · ingeniería | Checklist de auditoría de ingeniería en base a la ISO/IEC 29110 | Desarrollo del proyecto del semestre |
| 14 | SCAMPI: auditoría del software | Checklist de auditoría en base a la ISO/IEC 25010, con criterios de mantenibilidad (code smells corregidos y deuda técnica gestionada) | Desarrollo del proyecto del semestre |
| 15 | **Evaluación de la Unidad III** | Evaluación práctica de un caso: identificar hallazgos y analizar su impacto y riesgos | Preparación de la sustentación final |
| 16 | **Proyecto integrador: examen teórico y sustentación** | Examen teórico + sustentación del resultado del proyecto integrador | Levantamiento de observaciones |
