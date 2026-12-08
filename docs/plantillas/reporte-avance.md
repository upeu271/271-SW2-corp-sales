# Plantilla · Reporte integrado de avance

**Para qué sirve y cuándo se llena (semana 10).** Es el documento que presentas en el **control de avance** de la Unidad II. Junta en pocas
páginas tres cosas que el jurado quiere ver a la vez: cómo va el **plan** (horas planificadas y reales, desviación y decisión de PM.3 de la
ISO/IEC 29110), qué **resultados** dejó la evaluación de calidad del producto con la ISO/IEC 25010:2023 (semanas 6 a 9) y qué
**candidatos a hallazgo** y **riesgos** pasan a la Unidad III. No repite los artefactos: los enlaza y extrae su cifra principal.
Se vuelve a usar, con otras secciones, como base del informe final (semanas 15 y 16).

## Instrucciones

1. Calcula el estado del plan con tu [registro de seguimiento](registro-seguimiento.md): suma las horas planificadas y reales de las tareas **terminadas** a la fecha del reporte
   y escribe la desviación en horas y en %. Compárala con el criterio de control de tu plan (en el caso guía, replanificar si supera el 10 %).
2. Nombra la tarea con mayor desviación y su causa (sale de la columna `desviacion` del CSV, no de la memoria).
3. Escribe la evaluación PM.3 en tres partes: lectura, riesgo y **acción** (mantener, corregir o replanificar).
4. En «Resultados» pon una fila por semana de la unidad, con el enlace al artefacto y **una** cifra que lo resuma. Toda cifra que tenga una limitación va con su advertencia.
5. En «Candidatos a hallazgo» lista todo lo que podría terminar en el informe: ID provisional, descripción en una línea, de dónde sale y en qué auditoría
   de la Unidad III se confirmará. Antes de entregar, revisa que cada meta incumplida de tu matriz de calidad tenga su candidato o una razón escrita para no tenerlo.
6. Actualiza el estado de **todos** los riesgos del plan: abierto, vigilado, controlado, ocurrió (y cómo se resolvió) o no ocurrió.
7. Pide la revisión cruzada a quien no lo redactó: las cifras deben coincidir con el CSV, la matriz y los resultados de valoración.

## Plantilla

```markdown
# Reporte integrado de avance · Unidad <N>

| Campo | Valor |
|---|---|
| Producto evaluado | <entregable de la unidad y lo que incluye> |
| Base de gestión | [Plan del proyecto](<ruta>) y [registro de seguimiento](<ruta>) (PM.2–PM.3 de la ISO/IEC 29110) |
| Preparado por | <nombre (rol)>, con <nombre> · revisado por <nombre> |
| Fecha | <dd/mm/aaaa> (semana <n>) · Versión <x.y> |

## 1. Estado del plan

| Indicador | Valor |
|---|---|
| Tareas terminadas | <k> de <total> (<T-01 a T-k>) |
| Entregables cerrados | <E-01 …, con versión y semana> |
| Horas planificadas a la fecha | <suma de horas_plan de las tareas terminadas> |
| Horas reales a la fecha | <suma de horas_real> |
| Desviación acumulada del esfuerzo | **<±h> h (<±%> %)**, <dentro / fuera> del <umbral> % del criterio de control |
| Mayor desviación | <T-xx (±h): causa, tomada del CSV> |

**Evaluación (PM.3):** <lectura en una frase>. Riesgo: <qué podría empeorar>. **Acción:** <mantener / corregir / replanificar, y qué se hace>.

## 2. Resultados de la unidad

| Paso | Semana | Producto | Resultado principal |
|---|:---:|---|---|
| <Modelo de calidad> | <6> | [<archivo>](<ruta>) | <cifra o decisión clave> |
| <Medición «antes» e inventario> | <7> | [<archivo>](<ruta>) | <...> |
| <Refactorización> | <8> | [<archivo>](<ruta>) | <...> |
| <Valoración> | <9> | [<archivo>](<ruta>) | <puntaje global y su nivel; la característica más baja> |

## 3. Candidatos a hallazgo acumulados

| ID provisional | Descripción | Origen | Dónde se confirma |
|---|---|---|---|
| CH-01 | <una línea: qué no se cumple> | <artefacto, semana> | <auditoría y semana> |
| <...> | <...> | <...> | <...> |

## 4. Riesgos del proyecto

| ID | Estado | Comentario |
|---|---|---|
| RA-01 <nombre> | <Abierto · Vigilado · Controlado · Ocurrió y se resolvió · No ocurrió> | <evidencia del estado> |
| <...> | <...> | <...> |

## 5. Qué sigue

<tareas y entregables de la siguiente unidad, con semana>
```

## Ejemplo lleno: caso guía

Resumen fiel de [`proyecto/07-avance/reporte-avance-u2.md`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-10/proyecto/07-avance/reporte-avance-u2.md)
(rama `semana-10`). Producto evaluado: E-02 Evaluación de calidad del producto. Preparado por Fernanda (gerente del proyecto), con Julia.
17/05/2027 (semana 10) · Versión 1.0.

**1. Estado del plan**

| Indicador | Valor |
|---|---|
| Tareas terminadas | 9 de 16 (T-01 a T-09); T-10 es el propio reporte |
| Entregables cerrados | E-01 Charter (v1.1, semana 5) · E-02 Evaluación de calidad (semana 9) |
| Horas planificadas / reales a la fecha | 225 / 244 |
| Desviación acumulada | **+19 h (+8.4 %)**, dentro del 10 % que el equipo acepta sin replanificar |
| Mayor desviación | T-08 refactorización (+6 h): la medición «después» obligó a una corrección adicional |

**Evaluación (PM.3):** el equipo trabaja de forma sostenida un poco por encima del plan; la desviación crece en las semanas técnicas (T-07, T-08).
**Acción:** para la Unidad III las entrevistas se preparan una semana antes (respuesta al riesgo RA-01).

**2. Resultados de la Unidad II**

| Paso | Semana | Resultado principal |
|---|:---:|---|
| Modelo de calidad | 6 | 4 características priorizadas por pares: adecuación funcional, seguridad, fiabilidad y mantenibilidad |
| Medición «antes» e inventario | 7 | 11 code smells; complejidad baja (CC máx. 7), acoplamiento alto (6 clases con CBO > 20) |
| Refactorización | 8 | 11 → 6 smells, duplicación 0 %, 124 pruebas en verde antes y después |
| Valoración | 9 | Calidad global **6.05 (mínimamente aceptable)**; seguridad 3.33 (inaceptable) |

**3. Candidatos a hallazgo:** siete, de CH-01 (sin aseguramiento de la calidad independiente, 12207 7.2.3) a CH-07 (cobertura de ramas de 60.3 %
frente a la meta de 70 %), cada uno con su origen y la auditoría de la Unidad III donde se confirmará (S12, S13–S14 o S14).

**4. Riesgos:** RA-01 abierto (aún no se pidió evidencia al Equipo Puente); RA-02 **ocurrió y se resolvió** (CK exigía JDK 25 o superior, documentado
en `medir.sh`); RA-03 y RA-06 controlados; RA-04 no ocurrió (124 pruebas en verde); RA-05 vigilado (+8.4 %).

> El registro de seguimiento del caso, cerrado el 19/05/2027 con T-10 incluida, da **10 de 16 tareas, 250 / 267 h y +6.8 %**: el reporte y el
> seguimiento no se contradicen, miden en fechas distintas. Escribe siempre **a qué fecha** corresponde cada cifra.
