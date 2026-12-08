# Plantilla · Proceso de Implementación de Software (SI) aplicado

**Para qué sirve y cuándo se llena (semana 4).** Describe cómo tu equipo ejecuta las seis actividades del proceso de Implementación de Software
(SI.1–SI.6) de la ISO/IEC 29110-5-1-2:2025, perfil Básico, y qué productos de trabajo deja cada una. En la **ruta de auditoría** cumple dos papeles:
dice cómo tu equipo produce sus entregables de auditoría y fija la **línea de referencia** de la evidencia que esperas del equipo auditado (se audita
en la semana 13). En la **ruta de desarrollo** es el plan de ingeniería: qué producto dejará cada actividad, cuándo y quién lo verifica. Se llena en la
semana 4 junto con el Project Charter y se revisa en la Unidad 3.

## Instrucciones

1. Copia la plantilla a `proyecto/02-gestion-29110/proceso-implementacion-si.md` en el repositorio de tu equipo y reemplaza cada `<...>`.
2. Usa los nombres de actividades y productos de trabajo del [glosario del curso](../curso/fuentes.md). Escribe el propósito con tus palabras;
   no copies el texto de la norma.
3. Deja la nota de confianza: los nombres de las actividades están verificados en fuentes secundarias basadas en el TR de 2011, y las tareas
   de la edición 2025 quedan `PENDIENTE` de contrastar.
4. **Auditoría:** en la última columna pon el **enlace** a la evidencia del equipo auditado y una marca de existencia (✅ 🟡 ❌).
   **Desarrollo:** pon el producto de trabajo que dejarás, la semana y quién lo verifica (alguien distinto del autor).
5. Debajo de la tabla escribe la «primera lectura»: qué preguntas irán **más allá de la existencia** (verificación, validación, trazabilidad).
6. Cierra con la tabla de productos de trabajo de tu equipo y la actividad a la que pertenece cada uno.

## Plantilla

```markdown
# Proceso de Implementación de Software (SI) · ISO/IEC 29110 perfil Básico

| Campo | Valor |
|---|---|
| Proceso | ISO/IEC 29110-5-1-2:2025, Implementación de Software (SI), actividades SI.1 a SI.6 |
| Para qué | <auditoría: cómo producimos los entregables y línea de referencia para auditar al equipo <nombre> / desarrollo: plan de ingeniería del sistema> |
| Elaborado por | <nombre (rol 29110)> · revisado por <nombre (rol 29110)> |
| Fecha | <dd/mm/aaaa> (semana 4) · Versión 1.0 |

> Las actividades se tomaron de fuentes secundarias basadas en el informe técnico de 2011 (ver fuentes verificadas del curso).
> PENDIENTE: contrastar las tareas con la edición 2025.

## 1. Flujo del proceso

<diagrama Mermaid: PM.1 → SI.1 → SI.2 → SI.3 → SI.4 → SI.5 → SI.6 → PM.4, con el retorno de defectos de SI.5 a SI.4>

## 2. Cada actividad en nuestro proyecto

| Actividad | Propósito (con nuestras palabras) | Cómo la aplica nuestro equipo | <Auditoría: evidencia esperada del equipo auditado / Desarrollo: producto, semana y verificador> | <¿Existe?> |
|---|---|---|---|:---:|
| SI.1 Inicio de la implementación | <...> | <...> | <enlace o producto> | <✅/🟡/❌> |
| SI.2 Análisis de requisitos del software | <...> | <...> | <...> | <...> |
| SI.3 Diseño arquitectónico y detallado | <...> | <...> | <...> | <...> |
| SI.4 Construcción del software | <...> | <...> | <...> | <...> |
| SI.5 Integración y pruebas del software | <...> | <...> | <...> | <...> |
| SI.6 Entrega del producto | <...> | <...> | <...> | <...> |

**Primera lectura:** <qué muestra la tabla a nivel de existencia y qué preguntas de verificación, validación y trazabilidad quedan para la auditoría o para el control del proyecto>.

## 3. Productos de trabajo que maneja nuestro equipo

| Producto de trabajo 29110 | Nuestro artefacto | Actividad |
|---|---|---|
| Especificación de requisitos | <enlace> | SI.2 |
| Resultados de verificación / validación | <actas de revisión, inspección, aceptación> | <SI.2, SI.5> |
| Registro de trazabilidad | <enlace> | <SI.3–SI.5> |
| Configuración del software | <repositorio, ramas, etiquetas> | SI.1–SI.6 |
| <...> | <...> | <...> |
```

**Lista de verificación**

- [ ] Las seis actividades usan los nombres del glosario del curso.
- [ ] Cada actividad tiene un propósito escrito con tus palabras.
- [ ] Cada fila tiene un enlace (auditoría) o un producto con semana y verificador (desarrollo).
- [ ] La «primera lectura» plantea al menos una pregunta de verificación, una de validación y una de trazabilidad.
- [ ] Quedó la nota de confianza con el `PENDIENTE` de la edición 2025.

## Ejemplo lleno: caso guía

Resumen del [proceso SI del Equipo Faro](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-04/proyecto/02-gestion-29110/proceso-implementacion-si.md)
(rama `semana-04`, versión 1.0, 07/04/2027; elaborado por Helena, analista, y revisado por Gabriel, líder técnico):

| Actividad | Equipo Faro (auditor) | Evidencia del Equipo Puente (auditado) | ¿Existe? |
|---|---|---|:---:|
| SI.1 Inicio de la implementación | Reunión de arranque del 07/04; ambiente de medición con JDK, Docker y `medir.sh` | Plan del proyecto y manual técnico (SW1) | ✅ |
| SI.2 Análisis de requisitos del software | Criterios de auditoría y matriz de calidad validados con Rosa | Matriz de requerimientos y entrevista (SW1) | ✅ |
| SI.3 Diseño arquitectónico y detallado | Diseño de instrumentos: modelo de calidad (S6), niveles (S7), checklists (S12–S14) | Documento de arquitectura y diagramas (SW1) | ✅ |
| SI.4 Construcción del software | Scripts de medición y refactorizaciones con pruebas (S7–S8) | Código de LP2 con 104 pruebas unitarias | ✅ |
| SI.5 Integración y pruebas del software | Ejecución de mediciones y revisión cruzada de cada reporte | Casos, reporte de ejecución y registro de defectos (SW1) | ✅ |
| SI.6 Entrega del producto | Informe APA 7 y sustentación (S16) | Manual de usuario, capacitación y acta de aceptación (SW1) | ✅ |

**Primera lectura del equipo:** las seis actividades tienen evidencia **a nivel de existencia**. La semana 13 preguntará si los requisitos se
verificaron antes de diseñar y si los defectos de SI.5 se trazan al código corregido; la inspección IN-01 ya mostró que las 19 pruebas de SW1 y las
124 automatizadas no cubren la venta concurrente.

> La organización, la patrocinadora y los integrantes son ficticios; el sistema auditado es real.
