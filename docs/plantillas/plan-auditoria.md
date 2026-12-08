# Plantilla · Plan de auditoría (inspirado en SCAMPI clase C)

**Para qué sirve y cuándo se llena (semana 12).** El plan de auditoría es el producto de la fase 1 de SCAMPI, *Planificar y preparar*. Fija **antes**
de mirar la evidencia qué se evalúa, con qué modelo, con qué clase de método, en qué fechas, qué cuenta como evidencia y quién puede ser entrevistado
sobre qué. Se escribe en la semana 12 y rige toda la Unidad 3: los checklists de gestión (S12), ingeniería (S13) y producto (S14), los hallazgos (S15)
y el informe (S16). En la **ruta de desarrollo** sirve para autoauditar el propio proyecto, declarando la falta de independencia.

## Instrucciones

1. Elige la **clase** y justifícala. Sin un líder evaluador certificado, la clase es C: no se emiten calificaciones de nivel ([fuentes §4(c)](../curso/fuentes.md)).
2. Define la **unidad evaluada** (el proyecto) y el **alcance**: áreas de CMMI, procesos de la ISO/IEC 29110 y, si aplica, el modelo de producto. Enlaza las metas de tu matriz de calidad.
3. Pon cada fase de SCAMPI en el calendario del curso, con el producto que deja.
4. Escribe las **reglas de evidencia** (artefacto y afirmación) con un ejemplo propio de cada una.
5. Llena la tabla de **participantes**: rol de cada entrevistado y áreas sobre las que puede afirmar (solo aquellas en que trabajó).
6. Escribe las reglas de **confidencialidad e independencia** y la **regla de agregación** por área. Fíjalas ahora: cambiarlas al ver los datos sería ajustar la vara al resultado.

## Plantilla

```markdown
# Plan de auditoría · Método inspirado en SCAMPI clase <C>

| Campo | Valor |
|---|---|
| Método | SCAMPI v1.3 como referencia (CMU/SEI-2011-HB-001), clase <C>: <por qué esta clase> |
| Unidad evaluada | <proyecto y equipo evaluado> |
| Alcance del modelo | <áreas CMMI con su meta de la matriz> · <ISO/IEC 29110 PM y SI> · <ISO/IEC 25010, si aplica> |
| Líder de la auditoría | <nombre> (<formación>; <certificado o no>) |
| Fecha | <dd/mm/aaaa> (semana 12) · Versión <1.0> |

## 1. Fases y calendario

| Fase SCAMPI | Qué hace el equipo auditor | Semana | Producto |
|---|---|:---:|---|
| 1 Planificar y preparar | <plan; inventario inicial de evidencias> | <12> | <plan, lista de evidencias> |
| 2 Conducir: examinar y documentar la evidencia | <checklists> | <12–14> | <checklists caracterizados> |
| 2 Conducir: validar hallazgos preliminares | <entrevistas> | <12–14> | <actas de entrevista> |
| 2 Conducir: generar resultados | <consolidar hallazgos> | <15> | <registro de hallazgos> |
| 3 Reportar resultados | <informe y sustentación> | <16> | <informe final> |

## 2. Reglas de evidencia

1. **Artefacto:** solo vale si es producto de la práctica evaluada. Ejemplo: <…>
2. **Afirmación:** solo vale si la da alguien que participó en la práctica. Ejemplo: <…>
3. Toda caracterización distinta de FI lleva una **debilidad** escrita.
4. <regla propia: por ejemplo, buscar ambos tipos de evidencia cuando la práctica es candidata a hallazgo>

| Caracterización | Cuándo |
|---|---|
| FI Totalmente implementada | Evidencia suficiente, sin debilidades |
| LI Mayormente implementada | Evidencia suficiente, con debilidades |
| PI Parcialmente implementada | Evidencia incompleta o contradictoria; algunos aspectos sí |
| NI No implementada | No hay evidencia suficiente de la práctica |
| NY Aún no | El proyecto no llegó a la etapa |

## 3. Participantes y entrevistas

| Entrevistado (rol) | Qué hizo en el proyecto | Áreas que puede afirmar | Fecha |
|---|---|---|---|
| <rol> | <…> | <áreas> | <dd/mm/aaaa> |

## 4. Confidencialidad e independencia

- Los hallazgos se escriben sobre **prácticas y artefactos**, nunca sobre personas.
- <quién no audita qué, para que nadie revise lo que produjo>
- Las afirmaciones se registran sin el nombre del entrevistado en el informe final.
- <ruta de desarrollo: limitación de independencia y cómo se compensa>

## 5. Regla de agregación por área

<todas FI → satisfecha; FI y LI → satisfecha con debilidades; alguna PI o NI → no satisfecha> · El informe <no> asigna nivel de madurez.
```

## Ejemplo lleno: caso guía

El [plan de auditoría del Equipo Faro](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-12/proyecto/09-auditoria/plan-auditoria.md)
(rama `semana-12`, versión 1.0 del 31/05/2027) declara:

| Sección | Resumen |
|---|---|
| Método y clase | SCAMPI v1.3 como referencia, **clase C**: la líder, Fernanda, se formó en el curso pero no es líder certificada |
| Unidad y alcance | El proyecto Sistema de Ventas del Equipo Puente (una sola *basic unit*); MC-13 (REQM, PP, PMC, CM, PPQA, MA), MC-15 (RD, TS, PI, VER, VAL), 29110 PM y SI, 25010 |
| Fases | Fase 1 en la semana 12; fase 2 de la 12 a la 15 (gestión, ingeniería, producto, resultados); fase 3 en la 16 (informe APA 7 y sustentación ante Rosa) |
| Evidencia | Cuatro reglas: el artefacto debe ser producto de la práctica; la afirmación, de quien participó; toda no-FI con debilidad; en clase C basta un tipo, pero se buscan ambos para los candidatos a hallazgo |
| Participantes | Cinco integrantes del Equipo Puente, cada uno con las áreas que puede afirmar según su rol en SW1; entrevistas el 02/06 y el 09/06/2027 |
| Confidencialidad | Hallazgos sobre prácticas, no personas; ningún auditor revisa lo que produjo; afirmaciones sin nombre en el informe |
| Agregación | Todas FI → satisfecha; FI y LI → satisfecha con debilidades; alguna PI o NI → no satisfecha. Clase C no asigna nivel |
