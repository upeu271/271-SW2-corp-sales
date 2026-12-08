# Semana 14 · SCAMPI: auditoría del software

<!-- gen:encabezado -->
| Unidad | Semana | Fechas | Rama de inicio | Rama de llegada | Tiempo total |
|---|:---:|---|---|---|---|
| 3. Modelo de madurez y desarrollo de la auditoría | 14 de 16 | 14/06–20/06/2027 | [`semana-13`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-13) | [`semana-14`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-14) | 4 h académicas (2 h teoría + 2 h práctica) + 1 h autónoma |
<!-- /gen:encabezado -->

<!-- gen:meditacion -->
## 🙏 Meditación (3–5 min) · Pesas justas, inventario que cuadra

**Dimensión del carácter:** Ejecución

**Lectura:** Proverbios 11:1

**Idea central del pasaje:** El proverbio contrapone la balanza tramposa, que Dios rechaza, con la pesa exacta, que le agrada. La honradez no se queda en la intención: se ve en el instrumento con que se mide lo que se vende.

En el mercado antiguo, la trampa estaba en la pesa: el cliente pagaba un kilo y se llevaba menos. En el Sistema de Ventas la trampa no la puso nadie a propósito, pero el efecto se parece: ocho cajas venden ocho unidades de un producto que solo tenía cinco, y el inventario dice que queda cuatro. La balanza del minimarket está descalibrada, aunque cada venta parezca correcta por separado. Esta semana el Equipo Faro no se conformó con decir «el código se ve mal»: escribió una prueba, la ejecutó cinco veces y guardó cada resultado. Ejecutar con justicia es eso: medir con un instrumento que otro puede revisar y repetir. Lo mismo vale para tu propio trabajo. Cuando dices «ya lo terminé» o «ya lo entendí», ¿con qué pesa lo mides? Un aprendizaje autónomo honesto se comprueba con una prueba, no con una sensación.

**Para dialogar:** ¿Qué «pesa» usas para decir que tu parte del proyecto está terminada? ¿La aceptaría alguien que no confía en ti?

**Aplicación práctica:** Elige un criterio de tu checklist que hoy marcarías como cumplido «porque sí» y déjale una evidencia que otra persona pueda repetir: un comando, una prueba o un archivo con su ruta.

<sub>Esta meditación forma parte de las [16 meditaciones del curso](../../meditaciones.md).</sub>
<!-- /gen:meditacion -->

## 🎯 Meta de hoy

En las semanas 12 y 13 auditaste el **proceso**: cómo gestionó y cómo construyó el equipo auditado. Hoy auditas el **producto**: el
software que se entregó, backend y frontend, contra los criterios de calidad que tu equipo fijó en la matriz de calidad.

Al terminar la sesión, tu equipo tendrá en su repositorio:

1. Un **checklist de auditoría del producto** basado en la ISO/IEC 25010:2023: cada criterio con su componente, su subcaracterística,
   el resultado (sí, no o parcial), la **evidencia** que otro puede repetir y la fila de la matriz o el candidato a hallazgo de donde salió.
2. Una **prueba de auditoría** que **reproduce** un defecto que antes solo se había leído en el código, con su script y su CSV de resultados.
3. La **evidencia del frontend** generada por un script: pruebas, tamaño del bundle, formato y vulnerabilidades de dependencias, con fecha.
4. La **decisión** de qué candidatos a hallazgo pasan a la consolidación de la semana 15 y cuáles quedan como observación.

¿Para qué sirve? El producto de la Unidad 3 es el **informe de auditoría** con hallazgos, impacto y riesgo. Un hallazgo de producto sin
evidencia reproducible es fácil de discutir; uno con una prueba que falla cinco de cinco veces, no.

## 🔥 Reto de arranque

En la semana 2, el acta de la inspección IN-01 dijo esto del método que descuenta el stock: *«Si dos cajas venden la última unidad a la vez,
ambas leen stock = 1, ambas pasan la validación y ambas escriben stock = 0: se registran dos ventas con una sola unidad.»* Severidad: **mayor**.

Doce semanas después, imagina que alguien del Equipo Puente responde así (la frase es un ejercicio; no está en el acta de la entrevista):

> «Eso es teórico. Tenemos 124 pruebas en verde, el sistema pasó la aceptación y en el minimarket nunca nos pasó.»

En grupos de tres, durante **7 minutos**:

1. ¿Qué tiene razón en la respuesta del Equipo Puente y qué no?
2. ¿Qué evidencia haría falta para que la discusión **termine**, sin depender de quién habla más fuerte?
3. Si tuvieras que demostrarlo con una prueba automatizada, ¿qué harías que «pase a la vez»? ¿Cuántas veces la repetirías?

> [!NOTE]
> «Nunca nos pasó» no es lo mismo que «no puede pasar»: con tres cajas en hora punta, puede que haya pasado sin que nadie lo notara. Hoy
> el Equipo Faro convierte el defecto **leído** en un defecto **demostrado**: 8 ventas simultáneas de 1 unidad sobre un stock de 5, en 5 rondas.
> El resultado no deja lugar a dudas, y lo verás en el bloque B.

## 🗺️ Ruta de la sesión

<!-- gen:ruta -->
| Bloque | Duración | Reloj |
|---|:---:|:---:|
| Meditación y reto de arranque | 15 min | 0:00 – 0:15 |
| Teoría en corto + explicación interactiva | 60 min | 0:15 – 1:15 |
| Taller guiado sobre el caso | 60 min | 1:15 – 2:15 |
| Ahora tu proyecto | 50 min | 2:15 – 3:05 |
| Dinámica de equipo | 25 min | 3:05 – 3:30 |
| Retos por niveles | 15 min | 3:30 – 3:45 |
| Autoevaluación y cierre | 15 min | 3:45 – 4:00 |
<!-- /gen:ruta -->

## 📚 Teoría en corto

### Auditar el producto dentro de SCAMPI

El plan de auditoría del caso usa SCAMPI v1.3 **clase C** como referencia ([fuentes §4(c)](../fuentes.md)). La auditoría del producto
pertenece a la fase **2 Conducir** (*Conduct Appraisal*): examinar, documentar y verificar evidencia objetiva. Lo que cambia es el **objeto**:

| | Auditoría del proceso (S12, S13) | Auditoría del producto (hoy) |
|---|---|---|
| Pregunta | ¿El equipo **hizo** la práctica? | ¿El producto **cumple** el criterio? |
| Referencia | Prácticas CMMI e ISO/IEC 29110 | ISO/IEC 25010:2023 y la matriz de calidad (MC-05 a MC-12) |
| Evidencia típica | Artefactos (planes, actas) y afirmaciones (entrevistas) | Código, resultados de herramientas y **pruebas que se ejecutan** |
| Resultado por ítem | FI, LI, PI, NI, NY | Sí, no o parcial (regla del curso) |
| Cómo se discute | «Muéstrame el acta» | «Ejecútalo otra vez» |

> [!IMPORTANT]
> La escala FI/LI/PI/NI/NY de SCAMPI sirve para **prácticas**. Un criterio de producto («ninguna venta deja el stock descuadrado») se
> cumple o no se cumple; por eso el curso usa sí, no y parcial en el checklist del producto. Lo que sí se mantiene de SCAMPI es la
> regla de oro: **toda conclusión distinta de «cumple» lleva su evidencia y su brecha escritas**.

### Del criterio de la matriz a la evidencia

La ISO/IEC 25010 te da las características y subcaracterísticas; **no** te da los criterios. Cada criterio del checklist sale de una meta que
tu equipo ya escribió (matriz de calidad), de un candidato a hallazgo pendiente o de un compromiso del equipo auditado (Charter, decisiones de
arquitectura). Un buen criterio se puede contestar con sí o no mirando una evidencia concreta:

| Criterio débil | Criterio auditable | Evidencia |
|---|---|---|
| «El sistema es seguro» | No hay secretos versionados en el repositorio | Ruta del archivo en el repositorio público |
| «El inventario funciona bien» | Las ventas simultáneas del mismo producto respetan el stock | CSV de una prueba que lanza ventas a la vez |
| «El frontend es liviano» | El bundle inicial está dentro del presupuesto de `angular.json` | Salida de `ng build` con el tamaño |

Hay **tres tipos de evidencia** del producto, de menor a mayor fuerza frente a una discusión:

| Tipo | Ejemplo del caso | Fuerza |
|---|---|---|
| **Revisión** (leer código o configuración) | `PATCH /api/v1/ventas/{id}/anular` recibe solo el id | Buena si cita archivo y línea; se discute la interpretación |
| **Herramienta** (medición automática) | `medir.sh`: 0 métodos con complejidad > 10; 124 pruebas, 0 fallidas | Repetible; solo mide lo que la herramienta sabe medir |
| **Reproducción** (una prueba que provoca el defecto) | `concurrencia.sh`: 5 de 5 rondas con 7 unidades sin descontar | La más fuerte: muestra el **efecto** en el negocio |

### Leer no es probar: de la inspección a la reproducción

La inspección (estática) encuentra el defecto **razonando**; la reproducción (dinámica) lo **provoca**. Necesitas las dos: sin la inspección
no sabrías qué escenario probar (las 124 pruebas nunca lo probaron); sin la reproducción, el defecto queda como una opinión de auditor.

```mermaid
flowchart LR
    I["S2 · Inspección IN-01: leer descontarStock"] --> D["IN-01-D1 mayor y IN-01-D2 sin prueba"]
    D --> C["Candidato CH-04 y MC-10 en 0 en la valoración S9"]
    C --> H["Hipótesis e invariante: vendidas + stock final = stock inicial"]
    H --> P["Prueba de auditoría: 8 cajas a la vez, 5 rondas"]
    P --> E["concurrencia-in01d1.csv: 5 de 5 rondas con 7 unidades sin descontar"]
    E --> K{"¿Se reprodujo?"}
    K -- "sí" --> F["PR-01 no cumple: CH-04 pasa a hallazgo"]
    K -- "no" --> O["Registrar las condiciones probadas y revisar la hipótesis"]
```

### La actualización perdida

`ProductoServiceImpl.descontarStock` hace tres cosas dentro de la transacción de la venta: **leer** el stock, **comparar** con la cantidad
pedida y **escribir** el nuevo valor. Ninguna de las tres bloquea el registro. Con dos cajas y la última unidad:

| Tiempo | Caja 1 (transacción T1) | Caja 2 (transacción T2) | Stock en la base |
|:---:|---|---|:---:|
| t1 | Lee el stock: **1** | | 1 |
| t2 | | Lee el stock: **1** | 1 |
| t3 | Compara 1 ≥ 1: pasa | | 1 |
| t4 | | Compara 1 ≥ 1: pasa | 1 |
| t5 | Escribe 1 − 1 = 0 y confirma | | **0** |
| t6 | | Escribe 1 − 1 = 0 y confirma | **0** |

Resultado: **dos ventas registradas con una sola unidad**. La escritura de T2 pisa la de T1 sin enterarse de que existió: eso es una
*actualización perdida* (*lost update*). Oracle trabaja por defecto con el nivel de aislamiento *read committed*, que evita leer datos sin
confirmar, pero **no** evita este patrón de leer, decidir y escribir.

Tres formas conocidas de evitarlo (corregirlo le toca al Equipo Puente, no al auditor):

| Técnica | Cómo funciona | Qué ve la segunda caja |
|---|---|---|
| **Bloqueo pesimista** (`@Lock(PESSIMISTIC_WRITE)` en JPA, `SELECT … FOR UPDATE` en SQL) | La primera transacción que lee bloquea la fila hasta confirmar | Espera; luego lee 0 y la venta se rechaza por stock insuficiente |
| **Bloqueo optimista** (`@Version` en la entidad) | Cada escritura exige que la versión no haya cambiado desde la lectura | Su escritura falla por conflicto; la venta se deshace y se puede reintentar |
| **Actualización condicional** (`UPDATE … SET STOCK = STOCK - ? WHERE ID = ? AND STOCK >= ?`) | La comparación y la escritura ocurren en una sola sentencia atómica | Afecta 0 filas: la venta se rechaza |

### Una prueba de auditoría no es una prueba más del equipo

| Rasgo | Por qué | En el caso |
|---|---|---|
| Comprueba una **invariante** del negocio, no un detalle | Lo que importa es el efecto: el stock debe cuadrar | Vendidas + stock final = stock inicial, y nunca más ventas que unidades |
| Provoca el escenario **a propósito** | El intercalado al azar casi nunca aparece en una prueba secuencial | `CyclicBarrier`: las 8 cajas salen al mismo tiempo |
| Se **repite** | Una ronda puede ser casualidad; cinco iguales, no | 5 rondas, una fila del CSV por ronda |
| **Falla** mientras el defecto exista | El fallo es la evidencia | El script informa «la prueba FALLA: el defecto se reprodujo» |
| **No altera** la medición del equipo auditado | El auditor no cambia lo que mide | Su nombre no termina en `Test` ni en `IT`: ni Surefire ni Failsafe la ejecutan por defecto |
| Corre en un entorno **desechable** y limpia sus datos | No contamina nada | Oracle en el puerto 1522, sin volumen; borra sus ventas y devuelve el stock original |

### ¿Hallazgo u observación?

Regla del curso para decidir (no es texto de la norma; queda escrita en el plan de auditoría de tu equipo):

| Pasa a **hallazgo** si… | Queda como **observación** si… |
|---|---|
| Incumple un criterio acordado (matriz, Charter, regla de negocio) | El incumplimiento es parcial o el criterio es del auditor y no del acuerdo |
| Tiene evidencia objetiva que otro puede verificar o reproducir | La evidencia es indirecta o solo de segunda mano |
| Tiene impacto en el negocio o en un compromiso firmado | Su riesgo ya queda cubierto por otro hallazgo, o es una oportunidad de mejora |

<!-- gen:enlaces -->
> [!TIP]
> **Explicación interactiva de la semana 14:** [ábrela en GitHub Pages](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-14/)
> o, si clonaste el repositorio, con doble clic en [`docs/interactivo/semana-14/index.html`](../../interactivo/semana-14/index.html).
<!-- /gen:enlaces -->

## 🛠️ Taller guiado: el caso guía

El *Equipo Faro* dedicó la semana 14 a la tarea **T-14 Auditar el producto (25010)**. Iván y Gabriel auditaron; Helena revisó. Todo está en
la rama `semana-14`:

```bash
git diff semana-13 semana-14 --stat
#  herramientas/auditoria/concurrencia.sh                     (nuevo)
#  herramientas/auditoria/frontend.sh                         (nuevo)
#  proyecto/10-producto/checklist-producto.md y .csv          (nuevos: PR-01 a PR-20)
#  proyecto/10-producto/concurrencia-in01d1.csv               (nuevo)
#  proyecto/10-producto/frontend/                             (resumen-frontend.csv, pruebas.log, npm-audit.json)
#  sistema-auditado/sales-backend/src/test/java/pe/edu/upeu/sales/auditoria/VentaConcurrenciaAuditoria.java
#  proyecto/02-gestion-29110/registro-seguimiento.csv         (+1 fila: T-14)
```

### Bloque A · Del criterio de la matriz al checklist del producto

Abre [`checklist-producto.md`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-14/proyecto/10-producto/checklist-producto.md)
y su [CSV](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-14/proyecto/10-producto/checklist-producto.csv). Tiene **20 criterios**
(PR-01 a PR-20) con ocho columnas: `id, componente, caracteristica, subcaracteristica, criterio, cumple, evidencia, matriz_o_candidato`.

- [ ] Rastrea el origen de cada criterio. Ocho responden a las metas MC-05 a MC-12 de la matriz de calidad; cinco filas citan un candidato
  CH-04 a CH-07 (tres de ellas, también una meta); PR-09 sale de la decisión DA-04 de SW1, y las otras nueve son criterios nuevos (frontend,
  tolerancia a fallos, completitud funcional):

  ```bash
  git show semana-14:proyecto/03-charter/matriz-calidad.csv | grep -E "^MC-(0[5-9]|1[0-2])"
  git show semana-14:proyecto/07-avance/reporte-avance-u2.md | grep -E "CH-0[4-7]"
  git show semana-14:proyecto/10-producto/checklist-producto.csv \
    | python3 -c "import csv,sys; [print(r['id'], r['componente'], r['cumple'], r['matriz_o_candidato']) for r in csv.DictReader(sys.stdin)]"
  ```

- [ ] Completa la tabla de rastreo (está en la sección 2 del checklist):

  | Origen | Criterios del checklist | ¿Cumple? |
  |---|---|---|
  | MC-05 complejidad · MC-07 duplicación · MC-09 pruebas · MC-12 SpotBugs | PR-10, PR-12, PR-03, PR-08 | ✅ los cuatro |
  | MC-06 modularidad (CBO) | PR-11: 5 clases con CBO > 20 (meta ≤ 2) | ❌ |
  | MC-08 cobertura · CH-07 | PR-13: 85.7 % de líneas, 60.3 % de ramas (meta 70 %) | 🟡 parcial |
  | MC-10 corrección · CH-04 | PR-01 (ventas simultáneas) y PR-04 (sin prueba en la suite) | ❌ ❌ |
  | MC-11 confidencialidad · CH-05 | PR-06: `keys/dev-private.pem` y la contraseña `123456` | ❌ |
  | CH-06 responsabilidad | PR-07: la anulación no registra quién ni por qué | ❌ |

- [ ] Cuenta por característica y compara con la tabla de la §1 del checklist: adecuación funcional **1 de 2**, fiabilidad **3 de 4**,
  seguridad **5 de 7**, mantenibilidad **4 de 6**, eficiencia de desempeño **1 de 1**. En total, **14 de 20 (70 %)**. El parcial (PR-13) no suma.
- [ ] Fíjate en la columna `componente`: hay criterios del **backend**, del **frontend** y del **proceso de pruebas** (PR-02 y PR-04). Un
  checklist de producto que solo mira el backend deja fuera lo que usa la cajera.
- [ ] Lee PR-07 completo. Es la **contradicción** de esta semana: el acta de aceptación de SW1 marca el objetivo **OE-4** como cumplido
  («2 de 2 anulaciones» con usuario y motivo), pero el endpoint recibe solo el id y la interfaz no pide motivo. Compruébalo tú:

  ```bash
  git show semana-14:sistema-auditado/sales-backend/src/main/java/pe/edu/upeu/sales/ventas/venta/controller/VentaController.java | grep -n -A1 "PatchMapping"
  #  113:    @PatchMapping("/{id}/anular")
  #  114-    public ResponseEntity<VentaResponse> anular(@PathVariable Long id) {
  git show semana-14:sistema-auditado/sales-frontend/src/app/features/ventas/venta-service.ts | grep -n -A1 "anular("
  ```

> [!IMPORTANT]
> **Punto de control A.** Elige dos criterios: uno que se cumple y uno que no. Para cada uno, escribe en una línea la evidencia que
> permitiría a otra persona verificarlo **sin preguntarte nada**. Luego responde: ¿por qué PR-11 no cumple y, aun así, no es un candidato a hallazgo?
> (No hay una sola respuesta correcta: discútelo con la regla de hallazgo u observación de la teoría.)

### Bloque B · Reproducir IN-01-D1 con una prueba

Abre la prueba
[`VentaConcurrenciaAuditoria.java`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-14/sistema-auditado/sales-backend/src/test/java/pe/edu/upeu/sales/auditoria/VentaConcurrenciaAuditoria.java)
y el script [`concurrencia.sh`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-14/herramientas/auditoria/concurrencia.sh).

- [ ] Lee las constantes y la invariante. `STOCK_INICIAL = 5`, `CAJAS = 8`, `RONDAS = 5`. En cada ronda pone el stock en 5, crea 8 hilos que
  esperan en una `CyclicBarrier` (salen todos a la vez) y cada uno llama a `ventaService.crear(...)` con 1 unidad. Cuenta las ventas exitosas y
  las rechazadas por `StockInsuficienteException`, y comprueba: `exitosas + stockFinal == STOCK_INICIAL` y `exitosas <= STOCK_INICIAL`.
- [ ] Responde la pregunta del encargo: **¿por qué su nombre no termina en `Test` ni en `IT`?** Por convención, Surefire ejecuta las clases
  `*Test` y Failsafe las `*IT`. Con otro nombre, `medir.sh` no la ve y las cifras de las semanas 7 y 8 (124 pruebas, 0 fallidas) siguen
  midiendo **lo mismo**. Si se llamara `VentaConcurrenciaIT`, la suite del Equipo Puente fallaría de pronto y la medición dejaría de ser
  comparable. El script la ejecuta **a propósito** con `-Dit.test=VentaConcurrenciaAuditoria`.
- [ ] Revisa los requisitos: **JDK 21** (el script lo busca con `JAVA21` o `/usr/libexec/java_home -v 21`) y **Docker** (levanta el Oracle
  desechable de `herramientas/medicion/oracle-medicion.yml` en el puerto 1522 y lo apaga al final).
- [ ] En tu clon del caso guía, ejecútalo (la primera vez tarda varios minutos: descarga la imagen de Oracle y las dependencias de Maven):

  ```bash
  git switch semana-14
  herramientas/auditoria/concurrencia.sh proyecto/10-producto/concurrencia-in01d1.csv
  # La prueba FALLA: el defecto se reprodujo (ver .../proyecto/10-producto/concurrencia-in01d1.csv).
  cat proyecto/10-producto/concurrencia-in01d1.csv
  # ronda,stock_inicial,cajas,exitosas,rechazadas,stock_final,unidades_sin_descontar
  # 1,5,8,8,0,4,7
  # ...
  # 5,5,8,8,0,4,7
  git status --short proyecto/10-producto   # sin salida: obtuviste lo mismo que el Equipo Faro
  ```

- [ ] Interpreta una fila: **8 ventas registradas, 0 rechazadas, stock final 4**. Si la regla se cumpliera, habrían pasado 5 ventas, se
  habrían rechazado 3 y el stock quedaría en 0. Las unidades sin descontar son `exitosas + stock_final − stock_inicial = 8 + 4 − 5 = 7`.
- [ ] Explica el número con una línea de tiempo de dos de las ocho transacciones (cópiala en tu cuaderno y complétala):

  | Tiempo | T1 (caja 1) | T2 (caja 2) | Stock en la base |
  |:---:|---|---|:---:|
  | t1 | Lee **5** | | 5 |
  | t2 | | Lee **5** | 5 |
  | t3 | 5 ≥ 1: pasa | 5 ≥ 1: pasa | 5 |
  | t4 | Escribe 4 y confirma | | 4 |
  | t5 | | Escribe 4 y confirma | **4** (debió ser 3) |

  Con ocho cajas pasa lo mismo ocho veces: todas leen 5 antes de que ninguna confirme, todas escriben 4. Siete descuentos se pierden.
- [ ] Ensaya los intercalados en el **simulador de concurrencia** de la página interactiva: ejecuta paso a paso dos cajas, provoca la
  actualización perdida, y luego activa «con bloqueo» y «con @Version» para ver cómo cada técnica la evita.

> [!IMPORTANT]
> **Punto de control B.** Explica a tu compañero, sin mirar la guía, por qué el stock final es **4** y no 0, ni −3. Después responde: ¿por qué
> el Equipo Faro repitió la prueba **5** veces y guardó **una fila por ronda**, en lugar de informar «falló una vez»?

### Bloque C · Evidencia reproducible del frontend

El checklist tiene **7 criterios del frontend** (PR-14 a PR-20) y los 7 se cumplen. Los de herramienta salen de
[`frontend.sh`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-14/herramientas/auditoria/frontend.sh), que instala las dependencias
exactas (`npm ci`), ejecuta las pruebas, compila para producción, revisa el formato con Prettier y consulta `npm audit`.

- [ ] Requisito: **Node 22** con npm. Ejecuta el script en tu clon:

  ```bash
  node --version   # v22.x
  herramientas/auditoria/frontend.sh proyecto/10-producto/frontend
  #    archivos_de_prueba                   24 archivos
  #    pruebas_unitarias_frontend           126 pruebas
  #    pruebas_fallidas_frontend            0 pruebas
  #    compilacion_produccion               correcta
  #    bundle_inicial                       353.65 kB
  #    bundle_inicial_transferido           95.28 kB
  #    formato_prettier                     correcto
  #    vulnerabilidades_altas_o_criticas    0 avisos
  #    vulnerabilidades_total               0 avisos
  ```

- [ ] Compara con [`resumen-frontend.csv`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-14/proyecto/10-producto/frontend/resumen-frontend.csv)
  y con [`pruebas.log`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-14/proyecto/10-producto/frontend/pruebas.log)
  («Test Files 24 passed (24)», «Tests 126 passed (126)»).
- [ ] Ubica el presupuesto del bundle: `angular.json` avisa a **400 kB** y da error a **500 kB**. Con 353.65 kB, el bundle usa el 88 % del
  límite de aviso: cumple PR-15, pero con poco margen para crecer.
- [ ] Ahora mira qué cambió en Git:

  ```bash
  git status --short proyecto/10-producto/frontend
  git diff proyecto/10-producto/frontend/resumen-frontend.csv
  ```

  La fuente de `npm audit` lleva la **fecha** del día (el Equipo Faro lo ejecutó el **2026-12-08**). La base de vulnerabilidades cambia cada día:
  hoy puede aparecer un aviso que esa fecha no existía, sin que nadie toque el código. Por eso el checklist escribe «0 avisos (cambia con la
  fecha)». También verás registros que el Equipo Faro no versionó (`npm-ci.log`, `build.log`, `prettier.log`): decide si tu equipo los guarda.
- [ ] Revisa los criterios del frontend que **no** salen del script, sino de una revisión del código: PR-17 (guards de sesión y rol con su
  prueba `guards.spec.ts`), PR-18 (token en `sessionStorage`, con el riesgo XSS declarado) y PR-19 (un solo interceptor de errores HTTP).

> [!IMPORTANT]
> **Punto de control C.** Si dentro de un mes ejecutas `frontend.sh` y `npm audit` muestra 1 vulnerabilidad alta, ¿el Equipo Faro se equivocó
> el 2026-12-08? ¿Qué harías con PR-16 en tu checklist? (No se equivocó: la evidencia vale para su fecha. Registra el nuevo resultado con su
> fecha; no reescribas el anterior.)

### Bloque D · Decidir qué candidatos pasan a hallazgo

La §4 del checklist cierra los cuatro candidatos que la auditoría del producto tenía pendientes. Aplica la regla de hallazgo u observación
**antes** de leer la decisión del Equipo Faro:

| Candidato | Lo que muestra la auditoría del producto | Tu decisión | Equipo Faro |
|---|---|:---:|:---:|
| CH-04 Venta concurrente (IN-01-D1, IN-01-D2) | Reproducido en 5 de 5 rondas; sin prueba en la suite del equipo | | ✅ Hallazgo |
| CH-05 Secretos versionados | Clave privada y contraseña en la rama `semana-16` de LP2, repositorio público | | ✅ Hallazgo |
| CH-06 Anulación sin usuario ni motivo | Backend (solo el id) e interfaz (sin campo de motivo); el acta de SW1 declara OE-4 cumplido | | ✅ Hallazgo |
| CH-07 Cobertura de ramas 60.3 % | Confirmado frente a la meta de 70 % | | 🟡 Observación |

- [ ] Discute CH-07 en pareja. La cobertura sí incumple la meta MC-08, pero su **riesgo real** es el escenario que ninguna prueba cubre, y ese
  escenario ya es el hallazgo CH-04. Subir la cobertura de ramas sin una prueba de concurrencia no habría detectado IN-01-D1.
- [ ] Discute CH-06: ¿el hallazgo es del **producto** (el sistema no registra quién ni por qué), del **proceso** (se aceptó un objetivo con una
  evidencia que el sistema no puede producir) o de los dos? Anota qué le preguntarías al Equipo Puente sobre cómo midió «2 de 2 anulaciones».
- [ ] Revisa el costo en el registro de seguimiento: T-14, **25 h planificadas y 29 reales** (+4 h por la prueba contra Oracle y la evidencia
  del frontend). Acumulado T-01 a T-14: **350 h planificadas y 379 reales** (+29 h, +8.3 %), todavía bajo el 10 % del criterio de control.

  ```bash
  git show semana-14:proyecto/02-gestion-29110/registro-seguimiento.csv | tail -1
  ```

> [!IMPORTANT]
> **Punto de control D.** Redacta el hallazgo CH-04 en tres líneas con esta forma: **criterio** (qué debía cumplirse), **evidencia** (qué se
> observó, con su archivo o comando) e **impacto** (qué le pasa al minimarket). Guárdalo: en la semana 15 le agregarás el riesgo y la acción.

## 🚀 Ahora tu proyecto

Repite el taller con **tu proyecto**. Usa la [plantilla del checklist del producto](../../plantillas/checklist-producto.md) con su
[CSV sin evaluar](../../plantillas/csv/checklist-producto.csv) y la [plantilla de prueba de auditoría](../../plantillas/prueba-auditoria.md).

**🔎 Ruta de auditoría.** Auditas el producto del equipo auditado.

- [ ] **1.** Arma el checklist: una fila por meta de producto de tu matriz de calidad y una por cada candidato a hallazgo de producto. Agrega
  criterios del **frontend** (o de la interfaz que tenga el sistema), aunque tu matriz no los tuviera.
- [ ] **2.** Para cada criterio, consigue la evidencia **más fuerte posible**: revisión con archivo y línea, herramienta con su comando o
  reproducción con una prueba.
- [ ] **3.** Elige **un** defecto de tu inspección o de tu valoración y reprodúcelo con una prueba de auditoría que no se mezcle con la suite
  del equipo auditado (nombre fuera de la convención, etiqueta, carpeta propia). Repite varias rondas y guarda un CSV por ronda.
- [ ] **4.** Decide qué candidatos pasan a hallazgo y cuáles quedan como observación, con la razón escrita.

**🛠️ Ruta de desarrollo.** Auditas **tu propio producto** con un checklist y reproduces un defecto.

- [ ] **1.** Arma el checklist con las metas de producto que **prometiste** en tu matriz. Marca «no» cuando no se cumple: el checklist es para
  ti, no para la nota.
- [ ] **2.** Busca un defecto que tus pruebas no cubren (concurrencia, entradas límite, permisos, errores a mitad de una operación) y escribe
  una prueba que lo **provoque**. Primero que falle; después corrígelo y comprueba que la misma prueba pasa.
- [ ] **3.** Decide si esa prueba entra a tu suite (ruta de desarrollo: normalmente sí, cuando el defecto está corregido) y deja escrita la decisión.
- [ ] **4.** Genera la evidencia del frontend con un script como `frontend.sh`, con la fecha de `npm audit`.

**Evidencia que debe quedar en el repositorio de tu equipo:**

| Archivo | Contenido mínimo | Ruta |
|---|---|:---:|
| `proyecto/10-producto/checklist-producto.md` y `.csv` | Al menos 12 criterios (backend, frontend y pruebas), cada uno con evidencia y origen | Ambas |
| Prueba de auditoría (o de regresión) | Invariante, repetición, limpieza de datos; comentario que diga qué defecto reproduce | Ambas |
| Script de ejecución y CSV de resultados | Un comando que otro puede repetir; una fila por ronda | Ambas |
| `proyecto/10-producto/frontend/` | Resumen con pruebas, build, formato y `npm audit` con fecha | Ambas |
| Decisión de candidatos | Tabla candidato → hallazgo u observación, con la razón | Auditoría |
| Prueba en verde después de la corrección | El mismo comando, antes (falla) y después (pasa) | Desarrollo |
| `proyecto/02-gestion-29110/registro-seguimiento.csv` | Fila de la semana 14 con horas plan y reales | Ambas |

## 🤝 Dinámica de equipo: «Demuéstralo» (25 min)

**Objetivo:** comprobar que cada «no cumple» del checklist resiste a alguien que quiere defender el producto.

| Rol | Quién | Qué hace |
|---|---|---|
| Auditor(a) | Quien armó el checklist | Presenta tres criterios que no se cumplen con su evidencia |
| Defensor(a) del producto | 1 integrante | Usa los argumentos del equipo auditado: «es teórico», «nunca pasó», «las pruebas están en verde» |
| Reproductor(a) | 1 integrante | Ejecuta el comando o la prueba de un criterio elegido por el defensor, delante de todos |
| Juez(a) | 1 integrante | Decide por cada criterio: hallazgo, observación o retirar, con la regla de la teoría |
| Secretario(a) | 1 integrante | Anota la decisión y la razón en la tabla de candidatos |

1. **(8 min)** El auditor presenta. El defensor objeta cada criterio con un argumento concreto.
2. **(10 min)** El reproductor ejecuta la evidencia del criterio más discutido. Si no se puede repetir en el aula, el juez lo baja a observación
   hasta que la evidencia sea reproducible.
3. **(7 min)** El juez decide y el secretario actualiza la tabla. Cierren con una frase: «el criterio más fuerte de nuestro checklist es… porque…».

> [!TIP]
> Un «no cumple» bien documentado no necesita que el auditor lo defienda: la evidencia habla sola. Si tuviste que argumentar mucho, falta evidencia.

## 🆘 ¿Te atascaste?

<details>
<summary><b><code>concurrencia.sh</code> dice «Define JAVA21 con la carpeta de un JDK 21»</b></summary>

El script necesita un JDK 21 exactamente. En macOS lo busca con `/usr/libexec/java_home -v 21`; en Linux o Windows (Git Bash, WSL) define la
variable antes de ejecutarlo: `JAVA21=/ruta/al/jdk-21 herramientas/auditoria/concurrencia.sh proyecto/10-producto/concurrencia-in01d1.csv`.
</details>

<details>
<summary><b>El script termina mostrando 40 líneas de log y no escribe filas en el CSV</b></summary>

No llegó a ejecutar la prueba: casi siempre es Docker. Comprueba que Docker esté corriendo (`docker info`), que el puerto **1522** esté libre y
que la imagen de Oracle haya terminado de iniciar (la primera vez tarda). El script usa `--wait` para esperar el *healthcheck*; si tu versión
de Docker Compose no lo soporta, actualízala.
</details>

<details>
<summary><b>Mi CSV tiene una ronda distinta (por ejemplo, stock final 3)</b></summary>

Es posible: el intercalado depende de la máquina. La barrera hace que las cajas salgan juntas, pero no garantiza el orden exacto de cada
lectura. Lo que importa es la invariante: si `exitosas + stock_final ≠ stock_inicial` en cualquier ronda, el defecto se reprodujo. Registra
tu CSV como evidencia propia, con la fecha y la máquina; no lo «corrijas» para que coincida.
</details>

<details>
<summary><b>¿Puedo renombrar la prueba a <code>VentaConcurrenciaIT</code> para que sea más fácil de ejecutar?</b></summary>

En la ruta de auditoría, no: entraría a la suite del equipo auditado, `medir.sh` contaría una prueba fallida más y las mediciones de las
semanas 7 y 8 dejarían de ser comparables. En la ruta de desarrollo, sí puedes integrarla a tu suite **cuando** corrijas el defecto: desde ese
momento es una prueba de regresión.
</details>

<details>
<summary><b><code>frontend.sh</code> falla en <code>npm ci</code></b></summary>

`npm ci` exige que `package-lock.json` coincida con `package.json` y usa la versión de Node del entorno. Verifica `node --version` (22) y
`npm --version` (el `packageManager` declara npm 10.9.8). No uses `npm install` para «arreglarlo»: cambiaría el lockfile y ya no medirías las
dependencias exactas del sistema auditado.
</details>

<details>
<summary><b>No sé si un criterio es de «Proceso de pruebas» o de «Backend»</b></summary>

Pregúntate qué falla si el criterio no se cumple. Si falla el software en manos del usuario (el stock no cuadra), es del componente. Si falla
la capacidad del equipo para darse cuenta (no hay prueba que lo detecte), es del proceso de pruebas. Por eso CH-04 tiene dos filas: PR-01 y PR-04.
</details>

## 🏅 Retos por niveles

### 🥉 Básico · Calcula lo que debió pasar

Con stock inicial 5 y 8 ventas simultáneas de 1 unidad, completa la fila «esperada» del CSV si el sistema fuera correcto, y compárala con la
fila real (`5,8,8,0,4,7`). ¿Cuántas ventas sobran y cuántas unidades se «perdieron» del inventario?

<details>
<summary>Pista</summary>

Esperada: 5 exitosas, 3 rechazadas, stock final 0, 0 unidades sin descontar. Real: 8 exitosas (3 ventas de unidades que no existían) y el
stock solo bajó de 5 a 4, es decir, se descontó 1 unidad por 8 vendidas: 7 descuentos perdidos (la fórmula del CSV: 8 + 4 − 5 = 7). El
inventario dice que quedan 4 cuando en el estante no queda ninguna.
</details>

### 🥈 Intermedio · Predice el resultado con cada corrección

Para la misma ronda (8 cajas, stock 5, todas leen antes de que ninguna escriba), predice exitosas, rechazadas y stock final con: a) bloqueo
pesimista, b) `@Version` sin reintento, c) `@Version` con reintento. Comprueba tus predicciones en el simulador de la página interactiva.

<details>
<summary>Pista</summary>

a) Las cajas esperan en fila: 5 exitosas, 3 rechazadas por stock, stock 0. b) Solo la primera que escribe gana; las otras 7 fallan por conflicto
de versión: 1 exitosa, 7 rechazadas, stock 4 (el stock cuadra, pero el negocio pierde ventas). c) Con reintentos, cada caja vuelve a leer:
termina igual que a). Ninguna de las tres pierde descuentos.
</details>

### 🥇 Avanzado · Diseña la prueba de un segundo defecto

Elige CH-06 (anulación sin usuario ni motivo) y diseña una prueba de auditoría que lo demuestre: qué invariante comprueba, qué datos prepara,
cómo la ejecutas sin tocar la suite del equipo y qué escribirías en el CSV de resultados. Usa la plantilla de prueba de auditoría.

<details>
<summary>Pista</summary>

Invariante posible: «después de anular una venta, existe un registro con el usuario que anuló, la fecha y un motivo no vacío». La prueba anula
una venta como SUPERVISOR y busca ese registro en la base. Fallará porque el endpoint solo recibe el id y ninguna tabla guarda el motivo. Fíjate
que aquí no hace falta repetir rondas: el defecto es determinista, no depende del intercalado.
</details>

## ✅ Autoevaluación

<details>
<summary><b>1. ¿En qué se diferencia el checklist del producto de los checklists de gestión e ingeniería?</b></summary>

Los de las semanas 12 y 13 evalúan **prácticas** del equipo con la escala de SCAMPI (FI, LI, PI, NI, NY). El del producto evalúa **criterios**
del software (ISO/IEC 25010 y la matriz de calidad) con sí, no o parcial. En los dos casos, toda conclusión negativa lleva evidencia y brecha.
</details>

<details>
<summary><b>2. ¿Por qué la prueba <code>VentaConcurrenciaAuditoria</code> no termina en Test ni en IT?</b></summary>

Para que Surefire y Failsafe no la ejecuten por defecto: así `medir.sh` sigue midiendo la misma suite del Equipo Puente (124 pruebas) y las
mediciones son comparables. Es evidencia del auditor y se ejecuta a propósito con `concurrencia.sh` (`-Dit.test=VentaConcurrenciaAuditoria`).
</details>

<details>
<summary><b>3. ¿Qué es una actualización perdida y por qué el stock final quedó en 4?</b></summary>

Dos o más transacciones leen el mismo valor, deciden con él y escriben su resultado: la última escritura pisa a las demás. Las 8 cajas leyeron
5, todas pasaron la validación y todas escribieron 4. Se registraron 8 ventas y el stock bajó una sola unidad: 7 descuentos se perdieron.
</details>

<details>
<summary><b>4. ¿Qué cifras del frontend se auditaron y cuál cambia aunque nadie toque el código?</b></summary>

24 archivos de prueba con 126 pruebas en verde, bundle inicial de 353.65 kB (aviso a 400 kB), formato Prettier correcto y 0 vulnerabilidades en
`npm audit`. Esta última depende de la fecha (2026-12-08 en el caso): la base de vulnerabilidades cambia cada día.
</details>

<details>
<summary><b>5. ¿Por qué CH-07 queda como observación y CH-04, CH-05 y CH-06 pasan a hallazgo?</b></summary>

Los tres hallazgos incumplen un criterio acordado, tienen evidencia verificable (una prueba que falla 5 de 5 veces, un archivo en un repositorio
público, un endpoint que solo recibe el id) y tienen impacto en el negocio. CH-07 incumple parcialmente la meta de cobertura, pero su riesgo
real (un escenario sin prueba) ya está en CH-04.
</details>

## 🏠 Actividad autónoma (1 h)

**Desarrollo del proyecto del semestre: auditoría del producto con un checklist ISO/IEC 25010.**

Entrega en el repositorio de tu equipo:

- [ ] `proyecto/10-producto/checklist-producto.md` y `.csv` con al menos **12 criterios** (incluye frontend o interfaz), cada uno con evidencia
  verificable y el origen (fila de la matriz o candidato).
- [ ] Una prueba que **reproduce** un defecto, su script de ejecución y el CSV de resultados (varias rondas si el defecto depende del intercalado).
- [ ] La evidencia del frontend (o de la interfaz) generada por un script, con la fecha de `npm audit` o de la herramienta equivalente.
- [ ] La tabla de candidatos con la decisión hallazgo u observación y su razón; el hallazgo principal redactado con criterio, evidencia e impacto.
- [ ] La fila de la semana 14 en `registro-seguimiento.csv`.

## 🏁 Cierre

**Ya sé hacer…**

- [ ] Convertir las metas de producto de la matriz y los candidatos a hallazgo en criterios auditables de un checklist ISO/IEC 25010.
- [ ] Distinguir evidencia de revisión, de herramienta y de reproducción, y buscar la más fuerte para cada criterio.
- [ ] Escribir y ejecutar una prueba de auditoría que reproduce un defecto sin alterar la medición del equipo auditado.
- [ ] Explicar una actualización perdida con una línea de tiempo de dos transacciones y nombrar tres formas de evitarla.
- [ ] Generar evidencia del frontend con fecha y decidir qué candidatos pasan a hallazgo y cuáles quedan como observación.

**Guarda tu avance:**

```bash
git switch -c semana-14-auditoria-producto
git add proyecto/10-producto herramientas/auditoria proyecto/02-gestion-29110/registro-seguimiento.csv
git commit -m "Agrega el checklist del producto 25010, la reproducción del defecto y la evidencia del frontend"
git push -u origin semana-14-auditoria-producto   # luego abre el pull request en GitHub
```

**La próxima semana:** es la **evaluación de la Unidad 3**, con un caso práctico para identificar hallazgos y analizar su impacto y su riesgo.
El Equipo Faro consolidará en un registro de hallazgos lo que encontró en la gestión (S12), la ingeniería (S13) y el producto (hoy). Llega con
tu checklist del producto, tu prueba de auditoría y la redacción del hallazgo principal.
