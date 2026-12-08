# Plantilla · Project Charter

**Para qué sirve y cuándo se llena (semana 4).** El Project Charter es el documento con el que el patrocinador **autoriza** el proyecto y fija
el compromiso: para qué se hace, qué se logrará y cómo se sabrá, qué entra y qué no, contra qué normas se trabaja, qué se entrega y cuándo, y qué
calidad se garantiza (la matriz de calidad). Sirve para las dos rutas: en la de **auditoría** autoriza evaluar un proyecto existente y sus criterios
son las normas; en la de **desarrollo** autoriza construir un sistema y sus criterios son los de aceptación. Se llena en la semana 4 (versión 1.0),
se sustenta y corrige en la semana 5 (versión 1.1) y se actualiza con nueva versión si cambia el alcance o una meta.

## Instrucciones

1. Copia la plantilla a `proyecto/03-charter/project-charter.md` en el repositorio de tu equipo y reemplaza cada `<...>`.
2. Parte de lo que ya tienes: el enunciado de trabajo, el plan del proyecto y el problema. Enlázalos en el encabezado y **no copies** su contenido:
   resume y cita.
3. Cada objetivo lleva un **indicador de éxito** que se pueda decidir con un sí o un no al final del semestre.
4. El alcance lleva **exclusiones** explícitas (al menos tres). Lo que no se excluye por escrito, alguien lo reclamará después.
5. Escribe cada norma con su **versión** exacta, tal como aparece en [fuentes](../curso/fuentes.md).
6. La sección 6 es la matriz de calidad: llénala con la [plantilla de matriz de calidad](matriz-calidad.md) y pon aquí la tabla resumida.
7. Borra la columna o las filas que no correspondan a tu ruta y pide la aprobación del patrocinador (firma, acta o comentario en el pull request).

## Plantilla

```markdown
# Project Charter · <nombre del proyecto>

| Campo | Valor |
|---|---|
| Proyecto | <nombre completo> |
| Ruta | <Auditoría / Desarrollo> |
| Patrocinador(a) | <nombre y cargo> |
| Equipo | <nombre del equipo>: <integrante (rol)>, <integrante (rol)>, ... |
| Base | [Enunciado de trabajo](<ruta>) · [Plan del proyecto](<ruta>) · [Problema](<ruta>) |
| Fecha | <dd/mm/aaaa> (semana 4) · Versión 1.0 |

## 1. Propósito y justificación

<Qué decisión o necesidad del patrocinador resuelve el proyecto y por qué ahora. 3 a 5 líneas.>

## 2. Objetivos

| ID | Objetivo | Indicador de éxito |
|---|---|---|
| <OA-1 / OS-1> | <qué se determinará (auditoría) o qué permitirá el sistema (desarrollo)> | <dato que dirá si se cumplió> |
| <OA-2> | <...> | <...> |

## 3. Alcance

| Incluye | No incluye (exclusiones) |
|---|---|
| <objeto o función incluida> | <lo que no se evaluará o construirá> |
| <...> | <...> |

## 4. Entregables e hitos

| ID | Entregable | Hito | Fecha |
|---|---|---|---|
| E-01 | Este Charter con la matriz de calidad | Sustentación de la Unidad I | <dd/mm/aaaa> |
| E-02 | <...> | <...> | <dd/mm/aaaa> |

## 5. Criterios

<!-- Auditoría: criterios de auditoría = las normas. Desarrollo: normas que se aplican + criterios de aceptación del sistema. -->

| Objeto | Norma, modelo o criterio | Qué se usa |
|---|---|---|
| Procesos del ciclo de vida | NTP-ISO/IEC 12207:2016 | <...> |
| Gestión e implementación | ISO/IEC 29110-5-1-2:2025, perfil Básico | <PM.1–PM.4, SI.1–SI.6> |
| Producto | ISO/IEC 25010:2023 | <características priorizadas> |
| Madurez | CMMI-DEV v1.3 | <áreas de proceso> |
| <Método de auditoría o aceptación> | <SCAMPI v1.3 clase C / pruebas de aceptación> | <...> |

## 6. Matriz de calidad

<Una o dos líneas: la matriz es el contrato de calidad; el informe final responderá fila por fila.> Versión en CSV: [`matriz-calidad.csv`](matriz-calidad.csv).

| ID | Objeto | Atributo | Métrica o evidencia | Meta | Instrumento | Sem. |
|---|---|---|---|---|---|:---:|
| MC-01 | <Proceso / Producto / Madurez> | <...> | <...> | <...> | <...> | <...> |

> <Filas que ya sabes que están en rojo y por qué. La matriz no se ajusta al resultado.>

## 7. Riesgos principales

<Cita los riesgos de mayor exposición del plan del proyecto (ID, descripción, exposición) en lugar de copiar el registro completo.>

## 8. Supuestos y restricciones

- <supuesto o restricción verificable>
- <...>

## 9. Aprobación

| Rol | Nombre | Firma | Fecha |
|---|---|---|---|
| Patrocinador(a) | <nombre> | <firma o enlace al comentario> | <dd/mm/aaaa> |
| <Gerente del proyecto / auditor(a) líder> | <nombre> | <firma> | <dd/mm/aaaa> |
| Docente del curso | (revisión en la sustentación de la Unidad I) | — | <dd/mm/aaaa> |
```

**Lista de verificación antes del pull request**

- [ ] El encabezado enlaza al enunciado de trabajo, al plan y al problema.
- [ ] Cada objetivo tiene un indicador que se decide con un dato.
- [ ] Hay al menos tres exclusiones escritas.
- [ ] Cada norma lleva su versión exacta (12207:2016, 29110-5-1-2:2025, 25010:2023, CMMI-DEV v1.3).
- [ ] Las fechas de los entregables coinciden con el enunciado de trabajo y el plan.
- [ ] La matriz de calidad está en el §6 y en su CSV, con las mismas filas.
- [ ] El patrocinador aprobó y hay versión y fecha.

## Ejemplo lleno: caso guía

Resumen del [Project Charter del Equipo Faro](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-04/proyecto/03-charter/project-charter.md)
(rama `semana-04`, versión 1.0, 07/04/2027):

| Sección | Valor en el caso guía |
|---|---|
| Proyecto | Auditoría de calidad y madurez del Sistema de Ventas del Minimarket El Puente |
| Patrocinadora | Rosa, gerente, que debe decidir si lleva el sistema a una segunda tienda |
| Objetivos | **OA-1** procesos ejecutados con evidencia · **OA-2** calidad del producto con la 25010:2023 · **OA-3** madurez con CMMI · **OA-4** hallazgos accionables (100 % con criterio, evidencia, impacto, riesgo y acción) |
| Alcance | Procesos (12207 y 29110), producto (25010, mediciones del backend), madurez (CMMI-DEV v1.3), auditoría estilo SCAMPI clase C |
| Exclusiones | Certificación, *appraisal* oficial, métricas del frontend, pruebas de carga y de penetración |
| Entregables | E-01 Charter (12/04/2027) · E-02 evaluación del producto (17/05) · E-03 checklists llenos (20/06) · E-04 hallazgos y plan de acción (24/06) · E-05 informe final y sustentación (30/06) |
| Criterios de auditoría | NTP-ISO/IEC 12207:2016 · ISO/IEC 29110-5-1-2:2025 perfil Básico · ISO/IEC 25010:2023 · CMMI-DEV v1.3 (nivel 2 y RD, TS, PI, VER, VAL) · SCAMPI v1.3 inspirado en la clase C |
| Matriz de calidad | 14 filas, MC-01 a MC-14 (ver la [plantilla de matriz de calidad](matriz-calidad.md)); dos metas ya en rojo: MC-01 (53 % frente a 70 %) y MC-10 (IN-01-D1) |
| Riesgos | RA-01 y RA-05, exposición 12, del plan del proyecto |
| Supuestos | Código de LP2 `semana-16` (commit `c74c651`); el auditor no corrige el sistema auditado; versiones de herramientas fijadas |
| Aprobación | Fernanda 07/04/2027 · Rosa 09/04/2027 · docente en la sustentación del 12/04/2027 |

> La organización, la patrocinadora y los integrantes son ficticios; el sistema auditado es real.
