# Checklist de aseguramiento de la calidad

| Campo | Valor |
|---|---|
| Proceso de la norma | ISO/IEC 12207:2008, 7.2.3 Aseguramiento de la calidad del software · 7.2.6 Revisión del software |
| Para qué | Revisar **cualquier** artefacto del proyecto (documento o código) con los mismos criterios, sin depender de quien lo hizo |
| Versión en CSV | [`checklist-aseguramiento.csv`](checklist-aseguramiento.csv) (abre en Excel) |
| Elaborado por | Helena · revisado por Iván |
| Fecha | 24/03/2027 (semana 2) · Versión 1.0 |

## Cómo se usa

1. Elige los ítems que **aplican** al artefacto (columna «Aplica a»: documento, código o ambos).
2. Para cada ítem, responde la pregunta **mirando la evidencia**, no de memoria. Valoración: **Cumple** · **Cumple parcialmente** · **No cumple** · **No aplica**.
3. Cada «No cumple» o «Cumple parcialmente» se convierte en una **observación** del acta (revisión) o en un **defecto** del registro (inspección).

## Ítems

| ID | Dimensión | Criterio | Pregunta de verificación | Aplica a |
|---|---|---|---|---|
| CA-01 | Identificación | El artefacto tiene versión y fecha | ¿El encabezado indica versión y fecha de la última modificación? | Documento |
| CA-02 | Identificación | Tiene responsable y revisor | ¿Se sabe quién lo elaboró y quién lo revisó? | Documento |
| CA-03 | Completitud | Están todas las secciones de la plantilla | ¿Falta alguna sección obligatoria o hay secciones vacías? | Documento |
| CA-04 | Consistencia | Las cifras coinciden con su fuente | ¿Cada cifra coincide con el artefacto o reporte del que proviene? | Documento y código |
| CA-05 | Consistencia | No contradice otro artefacto vigente | ¿Hay decisiones posteriores que el artefacto no refleja? | Documento |
| CA-06 | Trazabilidad | Cada elemento se traza a su origen | ¿Objetivos, requerimientos y tareas se enlazan a su necesidad o requerimiento? | Documento |
| CA-07 | Verificabilidad | Los criterios son medibles | ¿Cada objetivo o criterio de aceptación tiene un valor medible? | Documento |
| CA-08 | Corrección | La lógica hace lo que dice el requerimiento | ¿El código cumple la regla de negocio en todos los casos, incluidos los concurrentes? | Código |
| CA-09 | Robustez | Los errores se manejan y se informan | ¿Qué pasa con entradas inválidas o fallos externos? | Código |
| CA-10 | Mantenibilidad | Fácil de entender y cambiar | ¿Hay métodos largos, duplicación o nombres confusos? | Código |
| CA-11 | Pruebas | El cambio tiene pruebas automatizadas | ¿Hay pruebas que fallarían si el comportamiento se rompe? | Código |
| CA-12 | Seguridad | No expone secretos ni datos sensibles | ¿Hay claves, contraseñas o datos personales en el repositorio o en los logs? | Documento y código |

## Revisión, inspección y checklist: cuándo usar cada uno

| Instrumento | Formalidad | Roles | Producto | En el caso guía |
|---|---|---|---|---|
| **Checklist** | Es la base de los otros dos | Quien lo aplica | Ítems valorados | Este documento |
| **Revisión** (técnica o de gestión) | Media: reunión con agenda, sin preparación individual obligatoria | Revisores y autor | Acta con observaciones y acuerdos | [`acta-revision-01.md`](acta-revision-01.md): Project Charter de SW1 |
| **Inspección** | Alta: preparación individual, reunión moderada, métricas del propio proceso | Moderador, autor, lector, registrador, inspectores | Registro de defectos clasificados y decisión de salida | [`acta-inspeccion-01.md`](acta-inspeccion-01.md): `VentaServiceImpl` y `ProductoServiceImpl` |
