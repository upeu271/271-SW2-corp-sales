# Registro de deuda técnica

| Campo | Valor |
|---|---|
| Datos | [`deuda-tecnica.csv`](deuda-tecnica.csv) |
| Fecha | 05/05/2027 (semana 8) · Versión 1.0 |

La **deuda técnica** es el costo futuro de una decisión cómoda hoy. Tiene un **principal** (horas para corregirla) y un **interés**
(cuánto encarece cada cambio mientras no se paga). Se registra para que sea una decisión visible y no un olvido.

| Estado | Ítems | Principal |
|---|:---:|---:|
| Pagada en la semana 8 (RF-01 a RF-03) | 3 | 5.5 h |
| Abierta | 7 | 44 h |
| Aceptada (no se pagará) | 2 | 2 h |

**Prioridad alta:** DT-03 (`VentaServiceImpl`, la clase central, con CBO 27) y DT-09 (no hay pruebas de ventas concurrentes, por eso IN-01-D1 sigue oculto).
Los IDs de smells «después» cambian porque `resumir.py` los renumera en cada medición; la columna `origen` conserva el ID original.
