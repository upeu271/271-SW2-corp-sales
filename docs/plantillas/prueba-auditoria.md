# Plantilla · Prueba de auditoría (reproducir un defecto)

**Para qué sirve y cuándo se llena (semana 14).** Convierte un defecto que encontraste **leyendo** el código (inspección, revisión,
valoración) en un defecto **demostrado**: una prueba automatizada que lo provoca, un script que cualquiera puede ejecutar y un CSV con el
resultado de cada ronda. Esta ficha documenta la prueba para que el informe de auditoría la cite como evidencia objetiva. En la **ruta de
auditoría** la prueba no se integra a la suite del equipo auditado; en la **ruta de desarrollo** se convierte en prueba de regresión cuando
corriges el defecto.

## Instrucciones

1. Copia la plantilla a `proyecto/10-producto/prueba-auditoria-<id-defecto>.md` (o agrégala como sección del checklist del producto).
2. Parte del defecto ya registrado: su ID, su ubicación en el código y su severidad. No pruebes «a ver qué sale».
3. Escribe la **invariante** del negocio que el defecto rompe, en una línea que el patrocinador entienda (por ejemplo: «vendidas + stock
   final = stock inicial»).
4. Diseña el escenario para **provocar** el defecto a propósito (barrera para salir a la vez, datos límite, rol concreto) y decide cuántas
   **rondas** repetirlo. Si el defecto no depende del intercalado, basta una ronda.
5. Aísla la prueba: en la ruta de auditoría, un nombre fuera de la convención de tu herramienta (en Maven, que no termine en `Test` ni en `IT`)
   o una etiqueta propia, para que la medición del equipo auditado no cambie. Usa un entorno desechable y deja los datos como estaban.
6. Escribe un script que la ejecute y deje **una fila por ronda** en un CSV. La prueba debe **fallar** mientras el defecto exista.
7. Ejecútala, guarda el CSV y escribe la lectura del resultado y su impacto. Pide a otra persona que repita el comando en su máquina.

## Plantilla

````markdown
# Prueba de auditoría · <ID del defecto>

| Campo | Valor |
|---|---|
| Defecto | <ID> · <ubicación: clase.método, líneas> · severidad <mayor/menor> · encontrado en <acta o artefacto, semana> |
| Criterio que incumple | <fila del checklist del producto y de la matriz o candidato: PR-xx, MC-xx, CH-xx> |
| Invariante | <regla de negocio que debe cumplirse siempre> |
| Prueba | `<ruta del archivo de la prueba>` |
| Por qué no entra a la suite del equipo | <nombre fuera de la convención / etiqueta / carpeta; efecto sobre la medición> |
| Comando | `<comando-del-script> <archivo-csv-de-salida>` |
| Requisitos | <versión del lenguaje o JDK, Docker, base de datos, puertos> |
| Resultados | `<ruta del CSV>` |
| Autor y revisor | <quién la escribió> · <quién la repitió en otra máquina> |
| Fecha | <dd/mm/aaaa> (semana 14) |

## 1. Escenario

- Datos iniciales: <qué prepara la prueba, por ejemplo stock = N>.
- Acción: <qué se ejecuta, cuántas veces y cómo se fuerza la simultaneidad o la condición límite>.
- Rondas: <n>, porque <razón>.
- Resultado esperado si el sistema fuera correcto: <valores>.
- Limpieza: <cómo deja la base o el entorno como estaba>.

## 2. Resultados

| Ronda | <columna 1> | <columna 2> | <…> |
|:---:|:---:|:---:|:---:|
| 1 | <…> | <…> | <…> |

**Lectura:** <qué pasó, cuántas rondas violaron la invariante, si es sistemático u ocasional>.

## 3. Explicación del defecto

<Para defectos de concurrencia, una línea de tiempo de dos transacciones; para otros, la secuencia de pasos que lleva al fallo.>

| Tiempo | <Actor o transacción 1> | <Actor o transacción 2> | <Estado compartido> |
|:---:|---|---|:---:|
| t1 | <…> | | <…> |

## 4. Impacto y siguiente paso

- Impacto en el negocio: <qué le pasa al usuario o al patrocinador>.
- Quién corrige: <equipo auditado / tu equipo>; formas conocidas de corregirlo: <opciones, sin implementarlas si eres auditor>.
- Después de la corrección: el mismo comando debe <pasar>; en la ruta de desarrollo la prueba entra a la suite como regresión.
````

CSV de resultados: define las columnas según tu invariante. El del caso guía usa
`ronda,stock_inicial,cajas,exitosas,rechazadas,stock_final,unidades_sin_descontar`.

## Ejemplo lleno: caso guía

Resumen fiel de la sección 3 del [checklist del producto](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-14/proyecto/10-producto/checklist-producto.md)
y de la prueba
[`VentaConcurrenciaAuditoria.java`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-14/sistema-auditado/sales-backend/src/test/java/pe/edu/upeu/sales/auditoria/VentaConcurrenciaAuditoria.java)
del Equipo Faro (rama `semana-14`).

| Campo | Valor |
|---|---|
| Defecto | IN-01-D1 · `ProductoServiceImpl.descontarStock` · mayor · inspección IN-01 (semana 2): lee, compara y escribe el stock sin bloqueo ni `@Version` |
| Criterio que incumple | PR-01 (corrección funcional) · MC-10 · CH-04 |
| Invariante | Unidades vendidas + stock final = stock inicial, y nunca se venden más unidades que las que hay (DA-03 de SW1) |
| Por qué no entra a la suite | Su nombre no termina en `Test` ni en `IT`: Surefire y Failsafe no la ejecutan por defecto y `medir.sh` mide lo mismo que en las semanas 7 y 8 |
| Comando | `herramientas/auditoria/concurrencia.sh proyecto/10-producto/concurrencia-in01d1.csv` (ejecuta solo esta prueba con `-Dit.test=VentaConcurrenciaAuditoria`) |
| Requisitos | JDK 21 y Docker (Oracle desechable en el puerto 1522, sin volumen; el script lo apaga al terminar) |
| Escenario | Stock 5; 8 cajas que salen a la vez con una `CyclicBarrier` y venden 1 unidad cada una; 5 rondas; al final borra sus ventas y devuelve el stock original |

**Resultados** ([`concurrencia-in01d1.csv`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-14/proyecto/10-producto/concurrencia-in01d1.csv)):
las 5 rondas dieron la misma fila: 8 ventas registradas, 0 rechazadas, stock final 4 y **7 unidades sin descontar**. Si la regla se cumpliera,
habrían pasado 5 ventas, se habrían rechazado 3 y el stock quedaría en 0. Las 8 transacciones leyeron 5 y escribieron 4: una actualización
perdida **sistemática** bajo concurrencia. Corregirla (bloqueo pesimista o `@Version`) le corresponde al Equipo Puente.
