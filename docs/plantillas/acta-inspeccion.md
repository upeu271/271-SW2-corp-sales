# Plantilla · Acta de inspección

**Para qué sirve y cuándo se llena (semana 2).** La inspección es la forma más rigurosa de revisión: un equipo con roles fijos (moderador,
lector, registrador, inspectores y autor) se prepara por separado, lee un producto pequeño línea por línea con el checklist y registra cada
defecto con su clase y severidad. Además mide la propia inspección (esfuerzo, densidad de defectos, tasa). Es evidencia de 7.2.4 Verificación
y 7.2.6 Revisión del software (ISO/IEC 12207:2008). Se usa desde la semana 2 para el código o los documentos **críticos**. En la **ruta de
auditoría** inspeccionas el código del proyecto auditado; en la **ruta de desarrollo**, tu propio código antes de integrarlo.

## Instrucciones

1. Copia la plantilla a `proyecto/01-procesos/aseguramiento/acta-inspeccion-NN.md` y el [registro de defectos en CSV](csv/registro-defectos-inspeccion.csv)
   a la misma carpeta (una fila por defecto).
2. **Planificación:** el moderador elige un fragmento pequeño (30 a 200 líneas), anota su tamaño exacto, los ítems del checklist y el origen
   (qué motivó la inspección).
3. **Preparación:** cada inspector lee por separado y anota posibles defectos. Registra los minutos de cada uno.
4. **Reunión:** el lector parafrasea; el registrador anota ubicación, descripción, ítem, clase y severidad. No se discute cómo corregir.
5. **Métricas:** calcula esfuerzo, densidad (defectos / líneas × 1000) y tasa (líneas / horas de reunión).
6. **Salida y seguimiento:** el moderador decide (aceptado · aceptado con correcciones · reinspección) y anota quién verifica las correcciones.

## Plantilla

```markdown
# Acta de inspección IN-<NN> · <qué se inspeccionó>

| Campo | Valor |
|---|---|
| Tipo | Inspección formal de <código / documento> (ISO/IEC 12207:2008, 7.2.4 Verificación y 7.2.6 Revisión del software) |
| Artefacto inspeccionado | <archivo, método y líneas exactas, con enlace> |
| Tamaño inspeccionado | <N> líneas |
| Origen | <observación, riesgo o requisito que motivó la inspección> |
| Instrumento | Checklist de aseguramiento, ítems <CA-NN…> |
| Fecha | Preparación: <dd/mm/aaaa> (<min> cada uno) · Reunión: <dd/mm/aaaa>, <min> |

## 1. Roles

| Rol | Integrante | Qué hizo |
|---|---|---|
| Moderador | <nombre> | <planificó, condujo, decidió la salida> |
| Lector | <nombre> | <parafraseó el producto> |
| Registrador | <nombre> | <anotó los defectos> |
| Inspectores | <nombres> | <buscaron defectos con el checklist> |
| Autor | <nombre o equipo> | <respondió dudas; si no estuvo, cómo se le consultará> |

## 2. Defectos registrados

| ID | Ubicación | Descripción | Ítem | Clase | Severidad |
|---|---|---|---|---|---|
| IN-<NN>-D1 | <archivo y líneas> | <qué está mal y qué consecuencia tiene> | CA-<NN> | <Lógica / Pruebas / Diseño / Mantenibilidad / Seguridad…> | <Mayor / Menor / Trivial> |

**Sin defecto:** <ítems revisados que se cumplen, con su evidencia>

## 3. Métricas de la inspección

| Métrica | Valor |
|---|---|
| Tiempo de preparación | <personas> × <min> = <min> |
| Tiempo de reunión | <personas> × <min> = <min> |
| Esfuerzo total | <min> (<horas-persona>) |
| Defectos encontrados | <total> (<mayores>, <menores>, <triviales>) |
| Densidad de defectos inspeccionados | <defectos> / <líneas> = <defectos/KLOC> |
| Tasa de inspección | <líneas> / <horas de reunión> = <líneas por hora> |

## 4. Decisión de salida

**<Aceptado / Aceptado con correcciones / Reinspección requerida para …>.** <qué pasa con cada defecto, quién corrige y quién verifica>
```

## Ejemplo lleno: caso guía

Resumen fiel del [acta IN-01 del Equipo Faro](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-02/proyecto/01-procesos/aseguramiento/acta-inspeccion-01.md)
(rama `semana-02`). Se inspeccionaron **44 líneas**: `VentaServiceImpl.crear` (líneas 95–127) y `ProductoServiceImpl.descontarStock`
(líneas 121–131) del sistema auditado. Origen: la observación RV-01-O3 (¿se cumple «0 ventas con stock insuficiente» con ventas simultáneas?).
Preparación el 23/03/2027 (30 min cada uno: Iván, Julia, Gabriel y Helena; la moderadora verifica la preparación, no se prepara) y reunión el 24/03/2027 (45 min). Roles: Fernanda moderadora, Iván lector, Julia registradora,
Gabriel y Helena inspectores; el autor (Equipo Puente) no estuvo y se le consultará por escrito.

| ID | Defecto | Ítem | Severidad |
|---|---|---|---|
| IN-01-D1 | Actualización perdida con ventas simultáneas: lee, compara y escribe el stock sin bloqueo ni `@Version`; dos cajas pueden vender la misma última unidad | CA-08 | Mayor |
| IN-01-D2 | Ninguna prueba ejecuta ventas concurrentes; `VentaRollbackIT` es secuencial | CA-11 | Mayor |
| IN-01-D3 | `crear` (24 líneas de código según CK) mezcla tres responsabilidades | CA-10 | Menor |
| IN-01-D4 | Dos búsquedas del producto por línea de venta | CA-10 | Menor |
| IN-01-D5 | El log INFO registra el usuario vendedor | CA-12 | Trivial |

Métricas: preparación 4 × 30 = 120 min; reunión 5 × 45 = 225 min; esfuerzo 345 min (5.75 horas-persona); 5 defectos; densidad
5 / 44 = **113.6 defectos/KLOC**; tasa 44 / 0.75 h = **58.7 líneas por hora**. Salida: **reinspección requerida para D1 y D2** tras la corrección;
los menores pasan al inventario de mantenibilidad (Unidad 2) y D1 queda como candidato a hallazgo de la auditoría.
