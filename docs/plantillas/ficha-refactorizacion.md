# Plantilla · Ficha de refactorización

**Para qué sirve y cuándo se llena (semana 8).** La ficha es la evidencia de que una refactorización mejoró la estructura **sin cambiar el
comportamiento**: qué *smell* atacó, con qué técnica, en qué commit, qué pruebas pasaron antes y después y qué efecto tuvo en las métricas,
incluido lo que empeoró. Se llena una ficha por refactorización en la semana 8, a partir del inventario priorizado de *smells* de la semana 7.
En la **ruta de auditoría** refactorizas una **copia** del sistema auditado (nunca el repositorio del equipo auditado), como demostración; en la
**ruta de desarrollo** refactorizas tu propio código.

## Instrucciones

1. Copia la plantilla a `proyecto/05-codigo/refactorizaciones.md` y llena la cabecera una sola vez.
2. Antes de tocar el código, corre las pruebas y anota cuántas pasan. Si alguna falla, no refactorices: primero repara o registra.
3. Haz **un commit por refactorización** con el ID de la ficha en el mensaje (`RF-01: …`).
4. Después de cada commit, corre las **mismas** pruebas sin modificarlas y anota el resultado.
5. Mide con el **mismo comando** que la medición «antes». Si aparece un *smell* nuevo, corrígelo en otro commit y cuéntalo en «Lección».
6. Escribe en «Lo que no cambia» los defectos que viste y **no** corregiste: corregirlos cambia el comportamiento y no es una refactorización.

## Plantilla

```markdown
# Fichas de refactorización

| Campo | Valor |
|---|---|
| Objeto | <ruta del código refactorizado; en auditoría, la copia del equipo auditor> |
| Origen | <inventario priorizado de code smells>: <IDs de los smells> |
| Regla | Refactorizar = cambiar la estructura sin cambiar el comportamiento: las <n> pruebas deben pasar antes y después; un commit por refactorización |
| Ejecutó | <nombre> · valoró <otro nombre> |
| Fecha | <dd/mm/aaaa> (semana 8) · Versión <1.0> |

## RF-<NN> · <Título en una línea>

| Campo | Detalle |
|---|---|
| Smell | <ID, tipo, ubicación y valor de la métrica (p. ej. CS-11 método largo, 24 líneas)> |
| Técnica | <Extract Method / Extract Class / Move Method / …>: <qué se movió a dónde> |
| Commit | `<hash>` |
| Pruebas | Antes: <n> en verde · Después: <n> en verde (<comando>) |
| Efecto | <métrica antes → después> |
| Lección | <smell nuevo, métrica que empeoró, decisión que tomaste> |
| Lo que **no** cambia | <defectos o deuda que siguen ahí y por qué> |

## Cómo verificarlo tú

<comandos: git log de los commits RF, git diff del código, comando de pruebas y de medición>
```

## Ejemplo lleno: caso guía

Resumen fiel de las [fichas de refactorización del Equipo Faro](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-08/proyecto/05-codigo/refactorizaciones.md)
(rama `semana-08`, 05/05/2027). Ejecutó Iván, valoró Gabriel; las 124 pruebas (104 unitarias + 20 de integración) pasaron antes y después.

| Ficha | Smell | Técnica | Commit | Efecto |
|---|---|---|---|---|
| RF-01 Formato único del cuerpo de error | CS-09 código duplicado (75 tokens) | *Extract Class*: `CuerpoError.crear` | `bdc1753` | Duplicación 0.32 % → 0 % |
| RF-02 Errores del protocolo HTTP | CS-02 CBO 26, CS-07 LCOM 136, CS-08 WMC 26 | *Extract Class*: 8 handlers a `ErroresHttpHandler` con `@Order(Ordered.HIGHEST_PRECEDENCE)` | `b407185`, `b14c5d2` | `GlobalExceptionHandler` sale del inventario |
| RF-03 Creación de una línea de venta | CS-11 método largo (24 líneas) | *Extract Method*: `crearDetalle(linea)` | `b242875` | `crear` 24 → 16 líneas |

**Lección de RF-02:** la primera medición «después» mostró un *smell* nuevo, el método `construir()` duplicado en los dos handlers (53 tokens);
se corrigió moviéndolo a `CuerpoError.respuesta()` en `b14c5d2`. **Lo que no cambia en RF-03:** el defecto de concurrencia IN-01-D1, porque
corregirlo cambia el comportamiento.
