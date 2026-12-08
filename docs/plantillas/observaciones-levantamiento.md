# Plantilla · Observaciones y su levantamiento

**Para qué sirve y cuándo se llena (semana 5).** Registra cada observación que recibe un producto en una evaluación (sustentación, revisión
del docente o de un equipo par) y deja escrito **cómo se levantó**: qué se corrigió, en qué versión, quién lo hizo y quién lo verificó.
Se empieza a llenar **durante** la sustentación de la Unidad I (el relator anota cada observación literal) y se completa en las 48 horas
siguientes, al publicar la versión 1.1 del Project Charter. Sirve igual en las evaluaciones de las semanas 10, 15 y 16.

## Instrucciones

1. Durante la sustentación, el relator anota cada observación **literal**, con su origen (docente, equipo par, cliente). Nadie la discute en ese momento.
2. Después, clasifica la severidad: **Mayor** si, sin corregirla, el resultado deja de ser confiable (meta no verificable, conflicto de independencia,
   cifra que cambia una conclusión); **Menor** si el resultado sigue siendo válido (inconsistencia de texto, sección faltante, comunicación).
3. Decide si cambia el **alcance** o un **entregable**. Si lo cambia, registra la solicitud de cambio y su aprobación por el cliente.
4. Corrige el artefacto, sube su versión (1.0 → 1.1) y escribe en la columna «Cómo se levantó» qué cambió y dónde.
5. Pide la revisión cruzada a un integrante distinto del responsable y cierra el estado: *Levantada*, *No procede* (con evidencia) o *Pendiente* (con fecha).
6. Si usas el [CSV](csv/observaciones.csv) (UTF-8, separado por comas, abre en Excel), el `.md` es la vista y el CSV la fuente.

## Plantilla

```markdown
# Observaciones de la <evaluación> · <producto>

| Campo | Valor |
|---|---|
| Artefacto evaluado | <enlace al artefacto> (versión <x.y>) |
| Evaluación | <sustentación de la Unidad N>, <dd/mm/aaaa> · <minutos de exposición> + <minutos de preguntas> |
| Observaciones de | <docente, equipo evaluador par, cliente> |
| Registró | <nombre del relator> |

## Observaciones y cómo se levantaron

| ID | Observación (literal) | Origen | Severidad | ¿Cambia alcance? | Cómo se levantó (versión) | Responsable | Verificó | Estado |
|---|---|---|---|:---:|---|---|---|---|
| OU<N>-01 | <texto tal como lo dijo el jurado> | <Docente / Equipo par / Cliente> | <Mayor / Menor> (<tipo>) | <Sí / No> | <qué se cambió y en qué sección> (v<x.y>) | <nombre> | <nombre> | <Levantada / No procede / Pendiente> |
| OU<N>-02 | <...> | <...> | <...> | <...> | <...> | <...> | <...> | <...> |

**Resultado:** <aprobado / aprobado con observaciones / desaprobado>. Las observaciones quedan levantadas en <enlace a la versión> del <dd/mm/aaaa>.

**Decisión sobre el alcance:** <ninguna observación cambia el alcance / la observación OU<N>-xx cambia <...>: solicitud de cambio <enlace>>.

## Lección

<qué revisarán en adelante para que no se repitan las observaciones mayores>
```

## Ejemplo lleno: caso guía

Resumen de [`proyecto/03-charter/observaciones-u1.md`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-05/proyecto/03-charter/observaciones-u1.md)
(rama `semana-05`). Artefacto evaluado: Project Charter v1.0 con la matriz de calidad, el plan del proyecto y el proceso SI. Sustentación del
12/04/2027, 15 minutos + 10 de preguntas. Observaciones del docente y de un equipo evaluador par; registró Julia.

| ID | Observación | Origen | Severidad | Cómo se levantó (v1.1) |
|---|---|---|---|---|
| OU1-01 | OA-2 cita «las 12 filas de producto y proceso», pero la matriz tiene 14 | Docente | Menor (inconsistencia interna) | OA-2 cita las 8 filas de producto, MC-05 a MC-12 |
| OU1-02 | MC-13 «≥ 70 % de las prácticas revisadas» no dice qué prácticas | Equipo par | **Mayor** (meta no verificable) | MC-13 fija REQM, PP, PMC, CM, PPQA y MA; se agrega MC-15 con RD, TS, PI, VER y VAL |
| OU1-03 | No dice cuánto cuesta la auditoría ni quién recibe qué información | Docente | Menor | Nuevas secciones «Esfuerzo» (400 horas-persona) e «Interesados y comunicación» |
| OU1-04 | Iván diseña la matriz de valoración y ejecuta la refactorización que se valora con ella | Equipo par | **Mayor** (independencia) | La valoración (T-09) la hacen Gabriel y Julia; nuevo riesgo RA-06; plan del proyecto v1.1 |
| OU1-05 | El guion advertía que el *lead time* de 18.1 min no es válido, pero la diapositiva mostraba la cifra sola | Docente | Menor (comunicación) | Toda cifra no válida va escrita junto con su advertencia (OBS-01), en la lámina y en el informe |

**Resultado:** aprobado con observaciones; las cinco quedan levantadas en el
[Charter v1.1](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-05/proyecto/03-charter/project-charter.md) del 14/04/2027,
que la patrocinadora volvió a firmar el 15/04/2027 porque cambió la matriz de calidad.

**Lección del equipo:** las dos observaciones mayores no son de formato. Antes de entregar, preguntarse *¿esta meta podría salir mal?* y
*¿alguien está evaluando su propio trabajo?*

> El registro del caso guía no tiene las columnas «¿Cambia alcance?», «Verificó» y «Estado»: la plantilla las agrega para que el levantamiento
> sea verificable. En el caso, ninguna observación cambió el alcance y las cinco quedaron levantadas.
