# Semana 7 · ISO/IEC 25010: métricas de código fuente y code smells

<!-- gen:encabezado -->
| Unidad | Semana | Fechas | Rama de inicio | Rama de llegada | Tiempo total |
|---|:---:|---|---|---|---|
| 2. Calidad del software con ISO/IEC 25010 | 7 de 16 | 26/04–02/05/2027 | [`semana-06`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-06) | [`semana-07`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-07) | 4 h académicas (2 h teoría + 2 h práctica) + 1 h autónoma |
<!-- /gen:encabezado -->

<!-- gen:meditacion -->
## 🙏 Meditación (3–5 min) · Examinar nuestros caminos

**Dimensión del carácter:** Constancia en el esfuerzo

**Lectura:** Lamentaciones 3:40

**Idea central del pasaje:** En medio de la ruina de Jerusalén, el autor invita al pueblo a revisar con cuidado su manera de vivir, ponerla a prueba y volver a Dios. Examinarse no es para hundirse en la culpa: es el primer paso para volver al camino.

Esta semana el Equipo Faro midió el código del Sistema de Ventas y tuvo que mirar números que no siempre son cómodos: seis clases con acoplamiento excesivo, una cobertura de ramas que no llega a la meta, once *code smells*. Hubiera sido fácil elegir umbrales que dejaran todo en verde. En cambio, fijó los niveles **antes** de medir y escribió de dónde sale cada uno. Examinarse con honestidad empieza así: con una regla que no se acomoda al resultado. Pero el pasaje no se queda en el diagnóstico; termina en «volvamos». Medir una vez no cambia nada: lo que mejora un sistema, y también a una persona, es volver a medir, corregir y medir otra vez, semana tras semana. Esa es la constancia: no un gran esfuerzo aislado, sino el hábito de revisar tu propio trabajo sin esperar a que otro lo haga por ti.

**Para dialogar:** ¿Qué parte de tu trabajo prefieres no medir porque sospechas que el número no te va a gustar?

**Aplicación práctica:** Esta semana mide tu propio código (o tu propio avance del proyecto) con una regla que fijes **antes** de mirar el resultado, y anota una sola mejora concreta para volver a medirla en la semana 14.

<sub>Esta meditación forma parte de las [16 meditaciones del curso](../../meditaciones.md).</sub>
<!-- /gen:meditacion -->

## 🎯 Meta de hoy

La [semana pasada](semana-06-iso25010-modelo-calidad.md) tu equipo construyó su **modelo de calidad** con la ISO/IEC 25010:2023 y priorizó las características. En el caso guía,
la **mantenibilidad** quedó en cuarto lugar (13.9 % del peso) con cinco subcaracterísticas: modularidad, reusabilidad, analizabilidad,
modificabilidad y capacidad de prueba. Hoy las **mides** en el código fuente.

Al terminar la sesión, tu equipo tendrá **tres artefactos** en su repositorio:

1. Los **niveles de medición**: para cada métrica de código, qué valor es bueno, aceptable o inaceptable, y **de dónde sale** cada umbral.
   Se escriben **antes** de medir.
2. El **reporte de la medición «antes»**: tamaño, complejidad, acoplamiento, cohesión, duplicación y cobertura del código, con los datos
   crudos de las herramientas y el comando para reproducirlos.
3. El **inventario de code smells**: cada elemento que pasó el nivel aceptable, asociado a una subcaracterística de mantenibilidad y
   **priorizado** por impacto y esfuerzo.

¿Para qué sirve? El producto de la Unidad 2 es la **evaluación de la calidad del producto** (entregable E-02). Esta medición es la línea base
«antes»: en la semana 8 refactorizarás los smells de mayor prioridad y en la semana 14 volverás a medir con **los mismos niveles** para
demostrar la mejora con números.

## 🔥 Reto de arranque

Mira estos dos métodos **reales** del Sistema de Ventas, medidos con PMD por el Equipo Faro
([`metodos.csv`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-07/proyecto/05-codigo/medicion-antes/metodos.csv)):

| Método | Líneas | Complejidad ciclomática | ¿Cubierto por pruebas? |
|---|:---:|:---:|:---:|
| `AuthServiceImpl.registrar` | 24 | **7** (el máximo del sistema) | Sí |
| `ProductoServiceImpl.descontarStock` | 8 | 3 | Sí |

En parejas, durante **5 minutos**:

1. Si solo pudieras revisar **uno** de los dos antes de abrir la segunda tienda, ¿cuál elegirías mirando solo los números?
2. `descontarStock` es el método donde la inspección de la semana 2 encontró **IN-01-D1**: dos cajas pueden vender a la vez la última unidad
   porque el stock se lee y se escribe sin bloqueo. ¿Alguna columna de la tabla te lo habría avisado?
3. Entonces, ¿para qué sirven las métricas de código?

> [!NOTE]
> Ninguna métrica ve IN-01-D1: el método es corto, simple y está cubierto por las pruebas. Las métricas de código no encuentran defectos de
> **corrección**; encuentran código **difícil de mantener**, donde es más probable que el próximo cambio introduzca uno. Por eso el reporte del
> Equipo Faro termina con una frase que conviene recordar: **«Medir no reemplaza inspeccionar.»**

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

### De la característica a la métrica

La ISO/IEC 25010:2023 define **qué** característica de calidad mirar, pero no fija **cuánto** es suficiente ni con qué herramienta medirla.
Las métricas de código son **indicadores** de las subcaracterísticas de mantenibilidad (nombres del [glosario del curso](../fuentes.md);
en inglés, *Maintainability: modularity, reusability, analysability, modifiability, testability*):

| Subcaracterística (curso) | Pregunta | Métricas de código que la indican |
|---|---|---|
| Modularidad | ¿Un cambio en una clase obliga a cambiar muchas? | Acoplamiento (CBO), cohesión (LCOM) |
| Reusabilidad | ¿Hay lógica repetida que debería estar en un solo lugar? | Duplicación (CPD) |
| Analizabilidad | ¿Se entiende rápido qué hace una clase? | Tamaño (LOC, WMC), complejidad cognitiva, números mágicos |
| Modificabilidad | ¿Es fácil cambiar un método sin romper otro? | Complejidad ciclomática, líneas por método |
| Capacidad de prueba | ¿Cuánto del código ejecutan las pruebas? | Cobertura de líneas y de ramas (JaCoCo) |

La relación entre una métrica y una subcaracterística es una **decisión del modelo de calidad** (la tomaste la semana pasada), no un dato
que venga en la norma.

### Las métricas, una por una

| Métrica | Qué cuenta | Unidad | Lo que dice | Lo que **no** dice |
|---|---|---|---|---|
| **LOC** (líneas de código) | Líneas sin blancos ni comentarios | sistema, clase | Tamaño: cuánto hay que leer | Si el código es bueno o malo |
| **Complejidad ciclomática** (McCabe, 1976) | Decisiones del método + 1 (`if`, `for`, `while`, `case`, `catch`, `&&`, `\|\|`, `?:`…) | método | Cuántos caminos independientes tiene: el mínimo de pruebas para recorrerlos | Si es difícil de **leer** (un `switch` plano de 10 casos suma 10) |
| **Complejidad cognitiva** (Campbell, 2018) | Rupturas del flujo lineal, **penalizando el anidamiento** | método | Cuánto cuesta entenderlo a una persona | Cuántas pruebas necesita |
| **CBO** (Chidamber y Kemerer, 1994) | Clases distintas de las que depende una clase | clase | Acoplamiento: cuántas cosas pueden romperla | Si esas dependencias son **necesarias** |
| **WMC** | Suma de la complejidad de los métodos de la clase | clase | Tamaño y esfuerzo de prueba de la clase | Si los métodos tienen relación entre sí |
| **LCOM** | Pares de métodos que **no** comparten atributos (menos los que sí) | clase | Falta de cohesión: la clase hace cosas sin relación | Por qué; en clases sin estado se dispara |
| **Duplicación** (CPD) | Bloques de ≥ 50 *tokens* repetidos; densidad = líneas duplicadas / LOC | bloque, sistema | Lógica copiada: un cambio hay que hacerlo dos veces | Si la copia fue intencional |
| **Cobertura** (JaCoCo) | % de líneas y de ramas que ejecutan las pruebas | sistema, clase | Qué código **nunca** se prueba | Si las pruebas **comprueban** algo |

> [!TIP]
> Cómo cuenta PMD la complejidad ciclomática: 1 por el método, +1 por cada `if`, `for`, `while`, `do`, `case`, `catch`, `?:`, cada `&&` o `||`
> de una condición, y **también cada `throw`**. Por eso `AuthServiceImpl.registrar`, con 3 `if` y 3 `throw`, mide **7** y no 4. Otras herramientas no
> cuentan el `throw`: cuando compares cifras, compara la misma herramienta y la misma versión.

### Niveles de medición: el umbral se fija antes

Un número sin umbral no permite decidir. Los **niveles de medición** convierten cada métrica en tres zonas:

| Nivel | Significado | Acción |
|:---:|---|---|
| 🟢 Bueno | Igual o mejor que el umbral «bueno» | Ninguna |
| 🟡 Aceptable | Entre «bueno» y «aceptable» | Vigilar en la siguiente medición |
| 🔴 Inaceptable | Peor que el umbral «aceptable» | Entra al inventario de code smells |

Dos reglas de honestidad:

1. **Antes de medir.** Si eliges el umbral después de ver el resultado, el criterio se acomoda al dato.
2. **Con origen declarado.** Algunos umbrales tienen fuente publicada (McCabe recomienda no pasar de 10; el perfil *Sonar way* de SonarQube pide
   ≤ 3 % de duplicación); otros son **decisión del equipo auditor**, y se escribe así. Otro auditor podría elegir distinto, pero debe poder ver
   los tuyos.

### Code smells: síntomas, no defectos

Un ***code smell*** («mal olor» del código; el término se popularizó con el libro *Refactoring* de Martin Fowler, 1999) es una señal en la
estructura del código que **sugiere** un problema de diseño: método largo, clase grande, código duplicado, alto acoplamiento, baja cohesión.
No es un defecto: el programa funciona. Es una zona donde cambiar cuesta más y donde es fácil equivocarse.

| Smell | Métrica que lo detecta | Subcaracterística afectada | Refactorización típica (semana 8) |
|---|---|---|---|
| Método largo | Líneas por método | Modificabilidad | Extraer método |
| Alta complejidad | Complejidad ciclomática o cognitiva | Modificabilidad, analizabilidad | Extraer método, reemplazar condicionales |
| Clase grande | WMC, LOC | Analizabilidad | Extraer clase |
| Baja cohesión | LCOM | Analizabilidad, modularidad | Separar responsabilidades |
| Alto acoplamiento | CBO | Modularidad | Mover método, introducir interfaz o fachada |
| Código duplicado | CPD | Reusabilidad | Extraer a un solo lugar |

> [!WARNING]
> **La herramienta detecta; el equipo interpreta.** Un CBO alto en un *controller* de Spring puede venir de las anotaciones
> (`@GetMapping`, `@PathVariable`, `@Operation`…), que la herramienta cuenta como dependencias. Eso es un **falso positivo parcial**: se documenta,
> no se refactoriza a ciegas.

### El pipeline de medición del caso guía

Todas las cifras del caso salen de un solo comando, [`herramientas/medicion/medir.sh`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-07/herramientas/medicion/medir.sh),
que usa herramientas con **versiones fijas** (declaradas en `herramientas/medicion/pom.xml`: PMD 7.7.0, Checkstyle 10.21.4, SpotBugs 4.9.3,
JaCoCo 0.8.13 y CK 0.7.0) y termina con `resumir.py`, que aplica los umbrales de `niveles.json`:

```mermaid
flowchart LR
    C["Claves de desarrollo"] --> P["Compilar y probar con JDK 21"]
    P --> PMD["PMD y CPD: complejidad, tamaño, duplicación"]
    PMD --> CS["Checkstyle: umbrales"]
    CS --> SB["SpotBugs: defectos probables"]
    SB --> CK["CK con JDK 25+: CBO, WMC, LCOM"]
    CK --> J["JaCoCo: cobertura"]
    J --> R["resumir.py + niveles.json"]
    R --> O[("resumen.csv, clases.csv, metodos.csv, smells.csv")]
    D["Oracle desechable en Docker, puerto 1522"] -. "--integracion" .-> P
```

Los reportes crudos (`pmd.xml`, `cpd.xml`…) llevan fecha; los CSV de `resumir.py` no, así que **dos mediciones del mismo código producen CSV
idénticos**. Eso es lo que hace la medición reproducible y comparable con la de la semana 14.

<!-- gen:enlaces -->
> [!TIP]
> **Explicación interactiva de la semana 7:** [ábrela en GitHub Pages](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-07/)
> o, si clonaste el repositorio, con doble clic en [`docs/interactivo/semana-07/index.html`](../../interactivo/semana-07/index.html).
<!-- /gen:enlaces -->

## 🛠️ Taller guiado: el caso guía

El *Equipo Faro* dedicó la semana 7 a la tarea **T-07 Medir el código e inventariar code smells**. Gabriel (métricas y herramientas) midió;
Iván (producto 25010) revisó los niveles, reprodujo la medición en su equipo con el mismo resultado y priorizó el inventario. Todo está en la
rama `semana-07`:

```bash
git diff semana-06 semana-07 --stat -- proyecto/
#  proyecto/05-codigo/niveles-medicion.md           (nuevo)
#  proyecto/05-codigo/reporte-medicion-antes.md     (nuevo)
#  proyecto/05-codigo/inventario-code-smells.md     (nuevo)
#  proyecto/05-codigo/medicion-antes/*.csv          (resumen, clases, metodos, smells, pruebas, checkstyle, spotbugs, jacoco, ck-*)
#  proyecto/05-codigo/medicion-antes/*.xml, *.log   (reportes crudos de PMD, CPD, Checkstyle, SpotBugs y Maven)
#  proyecto/02-gestion-29110/registro-seguimiento.csv  (+1 fila: T-07)
```

### Bloque A · Ejecutar la medición y leer el resumen

Lee primero los requisitos en el encabezado de `medir.sh` y en [`sistema-auditado/ORIGEN.md`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-07/sistema-auditado/ORIGEN.md):

| Requisito | Para qué | Cómo lo encuentra el script |
|---|---|---|
| **JDK 21** | Compilar y probar el sistema (Spring Boot 4, Java 21) | Variable `JAVA21` (carpeta del JDK) o, en macOS, `/usr/libexec/java_home -v 21`. **No** usa tu `JAVA_HOME` |
| **JDK 25 o superior** | Solo para la herramienta CK | Variable `JAVA_CK` (ruta del ejecutable `java`) o `/usr/libexec/java_home -v 25+` |
| Python 3 | `resumir.py` | `python3` |
| Internet la primera vez | Maven descarga las herramientas | — |
| Docker (opcional) | Oracle desechable en el puerto **1522** para las 20 pruebas de integración | Solo con `--integracion` |

- [ ] Clona el repositorio del curso (o actualízalo), cámbiate a la rama de la semana y genera las claves de desarrollo (no se versionan):

  ```bash
  git switch semana-07
  herramientas/medicion/preparar-claves.sh
  ```

- [ ] Ejecuta la medición **sin** integración (no necesita Docker). Tarda unos minutos la primera vez:

  ```bash
  herramientas/medicion/medir.sh /tmp/mi-medicion
  # == 1. Claves de desarrollo ... == 9. Resumen
  # Listo: /tmp/mi-medicion
  ```

  En Linux o Windows (Git Bash o WSL) no existe `java_home`: define las variables antes, por ejemplo
  `JAVA21=/ruta/jdk-21 JAVA_CK=/ruta/jdk-25/bin/java herramientas/medicion/medir.sh /tmp/mi-medicion`.
- [ ] Si tienes Docker, repite con `--integracion`: levanta un Oracle desechable en el puerto 1522 (sin tocar tu Oracle de desarrollo del 1521),
  corre las 124 pruebas y lo apaga al terminar.
- [ ] Abre tu `resumen.csv` y compáralo con el del Equipo Faro:

  ```bash
  diff <(git show semana-07:proyecto/05-codigo/medicion-antes/resumen.csv) /tmp/mi-medicion/resumen.csv
  ```

  Sin `--integracion`, las únicas diferencias deben ser las de pruebas y cobertura. Con `--integracion`, no debe haber diferencias.
- [ ] Lee el resumen del Equipo Faro (medido con `--integracion`) y ubica estas cifras:

  | Grupo | Métrica | Valor |
  |---|---|---:|
  | Tamaño | Clases Java (`src/main`) · líneas de código · líneas de pruebas | **74** · **2 198** · 2 154 |
  | Complejidad | Métodos medidos · CC promedio · CC máxima · métodos con CC > 10 | 163 · 1.3 · **7** · 0 |
  | Tamaño de método | Métodos con más de 20 líneas | 2 |
  | Acoplamiento | CBO máximo · clases con CBO > 20 | 26 · **6** |
  | Duplicación | Bloques · líneas duplicadas · densidad | 1 · 7 · **0.32 %** |
  | Pruebas | Unitarias + integración · fallidas | 104 + 20 = **124** · 0 |
  | Cobertura | Líneas / ramas | **85.8 % / 60.3 %** |
  | Inventario | Code smells con los umbrales de `niveles.json` | **11** |

- [ ] Verifica que la densidad de duplicación sale de su fórmula: 7 líneas duplicadas / 2 198 LOC = 0.318 % ≈ **0.32 %**.
- [ ] Mira el aporte de la integración en el §3 del [reporte](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-07/proyecto/05-codigo/reporte-medicion-antes.md):
  solo con unitarias la cobertura es 64.6 % de líneas y 48.7 % de ramas; las 20 pruebas de integración suman unos 21 puntos de líneas.

> [!IMPORTANT]
> **Punto de control A.** Ejecutaste `medir.sh` sin `--integracion`. ¿Qué filas de tu `resumen.csv` cambian frente a las del Equipo Faro y por qué
> las demás no pueden cambiar? (Cambian `pruebas_integracion` y la cobertura, porque solo corrieron las 104 unitarias. El tamaño, la complejidad, el CBO
> y la duplicación salen del **código**, no de las pruebas: el mismo código da las mismas cifras.)

### Bloque B · Los niveles y su origen

Abre [`niveles-medicion.md`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-07/proyecto/05-codigo/niveles-medicion.md)
(Gabriel, revisado por Iván, 26/04/2027: dos días **antes** del reporte del 28/04).

- [ ] Comprueba que el documento y la herramienta dicen lo mismo: la fuente de verdad es `niveles.json`, el archivo que lee `resumir.py`.

  ```bash
  git show semana-07:herramientas/medicion/niveles.json | grep -E '"(cbo|wmc|lcom|complejidad_ciclomatica)"'
  ```

- [ ] Clasifica cada umbral por su **origen**:

  | Origen | Métricas |
  |---|---|
  | Fuente publicada | Complejidad ciclomática ≤ 10 (McCabe, 1976; Watson y McCabe, 1996, NIST SP 500-235) · complejidad cognitiva ≤ 15 (Campbell, 2018) · duplicación ≤ 3 % (*Sonar way*) |
  | Configuración de una herramienta | CBO ≤ 20 (máximo por defecto de `ClassFanOutComplexity` en Checkstyle) · bloque duplicado desde 50 *tokens* (mínimo de CPD) |
  | Configuración del propio sistema | Cobertura de líneas 0.80 y de ramas 0.55 en el `pom.xml` del sistema auditado |
  | **Decisión del equipo auditor** | Líneas por método ≤ 20 · WMC ≤ 20 · LCOM ≤ 50 |

- [ ] Lee la nota bajo la tabla del §2: «Los umbrales que dicen *decisión del equipo auditor* no salen de una norma». Declararlo no debilita el
  informe: lo hace **auditable**.
- [ ] Fíjate en la cobertura de ramas: el Equipo Puente se exigió 55 % (su `pom.xml`); el Equipo Faro pone el nivel «bueno» en **70 %**, que es la
  meta de MC-08 en la matriz de calidad. 60.3 % queda en 🟡: aceptable para el equipo auditado, pero **no cumple** la meta de Rosa.
- [ ] Lee el §3: cada nivel verifica una fila de la matriz (MC-05 a MC-08). Sin esa relación, los niveles serían una lista de números sueltos.
- [ ] Lee `pmd-reglas.xml`: sus umbrales de reporte están en **1** a propósito, para obtener el inventario completo (cada método y cada clase).
  Quien decide qué es aceptable es `niveles.json`, no la herramienta.

> [!IMPORTANT]
> **Punto de control B.** Si el Equipo Faro hubiera puesto el umbral de CBO en 26 en lugar de 20, ¿cuántos smells de acoplamiento habría y qué
> tendría que escribir para justificarlo? (Ninguno, porque el máximo medido es 26. Tendría que declarar el 26 como decisión del equipo y, si lo
> decidió **después** de medir, el criterio se habría acomodado al resultado: por eso los niveles tienen fecha anterior al reporte.)

### Bloque C · El inventario y su priorización

Abre [`inventario-code-smells.md`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-07/proyecto/05-codigo/inventario-code-smells.md)
y su fuente, [`smells.csv`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-07/proyecto/05-codigo/medicion-antes/smells.csv).

- [ ] Cuenta los smells por tipo:

  ```bash
  git show semana-07:proyecto/05-codigo/medicion-antes/smells.csv | tail -n +2 | cut -d, -f2 | sort | uniq -c
  #   6 Alto acoplamiento
  #   1 Baja cohesión
  #   1 Clase grande
  #   1 Código duplicado
  #   2 Método largo
  ```

  Son **11**: ningún smell es de complejidad (la CC máxima es 7, por debajo de 10).
- [ ] Encuentra la clase que más se repite. `GlobalExceptionHandler` concentra **4 de los 11**: CS-02 (CBO 26), CS-07 (LCOM 136), CS-08 (WMC 26)
  y CS-09 (75 *tokens* duplicados con `RespuestaErrorJson`, líneas 231–237 y 25–31). Su LCOM de 136 es exactamente el número de pares de sus
  17 métodos (17 × 16 / 2): **ningún par** comparte atributos.
- [ ] Lee la regla de priorización: impacto (1–3) y esfuerzo (1–3); **prioridad = impacto × (4 − esfuerzo)**. Rehaz tú la cuenta:

  | ID | Impacto | Esfuerzo | Prioridad | Decisión |
  |---|:---:|:---:|:---:|---|
  | CS-09 Duplicado | 3 | 1 | 3 × 3 = **9** | RF-01 (semana 8) |
  | CS-07 + CS-08 + CS-02 `GlobalExceptionHandler` | 3 | 2 | 3 × 2 = **6** | RF-02 (semana 8): separar los errores del protocolo HTTP |
  | CS-11 `VentaServiceImpl.crear` | 2 | 1 | 2 × 3 = **6** | RF-03 (semana 8): extraer la creación del detalle |
  | CS-10 `AuthServiceImpl.registrar` | 1 | 1 | 1 × 3 = 3 | Deuda técnica registrada |
  | CS-01, CS-04, CS-06 *services* | 2 | 3 | 2 × 1 = 2 | Deuda técnica registrada |
  | CS-03, CS-05 *controllers* | 1 | 3 | 1 × 1 = 1 | Falso positivo parcial; se documenta |

- [ ] Fíjate en el **impacto** de `GlobalExceptionHandler`: no sale de la métrica sino del historial. El
  [reporte de métricas de proceso](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-07/proyecto/01-procesos/metricas-proceso/reporte-metricas-proceso.md)
  de la semana 2 mostró que **3 de las 5 correcciones** fueron del manejo de errores. Producto y proceso apuntan al mismo lugar.
- [ ] Lee el §3, «Lo que el inventario no incluye»: IN-01-D1 **no es un smell**, es un defecto de corrección funcional. Corregirlo cambia el
  comportamiento (requiere `@Version` o un bloqueo), así que no es una refactorización. Mira también cómo se cierran los defectos **menores**
  que la inspección IN-01 envió a este inventario:

  | Defecto de IN-01 | Qué pasó en el inventario |
  |---|---|
  | IN-01-D3 `crear` largo | Es el mismo problema que **CS-11**: se atiende con RF-03 |
  | IN-01-D4 dos búsquedas del producto por línea | Ninguna herramienta lo detecta y Hibernate lo resuelve con una consulta: deuda menor sin acción |
  | IN-01-D5 usuario en el log INFO | Trivial: se acepta si los logs están protegidos |
  | IN-01-D2 sin prueba de concurrencia | Es de fiabilidad, no de mantenibilidad: pasa al registro de deuda técnica de la semana 8 |

  Y los 26 números mágicos y los 22 avisos `EI_EXPOSE_REP` quedan como deuda menor. Una inspección y una medición se **cruzan**: IN-01-D3 y
  CS-11 son el mismo hallazgo visto por dos instrumentos.
- [ ] Revisa cuánto costó la semana:

  ```bash
  git show semana-07:proyecto/02-gestion-29110/registro-seguimiento.csv | tail -1
  # 7,2027-04-28,T-07 Medir el código e inventariar code smells,Terminada,100,25,29,+4 h: la herramienta CK exigió un JDK más reciente,...
  ```

  Acumulado de T-01 a T-07: **175 h planificadas y 186 reales (+11 h, +6.3 %)**. La causa de las +4 h es la misma que verás en «¿Te atascaste?».

> [!IMPORTANT]
> **Punto de control C.** CS-10 y CS-11 son el mismo smell (método largo, 24 líneas cada uno). ¿Por qué uno se refactoriza en la semana 8 y el otro
> queda como deuda? (Por el **impacto**: la venta es el proceso central y crecerá con la segunda tienda; el registro de usuarios casi no cambia.
> El mismo número no implica la misma prioridad.)

### Bloque D · Interpretar: lo que las métricas dicen y lo que no

Abre [`clases.csv`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-07/proyecto/05-codigo/medicion-antes/clases.csv) y ordena por CBO:

```bash
git show semana-07:proyecto/05-codigo/medicion-antes/clases.csv | sort -t, -k7 -n -r | head -7 | cut -d, -f1,6,7,10
# VentaServiceImpl,17,26,6          (clase, wmc, cbo, lcom)
# VentaController,6,26,0
# GlobalExceptionHandler,26,26,136
# ProductoController,6,25,0
# AuthServiceImpl,11,24,1
# ProductoServiceImpl,17,21,0
# CategoriaController,6,20,0
```

- [ ] Compara `VentaController` con `VentaServiceImpl`: los dos tienen CBO 26, pero el *controller* tiene WMC **6** (seis métodos de una sola
  línea de lógica). Abre sus `import`: de 29, 18 son anotaciones de Spring Web, Swagger, Lombok y Jakarta Validation (`@GetMapping`,
  `@Operation`, `@Valid`, `@Min`…). CK cuenta los tipos de las anotaciones como dependencias. Es el **falso positivo parcial** de CS-03 y CS-05.
- [ ] En cambio, en `GlobalExceptionHandler` y en los *services* las dependencias son **reales**: tipos de excepción, repositorios, otros servicios.
- [ ] Mira `CategoriaController`: CBO **20**, justo en el límite. Queda en 🟡 y no entra al inventario. Si mañana alguien le agrega una dependencia,
  entra. Los niveles no son una frontera moral: son una regla para decidir.
- [ ] Revisa la cobertura por clase de las clases con smells: `AuthServiceImpl` 56.2 %, `ProductoServiceImpl` 64.7 %, `VentaServiceImpl` 92.9 %,
  `GlobalExceptionHandler` 93.8 %. Antes de refactorizar `AuthServiceImpl` haría falta **más pruebas**; las otras dos tienen red de seguridad.
- [ ] Vuelve al reto de arranque: `ProductoServiceImpl.descontarStock` tiene CC 3, 8 líneas y está cubierto. Ninguna herramienta ve IN-01-D1.
  Escribe en una línea qué instrumento sí lo vio (la **inspección** IN-01 de la semana 2).

> [!IMPORTANT]
> **Punto de control D.** Redacta en dos líneas la «lectura» del reporte para Rosa, sin jerga: ¿el código del Sistema de Ventas es fácil de mantener?
> (Ejemplo: «Los métodos son simples y están bien probados, pero seis clases dependen de demasiadas otras y el manejo de errores concentra los
> problemas. Lo más grave, la venta simultánea de la última unidad, no lo detecta ninguna métrica: lo encontró la inspección.»)

## 🚀 Ahora tu proyecto

Repite el taller con **tu proyecto**.

**🔎 Ruta de auditoría.** Mides el código del equipo que auditas; **no lo corriges**: recomiendas.

- [ ] **1.** Con la [plantilla de niveles de medición](../../plantillas/niveles-medicion.md), fija los umbrales **antes** de medir, con su origen.
  Si tu auditado usa Java, puedes reutilizar `herramientas/medicion/` (copia `medir.sh`, `resumir.py`, `niveles.json`, `pom.xml` y las reglas, y
  ajusta la ruta `APP`).
- [ ] **2.** Mide y guarda los datos crudos **y** el resumen en `proyecto/05-codigo/medicion-antes/`. Escribe el comando exacto en el reporte y pide a
  otro integrante que lo **reproduzca** en su máquina.
- [ ] **3.** Escribe `reporte-medicion-antes.md`: resultado frente a las filas de producto de tu matriz de calidad, tamaño, otros hallazgos y una
  **lectura** que diga qué no ven las métricas.
- [ ] **4.** Con la [plantilla de inventario de code smells](../../plantillas/inventario-code-smells.md) y su [CSV vacío](../../plantillas/csv/inventario-code-smells.csv),
  inventaría, asocia cada smell a una subcaracterística y prioriza. Marca los falsos positivos con su razón.

**🛠️ Ruta de desarrollo.** Mides **tu propio código**; las prioridades más altas serán tus refactorizaciones de la semana 8.

- [ ] **1.** Fija tus niveles con la [plantilla de niveles de medición](../../plantillas/niveles-medicion.md). Puedes partir de los del caso guía,
  pero decide y declara los tuyos.
- [ ] **2.** Mide con las herramientas de tu lenguaje y deja el comando en un script versionado. Si tu proyecto es Java, adapta
  `herramientas/medicion/`. Si no lo es, estas son **sugerencias** de herramientas equivalentes (elige y verifica la que funcione con tu versión):

  | Métrica | JavaScript / TypeScript (sugerencia) | Python (sugerencia) | Varios lenguajes (sugerencia) |
  |---|---|---|---|
  | Complejidad ciclomática | Regla `complexity` de ESLint | `radon cc` | `lizard` |
  | Líneas por función | Reglas `max-lines-per-function` y `max-statements` de ESLint | `radon raw`, `pylint` | `lizard` |
  | Acoplamiento entre módulos | `dependency-cruiser`, `madge` | `pydeps` | SonarQube Community |
  | Duplicación | `jscpd` | `jscpd`, `pylint` (`duplicate-code`) | `jscpd`, CPD de PMD |
  | Cobertura | Vitest o Jest con `--coverage`, `c8` | `coverage.py`, `pytest-cov` | — |

- [ ] **3.** Escribe el reporte y el [inventario](../../plantillas/inventario-code-smells.md) igual que en la ruta de auditoría.
- [ ] **4.** Agrega la medición a tu CI (aunque sea solo como reporte, sin romper el *build*) para que la semana 14 sea un solo comando.

**Evidencia que debe quedar en el repositorio de tu equipo:**

| Archivo | Contenido mínimo | Ruta |
|---|---|:---:|
| `proyecto/05-codigo/niveles-medicion.md` | Escala de niveles, umbrales por métrica con unidad y **origen**, relación con la matriz de calidad; fecha anterior a la medición | Ambas |
| `proyecto/05-codigo/medicion-antes/` | Datos crudos de cada herramienta y un resumen en CSV (tamaño, complejidad, acoplamiento, duplicación, cobertura, pruebas) | Ambas |
| `proyecto/05-codigo/reporte-medicion-antes.md` | Comando exacto, resultado por fila de la matriz, lectura e interpretación; quién lo reprodujo | Ambas |
| `proyecto/05-codigo/inventario-code-smells.md` (y `.csv`) | Smells con métrica, valor, umbral y subcaracterística; priorización impacto × esfuerzo; decisiones | Ambas |
| Script de medición versionado | `medir.sh` adaptado o script equivalente de tu lenguaje | Desarrollo (y auditoría si adaptaste el script) |
| `proyecto/02-gestion-29110/registro-seguimiento.csv` | Fila de la semana 7 con horas plan y reales | Ambas |

## 🤝 Dinámica de equipo: «Abogado del código» (25 min)

**Objetivo:** que cada smell del inventario sobreviva a una defensa antes de convertirse en una refactorización o en un hallazgo.

| Rol | Quién | Qué hace |
|---|---|---|
| Medidor(a) | 1 integrante | Presenta cada smell con su métrica, valor y umbral, y muestra la línea del CSV |
| Abogado(a) del código | 1 integrante | Defiende el código: «es un falso positivo», «el umbral está mal», «no vale la pena tocarlo» |
| Juez(a) de impacto | 1 integrante | Asigna impacto (1–3) pensando en qué cambiará el sistema en los próximos meses |
| Juez(a) de esfuerzo | 1 integrante | Asigna esfuerzo (1–3) mirando cuántas pruebas cubren esa clase |
| Secretario(a) | 1 integrante | Anota prioridad y decisión, y los falsos positivos con su razón |

1. **(15 min)** Para cada smell, el medidor lo presenta (30 s), el abogado lo defiende (30 s) y los jueces puntúan. Un smell se declara falso positivo
   solo si el abogado lo demuestra **con el código** (por ejemplo, los `import` de anotaciones).
2. **(5 min)** Ordenen por prioridad y elijan **tres** para refactorizar en la semana 8.
3. **(5 min)** Comparen con el Equipo Faro: ¿tienen algún smell que el abogado ganó? ¿Alguno que ninguna métrica vio y que conocen por una inspección?

## 🆘 ¿Te atascaste?

<details>
<summary><b><code>medir.sh</code> se detiene con «Define JAVA21 con la carpeta de un JDK 21.»</b></summary>

El script **no** usa tu `JAVA_HOME` (suele apuntar a otra versión). En macOS lo busca con `/usr/libexec/java_home -v 21`; revisa qué JDK tienes con
`/usr/libexec/java_home -V`. En Linux o Windows (Git Bash, WSL) ese comando no existe: define la variable con la **carpeta** del JDK, por ejemplo
`JAVA21=/usr/lib/jvm/java-21-openjdk herramientas/medicion/medir.sh /tmp/mi-medicion`. Un JDK 17 o un JDK 25 no sirven para compilar: el sistema
está fijado en Java 21.
</details>

<details>
<summary><b>Aparece «AVISO: no hay un JDK 25+ para CK; se omiten ck-clases.csv y ck-metodos.csv»</b></summary>

CK (la herramienta de CBO, WMC y LCOM) necesita un **JDK 25 o superior**; fue la causa de las +4 h de T-07 en el caso guía. Instala uno y define
`JAVA_CK` con la ruta del **ejecutable** (no de la carpeta): `JAVA_CK=/ruta/jdk-25/bin/java`. Cuidado: sin CK, el resumen dice
`clases_cbo_mayor_20,0` y no aparece ningún smell de acoplamiento, cohesión, tamaño de clase ni método largo. **No es que no existan: no se
midieron.** Si ves el archivo `ck-omitido.txt` en tu carpeta de salida, no uses esas cifras.
</details>

<details>
<summary><b>Con <code>--integracion</code> falla Docker o el puerto 1522</b></summary>

`--integracion` levanta un Oracle desechable con `herramientas/medicion/oracle-medicion.yml` en el puerto **1522** y espera a que esté sano
(`docker compose ... up -d --wait`). Revisa que Docker esté encendido (`docker info`) y que nada use el 1522 (`lsof -i :1522` en macOS o Linux). Si una
ejecución anterior quedó a medias, apágalo con `docker compose -f herramientas/medicion/oracle-medicion.yml down`. La primera vez la imagen
de Oracle tarda en descargarse. Si no puedes usar Docker, mide sin `--integracion` y declara en el reporte que la cobertura es **solo de
unitarias** (64.6 % / 48.7 % en el caso guía, no 85.8 % / 60.3 %).
</details>

<details>
<summary><b>Las pruebas fallan y el script muestra las últimas 40 líneas de <code>pruebas.log</code></b></summary>

Si no se generaron las claves de desarrollo, ejecuta `herramientas/medicion/preparar-claves.sh` (el paso 1 de `medir.sh` lo hace, pero necesita
`openssl`). Con `--integracion`, un fallo en las pruebas `*IT` suele ser el Oracle que todavía no aceptaba conexiones o un puerto ocupado (mira el
bloque anterior). El log completo queda en `<carpeta-de-salida>/pruebas.log`: busca `FAIL` o `ERROR` y el nombre de la prueba.
</details>

<details>
<summary><b><code>sort</code> o <code>cut</code> dan columnas raras en <code>metodos.csv</code></b></summary>

Los nombres de métodos con varios parámetros van entre comillas y llevan comas: `"crear(VentaRequest, String)"`. `cut -d,` las corta. Para
`metodos.csv` usa las últimas columnas, que no tienen comas: `awk -F, 'NR>1 {print $(NF-1), $1}' metodos.csv | sort -n -r | head` lista la
complejidad ciclomática y la clase. O ábrelo en una hoja de cálculo.
</details>

<details>
<summary><b>Mi proyecto no es Java (ruta de desarrollo)</b></summary>

Usa las herramientas sugeridas en «Ahora tu proyecto» y fija los niveles con la plantilla. Lo importante no es la herramienta sino que el comando
quede escrito, que otro integrante lo reproduzca y que los umbrales se fijen **antes** de medir. Declara en el reporte qué métricas no pudiste
obtener (por ejemplo, LCOM rara vez existe fuera de la orientación a objetos).
</details>

## 🏅 Retos por niveles

### 🥉 Básico · Calcula la complejidad a mano

Este es `VentaServiceImpl.validarRango` del sistema auditado. Calcula su complejidad ciclomática **como PMD** y compárala con `metodos.csv`.

```java
private static void validarRango(LocalDate desde, LocalDate hasta) {
    if (desde != null && hasta != null && desde.isAfter(hasta)) {
        throw new SolicitudInvalidaException("La fecha 'desde' (" + desde
                + ") no puede ser posterior a la fecha 'hasta' (" + hasta + ")");
    }
}
```

<details>
<summary>Pista</summary>

1 por el método, +1 por el `if`, +1 por cada `&&` (hay dos) y +1 por el `throw` = **5**, el valor de `metodos.csv`. Su complejidad cognitiva es 2:
una persona lo lee como un solo `if` con una condición compuesta.
</details>

### 🥈 Intermedio · Prioriza un smell nuevo

Imagina que la medición encuentra un método de 30 líneas en `JwtKeyConfig` (cobertura de la clase: 100 %; la configuración de claves casi no cambia).
Asígnale impacto y esfuerzo, calcula la prioridad con la fórmula del Equipo Faro y di dónde quedaría en la tabla.

<details>
<summary>Pista</summary>

Impacto bajo (1: casi no cambia) y esfuerzo bajo (1: tiene pruebas) dan 1 × 3 = 3, igual que CS-10: **deuda técnica registrada**. Si alguien
argumenta que la seguridad de las claves es crítica, puede subir el impacto, pero debe escribir la razón.
</details>

### 🥇 Avanzado · Rebaja el CBO de un controller sin tocar el código

Propón cómo medir el acoplamiento **real** de `VentaController` (sin contar anotaciones), y calcula cuánto bajaría su CBO de 26. ¿Seguiría en el
inventario?

<details>
<summary>Pista</summary>

Cuenta sus `import` y separa los de anotaciones y validación (Swagger, Spring Web, Lombok, Jakarta) de los tipos que usa de verdad (DTO, servicio,
`ResponseEntity`, `HttpStatus`, `Authentication`, `LocalDate`, `List`). Con menos de 21 dependencias reales sale del inventario. Escríbelo como
**interpretación documentada**, no como un cambio del umbral: el número que reporta CK no se corrige a mano.
</details>

## ✅ Autoevaluación

<details>
<summary><b>1. ¿Qué cuenta la complejidad ciclomática y qué la diferencia de la cognitiva?</b></summary>

La ciclomática cuenta los caminos independientes de un método (decisiones + 1): dice cuántas pruebas hacen falta para recorrerlos. La cognitiva mide
cuánto cuesta **entenderlo**, y penaliza el anidamiento. Un `switch` plano de diez casos tiene CC alta y complejidad cognitiva baja.
</details>

<details>
<summary><b>2. ¿Por qué los niveles de medición se escriben antes de medir y con su origen?</b></summary>

Para que el resultado no influya en el criterio, y para que otro auditor pueda ver y discutir los umbrales. La ISO/IEC 25010 dice qué medir, no cuánto
es suficiente; los umbrales sin fuente se declaran como decisión del equipo.
</details>

<details>
<summary><b>3. ¿Cuántos code smells encontró el Equipo Faro, de qué tipos, y qué clase concentra más?</b></summary>

**11**: 6 de alto acoplamiento (CBO > 20), 1 de baja cohesión, 1 de clase grande, 1 de código duplicado y 2 métodos largos. `GlobalExceptionHandler`
concentra 4 (CBO 26, LCOM 136, WMC 26 y el bloque duplicado con `RespuestaErrorJson`). Ninguno es de complejidad: la CC máxima es 7.
</details>

<details>
<summary><b>4. ¿Por qué los CBO de <code>VentaController</code> y <code>ProductoController</code> son un falso positivo parcial?</b></summary>

Porque CK cuenta como dependencias las anotaciones y tipos de Spring, Swagger, Lombok y Jakarta Validation que usa un *controller*; su lógica es mínima
(WMC 6). Se documenta y se le da prioridad 1, en lugar de refactorizarlo a ciegas.
</details>

<details>
<summary><b>5. La cobertura es 85.8 % de líneas y ninguna métrica pasa de su umbral en <code>descontarStock</code>. ¿Por qué IN-01-D1 sigue abierto?</b></summary>

Porque las métricas de código indican mantenibilidad, no corrección. Ninguna prueba ejecuta dos ventas simultáneas, y la cobertura solo dice qué
líneas se ejecutaron. IN-01-D1 lo encontró la inspección: medir no reemplaza inspeccionar.
</details>

## 🏠 Actividad autónoma (1 h)

**Desarrollo del proyecto del semestre: la medición «antes» del código.**

Entrega en el repositorio de tu equipo:

- [ ] `proyecto/05-codigo/niveles-medicion.md` con al menos **cinco** métricas, su unidad, sus umbrales y su origen, con fecha anterior a la medición.
- [ ] `proyecto/05-codigo/medicion-antes/` con los datos crudos y el resumen, y `reporte-medicion-antes.md` con el comando exacto y el nombre de
  quien lo **reprodujo**.
- [ ] `proyecto/05-codigo/inventario-code-smells.md` (y su CSV) con la priorización impacto × esfuerzo y las **tres** refactorizaciones elegidas para
  la semana 8.
- [ ] Una línea en el reporte que diga qué **no** ven tus métricas (un defecto conocido, una parte del sistema que no mediste).
- [ ] La fila de la semana 7 en `registro-seguimiento.csv`.

## 🏁 Cierre

**Ya sé hacer…**

- [ ] Explicar qué cuentan LOC, complejidad ciclomática y cognitiva, CBO, WMC, LCOM, duplicación y cobertura, y qué no dicen.
- [ ] Relacionar cada métrica con una subcaracterística de mantenibilidad de la ISO/IEC 25010:2023.
- [ ] Fijar niveles de medición antes de medir y declarar el origen de cada umbral.
- [ ] Ejecutar una medición reproducible y leer su resumen.
- [ ] Inventariar code smells, priorizarlos por impacto y esfuerzo y distinguir un falso positivo de un problema real.

**Guarda tu avance:**

```bash
git switch -c semana-07-medicion
git add proyecto/05-codigo proyecto/02-gestion-29110/registro-seguimiento.csv
git commit -m "Agrega niveles de medición, medición antes e inventario de code smells"
git push -u origin semana-07-medicion   # luego abre el pull request en GitHub
```

**[La próxima semana](semana-08-iso25010-valoracion-refactorizacion.md):** refactorizarás los smells de mayor prioridad (en el caso guía, RF-01 a RF-03: el bloque duplicado, `GlobalExceptionHandler`
y `VentaServiceImpl.crear`) con las pruebas en verde antes y después, y medirás de nuevo cada clase tocada. Llega con tu inventario priorizado y
con `medir.sh` (o tu script) funcionando.
