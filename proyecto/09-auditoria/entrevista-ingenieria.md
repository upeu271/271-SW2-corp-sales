# Acta de entrevista · Auditoría de ingeniería

| Campo | Valor |
|---|---|
| Fecha y medio | 09/06/2027, 18:00–19:10, videollamada |
| Entrevistados | Integrantes del Equipo Puente con roles de arquitectura, desarrollo y pruebas (en el informe no se nombra a las personas) |
| Entrevistadores | Helena (conduce), Gabriel (pregunta técnica), Julia (registra) |
| Propósito | Obtener **afirmaciones** que confirmen o refuten HP-I1 a HP-I4 |

| # | Pregunta | Resumen de la respuesta | Práctica | Efecto |
|:---:|---|---|---|---|
| 1 | ¿Quién aprobaba los cambios antes de entrar a `main`? | «Subíamos directo; el pull request quedó en la Definición de Terminado, pero no lo usamos» | VER SP 2.1–2.3 | Confirma HP-I1 (NI) |
| 2 | ¿Probaron dos ventas simultáneas del mismo producto? | «Nunca probamos dos cajas a la vez; confiábamos en la transacción» | TS SP 3.1, RD SP 3.3 | Confirma HP-I2 |
| 3 | ¿Dónde se documentan las rutas y los errores de la API? ¿Alguien revisa ese contrato? | «En Swagger, que se genera del código; el frontend se ajustaba viendo las respuestas, nadie revisaba el contrato» | RD SP 2.3, PI SP 2.1 | Confirma HP-I3 |
| 4 | ¿Los diagramas se actualizaron después de la semana 9? | «Eran para la sustentación; el código cambió después» | TS SP 2.2 | Confirma la debilidad (LI) |
| 5 | ¿Cómo validaron que una venta toma menos de un minuto (OE-1)? | «Rosa lo vio en la Review, pero no lo cronometramos» | VAL SP 2.2 | Confirma la debilidad (LI) |

**Validación:** el Equipo Puente revisó este resumen el 10/06/2027 y no pidió cambios.
