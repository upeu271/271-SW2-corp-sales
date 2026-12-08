# Plantilla · Acta de entrevista de validación

**Para qué sirve y cuándo se llena (semanas 12 a 14).** La entrevista es la fuente de **afirmaciones**, el segundo tipo de evidencia objetiva de
SCAMPI, y es el momento de la fase 2 en que se **validan los hallazgos preliminares** con quienes hicieron el trabajo. El acta registra cada pregunta,
el resumen de la respuesta, la práctica a la que se refiere y su **efecto**: confirma, refuta o no basta. Se usa por primera vez en la semana 12
(gestión) y se repite en la 13 (ingeniería) y en la 14 (producto). En la **ruta de desarrollo**, la entrevista la conduce un equipo par.

## Instrucciones

1. Prepara una pregunta abierta por hallazgo preliminar o por práctica dudosa. Pregunta **cómo** se hacía algo, no si se hacía («¿cómo sabían que…?»).
2. Entrevista solo a quien participó en la práctica (revisa la tabla de participantes del plan). Una opinión de quien no participó no es una afirmación válida.
3. Un integrante conduce, otro pregunta y otro registra. Resume la respuesta con fidelidad; cita entre comillas solo frases breves.
4. Anota el efecto de cada respuesta: **Confirma** (coincide con el artefacto o la debilidad), **Refuta** (aporta evidencia contraria; pide el artefacto)
   o **No basta** (afirmación sin artefacto: la práctica no sube de PI).
5. Identifica a los entrevistados por **rol**, no por nombre: el informe no nombra personas.
6. Envía el resumen al equipo entrevistado para que lo valide y registra su respuesta al final.

## Plantilla

```markdown
# Acta de entrevista · Auditoría de <gestión / ingeniería / producto>

| Campo | Valor |
|---|---|
| Fecha y medio | <dd/mm/aaaa>, <hh:mm–hh:mm>, <presencial / videollamada> |
| Entrevistados | <roles de los entrevistados> (en el informe no se nombra a las personas) |
| Entrevistadores | <nombre> (conduce), <nombre> (pregunta), <nombre> (registra) |
| Propósito | Obtener afirmaciones que confirmen o refuten los hallazgos preliminares <HP-x1 a HP-xN> |

> Regla SCAMPI: una afirmación solo vale si la da alguien que participó en la práctica. Cada respuesta se anota con el área y la práctica.

| # | Pregunta | Resumen de la respuesta | Práctica | Efecto |
|:---:|---|---|---|---|
| 1 | <pregunta abierta> | <resumen fiel> | <área SP x.y> | <Confirma HP-x / Refuta HP-x / Afirmación sin artefacto: queda PI> |

**Validación:** el equipo entrevistado revisó este resumen el <fecha> y <no pidió cambios / pidió: …>.
```

## Ejemplo lleno: caso guía

El [acta de entrevista de gestión del Equipo Faro](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-12/proyecto/09-auditoria/entrevista-gestion.md)
(rama `semana-12`) registra una videollamada del 02/06/2027 con los integrantes del Equipo Puente de roles de coordinación, análisis y configuración.
Fernanda condujo, Helena preguntó y Julia registró. Seis preguntas:

| # | Práctica | Efecto |
|:---:|---|---|
| 1 | PPQA SP 1.2 | Confirma HP-G1: cada autor revisaba lo suyo |
| 2 | MA SP 1.1–1.2 | Confirma HP-G2: los indicadores del Charter no se midieron |
| 3 | REQM SP 1.5 | Confirma HP-G3: el Charter no se actualizó tras SC-002 y la decisión del servidor local |
| 4 | PMC SP 2.3 | Afirmación sin artefacto: la práctica queda PI |
| 5 | CM SP 3.2 | Confirma HP-G5: la auditoría revisó ramas y líneas base, no el contenido |
| 6 | PMC SP 1.3 | Confirma la debilidad (LI): los riesgos solo guardan el estado final |

El Equipo Puente revisó el resumen el 03/06/2027 y no pidió cambios.
