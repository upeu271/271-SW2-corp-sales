# Plantilla · Guion de sustentación

**Para qué sirve y cuándo se llena (semana 5).** Reparte el tiempo de la sustentación entre **todos** los integrantes, dice qué archivo del
repositorio se muestra en cada bloque y prepara las preguntas probables del jurado con su respuesta corta. Se llena antes de la sustentación
de la Unidad I (Project Charter con la matriz de calidad) y se reutiliza, con otros bloques, en las semanas 10, 15 y 16.

## Instrucciones

1. Escribe el producto que sustentas y el tiempo disponible (en la Unidad I: 15 minutos de exposición y 10 de preguntas).
2. Divide la exposición en bloques de 1 a 3 minutos. Cada integrante tiene al menos un bloque y un **suplente**: quien hizo la revisión cruzada de ese artefacto.
3. En «Qué se muestra» pon un archivo del repositorio (con su sección), no una diapositiva. Si una cifra tiene una limitación, escríbela en «Qué se dice».
4. Prepara al menos cuatro preguntas probables con una respuesta corta que cite evidencia, y asigna quién responde.
5. Ensaya con cronómetro al menos una vez; ajusta los bloques si alguno se pasa más de 30 segundos.

## Plantilla

```markdown
# Guion de sustentación · Unidad <N>

| Campo | Valor |
|---|---|
| Producto sustentado | <producto de la unidad y sus bases> |
| Fecha | <dd/mm/aaaa> (semana <n>) · <minutos de exposición> + <minutos de preguntas> |
| Preparado por | <nombres> |

| Min | Quién (suplente) | Qué se dice | Qué se muestra |
|:---:|---|---|---|
| 0–1 | <nombre> (<suplente>) | <el problema en una frase> | <archivo §sección> |
| 1–3 | <nombre> (<suplente>) | <idea y cifra clave, con su advertencia si la tiene> | <archivo §sección> |
| <...> | <...> | <...> | <...> |
| <fin−1>–<fin> | <nombre> (<suplente>) | <cierre: qué viene después o qué se pide al cliente> | <archivo> |

## Preguntas que preparamos

| Pregunta probable | Respuesta corta (con evidencia) | Quién |
|---|---|---|
| <...> | <...> | <nombre> |
| <...> | <...> | <nombre> |
| <...> | <...> | <nombre> |
| <...> | <...> | <nombre> |

## Relator de observaciones

<nombre>: anota cada observación literal en `observaciones-u<N>.md` durante las preguntas.
```

## Ejemplo lleno: caso guía

Resumen de [`proyecto/03-charter/guion-sustentacion-u1.md`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-05/proyecto/03-charter/guion-sustentacion-u1.md)
(rama `semana-05`). Producto: Project Charter de la auditoría con matriz de calidad (E-01) y sus bases. 12/04/2027 · 15 minutos + 10 de preguntas.
Preparado por Fernanda y Julia.

| Min | Quién | Qué se dice | Qué se muestra |
|:---:|---|---|---|
| 0–1 | Fernanda | Rosa quiere una segunda tienda y no sabe si el sistema y el equipo están listos | Problema de la auditoría §2 |
| 1–3 | Helena | Mapa 12207: 32 procesos aplicables, 17 con evidencia completa (53 %); vacío en 7.2.3 y 7.2.8 solo parcial | Mapa de procesos |
| 3–6 | Gabriel | 5 correcciones, 0.85 por KLOC; el *lead time* de 18.1 min no es válido (57 commits en 8.6 h, OBS-01) | Reporte de métricas §1 y §4 |
| 6–9 | Iván | RV-01 halló 2 inconsistencias; IN-01 halló la venta concurrente IN-01-D1 | Actas RV-01 e IN-01 |
| 9–12 | Fernanda | Objetivos OA-1 a OA-4, criterios, entregables E-01 a E-05 | Plan y Charter §2–§5 |
| 12–14 | Julia | Matriz de calidad: 14 filas, cada una con métrica, meta e instrumento; MC-10 ya está en rojo | `matriz-calidad.csv` |
| 14–15 | Fernanda | Qué viene en la Unidad II: medir el producto con la 25010 | Cronograma del plan |

| Pregunta probable | Respuesta corta | Quién |
|---|---|---|
| ¿Por qué usan la 12207:2008 si existe la 2017? | La NTP vigente adopta la de 2008; el mapa incluye la equivalencia con la 2017 | Helena |
| ¿Cómo saben que la inspección tiene razón sin una prueba? | El razonamiento es verificable línea por línea y no existe `@Version` ni `@Lock`; se confirmará con una prueba en la Unidad II | Iván |
| ¿Por qué no hay métricas del frontend? | Limitación declarada en el alcance: las herramientas fijadas miden Java; el frontend se audita con checklist | Gabriel |
| ¿Qué pasa si una meta de la matriz no se cumple? | Se informa como hallazgo; la matriz no se ajusta al resultado | Julia |

> El guion del caso no tiene suplentes ni relator explícito (las observaciones las registró Julia): la plantilla los agrega.
> Aun con guion, la sustentación recibió la observación OU1-05: el guion advertía que el *lead time* no es válido, pero la diapositiva mostraba la cifra sola.
> La advertencia tiene que estar escrita **en la lámina**, no solo dicha: quien solo mire la pantalla se lleva el dato engañoso.
