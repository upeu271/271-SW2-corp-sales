# Acta de inspección IN-01 · Registro de venta y descuento de stock

| Campo | Valor |
|---|---|
| Tipo | Inspección formal de código (ISO/IEC 12207:2008, 7.2.4 Verificación y 7.2.6 Revisión del software) |
| Artefacto inspeccionado | `VentaServiceImpl.crear` (líneas 95–127) y `ProductoServiceImpl.descontarStock` (líneas 121–131) de [`sistema-auditado/sales-backend`](../../../sistema-auditado/sales-backend/src/main/java/pe/edu/upeu/sales/ventas/venta/service/VentaServiceImpl.java) |
| Tamaño inspeccionado | 44 líneas de código |
| Origen | Observación RV-01-O3 de la [revisión RV-01](acta-revision-01.md): ¿se cumple OE-2 con ventas simultáneas? |
| Instrumento | [Checklist de aseguramiento](checklist-aseguramiento.md), ítems de código (CA-04, CA-08 a CA-12) |
| Fecha | Preparación individual: 23/03/2027 (30 min cada uno) · Reunión: 24/03/2027, 45 min |

## 1. Roles

| Rol | Integrante | Qué hizo |
|---|---|---|
| Moderador | Fernanda | Planificó, verificó la preparación, condujo la reunión y decidió la salida |
| Lector | Iván | Leyó el código en voz alta, parafraseando qué hace cada bloque |
| Registrador | Julia | Anotó cada defecto con su ubicación, clase y severidad |
| Inspectores | Gabriel, Helena | Buscaron defectos con el checklist durante la preparación y la reunión |
| Autor | (Equipo Puente, ausente) | En una auditoría el autor no está; sus respuestas se piden por escrito |

## 2. Defectos registrados

| ID | Ubicación | Descripción | Ítem | Clase | Severidad |
|---|---|---|---|---|---|
| IN-01-D1 | `ProductoServiceImpl.descontarStock`, líneas 124–129 | **Actualización perdida con ventas simultáneas.** El método lee el stock, lo compara y escribe el nuevo valor sin bloqueo (`@Lock`) ni control de versión (`@Version` no existe en ninguna entidad). Si dos cajas venden la última unidad a la vez, ambas leen `stock = 1`, ambas pasan la validación y ambas escriben `stock = 0`: se registran **dos ventas con una sola unidad**. Contradice el objetivo OE-2 del Charter | CA-08 | Lógica / concurrencia | **Mayor** |
| IN-01-D2 | `src/test/` | No hay ninguna prueba que ejecute ventas concurrentes; las pruebas de stock (`VentaRollbackIT`) son secuenciales, por eso IN-01-D1 pasa desapercibido | CA-11 | Pruebas | Mayor |
| IN-01-D3 | `VentaServiceImpl.crear`, líneas 98–127 | El método tiene 24 líneas de código según CK (el rango 98–127 incluye líneas vacías y comentarios) y mezcla tres responsabilidades: crear la cabecera, construir cada detalle y calcular el total | CA-10 | Mantenibilidad | Menor |
| IN-01-D4 | `VentaServiceImpl.crear`, líneas 106–107 | Por cada línea se llama a `productoService.obtener` y luego a `descontarStock`, que vuelve a buscar el producto: dos búsquedas por línea (Hibernate las resuelve con una consulta gracias al contexto de persistencia, pero el diseño no lo deja claro) | CA-10 | Diseño | Menor |
| IN-01-D5 | `VentaServiceImpl.crear`, línea 124 | El log de nivel INFO registra el usuario vendedor de cada venta | CA-12 | Seguridad (datos personales en logs) | Trivial: es útil para auditoría; se acepta si los logs están protegidos |

**Sin defecto:** CA-09 (las entradas inválidas se rechazan con `@NotEmpty`, `@Positive` y `@Valid` en `VentaRequest` y `DetalleVentaRequest`)
y CA-04 (el precio unitario se toma del producto en el servidor, no del cliente).

## 3. Métricas de la inspección

| Métrica | Valor |
|---|---|
| Tiempo de preparación | 4 personas × 30 min = 120 min (lector e inspectores: Iván, Julia, Gabriel y Helena; la moderadora verifica la preparación, no se prepara como inspectora) |
| Tiempo de reunión | 5 personas × 45 min = 225 min |
| Esfuerzo total | 345 min (5.75 horas-persona) |
| Defectos encontrados | 5 (2 mayores, 2 menores, 1 trivial) |
| Densidad de defectos inspeccionados | 5 / 44 líneas = **113.6 defectos/KLOC** |
| Tasa de inspección | 44 líneas / 0.75 h = 58.7 líneas por hora |

## 4. Decisión de salida

**Reinspección requerida para IN-01-D1 e IN-01-D2** después de la corrección. Los defectos menores pasan al inventario de mantenibilidad
(Unidad 2). IN-01-D1 se registra como **candidato a hallazgo de la auditoría**: el producto no garantiza el objetivo OE-2 con tres cajas.

> **Por qué la inspección lo encontró y las 124 pruebas no:** las pruebas verifican los casos que alguien pensó. La inspección obliga a
> leer cada línea preguntando «¿y si…?»: ¿y si dos personas ejecutan esto al mismo tiempo?
