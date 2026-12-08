# Plan de auditoría · Método inspirado en SCAMPI clase C

| Campo | Valor |
|---|---|
| Método | SCAMPI v1.3 como referencia (CMU/SEI-2011-HB-001), **clase C**: evidencia de artefactos y/o afirmaciones, sin calificación oficial ([fuentes §4(c) y §4(e)](https://github.com/upeu271/271-SW2-corp-sales/blob/main/docs/curso/fuentes.md)) |
| Unidad evaluada | Proyecto Sistema de Ventas del Equipo Puente (una sola *basic unit*; no hay funciones de soporte separadas) |
| Alcance del modelo | MC-13: REQM, PP, PMC, CM, PPQA, MA (nivel 2) · MC-15: RD, TS, PI, VER, VAL (Ingeniería) · ISO/IEC 29110 PM y SI · ISO/IEC 25010 (producto) |
| Líder de la auditoría | Fernanda (formada en el curso; no es líder certificada: por eso clase C) |
| Fecha | 31/05/2027 (semana 12) · Versión 1.0 |

## 1. Fases y calendario

| Fase SCAMPI | Qué hace el Equipo Faro | Semana | Producto |
|---|---|:---:|---|
| 1 Planificar y preparar | Este plan; inventario inicial de evidencias (lo ya revisado en las semanas 1 a 11) | 12 | Plan de auditoría, lista de evidencias |
| 2 Conducir: examinar y documentar la evidencia | Checklists de gestión (S12), ingeniería (S13) y producto (S14) | 12–14 | Checklists con caracterización FI/LI/PI/NI/NY |
| 2 Conducir: validar hallazgos preliminares | Entrevistas de validación con el Equipo Puente (afirmaciones) | 12–14 | Actas de entrevista |
| 2 Conducir: generar resultados | Consolidar hallazgos, impacto y riesgo | 15 | Registro de hallazgos y plan de acción |
| 3 Reportar resultados | Informe APA 7 y sustentación ante Rosa | 16 | Informe final |

## 2. Reglas de evidencia (adaptadas de SCAMPI v1.3)

1. **Artefacto:** solo vale si es producto de la práctica evaluada (un plan prueba planificación, no seguimiento).
2. **Afirmación:** solo vale si la da alguien que participó en la práctica (una entrevista a Bruno, PM de SW1, sirve para PMC; una opinión de Rosa sobre el código no sirve para TS).
3. **Toda caracterización distinta de FI** lleva una debilidad escrita: la brecha entre lo que hizo el equipo y lo que espera el modelo.
4. **Clase C:** puede bastar un solo tipo de evidencia, pero el Equipo Faro busca ambos cuando la práctica es candidata a hallazgo.

| Caracterización | Cuándo |
|---|---|
| FI Totalmente implementada | Evidencia suficiente, sin debilidades |
| LI Mayormente implementada | Evidencia suficiente, con debilidades |
| PI Parcialmente implementada | Evidencia incompleta o contradictoria; algunos aspectos sí |
| NI No implementada | No hay evidencia suficiente de la práctica |
| NY Aún no | El proyecto no llegó a la etapa |

## 3. Participantes y entrevistas

| Entrevistado (Equipo Puente) | Rol en SW1 | Áreas que puede afirmar | Fecha |
|---|---|---|---|
| Bruno | Coordinador; Project Manager en OpenUP y Scrum Master | PP, PMC, MA | 02/06/2027 |
| Ana | Analista; enlace con la patrocinadora | REQM, RD, VAL | 02/06/2027 |
| Carla | Arquitecta y desarrolladora backend; responsable de la configuración | CM, TS, PI | 09/06/2027 |
| Diego | Desarrollador frontend; responsable de diagramas | TS, PI | 09/06/2027 |
| Elena | Tester; responsable de la documentación | VER, VAL, PPQA | 09/06/2027 |

## 4. Confidencialidad e independencia

- Los hallazgos se escriben sobre **prácticas y artefactos**, nunca sobre personas («la práctica no se evidenció», no «Bruno no lo hizo»).
- Ningún integrante del Equipo Faro audita un artefacto que haya producido (la refactorización la valoró Gabriel, no Iván).
- Las afirmaciones de las entrevistas se registran sin el nombre del entrevistado en el informe final.

## 5. Escala de escalamiento del área (regla del curso)

Para resumir un área a partir de sus prácticas se usa la misma lógica de agregación de SCAMPI: todas FI → **satisfecha**; FI y LI → **satisfecha con debilidades**;
alguna PI o NI → **no satisfecha**. Clase C **no** asigna un nivel de madurez: el informe dirá qué áreas impedirían el nivel 2.
