# Plantilla · Inventario de code smells

**Para qué sirve y cuándo se llena (semana 7).** Registra cada elemento del código (método, clase, bloque) que pasó el nivel **aceptable**
de los [niveles de medición](niveles-medicion.md), lo asocia a una subcaracterística de mantenibilidad de la ISO/IEC 25010:2023 y lo
**prioriza** por impacto y esfuerzo. La herramienta detecta; el equipo interpreta y decide qué se corrige, qué queda como deuda técnica y qué es
un falso positivo. En la **ruta de auditoría** inventarías el código del equipo auditado (el auditor no lo corrige: recomienda); en la **ruta de
desarrollo**, tu propio código, y las prioridades más altas se convierten en refactorizaciones de la semana 8. Se llena en la semana 7 y se
vuelve a comparar en la semana 14.

## Instrucciones

1. Mide primero con los niveles ya fijados. Si tu script genera el inventario (como `smells.csv` del caso guía), copia sus filas; si no,
   copia el [CSV vacío](csv/inventario-code-smells.csv) a `proyecto/05-codigo/inventario-code-smells.csv` y llénalo a mano.
2. Una fila por smell: `ID` (CS-01, CS-02…), tipo, ubicación exacta (clase, método o archivo con líneas), métrica, valor y umbral superado.
3. Asocia cada smell a una subcaracterística de **mantenibilidad** con los nombres del glosario del curso: modularidad, reusabilidad,
   analizabilidad, modificabilidad o capacidad de prueba.
4. Prioriza: **impacto** (1–3: cuánto mejora la característica y cuánto cambia esa parte del código) y **esfuerzo** (1–3: cuánto código y
   cuántas pruebas hay que tocar). Prioridad = impacto × (4 − esfuerzo). Agrupa los smells de una misma clase si se corrigen juntos.
5. Decide para cada uno: **refactorizar** (con ID RF-nn y semana), **deuda técnica registrada** o **falso positivo** (explica por qué).
6. Escribe qué **no** es un smell: los defectos funcionales (por ejemplo, de concurrencia) se reportan como hallazgos, no se «refactorizan».
7. No uses comas dentro de las celdas del CSV; si debes, encierra la celda entre comillas.

| Columna del CSV | Qué va | Ejemplo |
|---|---|---|
| `id` | Identificador del smell | `CS-09` |
| `tipo` | Alto acoplamiento, Baja cohesión, Clase grande, Método largo, Alta complejidad, Código duplicado… | `Código duplicado` |
| `ubicacion` | Clase, método o archivo con líneas | `GlobalExceptionHandler:231-237 y RespuestaErrorJson:25-31` |
| `metrica` / `valor` / `umbral` | Métrica que lo detectó, valor medido y umbral superado | `tokens repetidos` / `75` / `>= 50` |
| `herramienta` | Herramienta que midió | `CPD` |
| `subcaracteristica_25010` | Subcaracterística de mantenibilidad afectada | `reusabilidad` |
| `impacto` / `esfuerzo` / `prioridad` | 1–3, 1–3 y el producto impacto × (4 − esfuerzo) | `3` / `1` / `9` |
| `decision` | Refactorizar (RF-nn), deuda técnica o falso positivo | `RF-01 (semana 8)` |

## Plantilla

```markdown
# Inventario de code smells

| Campo | Valor |
|---|---|
| Fuente | <archivo de datos, p. ej. medicion-antes/smells.csv, y los niveles usados> |
| Código medido | <repositorio, carpeta y commit o rama> |
| Elaborado por | <nombre (rol)> · priorizado con <nombre (rol)> |
| Fecha | <dd/mm/aaaa> (semana 7) · Versión <1.0> |

Un elemento entra al inventario cuando una métrica pasa el nivel aceptable (🔴).

## 1. Inventario

| ID | Tipo de smell | Ubicación | Métrica | Valor | Umbral | Característica 25010 afectada |
|---|---|---|---|:---:|:---:|---|
| CS-01 | <tipo> | <clase, método o líneas> | <métrica> | <valor> | <umbral> | Mantenibilidad · <subcaracterística> |

## 2. Priorización

Impacto (1–3) · Esfuerzo (1–3) · Prioridad = impacto × (4 − esfuerzo).

| ID | Impacto | Esfuerzo | Prioridad | Decisión |
|---|:---:|:---:|:---:|---|
| <CS-nn o grupo> | <n: razón> | <n: razón> | <n> | <RF-nn (semana 8) · Deuda técnica registrada · Falso positivo: razón> |

## 3. Lo que el inventario no incluye

- <defectos funcionales que las métricas no ven y dónde se reportan>
- <avisos menores que se registran como deuda y por qué>
```

## Ejemplo lleno: caso guía

Resumen fiel del [inventario de code smells del Equipo Faro](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-07/proyecto/05-codigo/inventario-code-smells.md)
(rama `semana-07`, 28/04/2027), elaborado por Gabriel y priorizado con Iván a partir de
[`medicion-antes/smells.csv`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-07/proyecto/05-codigo/medicion-antes/smells.csv).
Hay **11 smells**: 6 de alto acoplamiento (CBO > 20), 1 de baja cohesión, 1 de clase grande, 1 de código duplicado y 2 métodos largos.
`GlobalExceptionHandler` concentra 4 (CS-02, CS-07, CS-08 y CS-09).

| ID | Impacto | Esfuerzo | Prioridad | Decisión |
|---|:---:|:---:|:---:|---|
| CS-09 Duplicado (`GlobalExceptionHandler` y `RespuestaErrorJson`, 75 tokens) | 3 | 1 | **9** | RF-01 (semana 8) |
| CS-07 + CS-08 + CS-02 `GlobalExceptionHandler` (LCOM 136, WMC 26, CBO 26) | 3 | 2 | **6** | RF-02 (semana 8) |
| CS-11 `VentaServiceImpl.crear` (24 líneas) | 2 | 1 | **6** | RF-03 (semana 8) |
| CS-10 `AuthServiceImpl.registrar` (24 líneas) | 1 | 1 | 3 | Deuda técnica registrada |
| CS-01, CS-04, CS-06 *services* (CBO 24, 21 y 26) | 2 | 3 | 2 | Deuda técnica registrada |
| CS-03, CS-05 *controllers* (CBO 25 y 26) | 1 | 3 | 1 | Falso positivo parcial: el CBO lo inflan las anotaciones de Spring |

Fuera del inventario quedan el defecto de concurrencia **IN-01-D1** (es un defecto funcional, no un smell) y, como deuda menor, los 26 números
mágicos de Checkstyle y los 22 avisos `EI_EXPOSE_REP` de SpotBugs. El §3 también resuelve los defectos menores que la inspección IN-01 envió
al inventario: IN-01-D3 es el mismo problema que CS-11 (RF-03); IN-01-D4 queda como deuda menor sin acción (ninguna herramienta lo detecta);
IN-01-D5 es trivial y se acepta; IN-01-D2 (sin prueba de concurrencia) es de fiabilidad y pasa al registro de deuda técnica de la semana 8.
