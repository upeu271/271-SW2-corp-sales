# Semana 13 · SCAMPI: auditoría del ciclo de vida · ingeniería

<!-- gen:encabezado -->
| Unidad | Semana | Fechas | Rama de inicio | Rama de llegada | Tiempo total |
|---|:---:|---|---|---|---|
| 3. Modelo de madurez y desarrollo de la auditoría | 13 de 16 | 07/06–13/06/2027 | [`semana-12`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-12) | [`semana-13`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-13) | 4 h académicas (2 h teoría + 2 h práctica) + 1 h autónoma |
<!-- /gen:encabezado -->

<!-- gen:meditacion -->
## 🙏 Meditación (3–5 min) · Oír antes de responder

**Dimensión del carácter:** Constancia en el esfuerzo

**Lectura:** Proverbios 18:13, 17

**Idea central del pasaje:** Responder antes de haber escuchado todo es una necedad que termina en vergüenza. Y quien expone su caso primero parece tener la razón, hasta que llega el otro y lo examina.

La primera versión del checklist de ingeniería del Equipo Faro afirmaba que el Sistema de Ventas no tenía especificación de su API. Sonaba razonable: el manual técnico no la describía. Pero al revisar con más cuidado, apareció un contrato OpenAPI que el backend genera solo. El equipo corrigió dos caracterizaciones y la conclusión cambió de fondo: el problema no era que faltara la descripción, sino que nadie la revisaba. Fue un juicio dado antes de oír todo. Lo contrario también pasó: la Definición de Terminado de SW1 «aboga» por las revisiones con pull request, y bastó una consulta a GitHub para comprobar que nunca hubo ninguno. Buscar la verdad con diligencia cansa, porque hay que mirar otra vez, preguntar y comprobar. En tu aprendizaje autónomo pasa igual: antes de escribir «no existe» o «sí se cumple», busca la evidencia una vez más.

**Para dialogar:** ¿Qué conclusión de tu proyecto diste por cierta sin haber buscado la evidencia que podría contradecirla?

**Aplicación práctica:** Antes de marcar una práctica como NI esta semana, escribe dónde buscaste (archivo, comando o persona) y pídele a un compañero que busque en un lugar distinto.

<sub>Esta meditación forma parte de las [16 meditaciones del curso](../../meditaciones.md).</sub>
<!-- /gen:meditacion -->

## 🎯 Meta de hoy

La semana pasada auditaste la **gestión** del proyecto: cómo el Equipo Puente planificó, controló y midió su trabajo. Hoy bajas a la
**ingeniería**: cómo obtuvo los requerimientos, diseñó, integró, verificó y validó el Sistema de Ventas. Es la segunda mitad de la fase
*Conducir* de SCAMPI y la práctica del sílabo de esta semana: el **checklist de auditoría de ingeniería** basado en la ISO/IEC 29110.

Al terminar la sesión, tu equipo tendrá en su repositorio:

1. El **checklist de ingeniería**: las **40 prácticas específicas** de CMMI-DEV v1.3 de la categoría Ingeniería (RD, TS, PI, VER, VAL),
   cada una caracterizada con la escala de SCAMPI (FI, LI, PI, NI, NY), con su evidencia y su debilidad.
2. Los **12 criterios** del proceso de Implementación de Software (SI) de la ISO/IEC 29110, con «Sí», «Parcial» o «No» y la evidencia.
3. El **resumen por área** generado con un script (no a mano) y el resultado de las filas MC-15 y MC-04 de la matriz de calidad.
4. El **acta de la entrevista** que confirma o refuta los hallazgos preliminares.

¿Para qué sirve? El producto de la Unidad 3 es el **informe de auditoría**. Los checklists de las semanas 12 (gestión), 13 (ingeniería) y
14 (producto) son su evidencia, y los hallazgos preliminares de hoy (HP-I1 a HP-I4) se consolidan en la semana 15.

## 🔥 Reto de arranque

Lee este caso **hipotético** (lo armamos para la clase). En grupos de tres, **7 minutos**.

> Una auditora revisa el proyecto de una tienda en línea. Busca «especificación de la API» en la carpeta de documentos y no encuentra nada.
> Escribe: «**No existe** especificación de la API. Práctica no implementada». El equipo auditado le responde con un enlace: el backend publica
> su contrato en `/v3/api-docs`, generado desde el código, con todas las rutas y respuestas. La auditora tiene que corregir su informe delante del cliente.
>
> En el mismo proyecto, el proceso escrito dice: «Todo cambio entra a `main` por un *pull request* revisado por otra persona». El equipo lo
> repite en la entrevista. La auditora escribe: «Revisión por pares: implementada».

1. ¿Qué hizo mal la auditora en la **primera** conclusión? ¿Y en la **segunda**?
2. ¿Qué tienen en común los dos errores, aunque uno diga «no existe» y el otro «sí existe»?
3. ¿Qué **comando** o **consulta** habría evitado cada error?

> [!NOTE]
> Los dos errores son el mismo: **concluir sin buscar la evidencia**. En el primero se juzgó la ausencia mirando en un solo lugar; en el segundo
> se aceptó lo **declarado** sin comprobar lo **evidenciado**. Al Equipo Faro le pasó el primero de verdad esta semana (lo verás en el bloque C)
> y evitó el segundo con una consulta a la API de GitHub (bloque B). Esa es la diferencia entre una auditoría y una opinión.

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

### Las cinco áreas de Ingeniería de CMMI-DEV v1.3

En CMMI-DEV v1.3 la categoría **Ingeniería** tiene **cinco** áreas de proceso, todas de **nivel de madurez 3**. Gestión de Requerimientos (REQM)
**no** está aquí: pertenece a Gestión de Proyectos (nivel 2) y la auditaste la semana pasada. Los títulos de las metas y prácticas están
verificados en la tabla del modelo ([fuentes §4(d)](../fuentes.md)); las explicaciones son nuestras.

| Área (inglés) | En el curso | Metas específicas | Prácticas | Pregunta que responde |
|---|---|:---:|:---:|---|
| Requirements Development (RD) | Desarrollo de Requerimientos | 3 | 10 | ¿Entendimos lo que el cliente necesita y lo convertimos en requerimientos comprobables? |
| Technical Solution (TS) | Solución Técnica | 3 | 8 | ¿Elegimos, diseñamos e implementamos la solución con criterios? |
| Product Integration (PI) | Integración de Producto | 3 | 9 | ¿Las piezas encajan y sus interfaces se gestionan? |
| Verification (VER) | Verificación | 3 | 8 | ¿Cada producto de trabajo cumple lo especificado? (revisiones por pares y pruebas) |
| Validation (VAL) | Validación | 2 | 5 | ¿El producto sirve al usuario en su ambiente real? |
| **Total** | | **14** | **40** | |

> [!WARNING]
> **«PI» significa dos cosas** en esta semana: el área **Integración de Producto** (*Product Integration*) y la caracterización
> **Parcialmente implementada** (*Partially Implemented*). En el checklist del caso, la fila «PI SP 1.3» se caracteriza como 🟠 PI. Lee siempre
> la columna: «área» o «caracterización».

En CMMI V3.0 estas áreas se reorganizan: RD y REQM se unen en *Requirements Development and Management* (RDM), VER y VAL en
*Verification and Validation* (VV) y las revisiones por pares pasan a un área propia, *Peer Reviews* (PR). Esa correspondencia es **parcial**
(fuentes secundarias, ver [fuentes](../fuentes.md)).

### Las metas que más se auditan, en una línea

| Área · meta | Qué espera el modelo (con nuestras palabras) | Evidencia típica en un proyecto de curso |
|---|---|---|
| RD SG 1 y SG 2 | Necesidades → requerimientos del cliente → requerimientos del producto, asignados a componentes, **incluidas las interfaces** | Entrevista, matriz de requerimientos con columna «necesidad», especificación de la API |
| RD SG 3 | Escenarios, análisis de los requerimientos y **validación** temprana con el cliente | Casos de uso, criterios de aceptación, Sprint Review |
| TS SG 1 y SG 2 | Alternativas con criterios de selección; diseño, **paquete técnico** al día e **interfaces diseñadas con criterios** | Decisiones de arquitectura (DA-xx), diagramas, guía de la API |
| TS SG 3 | El código implementa el diseño; documentación de soporte | Código, manuales |
| PI SG 2 | Las descripciones de interfaz se **revisan** y sus cambios se **gestionan** | Contrato revisado, registro de cambios de la API |
| VER SG 2 | **Revisiones por pares** preparadas, conducidas y con datos analizados | *Pull requests* revisados, actas de revisión |
| VER SG 3 y VAL SG 2 | Pruebas ejecutadas contra lo especificado y validación con usuarios reales, con resultados analizados | Reporte de ejecución, registro de defectos, acta de aceptación |

### Declarado frente a evidenciado

La regla de SCAMPI que más pesa esta semana: **un artefacto vale solo si es producto de la práctica**. Un proceso escrito que dice «revisamos
cada cambio» es evidencia de que se **definió** la revisión, no de que se **hizo**. La revisión deja su propio rastro: comentarios, aprobaciones,
actas. Si ese rastro no existe, la práctica es NI aunque esté en todos los documentos.

| Lo que SW1 **declara** | Dónde lo declara | Lo que se **evidenció** | Caracterización |
|---|---|---|---|
| Cada cambio entra a `main` por un *pull request* aprobado | Definición de Terminado (`proceso-scrum.md` §7) | **0** *pull requests* en LP2 (API de GitHub) | VER SG 2: 🔴 NI ×3 |
| La venta y el descuento de stock en **una sola transacción** | DA-03 (`documento-arquitectura.md`) | `@Transactional` sí; bloqueo del producto no: dos cajas pueden dejar stock negativo | TS SP 3.1: 🟡 LI |
| Matriz y diagramas actualizados con cada cambio | Definición de Terminado | Diagramas sin Spring Modulith ni los módulos finales | TS SP 2.2: 🟡 LI |
| Plan de pruebas con criterios de entrada y salida | `plan-pruebas.md` §5 | 19 casos en dos ejecuciones, defectos con causa | VER SP 1.3, 3.1, 3.2: 🟢 FI |

Y la regla inversa: **antes de escribir «no existe», busca en más de un lugar**. La ausencia también se demuestra: con un comando, una búsqueda
en el código o una pregunta en la entrevista.

### La cadena de ingeniería y dónde se corta

Las cinco áreas forman una cadena: cada eslabón recibe algo del anterior. Una auditoría de ingeniería sigue la **traza** de un requerimiento
por toda la cadena y anota dónde se corta.

```mermaid
flowchart LR
    N["Necesidad N-02: conocer el stock real"] --> RD["RD: RF-05 y RNF-05"]
    RD --> TS["TS: DA-03 una sola transacción"]
    TS --> PI["PI: frontend y backend por la API"]
    PI --> VER["VER: CP-05 y CP-06 pasaron"]
    VER --> VAL["VAL: Rosa acepta el sistema"]
    TS -. "sin bloqueo del producto" .-> X["Corte: dos cajas a la vez dejan stock negativo"]
    VER -. "ningún caso concurrente ni revisión por pares" .-> X
```

La traza **parece** completa: hay necesidad, requerimiento, decisión de diseño, casos de prueba que pasaron y aceptación. Pero ningún eslabón
analizó, diseñó ni probó el escenario de **dos cajas vendiendo el mismo producto a la vez**. Por eso RD SP 3.3 y TS SP 3.1 quedan en LI y el
hallazgo HP-I2 se valida en la entrevista.

### ISO/IEC 29110 SI: el mismo terreno, otra vara

El proceso de Implementación de Software (SI.1 a SI.6) cubre lo mismo que las áreas de Ingeniería, con menos detalle. El checklist del caso lo
traduce en **12 criterios** (SI-01 a SI-12, dos por actividad) que se responden con «Sí», «Parcial» o «No». La fila **MC-04** de la matriz
pide **≥ 80 %** de criterios con «Sí». Ojo: los criterios son una **lectura del curso**; las tareas de la edición 2025 no están en la vista previa
pública (ver [fuentes §2](../fuentes.md)).

| Actividad SI | Criterios del caso | Áreas CMMI relacionadas |
|---|---|---|
| SI.1 Inicio de la implementación | SI-01 | — |
| SI.2 Análisis de requisitos del software | SI-02, SI-03 | RD |
| SI.3 Diseño arquitectónico y detallado | SI-04, SI-05 | TS, VER |
| SI.4 Construcción del software | SI-06, SI-07 | TS, VER |
| SI.5 Integración y pruebas del software | SI-08, SI-09, SI-10 | PI, VER |
| SI.6 Entrega del producto | SI-11, SI-12 | PI, VAL |

### Del checklist al estado del área

Se usa la misma regla del plan de auditoría (§5), inspirada en la agregación de SCAMPI: todas FI → **satisfecha**; solo FI y LI →
**satisfecha con debilidades**; alguna PI o NI → **no satisfecha**. Las NY no cuentan en el porcentaje. Recuerda: SCAMPI clase C **no asigna
un nivel de madurez**; dice qué áreas lo impedirían.

<!-- gen:enlaces -->
> [!TIP]
> **Explicación interactiva de la semana 13:** [ábrela en GitHub Pages](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-13/)
> o, si clonaste el repositorio, con doble clic en [`docs/interactivo/semana-13/index.html`](../../interactivo/semana-13/index.html).
<!-- /gen:enlaces -->

## 🛠️ Taller guiado: el caso guía

Helena y Gabriel auditaron la ingeniería del Equipo Puente (tarea **T-13**, 25 h planificadas y 27 reales: +2 h por verificar los *pull requests*
en la API de GitHub); Fernanda revisó. Todo está en la rama `semana-13`. Primero mira qué cambió:

```bash
git diff semana-12 semana-13 --stat -- proyecto/
#  proyecto/09-auditoria/checklist-ingenieria.md          (nuevo)
#  proyecto/09-auditoria/checklist-ingenieria-cmmi.csv    (nuevo: 40 prácticas)
#  proyecto/09-auditoria/checklist-ingenieria-29110.csv   (nuevo: SI-01 a SI-12)
#  proyecto/09-auditoria/resumen-ingenieria-cmmi.csv      (nuevo: generado por caracterizar.py)
#  proyecto/09-auditoria/entrevista-ingenieria.md         (nuevo)
#  proyecto/02-gestion-29110/registro-seguimiento.csv     (+1 fila: T-13)
```

### Bloque A · Prácticas de ingeniería y su evidencia

Abre el [checklist de ingeniería](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-13/proyecto/09-auditoria/checklist-ingenieria.md)
y su versión de datos, [`checklist-ingenieria-cmmi.csv`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-13/proyecto/09-auditoria/checklist-ingenieria-cmmi.csv)
(columnas `area,practica,titulo_curso,caracterizacion,evidencia,debilidad`).

- [ ] Cuenta las prácticas por área desde la terminal y compáralas con la tabla de la teoría (10 + 8 + 9 + 8 + 5 = 40):

  ```bash
  git show semana-13:proyecto/09-auditoria/checklist-ingenieria-cmmi.csv | tail -n +2 | cut -d, -f1 | sort | uniq -c
  #   9 PI
  #  10 RD
  #   8 TS
  #   5 VAL
  #   8 VER
  ```

- [ ] Abre la evidencia de **RD** en SW1 y comprueba que existe y que es **producto de la práctica**:
  - RD SP 1.1 · [entrevista](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/02-requerimientos/entrevista-01.md)
    y [problema](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/02-requerimientos/problema.md) con las necesidades N-01 a N-05.
  - RD SP 1.2 · [matriz de requerimientos](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/02-requerimientos/matriz-requerimientos.md):
    13 RF y 7 RNF, cada uno con su necesidad, su historia y su caso de prueba.
  - RD SP 3.4 · [documento de arquitectura](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/07-arquitectura/documento-arquitectura.md)
    §2: DA-05 y DA-06 con alternativas y razones.
- [ ] Abre la evidencia de **VER** y **VAL**: el [plan de pruebas](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/08-pruebas/plan-pruebas.md),
  el [reporte de ejecución](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/08-pruebas/reporte-ejecucion.md) (19 casos en dos
  ejecuciones), el [registro de defectos](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/08-pruebas/registro-defectos.csv)
  (DF-01 a DF-03 con causa) y el [acta de aceptación](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/10-integrador/acta-aceptacion.md).
  Por eso VER SG 1, VER SG 3 y casi toda VAL están en 🟢 FI.
- [ ] Ahora ve al **código** (`sistema-auditado/`, copia de LP2 `semana-16`). La decisión DA-03 pide una sola transacción para la venta y el
  descuento de stock. Busca cómo se descuenta:

  ```bash
  git show semana-13:sistema-auditado/sales-backend/src/main/java/pe/edu/upeu/sales/catalogo/producto/service/ProductoServiceImpl.java \
    | sed -n '/void descontarStock/,/^    }/p'
  ```

  Verás que lee el producto, compara `getStock() < cantidad` y escribe `setStock(...)`. La transacción existe (`@Transactional` en
  `VentaServiceImpl.crear`), pero **nada bloquea la fila del producto**: dos ventas simultáneas pueden leer el mismo stock y las dos descontarlo.
  Es el defecto IN-01-D1 de la [inspección de la semana 2](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-13/proyecto/01-procesos/aseguramiento/acta-inspeccion-01.md).
- [ ] Lee la tabla de resumen (§1) y anota el patrón que señala el Equipo Faro: el Equipo Puente **prueba** bien (VER SG 3 y VAL), pero **no revisa**
  (VER SG 2) y describe sus interfaces **solo desde el código** (TS SP 2.3, PI SG 2).

  | Área | FI | LI | PI | NI | % FI+LI | Estado |
  |---|:---:|:---:|:---:|:---:|:---:|---|
  | RD | 6 | 4 | 0 | 0 | 100 % | satisfecha con debilidades |
  | TS | 4 | 3 | 1 | 0 | 88 % | no satisfecha |
  | PI | 3 | 3 | 3 | 0 | 67 % | no satisfecha |
  | VER | 5 | 0 | 0 | 3 | 62 % | no satisfecha |
  | VAL | 4 | 1 | 0 | 0 | 100 % | satisfecha con debilidades |
  | **Total** | **22** | **11** | **4** | **3** | **82 %** | |

- [ ] Compara con el [mapeo CMMI de la semana 11](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-13/proyecto/08-madurez-cmmi/mapeo-cmmi.md):
  allí PI tenía una estimación «alta» (Docker Compose, pruebas de integración). Con la evidencia en la mano quedó en **67 %**. El mapeo dice
  dónde buscar; la auditoría dice qué se encontró.

> [!IMPORTANT]
> **Punto de control A.** Elige una práctica en 🟢 FI y una en 🟡 LI del checklist. Para cada una, abre el enlace de la evidencia y responde:
> ¿el artefacto es **producto de esa práctica** o solo la menciona? ¿La debilidad de la LI se podría comprobar con un archivo o un comando?

### Bloque B · Verificar una práctica declarada contra la realidad

La [Definición de Terminado de SW1](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/05-scrum/proceso-scrum.md) (§7) dice que un
elemento está terminado cuando «el cambio entró a `main` por un pull request aprobado por otro integrante». Es una **declaración**. ¿Dejó evidencia?

- [ ] Lee la Definición de Terminado completa (cinco condiciones) y marca cuáles se pueden comprobar con un artefacto.
- [ ] Consulta la API pública de GitHub, como lo hizo el Equipo Faro (§4 del checklist):

  ```bash
  curl -s "https://api.github.com/repos/upeu271/271-LP2-corp-sales/pulls?state=all" | python3 -c "import sys,json; print(len(json.load(sys.stdin)))"
  # 0
  ```

  `state=all` incluye los abiertos, cerrados y fusionados. **Cero**: ningún cambio pasó por un *pull request*.
- [ ] Une este dato con el historial de construcción de la semana 2: los 57 commits de LP2 se hicieron en 8.6 horas de un solo día (OBS-01).
  Dos evidencias independientes apuntan a lo mismo: la regla existe **en el papel**, no en el proceso.
- [ ] Mira cómo se caracterizó y por qué:

  | Práctica | Caract. | Razón |
  |---|:---:|---|
  | VER SP 2.1 Preparar las revisiones por pares | 🔴 NI | Ningún artefacto de preparación |
  | VER SP 2.2 Conducir las revisiones por pares | 🔴 NI | Ningún registro de revisión del código |
  | VER SP 2.3 Analizar los datos de las revisiones | 🔴 NI | Sin revisiones no hay datos |
  | PI SP 1.3 Procedimientos y criterios de integración | 🟠 PI | El criterio existe (la Definición de Terminado), pero no se aplicó |

  Fíjate en la diferencia: PI SP 1.3 es **PI** porque el criterio sí se definió (hay un artefacto de la práctica, incompleto); las de VER SG 2 son **NI**
  porque la práctica es **hacer** la revisión, y no hay nada.
- [ ] Lee la pregunta 1 del [acta de entrevista](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-13/proyecto/09-auditoria/entrevista-ingenieria.md):
  «Subíamos directo; el pull request quedó en la Definición de Terminado, pero no lo usamos». La **afirmación** confirma el **artefacto**
  (la consulta). Con los dos tipos de evidencia, HP-I1 queda validado.

> [!IMPORTANT]
> **Punto de control B.** Busca en la Definición de Terminado otra condición declarada y escribe el comando o el archivo con el que la
> verificarías. (Por ejemplo, «los diagramas afectados están actualizados»: compara `componentes.mmd` de SW1 con los paquetes de
> `sistema-auditado/sales-backend/src/main/java`. El Equipo Faro encontró que Spring Modulith y los módulos finales no aparecen: TS SP 2.2 en LI.)

### Bloque C · Caracterizar, corregir y resumir

Caracterizar no es elegir una letra: es decidir con la evidencia y escribir la brecha. Y a veces, **corregir**. Mira la historia del artefacto:

```bash
git log --oneline semana-12..semana-13 -- proyecto/09-auditoria
# c6828a3 Corrige la caracterización de las interfaces: el backend publica un contrato OpenAPI
# dd06c4b Agrega la auditoría de ingeniería: checklist CMMI (RD, TS, PI, VER, VAL) y 29110 SI, entrevista
```

- [ ] Mira qué decía la primera versión y qué cambió:

  ```bash
  git show c6828a3 -- proyecto/09-auditoria/checklist-ingenieria-cmmi.csv
  ```

  | Práctica | Versión 1 (dd06c4b) | Corregida (c6828a3) | Qué se descubrió |
  |---|---|---|---|
  | RD SP 2.3 Identificar los requerimientos de interfaz | 🟠 PI: «No existe una especificación de la API» | 🟡 LI | El backend publica un **contrato OpenAPI** generado con springdoc (`/v3/api-docs` y Swagger UI, en el README del backend) |
  | PI SP 2.1 Revisar la completitud de las descripciones de interfaz | 🔴 NI: «no hay qué revisar» | 🟠 PI | La descripción existe, pero nadie la revisó contra el frontend |
  | SI-03 La especificación incluye las interfaces | No | Parcial | El contrato no forma parte de la especificación de requerimientos |
  | Total MC-15 | 22 FI · 10 LI · 4 PI · 4 NI = **80 %** | 22 · 11 · 4 · 3 = **82 %** | |

- [ ] Comprueba tú mismo la evidencia que faltó en la primera versión:

  ```bash
  git show semana-13:sistema-auditado/sales-backend/pom.xml | grep -A1 springdoc
  git show semana-13:sistema-auditado/sales-backend/README.md | grep -n -i -E "api-docs|swagger"
  git grep -l -E "@Operation|@ApiResponse" semana-13 -- sistema-auditado/sales-backend/src/main   # 5 controladores
  ```

- [ ] Lee la lección: el hallazgo **no desapareció**, cambió de forma. HP-I3 pasó de «las interfaces no están especificadas» a «las interfaces solo
  se describen desde el código y nadie las revisa contra el frontend». Es más preciso y más difícil de rechazar. Un «no existe» mal fundado le
  habría dado al Equipo Puente un argumento para desacreditar todo el informe.
- [ ] Ahora genera el resumen con el script (no a mano). Desde un clon del repositorio en la rama `semana-13`:

  ```bash
  git switch semana-13
  python3 herramientas/calidad/caracterizar.py proyecto/09-auditoria/checklist-ingenieria-cmmi.csv proyecto/09-auditoria/resumen-ingenieria-cmmi.csv
  #       area         FI         LI         PI         NI         NY  pct_FI_LI     estado
  #         RD          6          4          0          0          0        100 satisfecha con debilidades
  #         TS          4          3          1          0          0         88 no satisfecha
  #         PI          3          3          3          0          0         67 no satisfecha
  #        VER          5          0          0          3          0         62 no satisfecha
  #        VAL          4          1          0          0          0        100 satisfecha con debilidades
  #      Total         22         11          4          3          0         82
  ```

  El script rechaza cualquier caracterización fuera de la escala (FI, LI, PI, NI, NY) y aplica la regla del plan §5. Si cambias una letra en el CSV
  y lo vuelves a correr, el resumen se recalcula: nadie «ajusta» el porcentaje a mano.
- [ ] Cuenta los criterios de la 29110:

  ```bash
  git show semana-13:proyecto/09-auditoria/checklist-ingenieria-29110.csv | tail -n +2 | cut -d, -f4 | sort | uniq -c
  #   4 Parcial
  #   8 Sí
  ```

  **MC-04** pide ≥ 80 % de criterios SI con evidencia: **8 de 12 = 67 % → ❌**. Los cuatro parciales son SI-03 (interfaces), SI-04 (diseño
  desactualizado), SI-07 (código contra diseño: DA-03 y sin revisiones) y SI-11 (entrega con una clave privada versionada).
- [ ] Contrasta las dos metas: **MC-15 ✅ (82 %)** y **MC-04 ❌ (67 %)**. El mismo proyecto aprueba por un criterio y reprueba por otro, porque
  miden con distinto grano. El informe debe reportar las dos y explicar el patrón, no solo el número que sale en verde.

> [!IMPORTANT]
> **Punto de control C.** Supón que el Equipo Puente muestra una revisión por pares hecha en una reunión, con acta firmada, para el módulo de
> ventas. Cambia en tu copia del CSV las caracterizaciones que correspondan, vuelve a correr `caracterizar.py` y responde: ¿VER queda satisfecha?
> (No: con VER SP 2.1 y 2.2 en LI y 2.3 en PI o NI, el área sigue «no satisfecha»; una sola revisión no da datos que analizar.)

### Bloque D · Entrevista y hallazgos preliminares

Una auditoría clase C puede vivir con un solo tipo de evidencia, pero el Equipo Faro busca **artefacto y afirmación** cuando una práctica es
candidata a hallazgo (plan de auditoría §2).

- [ ] Lee el [acta de entrevista](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-13/proyecto/09-auditoria/entrevista-ingenieria.md)
  del 09/06/2027 (Helena conduce, Gabriel hace la pregunta técnica, Julia registra). Cada pregunta apunta a una práctica y a un hallazgo:

  | # | Pregunta (resumen) | Práctica | Efecto |
  |:---:|---|---|---|
  | 1 | ¿Quién aprobaba los cambios antes de entrar a `main`? | VER SP 2.1–2.3 | Confirma HP-I1 (NI) |
  | 2 | ¿Probaron dos ventas simultáneas del mismo producto? | TS SP 3.1, RD SP 3.3 | Confirma HP-I2 |
  | 3 | ¿Dónde se documentan las rutas y los errores de la API? ¿Alguien revisa ese contrato? | RD SP 2.3, PI SP 2.1 | Confirma HP-I3 |
  | 4 | ¿Los diagramas se actualizaron después de la semana 9? | TS SP 2.2 | Confirma la debilidad (LI) |
  | 5 | ¿Cómo validaron que una venta toma menos de un minuto (OE-1)? | VAL SP 2.2 | Confirma la debilidad (LI) |

- [ ] Fíjate en la pregunta 3: es **abierta** y no presupone que no exista especificación. La primera versión del checklist la habría formulado
  como «¿por qué no tienen especificación de la API?», una pregunta que ya trae la conclusión.
- [ ] Revisa los cuatro hallazgos preliminares (§5 del checklist). Cada uno tiene **criterio** (la práctica de la norma), **evidencia** y estado de validación:

  | ID | Hallazgo preliminar | Criterio | Validado |
  |---|---|---|:---:|
  | HP-I1 | No se realizan revisiones por pares del código, aunque la Definición de Terminado las exige | CMMI VER SG 2; 29110 SI.4 | ✅ |
  | HP-I2 | La venta no garantiza el stock bajo concurrencia, contra la decisión DA-03 | CMMI TS SP 3.1, RD SP 3.3; 25010 corrección funcional | ✅ |
  | HP-I3 | Las interfaces solo se describen desde el código y nadie las revisa contra el frontend | CMMI TS SP 2.3, PI SG 2; 29110 SI.2 | ✅ |
  | HP-I4 | El diseño no se actualizó con el código final | CMMI TS SP 2.2; 29110 SI.3 | 🟡 |

- [ ] HP-I4 queda en 🟡: la respuesta («los diagramas eran para la sustentación») confirma la debilidad, pero también muestra que el equipo los
  consideraba un entregable académico y no un paquete técnico. En la semana 15 se decide si sube a hallazgo o queda como observación.
- [ ] Cierra con el costo: la fila T-13 del registro de seguimiento suma **27 h reales frente a 25 planificadas** y deja una acción: «Reproducir
  IN-01-D1 con una prueba en la auditoría del producto». La verás la próxima semana.

> [!IMPORTANT]
> **Punto de control D.** Redacta HP-I2 como lo leería Rosa, en dos líneas, sin nombres de personas y sin jerga de CMMI: ¿qué puede pasar en
> su tienda y por qué importa para la segunda tienda? (Recuerda: el plan de auditoría §4 escribe los hallazgos sobre prácticas, no sobre personas.)

## 🚀 Ahora tu proyecto

Repite el taller con **tu proyecto**. Usa la [plantilla del checklist de ingeniería](../../plantillas/checklist-ingenieria.md) con sus
dos CSV: [`checklist-ingenieria-cmmi.csv`](../../plantillas/csv/checklist-ingenieria-cmmi.csv) (40 prácticas sin caracterizar) y
[`checklist-ingenieria-29110.csv`](../../plantillas/csv/checklist-ingenieria-29110.csv) (SI-01 a SI-12). Para la entrevista, la
[plantilla del acta de entrevista](../../plantillas/acta-entrevista.md).

**🔎 Ruta de auditoría.** Ya tienes el plan de auditoría y el checklist de gestión de la semana 12.

- [ ] **1.** Para cada una de las 40 prácticas, busca la evidencia en los artefactos y en el **código** del proyecto auditado. Escribe la ruta exacta.
- [ ] **2.** Caracteriza con FI, LI, PI, NI o NY. Toda caracterización distinta de FI lleva una **debilidad** escrita.
- [ ] **3.** Elige al menos **una práctica declarada** (Definición de Terminado, proceso escrito, plan de pruebas) y verifícala con un comando o una
  consulta reproducible (`curl` a la API de GitHub, `git log`, `git grep`). Pega el comando y su salida en el checklist.
- [ ] **4.** Antes de cada NI, escribe **dónde buscaste** (al menos dos lugares distintos). Si es posible, que otro integrante busque en un tercero.
- [ ] **5.** Genera el resumen con `caracterizar.py` (cópialo del repositorio del curso, rama `semana-13`) y calcula tus filas de madurez e ingeniería
  de la matriz de calidad.
- [ ] **6.** Llena los 12 criterios SI y entrevista al equipo auditado sobre tus hallazgos preliminares (preguntas abiertas). Registra el acta.

**🛠️ Ruta de desarrollo.** Autoaudita la ingeniería de **tu propio** proyecto. Es incómodo y por eso vale.

- [ ] **1.** Responde con evidencia, no con intención: ¿cuántos *pull requests* revisados tiene tu repositorio?

  ```bash
  curl -s "https://api.github.com/repos/<organizacion>/<repositorio>/pulls?state=all" | python3 -c "import sys,json; print(len(json.load(sys.stdin)))"
  ```

  Si tu repositorio es privado, usa `gh pr list --state all --limit 200 | wc -l`.
- [ ] **2.** ¿Tienes una **especificación de la API**? Busca en tu código (`springdoc`, `@Operation`, un `openapi.yaml`) y en tus documentos. Si se genera
  del código, ¿alguien la revisó contra el frontend?
- [ ] **3.** ¿Tus **pruebas** trazan a requerimientos? Elige un requerimiento crítico y sigue su traza: necesidad → requerimiento → diseño → código →
  caso de prueba. Anota dónde se corta.
- [ ] **4.** Caracteriza las 40 prácticas sobre tu proyecto y genera el resumen. Toda NI se convierte en una **tarea** del backlog con fecha.
- [ ] **5.** Si tu Definición de Terminado declara algo que no haces, tienes dos caminos honestos: empezar a hacerlo o quitarlo del documento.

**Evidencia que debe quedar en el repositorio de tu equipo:**

| Archivo | Contenido mínimo | Ruta |
|---|---|:---:|
| `proyecto/09-auditoria/checklist-ingenieria.md` | Resumen por área, detalle de las 40 prácticas con evidencia y debilidad, 12 criterios SI, MC de ingeniería y de SI, hallazgos preliminares | Ambas |
| `proyecto/09-auditoria/checklist-ingenieria-cmmi.csv` | 40 filas `area,practica,titulo_curso,caracterizacion,evidencia,debilidad` | Ambas |
| `proyecto/09-auditoria/checklist-ingenieria-29110.csv` | 12 filas `id,actividad,criterio,cumple,evidencia` | Ambas |
| `proyecto/09-auditoria/resumen-ingenieria-cmmi.csv` | Generado por `caracterizar.py` (no editado a mano) | Ambas |
| Verificación de una práctica declarada | Comando reproducible y su salida, en el checklist | Ambas |
| `proyecto/09-auditoria/entrevista-ingenieria.md` | Preguntas abiertas, práctica y efecto; validación del resumen por los entrevistados | Auditoría |
| Tareas de mejora | Una tarea del backlog por cada práctica NI, con fecha | Desarrollo |
| `proyecto/02-gestion-29110/registro-seguimiento.csv` | Fila de la semana 13 con horas plan y reales | Ambas |

## 🤝 Dinámica de equipo: «Abogado del auditado» (25 min)

**Objetivo:** que cada NI y cada PI de tu checklist resista el ataque del equipo auditado **antes** del informe. Es Proverbios 18:17 aplicado.

| Rol | Quién | Qué hace |
|---|---|---|
| Auditor(a) | 2 integrantes | Presentan las prácticas en NI y PI con su evidencia |
| Abogado(a) del auditado | 1 integrante | Busca evidencia que **contradiga** cada caracterización: otra carpeta, el código, el historial, un README |
| Verificador(a) | 1 integrante | Ejecuta en vivo cada comando que se cite; si no se puede reproducir, la evidencia no cuenta |
| Secretario(a) | 1 integrante | Registra qué caracterización cambió, por qué, y el commit de la corrección |

1. **(5 min)** Los auditores eligen sus 4 prácticas más débiles (NI o PI) y las leen con su evidencia.
2. **(12 min)** El abogado tiene 3 minutos por práctica para encontrar evidencia contraria. El verificador comprueba lo que ambos citan.
3. **(5 min)** Decidan: ¿se mantiene, sube o baja? Si cambia, el secretario anota la razón para el mensaje del commit.
4. **(3 min)** Comparen con el caso: ¿encontraron su propio «contrato OpenAPI», una evidencia que no habían visto?

> [!TIP]
> Gana el abogado si logra cambiar una caracterización **con evidencia**. Si no cambia nada, el checklist sale más fuerte. En los dos casos gana el informe.

## 🆘 ¿Te atascaste?

<details>
<summary><b>No sé si una práctica es LI o PI</b></summary>

Pregúntate si la evidencia es **suficiente y adecuada**. Si sí, y solo tiene debilidades, es **LI** (RD SP 2.3: el contrato OpenAPI existe y
describe las interfaces, pero no se escribió antes de construir). Si la evidencia es incompleta, contradictoria o solo cubre una parte, es **PI**
(PI SP 2.1: hay contrato, pero la revisión que pide la práctica no existe). La pregunta clave: ¿la práctica **se hizo** con defectos, o solo **en parte**?
</details>

<details>
<summary><b>El proceso del equipo dice que hacen revisiones. ¿Eso no basta para LI?</b></summary>

No. Un proceso escrito prueba que la práctica se **definió**, no que se **ejecutó**. En SCAMPI el artefacto tiene que ser producto de la práctica:
para VER SG 2, comentarios de revisión, aprobaciones de *pull requests* o actas de revisión. El caso guía caracterizó VER SP 2.1–2.3 como NI
con la Definición de Terminado en la mano.
</details>

<details>
<summary><b>La consulta a la API de GitHub devuelve un mensaje y no un número</b></summary>

Si el repositorio es privado o no existe, la API devuelve un objeto con `"message": "Not Found"` y `len(...)` cuenta sus claves. Comprueba el nombre
exacto del repositorio. Para repositorios privados usa `gh pr list --state all` con tu sesión de GitHub CLI. La API devuelve 30 resultados por
página: si esperas más, agrega `&per_page=100` y revisa las páginas siguientes.
</details>

<details>
<summary><b><code>caracterizar.py</code> dice «Caracterización inválida»</b></summary>

Alguna celda de la columna `caracterizacion` está vacía o tiene un valor fuera de la escala (por ejemplo «FI ✅» o «parcial»). El script solo acepta
`FI`, `LI`, `PI`, `NI` y `NY`. La plantilla CSV viene **sin caracterizar**: llena las 40 filas antes de correrlo. Si una celda de texto tiene comas,
enciérrala entre comillas.
</details>

<details>
<summary><b>No encuentro evidencia de RD SP 2.2 (asignar requerimientos a componentes)</b></summary>

Busca una tabla o un diagrama que diga qué módulo resuelve cada requerimiento. Si solo hay módulos y requerimientos por separado, la asignación es
**implícita**: el caso guía lo dejó en LI («No hay una tabla que asigne cada requerimiento a su módulo»). En la ruta de desarrollo, agrega una
columna «módulo» a tu matriz de requerimientos.
</details>

<details>
<summary><b>MC-15 sale en verde y MC-04 en rojo: ¿no es contradictorio?</b></summary>

No. Miden cosas distintas con distinto grano: MC-15 cuenta 40 prácticas CMMI y acepta LI como suficiente; MC-04 cuenta 12 criterios SI y solo
acepta «Sí». Además, los promedios esconden patrones: el 82 % de MC-15 convive con VER en 62 % y PI en 67 %. Reporta las dos metas y explica por qué.
</details>

## 🏅 Retos por niveles

### 🥉 Básico · Ubica cada práctica en su área

Sin mirar, di a qué área (RD, TS, PI, VER, VAL) pertenece cada práctica: (a) analizar si hacer, comprar o reutilizar; (b) gestionar las interfaces;
(c) conducir las revisiones por pares; (d) establecer conceptos operacionales y escenarios; (e) establecer el ambiente de validación.

<details>
<summary>Pista</summary>

(a) TS SP 2.4 · (b) PI SP 2.2 · (c) VER SP 2.2 · (d) RD SP 3.1 · (e) VAL SP 1.2. Si dudaste con (b), recuerda que TS **diseña** las interfaces y PI
las **revisa y gestiona** cuando las piezas se juntan.
</details>

### 🥈 Intermedio · Sigue una traza hasta que se corte

Elige **RNF-03** (venta en 2 s o menos con 5 cajas simultáneas) en la matriz de requerimientos de SW1 y sigue su traza: necesidad, táctica en el
documento de arquitectura, caso de prueba y resultado. ¿La traza se corta? ¿Qué práctica CMMI lo registraría?

<details>
<summary>Pista</summary>

RNF-03 viene de N-01, su táctica es «transacción corta e índices» y se verifica en CP-04, que pasó con 48 de 50 ventas en ≤ 2 s (96 %). La traza de
**tiempo** está completa. Pero CP-04 tuvo 5 usuarios simultáneos y nadie revisó si el stock quedó correcto: es el mismo escenario de IN-01-D1 sin la
comprobación que importaba. Mira RD SP 3.3 y TS SP 3.1.
</details>

### 🥇 Avanzado · Defiende o ataca una NI

El Equipo Puente argumenta: «Hacíamos *pair programming* en las sesiones de laboratorio; eso es revisión por pares». Decide si eso cambia la
caracterización de VER SP 2.2, qué evidencia exigirías y cómo quedaría el área VER si la aceptaras.

<details>
<summary>Pista</summary>

La programación en pareja puede contar como revisión por pares si deja rastro: quién revisó qué y cuándo (por ejemplo, commits con coautor). Busca
`Co-authored-by` en el historial de LP2. Una afirmación sin artefacto, en clase C, podría subir la práctica a PI como mucho; VER seguiría «no satisfecha»
mientras SP 2.3 (analizar los datos de las revisiones) quede en NI.
</details>

## ✅ Autoevaluación

<details>
<summary><b>1. ¿Cuáles son las cinco áreas de Ingeniería de CMMI-DEV v1.3 y por qué REQM no está entre ellas?</b></summary>

Desarrollo de Requerimientos (RD), Solución Técnica (TS), Integración de Producto (PI), Verificación (VER) y Validación (VAL), todas de nivel 3.
REQM pertenece a la categoría Gestión de Proyectos y es de nivel 2 (Tabla 3.2 del modelo; ver [fuentes](../fuentes.md)).
</details>

<details>
<summary><b>2. ¿Por qué VER SP 2.1–2.3 son NI si la Definición de Terminado de SW1 exige pull requests revisados?</b></summary>

Porque la Definición de Terminado prueba que la revisión se **declaró**, no que se **hizo**. La práctica deja su propio rastro (revisiones,
aprobaciones, actas) y la API de GitHub devolvió **0** *pull requests* en LP2. La entrevista lo confirmó: «subíamos directo».
</details>

<details>
<summary><b>3. ¿Qué cambió entre la primera versión del checklist y la corregida, y qué lección deja?</b></summary>

La primera decía que no existía especificación de la API (RD SP 2.3 en PI, PI SP 2.1 en NI, SI-03 «No»). Luego se encontró el contrato OpenAPI que
el backend genera con springdoc: RD SP 2.3 pasó a LI, PI SP 2.1 a PI y SI-03 a «Parcial»; MC-15 subió de 80 % a 82 %. Lección: antes de concluir
«no existe», busca en más de un lugar (código, README, dependencias).
</details>

<details>
<summary><b>4. ¿Cuánto dan MC-15 y MC-04 en el caso guía y qué áreas quedan satisfechas?</b></summary>

MC-15: 22 FI + 11 LI de 40 = **82 %** (meta ≥ 70 %, ✅). MC-04: 8 de 12 criterios SI = **67 %** (meta ≥ 80 %, ❌). Solo **RD** y **VAL** quedan
«satisfechas con debilidades»; TS, PI y VER quedan «no satisfechas».
</details>

<details>
<summary><b>5. ¿Por qué HP-I2 (stock bajo concurrencia) se valida aunque CP-05 y CP-06 pasaron?</b></summary>

Porque esos casos prueban una venta sin stock y un fallo simulado, **una venta a la vez**. Ninguno ejecuta dos ventas simultáneas del mismo producto,
y el código descuenta el stock sin bloquear la fila. La traza necesidad → RF-05/RNF-05 → DA-03 → CP-05/CP-06 → aceptación parece completa, pero se
corta en el escenario concurrente. La entrevista lo confirmó: «nunca probamos dos cajas a la vez».
</details>

## 🏠 Actividad autónoma (1 h)

**Desarrollo del proyecto del semestre: checklist de auditoría de ingeniería.**

Entrega en el repositorio de tu equipo:

- [ ] `checklist-ingenieria-cmmi.csv` con las 40 prácticas caracterizadas, cada una con evidencia (ruta o enlace) y, si no es FI, su debilidad.
- [ ] `resumen-ingenieria-cmmi.csv` generado con `caracterizar.py` y la tabla de resumen en `checklist-ingenieria.md` con tu fila de ingeniería de la matriz.
- [ ] `checklist-ingenieria-29110.csv` con SI-01 a SI-12 y el porcentaje de la fila SI de tu matriz.
- [ ] Una práctica declarada verificada con un comando reproducible (pega el comando y su salida).
- [ ] De 3 a 5 hallazgos preliminares con criterio y evidencia, y el acta de la entrevista que los valida (ruta de auditoría) o las tareas de
  mejora con fecha (ruta de desarrollo).
- [ ] La fila de la semana 13 en `registro-seguimiento.csv`.

## 🏁 Cierre

**Ya sé hacer…**

- [ ] Nombrar las cinco áreas de Ingeniería de CMMI-DEV v1.3 y sus metas, y relacionarlas con SI.1–SI.6 de la ISO/IEC 29110.
- [ ] Caracterizar una práctica de ingeniería con evidencia de artefactos y del código, y escribir su debilidad.
- [ ] Verificar una práctica **declarada** contra la evidencia con un comando reproducible.
- [ ] Buscar evidencia en más de un lugar antes de concluir «no existe», y corregir una caracterización con un commit que explique el cambio.
- [ ] Generar el resumen por área con un script y reportar dos metas aunque una salga en verde y otra en rojo.
- [ ] Seguir la traza de un requerimiento hasta el código y las pruebas, y señalar dónde se corta.

**Guarda tu avance:**

```bash
git switch -c semana-13-auditoria-ingenieria
git add proyecto/09-auditoria proyecto/02-gestion-29110/registro-seguimiento.csv
git commit -m "Agrega el checklist de auditoría de ingeniería (CMMI RD, TS, PI, VER, VAL y 29110 SI) y la entrevista"
git push -u origin semana-13-auditoria-ingenieria   # luego abre el pull request y pide revisión: practica lo que auditas
```

**La próxima semana:** la **auditoría del software** (semana 14). Volverás al producto con la ISO/IEC 25010: mantenibilidad con los code smells
corregidos y la deuda técnica gestionada. Y el Equipo Faro intentará **reproducir IN-01-D1 con una prueba**, la acción que dejó abierta la fila T-13.
Llega con tus mediciones de la Unidad 2 y tu checklist de ingeniería terminado.
