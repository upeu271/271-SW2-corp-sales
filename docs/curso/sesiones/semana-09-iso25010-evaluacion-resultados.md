# Semana 9 · ISO/IEC 25010: evaluación del software y documentación de resultados

<!-- gen:encabezado -->
| Unidad | Semana | Fechas | Rama de inicio | Rama de llegada | Tiempo total |
|---|:---:|---|---|---|---|
| 2. Calidad del software con ISO/IEC 25010 | 9 de 16 | 10/05–16/05/2027 | [`semana-08`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-08) | [`semana-09`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-09) | 4 h académicas (2 h teoría + 2 h práctica) + 1 h autónoma |
<!-- /gen:encabezado -->

<!-- gen:meditacion -->
## 🙏 Meditación (3–5 min) · Hablar verdad con el prójimo

**Dimensión del carácter:** Firmeza de propósito

**Lectura:** Efesios 4:25

**Idea central del pasaje:** Pablo pide a la comunidad dejar la mentira y decirse la verdad unos a otros, y da la razón: todos forman un mismo cuerpo. Engañar al otro es dañarse a uno mismo, porque la vida de cada uno depende de la de los demás.

Esta semana el Equipo Faro tenía a mano una frase cómoda: «la mantenibilidad es excelente, 9.54». Era verdad, y habría dejado contenta a la gente. Pero Rosa no decide con un número suelto: decide si lleva el sistema a una segunda tienda, y la verdad completa es otra. Hay un defecto que permite vender dos veces la última unidad, una clave privada publicada en un repositorio abierto y anulaciones que no dejan ni nombre ni motivo. Informar todo eso no es ser duro con el Equipo Puente; es tratarlo como parte del mismo cuerpo, porque el error que hoy se calla lo pagará mañana la cajera o el cliente. Para mantener el propósito hace falta firmeza, sobre todo cuando un promedio te ofrece salir bien en la foto. En tu aprendizaje autónomo pasa lo mismo: un informe honesto de lo que aún no dominas te sirve más que una nota inflada.

**Para dialogar:** ¿Qué dato de tu proyecto te tienta presentar sin su contexto? ¿Qué decisión equivocada podría tomar alguien por eso?

**Aplicación práctica:** En los resultados de tu valoración, escribe primero la peor subcaracterística con su evidencia y después el promedio global, y pide a un compañero que confirme que el resumen no esconde nada.

<sub>Esta meditación forma parte de las [16 meditaciones del curso](../../meditaciones.md).</sub>
<!-- /gen:meditacion -->

## 🎯 Meta de hoy

En la semana 6 tu equipo armó el **modelo de calidad** (qué características importan y cuánto pesan); en la 7 **midió** el código; en la [semana 8](semana-08-iso25010-valoracion-refactorizacion.md) fijó
los **criterios de valoración** (cómo convertir cada medida en un puntaje de 0 a 10) y refactorizó. Hoy juntas todo eso y respondes la pregunta
que el patrocinador sí entiende: **¿qué tan bueno es el producto y dónde está el riesgo?**

Al terminar la sesión, tu equipo tendrá **tres artefactos** en su repositorio:

1. Un **registro de evidencias manuales**: los datos que ninguna herramienta calcula (defectos abiertos, secretos versionados, operaciones sin
   registro), cada uno con su **fuente** verificable.
2. La **valoración calculada** por métrica, subcaracterística, característica y calidad global, producida por un **script** que cualquiera puede
   volver a ejecutar, **antes** y **después** de la refactorización.
3. El **documento de resultados**: tabla por característica, evidencia de cada puntaje, comparación antes/después, respuesta a la matriz de calidad
   y limitaciones.

¿Para qué sirve? El producto de la Unidad 2 es el **avance del proyecto integrador con la evaluación de calidad según la ISO/IEC 25010**. El
documento de resultados es ese producto: lo presentarás en el control de la próxima semana, y en la Unidad 3 sus filas en rojo se convertirán en
**hallazgos de auditoría**.

## 🔥 Reto de arranque

El mismo sistema, la misma semana, dos resúmenes **verdaderos** para Rosa:

> **Resumen 1.** «Tras la refactorización, la mantenibilidad subió a **9.54 de 10 (excelente)**. Las **124 pruebas** automatizadas pasan, la
> duplicación de código bajó a **0 %** y ningún método supera la complejidad 10.»
>
> **Resumen 2.** «La calidad global es **6.05 de 10 (mínimamente aceptable)**. Dos cajas pueden vender a la vez la última unidad, la clave
> privada de los tokens está publicada en un repositorio público y las anulaciones no registran quién las hizo ni por qué.»

Y un tercer dato para pensar: el acta de aceptación del Equipo Puente (SW1, semana 16) marcó el objetivo **OE-4** («100 % de anulaciones con usuario
y motivo») como **cumplido: «2 de 2 anulaciones»**. El código que se entregó recibe solo el id de la venta en `PATCH /ventas/{id}/anular`.

En grupos de tres, durante **7 minutos**:

1. ¿Alguno de los dos resúmenes miente? ¿Cuál le darías a Rosa, que debe decidir si lleva el sistema a una **segunda tienda**?
2. La refactorización subió la mantenibilidad de 9.45 a 9.54. ¿Por qué la calidad global apenas pasó de 6.04 a 6.05?
3. ¿Con qué evidencia se pudo medir OE-4 en SW1, si el sistema no guarda el usuario ni el motivo de la anulación? ¿Qué le preguntarías al Equipo Puente?

> [!NOTE]
> Ninguno miente, pero el primero **omite** justo lo que la patrocinadora necesita. Hoy aprenderás a evaluar con la ISO/IEC 25010 de modo que el
> resultado no se pueda «maquillar»: cada puntaje con su fuente, un cálculo que otro puede repetir, una regla de veto y un documento que empieza
> por el riesgo. Y verás un detalle incómodo: en el caso guía la regla de veto **no cambió ningún número**. Averiguarás por qué.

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

### Medir no es evaluar

| Paso | Pregunta | Ejemplo del caso guía | Dónde quedó |
|---|---|---|---|
| **Medir** | ¿Cuánto vale el atributo? | Cobertura de ramas = 60.3 % | `medicion-despues/resumen.csv` (semana 8) |
| **Valorar** | ¿Qué tan bueno es ese valor según el criterio? | 60.3 % con bueno = 70 y aceptable = 55 → **7.41** de 10 | `criterios-valoracion.md` (semana 8) |
| **Agregar** | ¿Qué dice el conjunto, con los pesos acordados? | Mantenibilidad **9.54**; global **6.05** | `valoracion-caracteristicas.csv` (hoy) |
| **Interpretar** | ¿Qué significa para la decisión del patrocinador? | «Mínimamente aceptable: requiere un plan de mejora antes de la segunda tienda» | `resultados-valoracion.md` (hoy) |

La ISO/IEC 25010:2023 te da el **modelo**: 9 características y 40 subcaracterísticas con su nombre y su significado. **No** te dice qué métrica
usar, qué umbral poner ni cómo promediar: eso lo decide el equipo evaluador y debe quedar **escrito antes** de evaluar (los criterios de la semana 8).
Por eso una evaluación seria se puede discutir: no por el resultado, sino por sus criterios.

> [!NOTE]
> La familia SQuaRE tiene una norma dedicada al **proceso** de evaluación de la calidad del producto. PENDIENTE: verificar en
> [fuentes](../fuentes.md) su número y su edición vigente antes de citarla. Este curso sigue el proceso con sus propias palabras:
> especificar (modelo y pesos), diseñar (métricas, umbrales, funciones de valoración), ejecutar (medir, valorar, agregar) y concluir (informe).

### Dos tipos de dato: de herramienta y manuales

| Tipo | Lo produce | Ejemplos del caso guía | Lo que exige |
|---|---|---|---|
| **De herramienta** | `medir.sh` (PMD, CK, CPD, JaCoCo, SpotBugs, Maven) | Métodos con CC ≤ 10, clases con CBO ≤ 20, cobertura | El comando y la versión: cualquiera lo repite |
| **Manual (evidencia)** | Una persona que revisa un documento, el código o un repositorio | Defectos mayores abiertos (IN-01-D1), secretos versionados, operaciones sin registro | La **fuente** exacta: archivo, línea, acta, enlace |

Un dato manual sin fuente es una opinión. Por eso el Equipo Faro los guarda en un CSV con cuatro columnas: `id,descripcion,valor,fuente`.

### Funciones de valoración (recordatorio de la semana 8)

| Tipo | Puntaje de 0 a 10 | Ejemplo real |
|---|---|---|
| `proporcion` | 10 × cumplen / medidos | 47 de 52 clases con CBO ≤ 20 → **9.04** |
| `menos` (menos es mejor) | 10 si v ≤ bueno; entre 10 y 6 hasta aceptable; luego 6 × aceptable / v | Duplicación 0 % → **10** |
| `mas` (más es mejor) | 10 si v ≥ bueno; entre 6 y 10 desde aceptable; debajo, 6 × v / aceptable | Ramas 60.3 % → **7.41** |
| `cero` | 10 si el conteo es 0; si no, **0** | 2 secretos versionados → **0** |
| `existe` | 10 si hay al menos uno; si no, 0 | `VentaRollbackIT` existe → **10** |

### Agregación ponderada y regla de veto

1. **Subcaracterística** = promedio de sus métricas.
2. **Característica** = promedio de sus subcaracterísticas.
3. **Regla de veto**: si una métrica `cero` de **corrección funcional** o de **confidencialidad** falla, la característica queda en **6.9 como máximo**
   («mínimamente aceptable»), aunque el promedio dé más.
4. **Calidad global** = suma de cada característica × su peso. Los pesos son los de la priorización por pares (semana 6), normalizados a las
   4 características evaluadas: 20.8 + 19.4 + 18.1 + 13.9 = 72.2 → **28.8 %, 26.9 %, 25.1 % y 19.3 %**.

| Puntaje | Nivel | Lectura |
|:---:|---|---|
| 9.0 – 10 | Excelente | Cumple con margen |
| 7.0 – 8.9 | Satisfactorio | Cumple o casi; vigilar |
| 5.0 – 6.9 | Mínimamente aceptable | Requiere un plan de mejora |
| 0 – 4.9 | Inaceptable | Debe corregirse antes de crecer |

```mermaid
flowchart LR
    M["medir.sh: resumen, clases y métodos"] --> V["Valoración por métrica 0 a 10"]
    E["evidencias-manuales.csv con fuente"] --> V
    N["niveles.json: umbrales"] -.-> V
    V --> S["Subcaracterística: promedio"]
    S --> C["Característica: promedio"]
    C --> X{"¿Falla una métrica de veto?"}
    X -- "sí" --> T["Tope 6.9"]
    X -- "no" --> G
    T --> G["Calidad global ponderada"]
    P["Pesos de la priorización por pares"] -.-> G
    G --> R["Resultados: nivel, evidencia, matriz de calidad y limitaciones"]
```

### Lo que un promedio puede esconder

Un promedio compensa: un 10 tapa un 0. En el caso guía, la **mantenibilidad (9.54)** levanta el global, mientras tres subcaracterísticas valen
**0**: corrección funcional, confidencialidad y responsabilidad. Por eso los resultados se leen en este orden:

1. **Primero lo que está en 0** (o vetado), con su evidencia.
2. **Después cada característica** con su nivel.
3. **Al final el global**, como resumen y nunca solo.

> [!IMPORTANT]
> El veto protege contra un promedio alto que esconde un defecto grave. Pero **no siempre actúa**: si la característica ya está por debajo de 6.9,
> el tope no cambia nada. En el caso guía, adecuación funcional (5.00) y seguridad (3.33) ya estaban por debajo, así que el veto quedó marcado
> («sí») sin mover el número, como explica la nota bajo la tabla §1 de los resultados del caso. Lo comprobarás en el bloque C. La conclusión no cambia: el riesgo está a la vista porque el documento lo **escribe**,
> no porque lo diga un promedio.

### El documento de resultados

| Sección | Qué responde |
|---|---|
| Encabezado | Producto, modelo, criterios, datos, **comando** de cálculo, quién valoró (independencia), fecha y versión |
| 1. Resultado por característica | Peso, puntaje, nivel y veto; calidad global |
| 2. Subcaracterísticas y evidencia | **Por qué** vale lo que vale cada puntaje, con su fuente |
| 3. Antes y después | Cuánto movió la mejora (refactorización) y qué no movió |
| 4. Respuesta a la matriz de calidad | Fila por fila: meta, resultado, ¿cumple? |
| 5. Limitaciones | Qué no se evaluó y qué decisiones del evaluador influyen en el número |

<!-- gen:enlaces -->
> [!TIP]
> **Explicación interactiva de la semana 9:** [ábrela en GitHub Pages](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-09/)
> o, si clonaste el repositorio, con doble clic en [`docs/interactivo/semana-09/index.html`](../../interactivo/semana-09/index.html).
<!-- /gen:enlaces -->

## 🛠️ Taller guiado: el caso guía

El *Equipo Faro* dedicó la semana 9 a la tarea **T-09 Valorar y documentar resultados 25010**. Por la observación **OU1-04** de la sustentación
(Iván diseñó la matriz de valoración **y** refactorizó), la valoración la hizo **Gabriel** y la revisó Helena. Todo está en la rama `semana-09`:

```bash
git diff semana-08 semana-09 --stat
#  herramientas/calidad/valorar.py                         (nuevo)
#  proyecto/06-valoracion/evidencias-manuales.csv          (nuevo)
#  proyecto/06-valoracion/antes/valoracion-metricas.csv    (nuevo)
#  proyecto/06-valoracion/antes/valoracion-caracteristicas.csv
#  proyecto/06-valoracion/despues/valoracion-metricas.csv
#  proyecto/06-valoracion/despues/valoracion-caracteristicas.csv
#  proyecto/06-valoracion/resultados-valoracion.md         (nuevo)
#  proyecto/02-gestion-29110/registro-seguimiento.csv      (+1 fila: T-09)
```

### Bloque A · Evidencias manuales con su fuente

Abre [`evidencias-manuales.csv`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-09/proyecto/06-valoracion/evidencias-manuales.csv).
Tiene **7 evidencias**, cada una con `id`, `descripcion`, `valor` y `fuente`:

| id | Valor | Fuente (resumen) |
|---|:---:|---|
| `defectos_mayores_abiertos` | 1 | IN-01-D1: actualización perdida de stock con ventas simultáneas (`acta-inspeccion-01.md`) |
| `requisitos_must` | 12 | SW1 `08-pruebas/reporte-ejecucion.md` §2 (8 RF y 4 RNF) |
| `requisitos_must_con_prueba_que_pasa` | 12 | El mismo reporte, §2 |
| `secretos_versionados` | 2 | LP2 `semana-16`: `keys/dev-private.pem` en el repositorio **público** y la contraseña `123456` en `application-dev.yml` |
| `operaciones_sensibles_sin_registro` | 1 | `PATCH /ventas/{id}/anular` recibe solo el id; contradice OE-4 del Charter de SW1 |
| `escenarios_criticos_sin_prueba` | 1 | IN-01-D2: no hay prueba de ventas concurrentes |
| `pruebas_rollback` | 1 | `VentaRollbackIT` |

- [ ] Comprueba tú mismo **tres** fuentes. No se cree a un CSV: se le pide la evidencia.

  ```bash
  # 1. El defecto mayor sigue abierto en el acta de inspección
  git show semana-09:proyecto/01-procesos/aseguramiento/acta-inspeccion-01.md | grep "IN-01-D1"

  # 2. La contraseña de desarrollo y la clave privada que el perfil dev carga del classpath
  git show semana-09:sistema-auditado/sales-backend/src/main/resources/application-dev.yml | grep -n -E "password|clave-privada"
  #   8:    password: 123456
  #  56:    clave-privada: classpath:keys/dev-private.pem

  # 3. La anulación recibe solo el id: no hay usuario ni motivo
  git show semana-09:sistema-auditado/sales-backend/src/main/java/pe/edu/upeu/sales/ventas/venta/controller/VentaController.java | grep -n -A2 "anular"
  ```

- [ ] Fíjate en la nota del supuesto del Charter: al copiar el código a `sistema-auditado/` se **quitaron** las claves RSA de desarrollo. Por eso
  la fuente del secreto es el repositorio **público de LP2**, no esta copia. Verificarlo allí costó **+2 h** (registro de seguimiento, fila T-09).
- [ ] Lee la fuente de `operaciones_sensibles_sin_registro` junto con el acta de aceptación de SW1, que marcó OE-4 como cumplido («2 de 2
  anulaciones»). Una evidencia manual puede **contradecir** un documento firmado: cuando pasa, gana la que se puede reproducir (el código) y la
  contradicción se anota para la auditoría de la Unidad 3.
- [ ] Observa que `requisitos_must_con_prueba_que_pasa` sale del reporte del propio Equipo Puente. Es una evidencia **de segunda mano**: el Equipo Faro
  no volvió a ejecutar las 19 pruebas manuales de SW1. Esa clase de límite va en la sección «Limitaciones».

> [!IMPORTANT]
> **Punto de control A.** Elige una evidencia del CSV y escribe en una línea cómo la verificaría otra persona sin preguntarte nada (archivo,
> línea o comando). Si no puedes, la fuente está incompleta.

### Bloque B · Ejecutar `valorar.py` antes y después

Abre [`herramientas/calidad/valorar.py`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-09/herramientas/calidad/valorar.py). Recibe
cuatro argumentos: la carpeta de medición de `medir.sh`, el CSV de evidencias, el CSV de prioridades (pesos) y la carpeta de salida.

- [ ] En tu clon del caso guía, cámbiate a la rama de la semana y ejecuta la valoración **después** de la refactorización (el mismo comando que
  cita el encabezado de `resultados-valoracion.md`):

  ```bash
  git switch semana-09
  python3 herramientas/calidad/valorar.py proyecto/05-codigo/medicion-despues \
    proyecto/06-valoracion/evidencias-manuales.csv \
    proyecto/04-calidad-25010/prioridad-caracteristicas.csv \
    proyecto/06-valoracion/despues
  # Adecuación funcional      5.00 Mínimamente aceptable  peso 28.8 %  (veto)
  # Seguridad                 3.33 Inaceptable            peso 26.9 %  (veto)
  # Fiabilidad                7.50 Satisfactorio          peso 25.1 %
  # Mantenibilidad            9.54 Excelente              peso 19.3 %
  # Calidad global            6.05 Mínimamente aceptable
  ```

- [ ] Ahora **antes** de la refactorización: cambia solo la carpeta de medición y la de salida.

  ```bash
  python3 herramientas/calidad/valorar.py proyecto/05-codigo/medicion-antes \
    proyecto/06-valoracion/evidencias-manuales.csv \
    proyecto/04-calidad-25010/prioridad-caracteristicas.csv \
    proyecto/06-valoracion/antes
  # ...
  # Mantenibilidad            9.45 Excelente              peso 19.3 %
  # Calidad global            6.04 Mínimamente aceptable
  ```

- [ ] Comprueba que el resultado es **reproducible**: si regeneraste los mismos archivos, Git no debe ver cambios.

  ```bash
  git status --short proyecto/06-valoracion   # sin salida = mismos números que el Equipo Faro
  ```

- [ ] Abre [`despues/valoracion-metricas.csv`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-09/proyecto/06-valoracion/despues/valoracion-metricas.csv):
  **17 métricas**, cada una con `valor`, `puntaje`, `tipo` y `fuente`. Compara con la versión `antes/` y encuentra las que cambiaron:

  | Métrica | Antes | Después |
  |---|:---:|:---:|
  | Métodos con CC ≤ 10 | 163/163 | 165/165 |
  | Métodos con ≤ 20 líneas | 148/150 → 9.87 | 151/152 → **9.93** |
  | Clases con CBO ≤ 20 | 44/50 → 8.8 | 47/52 → **9.04** |
  | Densidad de duplicación | 0.32 % → 10 | 0 % → 10 |
  | Cobertura de líneas | 85.8 % → 10 | 85.7 % → 10 |
  | Clases con WMC ≤ 20 / LCOM ≤ 50 | 49/50 → 9.8 | 52/52 → **10** |

  Todas son de **mantenibilidad**. Ninguna métrica de adecuación funcional, seguridad ni fiabilidad se movió: la refactorización no cambia el
  comportamiento (124 de 124 pruebas siguen pasando), y justamente por eso no corrige un defecto de comportamiento.

> [!IMPORTANT]
> **Punto de control B.** Las clases con CBO ≤ 20 pasaron de 44/50 a 47/52, pero la meta MC-06 (≤ 2 clases con CBO > 20) sigue sin cumplirse.
> ¿Cuántas clases quedan por encima de 20 y por qué el puntaje subió aunque una clase (`VentaServiceImpl`) **empeoró** su CBO? (Quedan 5. El puntaje
> es una proporción: `GlobalExceptionHandler` bajó de CBO 26 a 16 y aparecieron dos clases nuevas con CBO bajo, así que los medidos pasaron de 50 a 52.)

### Bloque C · Agregación ponderada y veto, a mano

Abre [`despues/valoracion-caracteristicas.csv`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-09/proyecto/06-valoracion/despues/valoracion-caracteristicas.csv)
y rehaz el cálculo con una calculadora (o con la página interactiva de la semana).

- [ ] **Seguridad**: confidencialidad 0 (2 secretos), integridad 10 (0 avisos SpotBugs de prioridad alta), responsabilidad 0 (anulación sin registro).
  Promedio: (0 + 10 + 0) / 3 = **3.33** → inaceptable.
- [ ] **Fiabilidad**: ausencia de fallos = (10 + 0) / 2 = 5.0 (pruebas que fallan: 0; escenarios críticos sin prueba: 1). Tolerancia a fallos 10.
  Característica: (5 + 10) / 2 = **7.50**.
- [ ] **Mantenibilidad**: (9.98 + 9.04 + 10 + 8.71 + 10) / 5 = **9.54**.
- [ ] **Calidad global**: 5.00 × 28.8 % + 3.33 × 26.9 % + 7.50 × 25.1 % + 9.54 × 19.3 % ≈ 1.44 + 0.90 + 1.88 + 1.84 = **6.05**.
- [ ] Ahora el veto. Las dos características vetadas tienen `veto = sí`. ¿Cambió algún número? **No**: el tope es 6.9 y las dos ya estaban
  por debajo. Calcula el **máximo** que podrían alcanzar con la métrica vetada en 0: adecuación funcional (0 + 10) / 2 = 5.00 y seguridad
  (0 + 10 + 10) / 3 = 6.67. Con las subcaracterísticas medidas hoy, el tope de 6.9 **no llega a actuar**. Contrasta tu cálculo con la nota
  «¿El veto cambió algún número?» que el Equipo Faro dejó bajo la tabla de la §1 de `resultados-valoracion.md`: el veto se activa, pero solo
  recorta cuando otras subcaracterísticas suben el promedio por encima de 6.9 (por ejemplo, si se midieran más subcaracterísticas de seguridad).
- [ ] Discute en pareja: si el veto no movió el número, ¿sirve de algo? (Sí: deja escrita la **regla** y marca la característica. Pero si el
  equipo quiere que un 0 en corrección funcional baje el **global**, la regla tendría que actuar sobre el global o sobre la decisión. Esa es una
  propuesta de mejora del criterio, no un cambio silencioso del resultado.)
- [ ] Prueba el «¿qué pasaría si...?» en la página interactiva: corregir IN-01-D1 lleva el global a **7.49**; quitar los dos secretos, a **6.95**;
  registrar usuario y motivo de la anulación, también a **6.95**; las tres correcciones juntas, a **9.29**. Compáralo con lo que movió la
  refactorización: **+0.01**.

> [!IMPORTANT]
> **Punto de control C.** Con los pesos del caso, ¿qué corrección sube más el global: IN-01-D1 o los secretos? Explica por qué con dos números:
> el peso de la característica y cuánto sube su puntaje. (IN-01-D1: adecuación funcional pasa de 5 a 10 con peso 28.8 % → +1.44. Los secretos:
> seguridad pasa de 3.33 a 6.67 con peso 26.9 % → +0.90.)

### Bloque D · Redactar los resultados y responder la matriz de calidad

Abre [`resultados-valoracion.md`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-09/proyecto/06-valoracion/resultados-valoracion.md).

- [ ] Revisa el **encabezado**: el comando de cálculo está escrito, los datos enlazan a sus archivos y dice **quién valoró** (Gabriel, no Iván,
  por OU1-04). Sin eso, el resultado no se puede repetir ni defender.
- [ ] Lee la §2: cada puntaje tiene al lado la **evidencia que lo explica**. Un lector que vea «Confidencialidad 0.0» sabe de inmediato que se trata de
  `dev-private.pem` en un repositorio público y de la contraseña `123456`.
- [ ] Lee la §3 y su conclusión: los problemas que importan para la segunda tienda **no están en la estructura del código**, sino en una regla de
  negocio (concurrencia), en el manejo de secretos y en la trazabilidad de las anulaciones. Eso requiere cambios de comportamiento con sus pruebas.
- [ ] Responde la matriz de calidad (§4) fila por fila, MC-05 a MC-12:

  | Fila | Meta | Resultado | ¿Cumple? |
  |:---:|---|---|:---:|
  | MC-05 | 0 métodos con CC > 10 | 0 | ✅ |
  | MC-06 | ≤ 2 clases con CBO > 20 | 5 | ❌ |
  | MC-07 | Duplicación < 3 % | 0 % | ✅ |
  | MC-08 | Cobertura ≥ 80 % líneas y ≥ 70 % ramas | 85.7 % y 60.3 % | 🟡 |
  | MC-09 | 0 pruebas que fallan | 0 de 124 | ✅ |
  | MC-10 | 0 defectos mayores abiertos en reglas de negocio | 1 (IN-01-D1) | ❌ |
  | MC-11 | 0 secretos versionados | 2 | ❌ |
  | MC-12 | 0 avisos SpotBugs de prioridad alta | 0 | ✅ |

  **Cuatro de ocho** metas de producto se cumplen. Las tres que fallan y la parcial pasan a la auditoría de producto de la semana 14 como
  **candidatas a hallazgo**. Ninguna meta se tocó para salir en verde.
- [ ] Lee las **limitaciones** (§5): solo backend; la seguridad se valoró con conteos de evidencias, sin pruebas de penetración; y los umbrales
  marcados como «decisión del equipo auditor» en `niveles.json` influyen en la mantenibilidad. Una limitación declarada no debilita el informe:
  le dice al lector **hasta dónde** puede confiar en él.
- [ ] Revisa el costo en el registro de seguimiento: T-09, 25 h planificadas y **27 reales**. Acumulado T-01 a T-09: **225 h planificadas y 244 reales**
  (+19 h, +8.4 %), todavía bajo el criterio de control del 10 % del plan.

  ```bash
  git show semana-09:proyecto/02-gestion-29110/registro-seguimiento.csv | tail -1
  ```

> [!IMPORTANT]
> **Punto de control D.** Escribe el primer párrafo que leería Rosa (máximo cuatro líneas). Debe nombrar el global con su nivel, las tres evidencias
> que lo explican y lo que **no** resolvió la refactorización. Compáralo con el «Resumen 1» del reto: ¿el tuyo esconde algo?

## 🚀 Ahora tu proyecto

Repite el taller con **tu proyecto**. Necesitas el modelo de calidad con pesos (semana 6), la medición (semana 7) y los criterios de valoración
(semana 8, [plantilla](../../plantillas/criterios-valoracion.md)). Usa la [plantilla de resultados de la valoración](../../plantillas/resultados-valoracion.md) y el
[CSV vacío de evidencias manuales](../../plantillas/csv/evidencias-manuales.csv).

**🔎 Ruta de auditoría.** Valoras el producto del equipo auditado con los criterios que tu equipo fijó.

- [ ] **1.** Llena `evidencias-manuales.csv` con todo dato que no salga de una herramienta (defectos abiertos de tu inspección, secretos,
  operaciones sensibles sin registro, requisitos con prueba). Cada fila con **fuente** verificable.
- [ ] **2.** Calcula la valoración con un script (puedes adaptar `valorar.py` a tus métricas) o con una hoja de cálculo cuyas fórmulas queden en el
  repositorio. Hazlo **antes** y **después** de tu refactorización demostrativa.
- [ ] **3.** Aplica tu regla de veto y comprueba si **actúa** de verdad con tus números. Si nunca puede actuar, dilo en las limitaciones.
- [ ] **4.** Redacta `resultados-valoracion.md`: tabla por característica, evidencia por subcaracterística, antes/después, respuesta a tu matriz de
  calidad fila por fila y limitaciones. La valoración la hace **alguien que no refactorizó**.

**🛠️ Ruta de desarrollo.** Valoras **tu propio producto**: es la prueba más difícil de honestidad.

- [ ] **1.** Mide tu sistema con tus herramientas de CI y registra como evidencias manuales lo que el CI no ve: secretos en el repositorio
  (incluido el historial), defectos abiertos de tus revisiones, operaciones sensibles sin registro de usuario.
- [ ] **2.** Valora con los criterios que escribiste en la semana 8, **sin cambiarlos** ahora que conoces los números. Si un criterio era
  injusto, propón la versión nueva para la siguiente medición y deja la actual como está.
- [ ] **3.** Pide que la valoración la ejecute o revise un integrante que **no** escribió el código evaluado.
- [ ] **4.** En `resultados-valoracion.md`, empieza por lo que está en 0 y termina con un **plan de mejora** priorizado por su efecto en el
  global (como el «¿qué pasaría si...?» del bloque C).

**Evidencia que debe quedar en el repositorio de tu equipo:**

| Archivo | Contenido mínimo | Ruta |
|---|---|:---:|
| `proyecto/06-valoracion/evidencias-manuales.csv` | `id,descripcion,valor,fuente`; cada fuente con archivo, línea, acta o enlace | Ambas |
| `proyecto/06-valoracion/antes/` y `despues/` | `valoracion-metricas.csv` y `valoracion-caracteristicas.csv` generados por el mismo comando | Ambas |
| Script u hoja de cálculo de la valoración | El comando o las fórmulas, versionados | Ambas |
| `proyecto/06-valoracion/resultados-valoracion.md` | Encabezado con comando y valorador, 5 secciones, respuesta a la matriz fila por fila | Ambas |
| `proyecto/02-gestion-29110/registro-seguimiento.csv` | Fila de la semana 9 con horas plan y reales | Ambas |
| Pull request | Revisado por quien no valoró; la descripción incluye el global y lo que está en 0 | Ambas |

## 🤝 Dinámica de equipo: «El informe que no esconde» (25 min)

**Objetivo:** comprobar que el documento de resultados resiste a un lector que busca lo que falta.

| Rol | Quién | Qué hace |
|---|---|---|
| Valorador(a) | Quien ejecutó el cálculo | Presenta la tabla por característica y el global |
| Abogado(a) del producto | 1 integrante | Intenta que el informe suene mejor: pide destacar lo bueno, mover un umbral, «redondear» una evidencia |
| Verificador(a) | 1 integrante | Elige dos puntajes al azar y exige la fuente o vuelve a correr el comando |
| Patrocinador(a) | 1 integrante | Lee solo el primer párrafo y dice qué decisión tomaría |
| Secretario(a) | 1 integrante | Anota cada cambio pedido y si se aceptó, con su razón |

1. **(8 min)** El valorador presenta. El verificador comprueba dos puntajes. Si uno no se puede reproducir, el informe vuelve al bloque B.
2. **(8 min)** El abogado del producto hace tres pedidos. El equipo decide cada uno: se acepta solo si **mejora la verdad** del informe (más
   contexto, una limitación declarada), nunca si solo mejora el número.
3. **(9 min)** El patrocinador lee el primer párrafo y anuncia su decisión. Si la decisión sería distinta leyendo todo el informe, reescriban el párrafo.

> [!TIP]
> Un buen informe pasa esta prueba: quien lea solo el primer párrafo toma la **misma** decisión que quien lee todo.

## 🆘 ¿Te atascaste?

<details>
<summary><b><code>valorar.py</code> termina con <code>KeyError</code></b></summary>

El script busca claves fijas en `evidencias-manuales.csv` (por ejemplo `secretos_versionados`) y métricas fijas en `resumen.csv`
(`cobertura_ramas`, `pruebas_fallidas`...). Si cambiaste un `id` o tu medición no produjo esa métrica, falla. Revisa que los nombres coincidan
exactamente, sin espacios, y que pasas los argumentos en el orden: medición, evidencias, prioridad, salida.
</details>

<details>
<summary><b>Mis puntajes no coinciden con los del caso por una centésima</b></summary>

El script redondea el puntaje de cada **métrica** a dos decimales antes de promediar. Si promedias los valores sin redondear, la segunda cifra puede
cambiar (por ejemplo, capacidad de prueba da 8.71 con 7.41 redondeado). Redondea igual que el script o, mejor, usa el script.
</details>

<details>
<summary><b>La regla de veto no cambia nada en mi proyecto</b></summary>

Es lo mismo que le pasó al Equipo Faro: si la característica ya está por debajo del tope, el veto no actúa. Calcula el máximo posible de la
característica con la métrica vetada en 0. Si siempre queda por debajo del tope, declara en las limitaciones que el veto es «de marca» y no de cálculo,
y considera una regla que actúe sobre la decisión (por ejemplo: «ninguna característica vetada puede ir a producción»).
</details>

<details>
<summary><b>No sé qué fuente escribir para una evidencia manual</b></summary>

Lo que otra persona necesitaría para verificarla sin hablar contigo: ruta del archivo y línea, nombre del acta y el ID del defecto, o el enlace al
commit. «Revisión del equipo» no es una fuente.
</details>

<details>
<summary><b>Encontramos un secreto en el repositorio. ¿Lo borramos antes de valorar?</b></summary>

En la **ruta de auditoría**, no: el auditor no corrige el sistema auditado (supuesto del Charter); lo registra como evidencia. En la **ruta de
desarrollo**, sí debes corregirlo, pero valora **primero** el estado real y registra la corrección como mejora posterior. Borrar un archivo no lo quita
del historial de Git: la clave sigue expuesta y hay que **cambiarla**.
</details>

<details>
<summary><b>La refactorización casi no subió nuestro global. ¿Hicimos algo mal?</b></summary>

Probablemente no. Una refactorización mejora la estructura sin cambiar el comportamiento; si tus riesgos están en corrección o seguridad, no los toca.
Escríbelo así en la §3: lo que mejoró, cuánto, y qué no podía mejorar. Es un resultado, no un fracaso.
</details>

## 🏅 Retos por niveles

### 🥉 Básico · Recalcula la fiabilidad

Sin mirar el CSV de resultados, calcula la fiabilidad del caso guía a partir de sus tres métricas (pruebas que fallan: 0; escenarios críticos sin
prueba: 1; pruebas de recuperación a mitad de una venta: 1) y di su nivel.

<details>
<summary>Pista</summary>

Las dos primeras son de tipo `cero` y forman la ausencia de fallos: (10 + 0) / 2 = 5. La tercera es de tipo `existe` y forma la tolerancia a fallos: 10.
La característica es el promedio de las dos subcaracterísticas: 7.50, satisfactorio.
</details>

### 🥈 Intermedio · El plan de mejora más rentable

Rosa puede pagar **una sola** corrección antes de la segunda tienda: IN-01-D1, los dos secretos o el registro de anulaciones. Ordénalas por su efecto en
el global y luego por su riesgo para el negocio. ¿Coinciden los dos órdenes?

<details>
<summary>Pista</summary>

Efecto en el global: IN-01-D1 lleva a 7.49; cada una de las otras dos, a 6.95. Pero piensa en el riesgo: con la clave privada del perfil de desarrollo publicada,
cualquiera puede **firmar tokens** válidos para todo entorno que la use, y la contraseña `123456` muestra un hábito que podría repetirse en producción. El número ayuda a decidir; no decide solo. Escribe tu
razonamiento.
</details>

### 🥇 Avanzado · Una regla de veto que actúe

Propón una regla de veto que, con los datos del caso, **sí** cambie la conclusión (por ejemplo, que actúe sobre el global o sobre el nivel), escríbela
como en `criterios-valoracion.md` y calcula el nuevo global. Luego argumenta por qué ese cambio se aplicaría en la **siguiente** evaluación y no en esta.

<details>
<summary>Pista</summary>

Una opción: «si alguna característica tiene veto, el nivel global no puede superar el de la peor característica vetada». Con los datos, el nivel global
bajaría de «mínimamente aceptable» a «inaceptable» (seguridad 3.33). Cambiar el criterio después de ver los números para que el resultado cambie es el
mismo error que cambiar una meta de la matriz: se versiona y se aplica hacia adelante.
</details>

## ✅ Autoevaluación

<details>
<summary><b>1. ¿Qué diferencia hay entre medir, valorar y evaluar?</b></summary>

Medir es obtener el valor de un atributo (cobertura de ramas 60.3 %). Valorar es convertirlo en un puntaje según un criterio escrito (7.41 de 10).
Evaluar es agregar los puntajes con sus pesos e interpretar el resultado para una decisión (global 6.05, mínimamente aceptable, con el riesgo en
corrección y seguridad).
</details>

<details>
<summary><b>2. ¿Por qué el Equipo Faro guarda algunos datos en <code>evidencias-manuales.csv</code> con una columna <code>fuente</code>?</b></summary>

Porque ninguna herramienta los calcula (un defecto abierto en un acta, una clave en un repositorio público, un endpoint sin registro de usuario). Sin la
fuente, el dato sería una opinión; con ella, cualquiera puede verificarlo.
</details>

<details>
<summary><b>3. ¿Cómo se calcula la calidad global del caso guía y cuánto da?</b></summary>

Cada característica por su peso normalizado (28.8 %, 26.9 %, 25.1 % y 19.3 %, de la priorización por pares): 5.00, 3.33, 7.50 y 9.54 dan
**6.05**, nivel «mínimamente aceptable». Antes de la refactorización daba 6.04.
</details>

<details>
<summary><b>4. ¿Por qué la regla de veto no cambió ningún número en el caso guía?</b></summary>

Porque el tope es 6.9 y las dos características vetadas ya estaban por debajo: adecuación funcional 5.00 y seguridad 3.33. Con la métrica vetada en 0,
su máximo posible es 5.00 y 6.67. Así lo explica la nota bajo la tabla §1 de `resultados-valoracion.md`. El veto queda marcado, pero el riesgo se ve porque el documento lo escribe en la evidencia de cada subcaracterística.
</details>

<details>
<summary><b>5. ¿Cuántas metas de producto de la matriz se cumplen y qué pasa con las que no?</b></summary>

Cuatro de ocho (MC-05, MC-07, MC-09 y MC-12). MC-06, MC-10 y MC-11 fallan y MC-08 es parcial; las cuatro pasan a la auditoría de producto de la semana 14
como candidatas a hallazgo. No se cambió ninguna meta.
</details>

## 🏠 Actividad autónoma (1 h)

**Desarrollo del proyecto del semestre: valoración 25010 y documento de resultados.**

Entrega en el repositorio de tu equipo:

- [ ] `proyecto/06-valoracion/evidencias-manuales.csv` con al menos **5 evidencias**, cada una con fuente verificable.
- [ ] Los resultados **antes** y **después** de la refactorización (`valoracion-metricas.csv` y `valoracion-caracteristicas.csv`), generados con el
  mismo comando o la misma hoja, y el comando escrito en el encabezado de los resultados.
- [ ] `proyecto/06-valoracion/resultados-valoracion.md` con las cinco secciones de la plantilla y la respuesta a tu matriz de calidad fila por fila.
- [ ] Una nota de un párrafo: ¿tu regla de veto actuó? Si no, ¿por qué?
- [ ] La fila de la semana 9 en `registro-seguimiento.csv`.

## 🏁 Cierre

**Ya sé hacer…**

- [ ] Distinguir medir, valorar, agregar e interpretar, y ubicar cada paso en un artefacto.
- [ ] Registrar evidencias manuales con una fuente que otro pueda verificar.
- [ ] Ejecutar una valoración reproducible antes y después de una mejora y comparar los resultados.
- [ ] Calcular la agregación ponderada a mano y comprobar si la regla de veto actúa.
- [ ] Redactar resultados que empiezan por el riesgo, responden la matriz de calidad y declaran sus limitaciones.

**Guarda tu avance:**

```bash
git switch -c semana-09-valoracion
git add proyecto/06-valoracion proyecto/02-gestion-29110/registro-seguimiento.csv
git commit -m "Agrega la valoración 25010 antes y después y el documento de resultados"
git push -u origin semana-09-valoracion   # luego abre el pull request en GitHub
```

**La próxima semana:** es la [**evaluación de la Unidad 2**](semana-10-evaluacion-unidad-2.md) (examen teórico y control de avance del proyecto integrador). Llega con el modelo de
calidad, la medición, los criterios, la refactorización y los resultados de hoy en el repositorio. Te preguntarán por qué tu global vale lo que vale
y qué esconde.
