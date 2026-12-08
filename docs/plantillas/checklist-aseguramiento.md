# Plantilla · Checklist de aseguramiento de la calidad

**Para qué sirve y cuándo se llena (semana 2).** El checklist es el instrumento base del aseguramiento de la calidad (7.2.3 de la
ISO/IEC 12207:2008): una lista de criterios con su **pregunta de verificación** que permite revisar cualquier artefacto, documento o código,
con los mismos criterios y sin depender de quién lo hizo. Se arma en la semana 2 y se usa en cada revisión y cada inspección del semestre.
En la **ruta de auditoría** se aplica a los artefactos del proyecto auditado; en la **ruta de desarrollo**, a los artefactos propios antes
de aprobarlos (por ejemplo, en cada pull request).

## Instrucciones

1. Descarga el [CSV del checklist](csv/checklist-aseguramiento.csv) (UTF-8, separado por comas) y guárdalo como
   `proyecto/01-procesos/aseguramiento/checklist-aseguramiento.csv`. Trae 12 ítems genéricos: adáptalos, quita los que no apliquen y agrega
   los propios de tu proyecto (por ejemplo, de accesibilidad o de datos personales).
2. Cada ítem necesita una **pregunta de verificación** que se responda mirando una evidencia, y la columna «Aplica a» (documento, código o ambos).
3. Al aplicarlo, valora cada ítem con **Cumple · Cumple parcialmente · No cumple · No aplica** y escribe la evidencia (cita, enlace, línea).
4. Cada «No cumple» o «Cumple parcialmente» pasa a ser una **observación** del acta de revisión o un **defecto** del registro de inspección.
5. Versiona el checklist: si cambias un ítem, sube la versión para que las revisiones anteriores sigan siendo comparables.

## Plantilla

```markdown
# Checklist de aseguramiento de la calidad

| Campo | Valor |
|---|---|
| Proceso de la norma | ISO/IEC 12207:2008, 7.2.3 Aseguramiento de la calidad del software · 7.2.6 Revisión del software |
| Para qué | Revisar cualquier artefacto del proyecto con los mismos criterios |
| Versión en CSV | [`checklist-aseguramiento.csv`](checklist-aseguramiento.csv) |
| Elaborado por | <nombre (rol)>, revisado por <nombre (rol)> |
| Fecha | <dd/mm/aaaa> (semana 2) · Versión <1.0> |

## Cómo se usa

1. Elige los ítems que aplican al artefacto (columna «Aplica a»).
2. Responde cada pregunta mirando la evidencia. Valoración: Cumple · Cumple parcialmente · No cumple · No aplica.
3. Cada «No cumple» o «Cumple parcialmente» se convierte en observación (revisión) o defecto (inspección).

## Ítems

| ID | Dimensión | Criterio | Pregunta de verificación | Aplica a |
|---|---|---|---|---|
| CA-01 | <Identificación> | <criterio> | <pregunta que se responde con evidencia> | <Documento / Código / Documento y código> |
| CA-<NN> | <dimensión> | <criterio> | <pregunta> | <aplica a> |

## Revisión, inspección y checklist: cuándo usar cada uno

| Instrumento | Formalidad | Roles | Producto | En nuestro proyecto |
|---|---|---|---|---|
| Checklist | Base de los otros dos | Quien lo aplica | Ítems valorados | <este documento> |
| Revisión | Media | <quién conduce, registra y revisa> | Acta con observaciones | <acta-revision-01.md: qué artefacto> |
| Inspección | Alta | Moderador, lector, registrador, inspectores, autor | Registro de defectos y métricas | <acta-inspeccion-01.md: qué código> |
```

## Ejemplo lleno: caso guía

El [checklist del Equipo Faro](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-02/proyecto/01-procesos/aseguramiento/checklist-aseguramiento.md)
(rama `semana-02`, elaborado por Helena y revisado por Iván, versión 1.0) tiene **12 ítems** en ocho dimensiones:

| Dimensión | Ítems | Aplica a |
|---|---|---|
| Identificación | CA-01 versión y fecha · CA-02 responsable y revisor | Documento |
| Completitud | CA-03 secciones de la plantilla | Documento |
| Consistencia | CA-04 cifras que coinciden con su fuente · CA-05 no contradice otro artefacto | CA-04 ambos · CA-05 documento |
| Trazabilidad y verificabilidad | CA-06 cada elemento se traza a su origen · CA-07 criterios medibles | Documento |
| Corrección y robustez | CA-08 la lógica cumple la regla de negocio, también con concurrencia · CA-09 manejo de errores | Código |
| Mantenibilidad y pruebas | CA-10 fácil de entender y cambiar · CA-11 pruebas automatizadas del cambio | Código |
| Seguridad | CA-12 sin secretos ni datos sensibles | Documento y código |

Se usó dos veces en la semana 2: en la [revisión RV-01](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-02/proyecto/01-procesos/aseguramiento/acta-revision-01.md)
(ítems de documento, sobre el Project Charter de SW1) y en la [inspección IN-01](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-02/proyecto/01-procesos/aseguramiento/acta-inspeccion-01.md)
(ítems de código, sobre el registro de venta y el descuento de stock). Su versión CSV agrega la columna «evidencia esperada» para cada ítem.
