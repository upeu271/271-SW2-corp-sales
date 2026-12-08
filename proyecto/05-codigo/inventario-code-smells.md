# Inventario de code smells

| Campo | Valor |
|---|---|
| Fuente | [`medicion-antes/smells.csv`](medicion-antes/smells.csv), generado por `resumir.py` con los umbrales de [`niveles.json`](../../herramientas/medicion/niveles.json) |
| Elaborado por | Gabriel · priorizado con Iván |
| Fecha | 28/04/2027 (semana 7) · Versión 1.0 |

Un elemento entra al inventario cuando una métrica pasa el nivel **aceptable** (🔴). La herramienta detecta; el equipo **interpreta**
y decide qué vale la pena corregir.

## 1. Inventario

| ID | Tipo de smell | Ubicación | Métrica | Valor | Umbral | Característica 25010 afectada |
|---|---|---|---|:---:|:---:|---|
| CS-01 | Alto acoplamiento | `AuthServiceImpl` | CBO | 24 | > 20 | Mantenibilidad · modularidad |
| CS-02 | Alto acoplamiento | `GlobalExceptionHandler` | CBO | 26 | > 20 | Mantenibilidad · modularidad |
| CS-03 | Alto acoplamiento | `ProductoController` | CBO | 25 | > 20 | Mantenibilidad · modularidad |
| CS-04 | Alto acoplamiento | `ProductoServiceImpl` | CBO | 21 | > 20 | Mantenibilidad · modularidad |
| CS-05 | Alto acoplamiento | `VentaController` | CBO | 26 | > 20 | Mantenibilidad · modularidad |
| CS-06 | Alto acoplamiento | `VentaServiceImpl` | CBO | 26 | > 20 | Mantenibilidad · modularidad |
| CS-07 | Baja cohesión | `GlobalExceptionHandler` | LCOM | 136 | > 50 | Mantenibilidad · analizabilidad |
| CS-08 | Clase grande | `GlobalExceptionHandler` | WMC | 26 | > 20 | Mantenibilidad · analizabilidad |
| CS-09 | Código duplicado | `GlobalExceptionHandler` 231–237 y `RespuestaErrorJson` 25–31 | tokens repetidos | 75 | ≥ 50 | Mantenibilidad · reusabilidad |
| CS-10 | Método largo | `AuthServiceImpl.registrar` | líneas | 24 | > 20 | Mantenibilidad · modificabilidad |
| CS-11 | Método largo | `VentaServiceImpl.crear` | líneas | 24 | > 20 | Mantenibilidad · modificabilidad |

## 2. Priorización

Impacto: cuánto mejora la característica si se corrige y cuánto riesgo de cambio futuro tiene la clase (1–3).
Esfuerzo: cuánto código y cuántas pruebas hay que tocar (1–3). Prioridad = impacto × (4 − esfuerzo).

| ID | Impacto | Esfuerzo | Prioridad | Decisión |
|---|:---:|:---:|:---:|---|
| CS-09 Duplicado | 3: el formato de error vive en dos lugares; un cambio en uno rompe la uniformidad que costó 3 correcciones | 1 | **9** | **RF-01** (semana 8) |
| CS-07 + CS-08 + CS-02 `GlobalExceptionHandler` | 3: la clase más corregida del historial | 2 | **6** | **RF-02** (semana 8): separar los errores del protocolo HTTP |
| CS-11 `VentaServiceImpl.crear` | 2: la venta es el proceso central y crecerá con la segunda tienda | 1 | **6** | **RF-03** (semana 8): extraer la creación del detalle |
| CS-10 `AuthServiceImpl.registrar` | 1: casi no cambia | 1 | 3 | Deuda técnica registrada |
| CS-01, CS-04, CS-06 *services* | 2 | 3: dividir un service cambia muchos tests | 2 | Deuda técnica registrada |
| CS-03, CS-05 *controllers* | 1: el CBO lo inflan las anotaciones de Spring | 3 | 1 | Falso positivo parcial; se documenta |

## 3. Lo que el inventario no incluye

- **IN-01-D1** (actualización perdida de stock) no es un *smell*: es un **defecto** de corrección funcional. Se reporta como hallazgo, no se «refactoriza»:
  corregirlo cambia el comportamiento (requiere `@Version` o un bloqueo).
- **Los defectos menores de la inspección IN-01** (el acta los envía a este inventario): IN-01-D3 (método `crear` largo) es el mismo
  problema que **CS-11** y se atiende con RF-03; IN-01-D4 (dos búsquedas del producto por línea) no lo detecta ninguna herramienta y
  Hibernate lo resuelve con una sola consulta, así que se anota como deuda menor sin acción; IN-01-D5 (usuario en el log INFO) es trivial
  y se acepta si los logs están protegidos. IN-01-D2 (sin prueba de concurrencia) es de fiabilidad, no de mantenibilidad: queda en el
  registro de deuda técnica de la semana 8.
- Los 26 números mágicos de Checkstyle y los 22 avisos `EI_EXPOSE_REP` se registran como deuda menor: la mayoría están en configuración
  (tiempos de expiración, tamaños de clave) y en entidades JPA, donde exponer la lista es el patrón esperado.
