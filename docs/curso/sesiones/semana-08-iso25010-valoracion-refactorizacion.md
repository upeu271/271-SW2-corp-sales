# Semana 8 · ISO/IEC 25010: criterios de valoración y refactorización

<!-- gen:encabezado -->
| Unidad | Semana | Fechas | Rama de inicio | Rama de llegada | Tiempo total |
|---|:---:|---|---|---|---|
| 2. Calidad del software con ISO/IEC 25010 | 8 de 16 | 03/05–09/05/2027 | [`semana-07`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-07) | [`semana-08`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-08) | 4 h académicas (2 h teoría + 2 h práctica) + 1 h autónoma |
<!-- /gen:encabezado -->

<!-- gen:meditacion -->
## 🙏 Meditación (3–5 min) · Renovar por dentro y comprobarlo

**Dimensión del carácter:** Ejecución

**Lectura:** Romanos 12:2

**Idea central del pasaje:** Pablo invita a no amoldarse a la forma de pensar de este tiempo, sino a dejarse transformar por la renovación de la mente. Esa renovación tiene un fruto práctico: poder comprobar qué es lo bueno, lo agradable y lo perfecto que Dios quiere.

Hay una frase que sostiene mucho código malo: «funciona, no lo toques». Es amoldarse. Esta semana el Equipo Faro hizo lo contrario con el Sistema de Ventas: cambió la forma por dentro (separó clases, extrajo métodos) sin cambiar lo que el sistema hace por fuera, y antes de dar el paso siguiente lo **comprobó** con 124 pruebas en verde. Fíjate en el orden del pasaje: primero la renovación y después la capacidad de comprobar. Un cambio que no se puede verificar es solo una opinión. Y la renovación no es un golpe de una vez: el equipo hizo un commit por refactorización, midió y descubrió que había dejado un duplicado nuevo, y lo corrigió. Ejecutar bien es eso: pasos pequeños, honestos, comprobados. En tu aprendizaje autónomo pasa igual: no basta con «ya lo entiendo»; renueva tu forma de trabajar y ponla a prueba con evidencia.

**Para dialogar:** ¿Qué parte de tu forma de trabajar sigue en «funciona, no lo toques», y qué prueba te daría confianza para cambiarla?

**Aplicación práctica:** Esta semana haz una sola refactorización en tu código, con las pruebas en verde antes y después, en un commit propio que diga qué cambiaste y cómo lo comprobaste.

<sub>Esta meditación forma parte de las [16 meditaciones del curso](../../meditaciones.md).</sub>
<!-- /gen:meditacion -->

## 🎯 Meta de hoy

La [semana pasada](semana-07-iso25010-metricas-code-smells.md) tu equipo **midió** el código y armó un inventario priorizado de *code smells*. Hoy haces dos cosas con esas cifras:

1. **Valorarlas.** Un CBO de 27 o una cobertura de ramas de 60.3 % no se pueden sumar entre sí. Los **criterios de valoración** convierten cada
   métrica en una **puntuación de 0 a 10** comparable, con una escala de interpretación y una **regla de veto**. Con ellos, la semana 9 podrá
   agregar las puntuaciones por subcaracterística y característica de la ISO/IEC 25010:2023.
2. **Mejorar el código sin romperlo.** **Refactorizas** los *smells* de mayor prioridad: cambias la estructura **sin cambiar el comportamiento**,
   con las pruebas en verde antes y después, un commit por refactorización, y vuelves a medir para demostrar el efecto.

Al terminar, tu equipo tendrá en su repositorio: los **criterios de valoración**, las **fichas de refactorización**, la **comparación antes/después**
y el **registro de deuda técnica** (lo que decidiste no corregir todavía, con su costo). Todo eso alimenta el producto de la Unidad 2: el avance
del proyecto integrador con la **evaluación de calidad según la ISO/IEC 25010**.

## 🔥 Reto de arranque

Lee este caso **hipotético** (lo armamos para la clase; las dos trampas son reales y frecuentes).

> Un equipo recibe la orden de «limpiar el código antes de la auditoría». En un solo commit de 1 400 líneas cambia nombres, separa tres clases
> y, de paso, «arregla» un cálculo de descuento que le parecía raro. El analizador estático ahora muestra 40 % menos avisos y el jefe celebra.
> Dos semanas después, los clientes con tarjeta de fidelidad pagan de más: el cálculo «raro» era una regla de negocio. Nadie sabe qué línea
> del commit gigante lo causó, y deshacerlo borraría también lo bueno.

En grupos de tres, durante **7 minutos**:

1. ¿Ese commit era una **refactorización**? ¿Qué parte sí y qué parte no?
2. ¿Qué **evidencia** debieron tener antes de tocar el código y después de cada cambio?
3. «40 % menos avisos» ¿prueba que el código mejoró? ¿Qué otra cifra mirarían?

> [!NOTE]
> Refactorizar es cambiar la **estructura** sin cambiar el **comportamiento**. Cambiar un cálculo es corregir (o romper) una regla de negocio: eso
> es otra cosa y necesita su propio análisis. Y sin pruebas en verde antes y después, «no cambió nada» es una opinión. Hoy verás cómo el
> Equipo Faro refactorizó tres *smells* del Sistema de Ventas en **commits separados**, con **124 pruebas** como red, y cómo la medición «después»
> le mostró un problema que **él mismo** había introducido.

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

### De la medición a la valoración

La ISO/IEC 25010:2023 dice **qué** características y subcaracterísticas mirar (por ejemplo, Mantenibilidad: modularidad, reusabilidad,
analizabilidad, modificabilidad y capacidad de prueba), pero no **cuánto** es suficiente ni cómo juntar números distintos. Eso lo decide el
equipo evaluador y lo **declara antes de valorar**, igual que los umbrales de la semana 7.

| Paso | Pregunta | Ejemplo del caso guía |
|---|---|---|
| Medir | ¿Cuánto vale la métrica? | Cobertura de ramas = 60.3 % (JaCoCo) |
| Nivel | ¿Es bueno, aceptable o inaceptable? | Bueno ≥ 70 %, aceptable ≥ 55 % (`niveles.json`) → 🟡 aceptable |
| **Valorar** | ¿Qué puntuación de 0 a 10 le corresponde? | 6 + 4 × (60.3 − 55)/(70 − 55) = **7.4** |
| Agregar | ¿Cuánto vale la subcaracterística y la característica? | Promedios y pesos (semana 9) |
| Decidir | ¿Qué le decimos a Rosa? | Escala de interpretación y regla de veto |

### Las cuatro funciones de valoración

B es el umbral **bueno** y A el **aceptable** (los de `niveles.json`). Todas devuelven un número entre 0 y 10.

| Tipo de métrica | Puntuación | Para qué métricas |
|---|---|---|
| **Proporción** de elementos que cumplen | `10 × cumplen / medidos` | Clases con CBO ≤ 20, métodos con ≤ 20 líneas |
| **Menos es mejor** | 10 si v ≤ B · `10 − 4 × (v − B)/(A − B)` si B < v ≤ A · `6 × A / v` si v > A | Densidad de duplicación |
| **Más es mejor** | 10 si v ≥ B · `6 + 4 × (v − A)/(B − A)` si A ≤ v < B · `6 × v / A` si v < A | Cobertura de líneas y de ramas |
| **Cero o nada** | 10 si el conteo es 0 · 0 si es 1 o más | Pruebas que fallan, secretos, defectos mayores |

Fíjate en el diseño: en el tramo entre B y A la puntuación baja de 10 a 6 de forma lineal; por debajo de lo aceptable cae **debajo de 6**.
Así, el umbral aceptable coincide con el borde inferior de «Mínimamente aceptable» en la escala:

| Puntuación | Nivel | Lectura |
|:---:|---|---|
| 9.0 – 10 | Excelente | Cumple la meta con margen |
| 7.0 – 8.9 | Satisfactorio | Cumple o casi; vigilar |
| 5.0 – 6.9 | Mínimamente aceptable | Requiere un plan de mejora |
| 0 – 4.9 | Inaceptable | Debe corregirse antes de crecer a la segunda tienda |

> [!WARNING]
> **Regla de veto.** Un promedio puede esconder un defecto grave. Si una métrica de tipo «cero o nada» falla en **corrección funcional** o en
> **confidencialidad**, la característica no puede quedar por encima de «Mínimamente aceptable», aunque el promedio dé más. Nueve métricas
> excelentes no compensan vender dos veces la última unidad (IN-01-D1).

### Refactorizar: cambiar la forma, no lo que hace

**Refactorizar** es mejorar la estructura interna del código **sin cambiar su comportamiento observable**. Se hace en pasos pequeños y cada paso
se comprueba. Las reglas que siguió el Equipo Faro (y que seguirás tú):

| Regla | Por qué |
|---|---|
| Pruebas en verde **antes** de empezar | Si ya fallan, no sabrás si la falla es tuya |
| Un **commit por refactorización** | Si algo se rompe, se revierte solo ese paso; el historial cuenta qué se hizo |
| Pruebas en verde **después** de cada commit | Es la evidencia de que el comportamiento no cambió |
| **Medir** después con el mismo comando | Demuestra el efecto y detecta *smells* nuevos |
| No mezclar con correcciones de defectos | Corregir **cambia** el comportamiento: es otra decisión, con otra evidencia |

```mermaid
flowchart LR
    V["Pruebas en verde: 124"] --> R["Refactorizar: un commit"]
    R --> P["Pruebas otra vez"]
    P -->|"fallan"| X["Revertir el commit"]
    X --> R
    P -->|"verdes"| M["Medir con medir.sh"]
    M -->|"smell nuevo"| C["Corregir: otro commit"]
    C --> P
    M -->|"sin smells nuevos"| D["Comparar antes y después y registrar la deuda"]
```

### Técnicas de refactorización

Los nombres vienen del catálogo clásico de refactorizaciones de Martin Fowler (*Refactoring*); se usan en inglés porque así aparecen en los IDE.

| Técnica | Smell que ataca | Qué haces | En el caso guía |
|---|---|---|---|
| *Extract Method* | Método largo | Sacas un trozo con sentido propio a un método con nombre | RF-03: `crearDetalle` sale de `VentaServiceImpl.crear` |
| *Extract Class* | Clase grande, baja cohesión, código duplicado entre clases | Mueves un grupo de responsabilidades a una clase nueva | RF-01: `CuerpoError`; RF-02: `ErroresHttpHandler` |
| *Move Method* | Un método vive en la clase equivocada o está repetido en dos | Lo llevas a la clase que tiene sus datos o que todos usan | Corrección de RF-02: `construir()` pasa a `CuerpoError.respuesta()` |
| *Replace Magic Number with Symbolic Constant* | Números sin nombre | Creas una constante con nombre (o lo pasas a configuración) | DT-06: 26 números mágicos, como `3600` en `CorsConfig` |
| *Introduce Parameter Object* | Los mismos parámetros viajan juntos | Los agrupas en un objeto | `buscar`, `reporte` y `topProductos` reciben `(desde, hasta)` (lectura del curso, no está en el inventario) |

### Refactorizar no es corregir

| | Refactorización | Corrección de un defecto |
|---|---|---|
| Comportamiento observable | **No cambia** | **Cambia** (a propósito) |
| Pruebas existentes | Pasan igual, sin tocarlas | Se agrega una prueba que fallaba y ahora pasa |
| Ejemplo del caso | RF-01 a RF-03 | IN-01-D1: dos cajas venden la última unidad; corregirlo exige un bloqueo o `@Version` |
| Dónde se registra | Ficha de refactorización | Hallazgo y plan de acción (Unidad 3) |

### Deuda técnica: lo que no se corrige también se gestiona

La **deuda técnica** es el costo futuro de una decisión cómoda de hoy (la metáfora la propuso Ward Cunningham). Tiene dos partes:

- **Principal:** las horas que cuesta corregirla.
- **Interés:** cuánto encarece **cada cambio** mientras no se paga. Una clase que casi no cambia cobra poco interés; la clase central de las ventas cobra mucho.

No toda la deuda se paga: se **prioriza** por interés y se registra con su estado (pagada, abierta o aceptada) para que sea una **decisión visible**
y no un olvido. En la ISO/IEC 25010 la deuda de código afecta sobre todo a la Mantenibilidad, pero también puede tocar Fiabilidad o Seguridad
(por ejemplo, la falta de pruebas de concurrencia).

<!-- gen:enlaces -->
> [!TIP]
> **Explicación interactiva de la semana 8:** [ábrela en GitHub Pages](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-08/)
> o, si clonaste el repositorio, con doble clic en [`docs/interactivo/semana-08/index.html`](../../interactivo/semana-08/index.html).
<!-- /gen:enlaces -->

## 🛠️ Taller guiado: el caso guía

Con el inventario de la semana 7 (11 *smells*, tres de ellos priorizados para refactorizar), el *Equipo Faro* dedicó la semana 8 a la tarea
**T-08 Criterios de valoración y refactorización**. Iván diseñó los criterios y ejecutó las refactorizaciones; Gabriel las valoró (por la
observación OU1-04 de independencia: quien refactoriza no se califica a sí mismo). Primero mira qué cambió:

```bash
git diff semana-07 semana-08 --stat -- proyecto/
#  proyecto/05-codigo/criterios-valoracion.md          (nuevo)
#  proyecto/05-codigo/refactorizaciones.md             (nuevo: RF-01 a RF-03)
#  proyecto/05-codigo/comparacion-antes-despues.md     (nuevo)
#  proyecto/05-codigo/deuda-tecnica.md y .csv          (nuevos)
#  proyecto/05-codigo/medicion-despues/                (nueva medición completa)
#  proyecto/05-codigo/medicion-despues-intento-1/      (la medición que encontró el smell nuevo)
#  proyecto/02-gestion-29110/registro-seguimiento.csv  (+1 fila: T-08)
```

### Bloque A · Criterios de valoración: de la cifra a la puntuación

Abre [`criterios-valoracion.md`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-08/proyecto/05-codigo/criterios-valoracion.md) (versión 1.0, 05/05/2027).

- [ ] Ubica la **base** del documento: los niveles de medición (semana 7) y el modelo de calidad (semana 6). Los criterios no inventan umbrales:
  usan los B y A de `niveles.json`.
- [ ] Recalcula a mano los cuatro ejemplos de la sección 1 con las fórmulas de la teoría:

  | Función | Dato del caso | Cálculo | Puntuación |
  |---|---|---|:---:|
  | Proporción | 44 de las 50 clases con CBO en `medicion-antes/clases.csv` tienen CBO ≤ 20 | 10 × 44 / 50 | **8.8** |
  | Menos es mejor | Duplicación 0.32 % con B = 3 | v ≤ B | **10** |
  | Más es mejor | Ramas 60.3 % con B = 70, A = 55 | 6 + 4 × 5.3 / 15 | **7.4** |
  | Cero o nada | 1 defecto mayor abierto (IN-01-D1) | conteo ≥ 1 | **0** |

- [ ] Comprueba la proporción con los datos crudos (de las 74 clases de `clases.csv`, CK mide 50; las demás no tienen CBO):

  ```bash
  git show semana-08:proyecto/05-codigo/medicion-antes/clases.csv | python3 -c "
  import csv, sys
  f = [r for r in csv.DictReader(sys.stdin) if r['cbo']]
  ok = sum(int(r['cbo']) <= 20 for r in f)
  print(ok, 'de', len(f), '->', round(10 * ok / len(f), 1))"
  # 44 de 50 -> 8.8
  ```

  Cambia `medicion-antes` por `medicion-despues` y repite: obtendrás **47 de 52 → 9.0**. La misma función, aplicada antes y después, muestra la mejora.
- [ ] Lee la sección 3, **Agregación**: subcaracterística = promedio de sus métricas; característica = promedio de sus subcaracterísticas; calidad
  global = suma ponderada de las **4 características evaluadas** con los pesos de la priorización por pares de la semana 6, normalizados:
  20.8 + 19.4 + 18.1 + 13.9 = 72.2 → **28.8 %** Adecuación funcional, **26.9 %** Seguridad, **25.1 %** Fiabilidad y **19.3 %** Mantenibilidad.
- [ ] Lee la **regla de veto** y aplícala a MC-10: con IN-01-D1 abierto, Adecuación funcional no podrá pasar de «Mínimamente aceptable» en la semana 9,
  dé lo que dé el promedio.

> [!IMPORTANT]
> **Punto de control A.** Valora la cobertura de **líneas** de la medición «después» (85.7 %, B = 80, A = 70) y la densidad de duplicación del
> **intento 1** (0.36 %, B = 3, A = 5). ¿En qué nivel de la escala queda cada una? (Las dos dan **10**: Excelente. Ojo: la duplicación del intento 1
> puntúa 10 aunque había un *smell* nuevo. La valoración del sistema y el inventario de *smells* miran cosas distintas; necesitas los dos.)

### Bloque B · Las tres refactorizaciones, commit por commit

Abre [`refactorizaciones.md`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-08/proyecto/05-codigo/refactorizaciones.md).
La regla está en la cabecera: **las 124 pruebas (104 unitarias + 20 de integración) deben pasar antes y después; un commit por refactorización**.

- [ ] Lista los commits que tocaron el sistema auditado (en orden, el más reciente arriba):

  ```bash
  git log --oneline semana-07..semana-08 -- sistema-auditado/
  # 3a7af8c Devuelve el javadoc de validarRango a su método y aclara las semanas de LP2 en ErroresHttpHandler
  # 179a85e Corrige el cierre de clase de los dos handlers de errores
  # b14c5d2 RF-02: lleva la respuesta de error a CuerpoError.respuesta
  # b242875 RF-03: extrae crearDetalle de VentaServiceImpl.crear
  # b407185 RF-02: separa los errores del protocolo HTTP en ErroresHttpHandler
  # bdc1753 RF-01: extrae CuerpoError para el formato único de los errores de la API
  ```

  Cada mensaje dice **qué** refactorización es. `179a85e` solo arregla el formato del cierre de las dos clases (`}}` → `}` en dos líneas) y `3a7af8c` solo toca comentarios: RF-03 había dejado el javadoc de `validarRango` encima de `crearDetalle`. Hasta un cambio de comentarios va en su propio commit y con las pruebas en verde.
- [ ] **RF-01 · Extract Class** (CS-09, código duplicado de 75 tokens). Mira el diff:

  ```bash
  git show bdc1753 --stat
  git show bdc1753 -- '*RespuestaErrorJson.java'
  ```

  Antes, `GlobalExceptionHandler` y `RespuestaErrorJson` armaban **cada uno** el mapa `{timestamp, status, error, message, path}`. Ahora los dos
  llaman a `CuerpoError.crear(status, mensaje, path)`. El JSON que recibe el frontend es **idéntico**: eso es lo que comprueban las pruebas.
- [ ] **RF-02 · Extract Class** (CS-02 CBO 26, CS-07 LCOM 136, CS-08 WMC 26 en `GlobalExceptionHandler`). Los **8 handlers del protocolo HTTP**
  (400 de parámetros y JSON, 404 de ruta, 405, 415) pasan a `ErroresHttpHandler`:

  ```bash
  git show b407185 --stat
  git show semana-08:sistema-auditado/sales-backend/src/main/java/pe/edu/upeu/sales/exception/ErroresHttpHandler.java | sed -n 28,38p
  ```

  Lee el comentario sobre `@Order(Ordered.HIGHEST_PRECEDENCE)`: Spring prueba los `@RestControllerAdvice` en orden, y `GlobalExceptionHandler`
  tiene un handler de `Exception` que **también** sabría atender un 405. Sin la prioridad, podría responder 500 en lugar de 405: el
  comportamiento cambiaría. Por eso la prueba de integración `ErroresHttpIT` comprueba 400, 404, 405 y 415 de punta a punta.
- [ ] **RF-03 · Extract Method** (CS-11, `VentaServiceImpl.crear` con 24 líneas):

  ```bash
  git show b242875
  ```

  `crearDetalle(linea)` valida el producto, descuenta el stock y fija el precio vigente; `crear` arma la cabecera y suma. Resultado: `crear` baja
  de **24 a 16 líneas** y `crearDetalle` tiene **11**. Lo que **no** cambia: el defecto IN-01-D1 sigue ahí, porque corregirlo cambia el comportamiento.
- [ ] **Corre las pruebas tú mismo** en tu clon (necesitas JDK 21; en Windows define `JAVA_HOME` a mano y usa `mvnw.cmd`):

  ```bash
  git switch semana-08
  cd sistema-auditado/sales-backend
  JAVA_HOME=$(/usr/libexec/java_home -v 21) ./mvnw test      # macOS; en Linux: JAVA_HOME=/ruta/al/jdk-21 ./mvnw test
  # Resultado esperado: Tests run: 104, Failures: 0, Errors: 0, Skipped: 0 · BUILD SUCCESS
  cd ../..
  herramientas/medicion/medir.sh /tmp/mi-medicion --integracion   # Docker: + 20 pruebas de integración y la medición completa
  ```

  Para ver la red de seguridad en acción, vuelve a `semana-07` y corre lo mismo: también 104 en verde. **Mismas pruebas, mismo resultado, otra
  estructura.** Revisa con `git diff semana-07 semana-08 --stat -- sistema-auditado/sales-backend/src/test`: no se tocó **ninguna** prueba.

> [!IMPORTANT]
> **Punto de control B.** ¿Por qué el Equipo Faro hizo un commit por refactorización (y uno más para cada arreglo) y no uno solo? Responde pensando en qué pasaría si `ErroresHttpIT` fallara después
> de RF-02. (Con un commit por refactorización se revierte solo `b407185`; RF-01 y RF-03 quedan intactos y el historial explica cada paso.)

### Bloque C · Medir después: la comparación y el smell que nadie esperaba

Abre [`comparacion-antes-despues.md`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-08/proyecto/05-codigo/comparacion-antes-despues.md).
«Antes» y «después» salen del **mismo comando** (`medir.sh <salida> --integracion`); si no, la comparación no vale.

- [ ] Compara los dos resúmenes desde la terminal:

  ```bash
  diff <(git show semana-08:proyecto/05-codigo/medicion-antes/resumen.csv) \
       <(git show semana-08:proyecto/05-codigo/medicion-despues/resumen.csv)
  ```

  | Métrica | Antes | Después | Cambio |
  |---|---:|---:|:---:|
  | Code smells | 11 | **6** | ✅ −5 |
  | Clases con CBO > 20 | 6 | **5** | ✅ −1 |
  | WMC máximo | 26 | **18** | ✅ |
  | CBO máximo | 26 | 27 | 🔺 +1 (`VentaServiceImpl`) |
  | Bloques duplicados / densidad | 1 / 0.32 % | **0 / 0 %** | ✅ |
  | Métodos con más de 20 líneas | 2 | **1** | ✅ |
  | Avisos de Checkstyle | 32 | 31 | ✅ −1 |
  | Pruebas que pasan | 124 de 124 | **124 de 124** | = comportamiento intacto |
  | Cobertura de líneas / ramas | 85.8 % / 60.3 % | 85.7 % / 60.3 % | = |
  | Clases / LOC | 74 / 2 198 | 76 / 2 220 | +2 clases, +22 líneas |

- [ ] Ahora mira la **primera** medición «después», la que hicieron justo tras `b407185` y `b242875`:

  ```bash
  git show semana-08:proyecto/05-codigo/medicion-despues-intento-1/smells.csv | grep Código
  # CS-06,Código duplicado,ErroresHttpHandler:136-143 y GlobalExceptionHandler:114-121,tokens repetidos,53,>= 50,CPD
  ```

  Al separar la clase, el método privado `construir()` quedó **copiado en los dos handlers** (53 tokens). RF-02 resolvía cuatro *smells* y creaba
  uno nuevo: el intento 1 tenía **7** *smells*, densidad 0.36 %. La corrección `b14c5d2` movió el método a `CuerpoError.respuesta()` (*Move Method*)
  y la segunda medición dio **6** *smells* y **0** duplicados. **Sin medir después, no lo habrían visto.** Por eso T-08 costó +6 h (31 frente a 25)
  y la acción del registro de seguimiento dice: «Medir siempre después de refactorizar».
- [ ] Lee la tabla de **clases tocadas**. `GlobalExceptionHandler` pasó de 168 LOC, WMC 26, CBO 26 y LCOM 136 a dos clases de menos de 100 líneas
  con CBO 16 cada una: salió del inventario en sus **cuatro** *smells*.
- [ ] Lee la **lectura** de la sección 3, la parte incómoda: RF-03 bajó el método largo pero **subió** el CBO de `VentaServiceImpl` de 26 a 27 y su LCOM de
  6 a 13 (una dependencia más y un método que no comparte atributos). **Refactorizar es elegir:** el método se lee mejor y la clase sigue siendo un problema.
  Y el tamaño total **creció**: menos líneas no es la meta; responsabilidades claras sí.

> [!IMPORTANT]
> **Punto de control C.** La cobertura de ramas no cambió (60.3 %). ¿Es un fallo de la refactorización? (No: refactorizar no agrega pruebas, solo
> reorganiza el código. MC-08 sigue sin cumplirse y eso va a la deuda técnica como DT-08, no a la cuenta de RF-01 a RF-03.)

### Bloque D · El registro de deuda técnica

Abre [`deuda-tecnica.md`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-08/proyecto/05-codigo/deuda-tecnica.md) y su
[`deuda-tecnica.csv`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-08/proyecto/05-codigo/deuda-tecnica.csv).

- [ ] Suma el principal por estado desde la terminal:

  ```bash
  git show semana-08:proyecto/05-codigo/deuda-tecnica.csv | awk -F, 'NR>1 {h[$9]+=$7; n[$9]++} END {for (e in h) print e, n[e], "ítems", h[e], "h"}'
  # Pagada 3 ítems 5.5 h  ·  Abierta 7 ítems 44 h  ·  Aceptada 2 ítems 2 h
  ```

- [ ] Lee las columnas de una fila: `origen` (el *smell* o la herramienta), `caracteristica_25010`, **`interes`**, **`principal_horas`**, `prioridad`,
  `estado` y `decision`. La prioridad sale del interés, no del tamaño:

  | ID | Deuda | Interés | Principal | Prioridad | Decisión |
  |---|---|---|---:|:---:|---|
  | DT-03 | `VentaServiceImpl` con CBO 27 | Alto: la venta es el proceso central | 10 h | **Alta** | Separar el registro de la anulación y el reporte |
  | DT-09 | No hay pruebas de ventas concurrentes | Alto: oculta IN-01-D1 | 4 h | **Alta** | Prueba con dos hilos que venden la última unidad |
  | DT-08 | Cobertura de ramas 60.3 % (meta 70 %) | Medio: ramas de error sin probar | 12 h | Media | Pruebas de las ramas de error de los services |
  | DT-01 | `AuthServiceImpl` con CBO 24 | Bajo: la autenticación casi no cambia | 6 h | Baja | Aceptada hasta la segunda tienda |
  | DT-04 | Controllers con CBO 25 y 26 | Bajo: parte del CBO son anotaciones de Spring | 0 h | Baja | Falso positivo parcial documentado |

- [ ] Observa que **DT-09 es deuda de Fiabilidad**, no de Mantenibilidad: la deuda técnica no es solo «código feo».
- [ ] Fíjate en la nota del final: los IDs de los *smells* «después» cambian porque `resumir.py` los **renumera** en cada medición (CS-06 «antes» era
  `VentaServiceImpl`; CS-06 «después» es `AuthServiceImpl.registrar`). La columna `origen` conserva el ID original para no perder la trazabilidad.
- [ ] Revisa el costo acumulado en el registro de seguimiento: de T-01 a T-08, **200 h planificadas y 217 reales (+17 h, +8.5 %)**.

  ```bash
  git show semana-08:proyecto/02-gestion-29110/registro-seguimiento.csv | tail -1
  ```

> [!IMPORTANT]
> **Punto de control D.** IN-01-D1 no aparece como deuda técnica ni como refactorización. ¿Dónde está y por qué? (Es un **defecto**: corregirlo cambia
> el comportamiento. Se reporta como hallazgo y pesa en la regla de veto. Lo que sí está en la deuda es DT-09: la **falta de la prueba** que lo haría visible.)

## 🚀 Ahora tu proyecto

Repite el taller con **tu proyecto**. Partes del inventario de *smells* y de la medición «antes» de la semana 7.

**🔎 Ruta de auditoría.** No tocas el repositorio del equipo auditado: trabajas sobre **tu copia** del sistema (como `sistema-auditado/` del caso guía).

- [ ] **1.** Escribe los criterios con la [plantilla de criterios de valoración](../../plantillas/criterios-valoracion.md): para cada métrica de tu
  matriz de calidad, su función (proporción, menos es mejor, más es mejor, cero o nada), sus umbrales B y A y un ejemplo calculado con tu medición
  «antes». Incluye la escala, la agregación con los pesos de tu priorización de la semana 6 y la regla de veto.
- [ ] **2.** Elige **2 o 3 smells** de prioridad alta de tu inventario y refactorízalos en tu copia, con la [plantilla de ficha de
  refactorización](../../plantillas/ficha-refactorizacion.md): pruebas en verde antes, un commit por refactorización, pruebas en verde después.
- [ ] **3.** Mide **después** con el mismo comando y guarda la salida en `medicion-despues/`. Si aparece un *smell* nuevo, corrígelo en otro commit,
  guarda la medición que lo mostró y cuéntalo en la ficha.
- [ ] **4.** Escribe la comparación antes/después (sistema y clases tocadas) e incluye lo que **empeoró**, si algo empeoró.
- [ ] **5.** Registra la deuda que no pagarás con la [plantilla de registro de deuda técnica](../../plantillas/deuda-tecnica.md) y su
  [CSV vacío](../../plantillas/csv/deuda-tecnica.csv).

**🛠️ Ruta de desarrollo.** Refactorizas **tu propio** código: es la mejor forma de aprender a hacerlo con red.

- [ ] **1.** Define los criterios de valoración de las métricas de código que prometiste en tu matriz de calidad (misma plantilla).
- [ ] **2.** Elige **1 o 2 smells** de tu código (un método largo, una clase con demasiadas responsabilidades, un duplicado). Si no tienes pruebas
  que cubran esa parte, **escríbelas primero**, en un commit aparte: sin red no se refactoriza.
- [ ] **3.** Refactoriza con pruebas en verde antes y después, **un commit por refactorización** con el ID de la ficha en el mensaje
  (por ejemplo, `RF-01: extrae calcularSubtotal de Pedido.cerrar`).
- [ ] **4.** Mide antes y después con la misma herramienta (la de tu CI) y llena la ficha y la comparación.
- [ ] **5.** Registra en la deuda técnica lo que decidiste dejar para después, con su interés.

**Evidencia que debe quedar en el repositorio de tu equipo:**

| Archivo | Contenido mínimo | Ruta |
|---|---|:---:|
| `proyecto/05-codigo/criterios-valoracion.md` | Función de cada métrica con B y A, escala, agregación con pesos y regla de veto | Ambas |
| `proyecto/05-codigo/refactorizaciones.md` | Una ficha por refactorización: smell, técnica, commit, pruebas antes/después, efecto | Ambas |
| Commits `RF-NN: …` | Uno por refactorización, con las pruebas en verde | Ambas |
| `proyecto/05-codigo/medicion-despues/` | Salida del mismo comando de medición que «antes» | Ambas |
| `proyecto/05-codigo/comparacion-antes-despues.md` | Tabla del sistema y de las clases tocadas, con lo que mejoró y lo que empeoró | Ambas |
| `proyecto/05-codigo/deuda-tecnica.md` y `.csv` | Ítems con origen, interés, principal, prioridad, estado y decisión | Ambas |
| `proyecto/02-gestion-29110/registro-seguimiento.csv` | Fila de la semana 8 con horas plan y reales | Ambas |

## 🤝 Dinámica de equipo: «Refactorización con árbitro» (25 min)

**Objetivo:** hacer **una** refactorización real en vivo, con evidencia, y que nadie la apruebe sin pruebas.

| Rol | Quién | Qué hace |
|---|---|---|
| Conductor(a) | 1 integrante | Escribe el código; solo él o ella toca el teclado |
| Navegante | 1 integrante | Dice qué técnica aplicar y vigila que el paso sea pequeño |
| Árbitro de pruebas | 1 integrante | Corre las pruebas antes y después; si algo falla, ordena revertir |
| Medidor(a) | 1 integrante | Mide la clase o el método antes y después y anota las cifras |
| Registrador(a) de deuda | 1 integrante | Anota lo que no se alcanzó a refactorizar, con interés y principal |

1. **(5 min)** Elijan el *smell* de mayor prioridad que se pueda refactorizar en 10 minutos. El árbitro corre las pruebas: deben estar en verde.
2. **(10 min)** El conductor refactoriza siguiendo al navegante. Al terminar, el árbitro corre las pruebas. Verde: commit. Rojo: `git restore .` y otro intento más pequeño.
3. **(5 min)** El medidor compara antes y después; el registrador anota en la deuda lo que quedó pendiente.
4. **(5 min)** Roten: ¿la refactorización subió alguna métrica, como el CBO de RF-03? ¿Vale la pena igual?

> [!TIP]
> El árbitro tiene la última palabra: un cambio sin pruebas en verde **no entra**, por bonito que se vea.

## 🆘 ¿Te atascaste?

<details>
<summary><b><code>./mvnw: Permission denied</code> o «JAVA_HOME is not defined correctly»</b></summary>

Dale permiso de ejecución con `chmod +x mvnw`. Si Maven usa otra versión de Java, define `JAVA_HOME` solo para ese comando:
`JAVA_HOME=$(/usr/libexec/java_home -v 21) ./mvnw test` en macOS, o la ruta de tu JDK 21 en Linux. En Windows: `set JAVA_HOME=C:\ruta\jdk-21` y `mvnw.cmd test`.
`medir.sh` busca el JDK 21 por su cuenta (variable `JAVA21`).
</details>

<details>
<summary><b>Después de refactorizar falla una prueba</b></summary>

Cambiaste el comportamiento, o la prueba dependía de un detalle interno. No «arregles» la prueba para que pase: revierte el commit
(`git revert <hash>` o, si no hiciste commit, `git restore .`) y vuelve a intentarlo en un paso más pequeño. Si la prueba probaba un detalle interno
(un método privado, por ejemplo), anótalo como observación: es deuda de las pruebas.
</details>

<details>
<summary><b>La medición «después» muestra un smell que antes no estaba</b></summary>

Te pasó lo mismo que al Equipo Faro en el intento 1: al separar una clase, quedó un método copiado en las dos. Guarda esa medición (es evidencia),
corrige en un commit aparte (*Move Method* a una clase que todos usen, como `CuerpoError.respuesta()`) y mide otra vez. Cuéntalo en la ficha:
es una lección, no una vergüenza.
</details>

<details>
<summary><b>La refactorización mejoró una métrica pero empeoró otra</b></summary>

Es normal: RF-03 bajó `crear` de 24 a 16 líneas y subió el CBO de `VentaServiceImpl` de 26 a 27. Escríbelo en la comparación y explica por qué
la decisión sigue valiendo la pena (o no). Esconderlo sería maquillar el informe.
</details>

<details>
<summary><b>No tengo Docker para <code>--integracion</code></b></summary>

Sin `--integracion`, `medir.sh` corre solo las pruebas unitarias y la cobertura sale de ellas. Sirve para practicar, pero **no la compares** con una
medición hecha con integración: «antes» y «después» deben salir del mismo comando. Declara en la comparación qué comando usaste.
</details>

<details>
<summary><b>¿Corregir un defecto de concurrencia es una refactorización?</b></summary>

No. Corregir IN-01-D1 (con `@Version` o un bloqueo) **cambia** lo que pasa cuando dos cajas venden la última unidad: una de las dos ventas debe
fallar. Eso es una corrección, con su propia prueba que hoy falla. Va al plan de acción de los hallazgos, no a las fichas de refactorización.
</details>

<details>
<summary><b>Mi puntuación salió mayor que 10 o negativa</b></summary>

Revisa el tramo: cada función tiene tres casos según dónde cae el valor respecto a B y A. En «menos es mejor», B es **menor** que A; en «más es
mejor», B es **mayor** que A (cobertura: B = 80, A = 70). Si los inviertes, el tramo intermedio sale fuera de rango.
</details>

## 🏅 Retos por niveles

### 🥉 Básico · Valora tres métricas

Con los criterios del caso guía, valora: (a) cobertura de ramas 52 %; (b) densidad de duplicación 4 %; (c) 2 pruebas que fallan. Di el nivel de cada una.

<details>
<summary>Pista</summary>

(a) Más es mejor, v < A = 55: 6 × 52 / 55 = 5.7, Mínimamente aceptable. (b) Menos es mejor, B = 3 < 4 ≤ A = 5: 10 − 4 × 1 / 2 = 8.0, Satisfactorio.
(c) Cero o nada: 0, Inaceptable, y si la característica es corrección funcional, activa la regla de veto.
</details>

### 🥈 Intermedio · Diseña un *Introduce Parameter Object*

En `VentaServiceImpl`, los métodos `buscar`, `reporte` y `topProductos` reciben `(desde, hasta)` y los tres llaman a `validarRango(desde, hasta)` y a
`inicioDe`/`finDe`. Esboza la clase `RangoFechas` (atributos, constructor, métodos) y explica qué prueba existente te daría la red para hacerlo.

<details>
<summary>Pista</summary>

Un `record RangoFechas(LocalDate desde, LocalDate hasta)` puede validar en su constructor y ofrecer `inicio()` y `fin()`. Cuidado: si mueves la
validación, el mensaje y el código 400 deben ser **los mismos**. Tu red ya existe: `VentaConsultaControllerTest` tiene
`listar_conDesdePosteriorAHasta_devuelve400` y `topProductos_conRangoAlReves_devuelve400`, que comprueban el mensaje exacto.
</details>

### 🥇 Avanzado · Paga DT-05

En **tu clon** del repositorio del curso, refactoriza `AuthServiceImpl.registrar` (24 líneas, DT-05: «Extraer la validación del usuario») con las
104 pruebas en verde antes y después, en un commit `RF-04: …`, y mide con `medir.sh`. ¿Cuántos *smells* quedan? ¿Subió alguna métrica?

<details>
<summary>Pista</summary>

*Extract Method*: separa la validación (usuario o correo repetido) de la creación del usuario. Corre `./mvnw test` antes de tocar nada, y después
`medir.sh /tmp/rf04`; compara `smells.csv` con `medicion-despues/smells.csv`. Si bajó a 5 *smells*, no olvides mover DT-05 a «Pagada».
</details>

## ✅ Autoevaluación

<details>
<summary><b>1. ¿Qué es refactorizar y qué evidencia demuestra que una refactorización no cambió el comportamiento?</b></summary>

Mejorar la estructura interna del código sin cambiar su comportamiento observable. La evidencia es que **las mismas pruebas**, sin modificarlas,
pasan antes y después de cada commit: en el caso guía, 124 de 124 (104 unitarias + 20 de integración).
</details>

<details>
<summary><b>2. Valora una cobertura de ramas de 60.3 % con B = 70 y A = 55. ¿Qué función usas y en qué nivel queda?</b></summary>

«Más es mejor», tramo A ≤ v < B: 6 + 4 × (60.3 − 55)/(70 − 55) = **7.4**, Satisfactorio. Cumple el mínimo aceptable pero no la meta de MC-08.
</details>

<details>
<summary><b>3. ¿Qué técnica se usó en RF-01, RF-02 y RF-03, y qué se hizo con el smell nuevo?</b></summary>

RF-01 y RF-02: *Extract Class* (`CuerpoError` y `ErroresHttpHandler`). RF-03: *Extract Method* (`crearDetalle`). El smell nuevo (el método `construir()`
duplicado en los dos handlers, 53 tokens) se corrigió moviéndolo a `CuerpoError.respuesta()` en el commit `b14c5d2`.
</details>

<details>
<summary><b>4. ¿Para qué sirve la regla de veto?</b></summary>

Para que un promedio alto no esconda un defecto grave: si falla una métrica de «cero o nada» en corrección funcional o confidencialidad, la característica
no puede quedar por encima de «Mínimamente aceptable». Con IN-01-D1 abierto, Adecuación funcional queda limitada así.
</details>

<details>
<summary><b>5. ¿Qué es la deuda técnica y por qué DT-03 tiene prioridad alta?</b></summary>

El costo futuro de una decisión cómoda de hoy: un **principal** (horas para corregirla) y un **interés** (cuánto encarece cada cambio mientras no se paga).
DT-03 es `VentaServiceImpl` con CBO 27, la clase del proceso central de ventas: cada cambio que pida la segunda tienda pasará por ella.
</details>

## 🏠 Actividad autónoma (1 h)

**Desarrollo del proyecto del semestre: refactorización con evidencia.**

Entrega en el repositorio de tu equipo:

- [ ] `proyecto/05-codigo/criterios-valoracion.md` con la función, B y A de **cada** métrica de producto de tu matriz y un ejemplo calculado.
- [ ] Al menos **una** refactorización terminada por integrante del equipo, en su propio commit `RF-NN: …`, con su ficha en `refactorizaciones.md`.
- [ ] La salida de la ejecución de las pruebas antes y después (o el enlace al CI) que muestre el mismo número de pruebas en verde.
- [ ] `medicion-despues/` y `comparacion-antes-despues.md`, con al menos una línea sobre lo que **no** mejoró.
- [ ] `deuda-tecnica.csv` con 5 o más ítems y su prioridad, y la fila de la semana 8 en `registro-seguimiento.csv`.

## 🏁 Cierre

**Ya sé hacer…**

- [ ] Convertir una métrica en una puntuación de 0 a 10 con la función que le corresponde, e interpretarla en la escala.
- [ ] Explicar la agregación ponderada y por qué existe la regla de veto.
- [ ] Refactorizar con pruebas en verde antes y después, un commit por refactorización, y elegir la técnica según el *smell*.
- [ ] Comparar antes y después con el mismo comando, incluyendo lo que empeoró.
- [ ] Distinguir una refactorización de una corrección de defecto.
- [ ] Registrar la deuda técnica con su principal, su interés y una decisión.

**Guarda tu avance:**

```bash
git switch -c semana-08-refactorizacion
git add proyecto/05-codigo proyecto/02-gestion-29110/registro-seguimiento.csv
git commit -m "Agrega los criterios de valoración, las fichas de refactorización, la comparación y la deuda técnica"
git push -u origin semana-08-refactorizacion   # luego abre el pull request en GitHub
```

(Los commits `RF-NN` del código van **antes**, uno por refactorización, en la misma rama.)

**La próxima semana:** [semana 9, **evaluación del software y documentación de resultados**](semana-09-iso25010-evaluacion-resultados.md). Con los criterios de hoy valorarás **todas** las métricas
de la matriz, las agregarás por subcaracterística y característica con los pesos de la semana 6 y aplicarás la regla de veto. Trae tu medición
«después» y tus criterios en el repositorio.
