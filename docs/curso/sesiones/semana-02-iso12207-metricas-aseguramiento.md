# Semana 2 · NTP ISO/IEC 12207: métricas de proceso e instrumentos de aseguramiento de la calidad

<!-- gen:encabezado -->
| Unidad | Semana | Fechas | Rama de inicio | Rama de llegada | Tiempo total |
|---|:---:|---|---|---|---|
| 1. Calidad en los procesos de desarrollo de software | 2 de 16 | 22/03–28/03/2027 | [`semana-01`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-01) | [`semana-02`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-02) | 4 h académicas (2 h teoría + 2 h práctica) + 1 h autónoma |
<!-- /gen:encabezado -->

<!-- gen:meditacion -->
## 🙏 Meditación (3–5 min) · Balanzas justas

**Dimensión del carácter:** Ejecución

**Lectura:** Proverbios 11:1

**Idea central del pasaje:** A Dios le desagrada la balanza tramposa y le agrada la pesa exacta. Medir con honestidad no es un detalle técnico del comercio: es una forma de justicia hacia el otro.

En un mercado antiguo bastaba una piedra un poco más liviana para que el comprador pagara de más sin darse cuenta. Hoy la balanza puede ser una hoja de cálculo. Esta semana verás un *lead time* de 18 minutos que parece la marca de un equipo brillante, pero que solo refleja cómo se registró el historial. Nadie lo falseó a propósito y, aun así, el número engaña. Por eso medir bien es parte de **ejecutar** bien: escribir la ficha antes de calcular, publicar la regla de conteo, anotar la limitación y decir «este dato no sirve» cuando no sirve, aunque el número nos favorezca. Una métrica es una promesa a quien la va a leer, sea Rosa, tu docente o tu equipo. El aprendizaje autónomo empieza aquí: en no engañarte con tus propios números.

**Para dialogar:** ¿Alguna vez presentaste un dato que era cierto, pero que dejaba una impresión falsa? ¿Qué habría hecho falta para que fuera una «pesa exacta»?

**Aplicación práctica:** En cada métrica que tu equipo publique esta semana, escribe su limitación en la misma ficha y pide a alguien de otro equipo que la recalcule con tu fórmula.

<sub>Esta meditación forma parte de las [16 meditaciones del curso](../../meditaciones.md).</sub>
<!-- /gen:meditacion -->

## 🎯 Meta de hoy

La semana pasada el mapa de procesos te dijo **qué** procesos tiene el proyecto y dónde está su rastro. Encontraste dos debilidades:
6.3.7 Medición quedó 🟡 porque «se midió, pero nadie definió qué medir ni para qué», y 7.2.3 Aseguramiento de la calidad quedó ❌ porque
nadie distinto de los desarrolladores revisó el trabajo. Hoy atacas las dos.

Al terminar la sesión, tu equipo tendrá en su repositorio:

1. **Fichas de métricas de proceso**: cada métrica con propósito, fórmula, fuente, umbral y limitación, y un primer reporte con datos reales
   (defectos, *lead time*, *cycle time*).
2. Un **checklist de aseguramiento de la calidad** que sirva para revisar cualquier artefacto, y su primer uso en una **revisión** (acta)
   y en una **inspección** de código (registro de defectos con métricas).
3. El **planteamiento del problema** que resolverá tu auditoría o tu desarrollo (actividad autónoma).

¿Para qué sirve? El producto de la Unidad 1 es un **Project Charter fundamentado en la 12207 y la 29110**. Un Charter fundamentado dice
cómo se va a **medir** el avance y la calidad, y cómo se va a **asegurar** que lo entregado cumple. Las fichas y el checklist de hoy son
esas dos piezas; el problema de la actividad autónoma es la primera sección del Charter.

## 🔥 Reto de arranque

Gabriel, el responsable de métricas del *Equipo Faro*, ejecutó un script sobre el historial de git del Sistema de Ventas y obtuvo esto.
Las cifras son **reales**: salen del repositorio de LP2.

| Dato | Valor |
|---|---|
| Plan del proyecto | 16 semanas, una entrega por semana |
| Entregas encontradas | 16 de 16 |
| *Lead time* promedio (tiempo entre una entrega y la siguiente) | **18.1 minutos** |
| Correcciones de defectos en todo el proyecto | 5 |
| Densidad de defectos | 0.85 correcciones por cada mil líneas |

En grupos de tres, durante **7 minutos**:

1. Si fueras Rosa, la patrocinadora, ¿contratarías a este equipo para la segunda tienda? ¿Qué te dicen esos 18 minutos?
2. El plan decía «una entrega por semana». ¿Cuántos minutos debería durar el *lead time* si el equipo siguió el plan?
3. ¿Qué tendría que ser verdad para que el número sea **imposible**? ¿Qué dato pedirías para comprobarlo?

> [!NOTE]
> Una semana tiene 7 × 24 × 60 = **10 080 minutos**. Un *lead time* de 18.1 minutos es el 0.18 % del plan: o el equipo entregaba
> unas 557 veces más rápido de lo planificado, o el número no mide lo que creemos. Gabriel lo comprobó: los **57 commits** de LP2 ocurrieron
> en **8.6 horas** de un mismo día (07/12/2026, de 11:03 a 19:39). El historial se registró en lote, así que las métricas de **tiempo**
> no describen el ritmo del equipo. Lo dejó escrito como la observación **OBS-01**. Esa es la lección de hoy: **un número sin ficha y
> sin validar su fuente puede engañar**, aunque nadie haya mentido.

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

### Dónde está esto en la norma

Hoy trabajas con cinco procesos de la ISO/IEC 12207:2008 (que adopta la NTP-ISO/IEC 12207:2016). Los nombres en español son traducción
del curso; cuando cites la norma, da también el nombre en inglés.

| Proceso | Grupo | Qué aporta hoy |
|---|---|---|
| 6.3.7 Medición (*Measurement*) | 6.3 Proyecto | Definir qué medir, para qué, y recolectar datos válidos |
| 6.3.2 Evaluación y control del proyecto (*Project Assessment and Control*) | 6.3 Proyecto | Usar las métricas para decidir |
| 7.2.3 Aseguramiento de la calidad del software (*Software Quality Assurance*) | 7.2 Soporte | Que alguien independiente compruebe que productos y procesos cumplen |
| 7.2.4 Verificación del software (*Software Verification*) | 7.2 Soporte | Comprobar que cada producto cumple sus requisitos (la inspección es una técnica de verificación) |
| 7.2.6 Revisión del software (*Software Review*) | 7.2 Soporte | Reuniones formales para evaluar el estado de un producto o del proyecto |

En CMMI-DEV v1.3 (Unidad 3) verás las mismas ideas como áreas de proceso de la categoría **Soporte**, nivel 2: **Measurement and Analysis
(MA)** y **Process and Product Quality Assurance (PPQA)**. Las revisiones entre pares forman parte de **Verification (VER)**, de nivel 3;
en CMMI V3.0 pasaron a un área propia, **Peer Reviews (PR)**. Lo que hagas hoy será evidencia para esas áreas.

<!-- PENDIENTE: contrastar con el texto de la NTP-ISO/IEC 12207:2016 el propósito y los resultados de 6.3.7, 7.2.3 y 7.2.6. Aquí se describen con palabras propias del curso. -->

### Una métrica necesita una ficha

Un número suelto («18.1 minutos») no dice nada. La **ficha** lo convierte en una métrica: dice para qué se mide, cómo se calcula
**exactamente** y qué valor es bueno. La prueba de una buena ficha: dos personas que la apliquen a los mismos datos obtienen el mismo valor.

| Campo de la ficha | Pregunta que responde | Ejemplo: MP-04 *lead time* del caso guía |
|---|---|---|
| Propósito | ¿Para qué la queremos? | Medir cada cuánto el equipo entrega valor |
| Pregunta | ¿Qué decisión ayuda a tomar? | Desde la entrega anterior, ¿cuánto tarda la siguiente? |
| Fórmula | ¿Cómo se calcula, sin ambigüedad? | Fecha de la punta de `semana-N` − fecha de la punta de `semana-(N−1)` |
| Unidad | ¿En qué se expresa? | Minutos |
| Fuente de datos | ¿De dónde sale, con qué comando? | `git log -1 --format=%cI semana-NN` |
| Frecuencia | ¿Cada cuánto se mide? | Por semana |
| Umbral | ¿Qué valor es bueno, regular o malo? | 🟢 dentro de ±20 % del plan (8 064 a 12 096 min) · 🔴 fuera |
| Limitación | ¿Cuándo engaña? | En un proyecto real el *lead time* empieza cuando **se pide** el cambio; LP2 no tiene gestor de incidencias |

La **limitación** es el campo que más se olvida y el que más protege. Una ficha honesta dice cuándo **no** confiar en el número.

### Las cuatro métricas de proceso del caso

| Métrica | Qué mide | Fórmula del caso guía | Resultado | Lectura |
|---|---|---|---:|:---:|
| MP-01 Correcciones | Defectos que se escaparon y hubo que corregir | Commits cuyo mensaje empieza con un verbo de corrección (reglas públicas en `clasificacion-commits.json`) | **5** | 🟢 salvo la semana 14 (2) 🟡 |
| MP-02 Densidad de defectos | Defectos en proporción al tamaño | MP-01 / KLOC del producto final | **0.85** correcciones/KLOC (5 / 5.88) | 🟢 |
| MP-03 *Cycle time* | Tiempo de trabajo **activo** de una entrega | Último commit de la semana − primer commit de la semana | **19.1 min** promedio | 🔴 |
| MP-04 *Lead time* | Tiempo **entre entregas** | Punta de `semana-N` − punta de `semana-(N−1)` | **18.1 min** promedio | 🔴 |

Distingue bien los dos tiempos. El ***cycle time*** empieza cuando alguien **empieza a trabajar**; el ***lead time*** empieza antes, cuando
**se pide** el cambio (en el caso, desde la entrega anterior), e incluye la espera. Por eso el *lead time* nunca debería ser menor que el *cycle time*
de la misma entrega.

```mermaid
flowchart LR
    N["Necesidad de información<br/>¿Rosa puede confiar en el ritmo del equipo?"] --> F["Ficha<br/>propósito, fórmula, umbral, limitación"]
    F --> R["Recolección con script<br/>historial.py sobre git"]
    R --> V{"¿Los datos son válidos<br/>para esa necesidad?"}
    V -- "sí" --> I["Interpretar con el umbral<br/>🟢 🟡 🔴"]
    V -- "no" --> O["Registrar una observación<br/>OBS-01"]
    I --> D["Decidir y actuar<br/>evaluación y control"]
    O --> D
    D -. "ajustar la ficha" .-> F
```

> [!WARNING]
> **La métrica engañosa.** Antes de interpretar un número, valida su fuente. En el caso, el rombo «¿los datos son válidos?» dice **no**
> para MP-03 y MP-04 (todo ocurrió en 8.6 horas) y **sí, con cautela** para MP-01 y MP-02 (los mensajes de commit describen bien el contenido).
> Un auditor no descarta el dato inválido en silencio: lo registra como observación, porque eso **también** es un hallazgo sobre el proceso.

### Revisión, inspección y checklist

El aseguramiento de la calidad necesita **instrumentos**: formas repetibles de mirar un producto con criterios que no dependen de quién lo hizo.

| Instrumento | Formalidad | Quiénes | Qué deja | Bueno para encontrar… |
|---|---|---|---|---|
| **Checklist** | Es la base de los otros dos | Quien lo aplica | Cada ítem valorado: Cumple · Parcial · No cumple · No aplica | Lo que siempre se olvida (versión, responsable, cifras sin fuente) |
| **Revisión** | Media: reunión con agenda, sin preparación individual obligatoria | Quien conduce, quien registra, revisores | Acta con observaciones, severidad y acuerdos | Inconsistencias **entre documentos** |
| **Inspección** | Alta: planificación, preparación individual, reunión moderada, seguimiento | Moderador, lector, registrador, inspectores y autor | Registro de defectos clasificados, **métricas de la inspección** y decisión de salida | Defectos de lógica que las pruebas no ven |

**Los roles de la inspección** (los que usa el caso guía, que siguen la práctica clásica de inspección formal):

| Rol | Qué hace | En IN-01 |
|---|---|---|
| Moderador | Planifica, comprueba que todos se prepararon, conduce la reunión y decide la salida | Fernanda |
| Lector | Lee el producto en voz alta, **parafraseando** qué hace cada bloque (no lo lee literal) | Iván |
| Registrador | Anota cada defecto con ubicación, clase y severidad | Julia |
| Inspectores | Buscan defectos con el checklist, antes y durante la reunión | Gabriel, Helena |
| Autor | Responde dudas y luego corrige; en la reunión **no defiende**, escucha | Equipo Puente (ausente: en una auditoría se le pregunta por escrito) |

<!-- PENDIENTE: verificar en una fuente primaria (por ejemplo IEEE Std 1028 o el trabajo original de Fagan) los nombres de los roles y de las etapas de la inspección; no figuran en docs/curso/fuentes.md. -->

**Las métricas de la inspección** miden el propio instrumento: si una inspección va demasiado rápido, encuentra poco.

| Métrica | Fórmula | IN-01 |
|---|---|---:|
| Esfuerzo de preparación | personas × minutos de preparación | 4 × 30 = 120 min (lector, registradora e inspectores) |
| Esfuerzo de reunión | personas × minutos de reunión | 5 × 45 = 225 min |
| Esfuerzo total | preparación + reunión | 345 min (5.75 horas-persona) |
| Defectos encontrados | por severidad | 5 (2 mayores, 2 menores, 1 trivial) |
| Densidad de defectos inspeccionados | defectos / KLOC inspeccionadas | 5 / 44 líneas = **113.6 defectos/KLOC** |
| Tasa de inspección | líneas / horas de reunión | 44 / 0.75 h = **58.7 líneas por hora** |

Fíjate en el contraste: la densidad del **historial** (MP-02) es 0.85 correcciones/KLOC; la de la **inspección** es 113.6 defectos/KLOC.
No se contradicen: MP-02 solo cuenta lo que alguien corrigió; la inspección cuenta lo que se encontró leyendo con cuidado 44 líneas críticas.
Una densidad baja en el historial puede significar **pocas búsquedas**, no pocos defectos.

**Severidad.** El caso usa tres niveles: **Mayor** (el producto no cumple un requisito u objetivo, o el riesgo es alto), **Menor**
(dificulta mantener o entender, pero no falla) y **Trivial** (estilo o detalle aceptable con una condición).

<!-- gen:enlaces -->
> [!TIP]
> **Explicación interactiva de la semana 2:** [ábrela en GitHub Pages](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-02/)
> o, si clonaste el repositorio, con doble clic en [`docs/interactivo/semana-02/index.html`](../../interactivo/semana-02/index.html).
<!-- /gen:enlaces -->

## 🛠️ Taller guiado: el caso guía

El *Equipo Faro* dedicó su segunda semana a medir el proceso de construcción y a estrenar sus instrumentos de aseguramiento.
Todo está en la rama `semana-02`. Mira primero qué cambió respecto a la semana 1:

```bash
git diff semana-01 semana-02 --stat -- proyecto/
```

Verás 11 archivos: la carpeta `01-procesos/metricas-proceso/` (fichas, reporte y tres CSV), la carpeta `01-procesos/aseguramiento/`
(checklist en `.md` y `.csv`, acta de revisión y acta de inspección), `00-equipo/problema-auditoria.md` y la tabla de `proyecto/README.md`.

### Bloque A · Medir el historial con `historial.py`

- [ ] Ubica el script y sus reglas en la rama `main` del curso: `herramientas/medicion/historial.py` y `herramientas/medicion/clasificacion-commits.json`.
  Lee el docstring del script: recorre las ramas `semana-01` a `semana-16` del repositorio **público** de LP2 y no modifica nada.
- [ ] Ejecútalo (necesitas Python 3 y git; la primera vez clona LP2 en una carpeta temporal):

  ```bash
  python3 herramientas/medicion/historial.py /tmp/metricas-s02
  ```

  Debe imprimir 10 líneas, entre ellas `commits 57`, `lead_time_promedio_min 18.1`, `cycle_time_promedio_min 19.1`,
  `correcciones 5`, `kloc_producto 5.88` y `densidad_defectos_kloc 0.85`.

- [ ] Comprueba que tu resultado es **idéntico** al del Equipo Faro. Si `diff` no imprime nada, la métrica es reproducible:

  ```bash
  git show semana-02:proyecto/01-procesos/metricas-proceso/datos/metricas-proceso.csv > /tmp/faro.csv
  diff /tmp/faro.csv /tmp/metricas-s02/metricas-proceso.csv && echo "reproducible"
  ```

- [ ] Lee los tres CSV. En la terminal, `column` los alinea:

  ```bash
  column -s, -t < /tmp/metricas-s02/metricas-proceso.csv | cut -c1-140
  ```

  | Archivo | Una fila por… | Columnas clave |
  |---|---|---|
  | [`historial-commits.csv`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-02/proyecto/01-procesos/metricas-proceso/datos/historial-commits.csv) | commit (57) | `semana, commit, fecha, tipo, mensaje` |
  | [`metricas-proceso.csv`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-02/proyecto/01-procesos/metricas-proceso/datos/metricas-proceso.csv) | semana (16) | `commits, correccion, inicio, fin, cycle_time_min, lead_time_min` |
  | [`resumen-proceso.csv`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-02/proyecto/01-procesos/metricas-proceso/datos/resumen-proceso.csv) | cifra del proyecto (10) | `metrica, valor, unidad, nota` |

- [ ] Calcula **a mano** dos valores de la semana 14 para entender las fórmulas. Primer commit: 19:10:00; último: 19:37:58;
  punta de la semana 13: 18:57:41.

  | Métrica | Cálculo | Tu resultado | CSV |
  |---|---|---|---:|
  | *Cycle time* | 19:37:58 − 19:10:00 | | 28.0 |
  | *Lead time* | 19:37:58 − 18:57:41 | | 40.3 |

- [ ] Encuentra la evidencia de OBS-01. Filtra los commits de una semana y mira sus fechas:

  ```bash
  grep "^2," /tmp/metricas-s02/historial-commits.csv | cut -d, -f1-4
  ```

  Los seis commits de la semana 2 tienen la **misma** marca de tiempo: `2026-12-07T16:29:09-05:00`. Por eso su *cycle time* es 0.0.

- [ ] Abre las reglas de clasificación y discútelas. Un commit es `correccion` si su mensaje empieza con `Corrige`, `Uniformiza los errores`,
  `Responde 400 claro`, `Traduce a 409` o `Muestra "Página no encontrada"`. ¿Te parece justo contar así? ¿Qué commit de corrección se escaparía?
  Que la regla sea **pública** es lo que permite discutirla.

> [!IMPORTANT]
> **Punto de control A.** Explica con tus palabras por qué la semana 1 tiene un *cycle time* de 244.9 minutos y la semana 2 de 0.0, y por
> qué ninguno de los dos dice cuánto trabajó el equipo. (Semana 1: del «Primer commit» a las 11:03 al lote de las 15:08; semana 2: seis commits
> en el mismo segundo. Ambos miden cómo se **registró** el historial, no cómo se trabajó.)

### Bloque B · Leer y llenar fichas de métricas

Abre [`fichas-metricas.md`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-02/proyecto/01-procesos/metricas-proceso/fichas-metricas.md)
y luego el [reporte](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-02/proyecto/01-procesos/metricas-proceso/reporte-metricas-proceso.md).

- [ ] Fíjate en el encabezado de las fichas: proceso evaluado (7.1 Implementación del software), procesos que se apoyan en ellas
  (6.3.7, 6.3.2, 7.2.8), fuente, script, quién elaboró (Gabriel) y quién revisó (Helena).
- [ ] Para cada ficha, subraya la **limitación**. Las cuatro son distintas:

  | Ficha | Limitación declarada |
  |---|---|
  | MP-01 Correcciones | Depende de cómo se redactó el mensaje |
  | MP-02 Densidad | Solo cuenta lo corregido; lo que nadie detectó no aparece |
  | MP-03 *Cycle time* | Mide el tiempo entre commits, no el trabajo real; un solo commit da 0 |
  | MP-04 *Lead time* | En un proyecto real empieza cuando se pide el cambio |

- [ ] En el reporte, lee la §3, «Las 5 correcciones»: **tres de cinco** son del manejo de errores (semanas 5, 14 y 14). Una métrica bien leída
  no solo da un número: señala **dónde** mirar (la clase `GlobalExceptionHandler`, que se medirá en la semana 7).
- [ ] Lee la §4 y la OBS-01. El criterio que la sostiene es 6.3.7 Medición: los datos deben ser **válidos para la necesidad de información**.
- [ ] Ahora llena tú una ficha nueva con los datos reales, usando la [plantilla de ficha de métrica](../../plantillas/ficha-metrica.md):
  **MP-05 Proporción de commits de pruebas**.

  | Campo | Completa |
  |---|---|
  | Propósito | ¿Las pruebas se escribieron a lo largo del proyecto o al final? |
  | Fórmula | commits de tipo `pruebas` / commits totales |
  | Fuente | `historial-commits.csv`, columna `tipo` |
  | Resultado | 5 / 57 = <calcúlalo> % |
  | Distribución | ¿En qué semanas hay commits de pruebas? (pista: `grep ",pruebas," ...`) |
  | Umbral | <propón uno y justifícalo> |
  | Limitación | <¿qué pasa con el commit «Agrega el CRUD REST de productos con sus pruebas de controlador»?> |

> [!IMPORTANT]
> **Punto de control B.** La proporción es 5 / 57 ≈ **8.8 %**, y los commits de pruebas están solo en las semanas **1, 4 y 14** (1 + 1 + 3).
> Pero el commit `de082ed` de la semana 2 trae pruebas y se clasificó como `funcionalidad` porque su mensaje empieza con «Agrega el CRUD».
> Esa es la limitación de tu ficha: la regla mira el **mensaje**, no los archivos tocados.

### Bloque C · Aplicar el checklist en una revisión (RV-01)

Abre el [checklist de aseguramiento](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-02/proyecto/01-procesos/aseguramiento/checklist-aseguramiento.md)
y su [versión CSV](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-02/proyecto/01-procesos/aseguramiento/checklist-aseguramiento.csv).

- [ ] Recorre los **12 ítems** (CA-01 a CA-12). Cada uno tiene dimensión, criterio, una **pregunta de verificación** y a qué aplica
  (documento, código o ambos). CA-01 a CA-03 y CA-05 a CA-07 son solo de documento; CA-08 a CA-11, solo de código; CA-04 y CA-12, de ambos.
- [ ] Lee la regla de uso: se responde **mirando la evidencia**, no de memoria, y cada «No cumple» o «Parcial» se vuelve una observación
  (revisión) o un defecto (inspección).
- [ ] Abre el [acta de revisión RV-01](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-02/proyecto/01-procesos/aseguramiento/acta-revision-01.md).
  Revisó el [Project Charter v1.3](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/04-charter/project-charter.md) del
  Equipo Puente en 40 minutos, con Helena (conduce), Julia (registra) y Fernanda (revisora), usando los ítems de documento.
- [ ] Reproduce la observación más fácil, **RV-01-O1** (CA-04, cifras que coinciden con su fuente). El Charter dice «12 RF y 7 RNF»;
  cuenta los RF de la matriz vigente:

  ```bash
  curl -s https://raw.githubusercontent.com/upeu271/271-SW1-corp-sales/semana-16/proyecto/02-requerimientos/matriz-requerimientos.csv | grep -c "^RF-"
  ```

  Si te da 13, confirmaste el hallazgo. (Cambia `^RF-` por `^RNF-` y obtendrás los 7 RNF, que sí coinciden.)

- [ ] Lee las tres observaciones y su severidad:

  | ID | Observación | Ítem | Severidad |
  |---|---|---|---|
  | RV-01-O1 | El alcance cita 12 RF cuando la línea base vigente tiene 13 | CA-04 | Menor |
  | RV-01-O2 | El presupuesto incluye un servidor en la nube, pero la decisión DA-05 eligió un servidor local | CA-05 | Mayor |
  | RV-01-O3 | El objetivo OE-2 («0 ventas con stock insuficiente») no se verifica con ventas simultáneas en 3 cajas | CA-07 | Mayor |

- [ ] Fíjate en la decisión («Aceptado con observaciones») y en la lección del acta: una revisión encuentra **inconsistencias entre documentos**
  en minutos, pero no demuestra que el sistema cumpla un objetivo. Por eso RV-01-O3 **dispara una inspección** del código.

> [!IMPORTANT]
> **Punto de control C.** ¿Por qué CA-06 Trazabilidad quedó «Parcial» y no «No cumple»? (Porque cada objetivo OE-1 a OE-5 sí se traza a una
> necesidad y a requerimientos; lo que falla es que un RF vigente, el número 13, no aparece en ninguna línea. Hay rastro, pero incompleto.)

### Bloque D · Inspección de código (IN-01)

La pregunta que dejó la revisión: con **tres cajas** vendiendo a la vez, ¿el sistema garantiza «0 ventas con stock insuficiente»?

- [ ] **Antes de leer el acta, inspecciona tú.** Este es el método que descuenta el stock en el sistema auditado:

  ```bash
  sed -n 121,131p sistema-auditado/sales-backend/src/main/java/pe/edu/upeu/sales/catalogo/producto/service/ProductoServiceImpl.java
  ```

  ```java
  @Override
  @Transactional
  public void descontarStock(Long id, Integer cantidad) {
      Producto producto = buscarOFallar(id);
      if (producto.getStock() < cantidad) {
          throw new StockInsuficienteException("Stock insuficiente para " + producto.getNombre()
                  + ": disponible " + producto.getStock() + ", solicitado " + cantidad);
      }
      producto.setStock(producto.getStock() - cantidad);
      log.debug("Stock descontado productoId={} cantidad={} nuevoStock={}", id, cantidad, producto.getStock());
  }
  ```

  Con el ítem **CA-08** en la mano («¿el código cumple la regla de negocio en todos los casos, **incluidos los concurrentes**?»), imagina dos
  cajas que venden la última unidad del mismo producto en el mismo instante. Escribe qué pasa, paso a paso, durante 3 minutos.

- [ ] Ahora abre el [acta de inspección IN-01](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-02/proyecto/01-procesos/aseguramiento/acta-inspeccion-01.md)
  y compara. Se inspeccionaron 44 líneas: `VentaServiceImpl.crear` (líneas 95–127) y `ProductoServiceImpl.descontarStock` (líneas 121–131).
- [ ] Identifica las etapas de la inspección en el acta: **planificación** (la moderadora define artefacto, checklist y equipo), **preparación**
  individual (23/03, 30 min cada uno: Iván, Julia, Gabriel y Helena; la moderadora no se prepara como inspectora), **reunión** (24/03, 45 min, Iván lee parafraseando), **registro** (Julia anota cinco defectos),
  y la **decisión de salida**, que pide **corrección** y **seguimiento** (reinspección).
- [ ] Lee el defecto principal, **IN-01-D1** (mayor, lógica y concurrencia): el método lee el stock, lo compara y escribe el nuevo valor
  sin bloqueo ni control de versión. Si dos cajas venden la última unidad a la vez, ambas leen `stock = 1`, ambas pasan la validación y ambas
  escriben `stock = 0`: **dos ventas con una sola unidad**. Compruébalo tú:

  ```bash
  grep -rn "@Version\|@Lock" sistema-auditado/sales-backend/src/main     # no imprime nada
  grep -rho "@Test" sistema-auditado/sales-backend/src/test | wc -l       # 124
  ```

- [ ] Lee los otros cuatro defectos y clasifícalos por severidad:

  | ID | Qué | Ítem | Severidad |
  |---|---|---|---|
  | IN-01-D1 | Actualización perdida con ventas simultáneas | CA-08 | Mayor |
  | IN-01-D2 | Ninguna prueba ejecuta ventas concurrentes (`VentaRollbackIT` es secuencial) | CA-11 | Mayor |
  | IN-01-D3 | `crear` mezcla tres responsabilidades | CA-10 | Menor |
  | IN-01-D4 | Dos búsquedas del producto por línea de venta | CA-10 | Menor |
  | IN-01-D5 | El log INFO registra el usuario vendedor | CA-12 | Trivial |

- [ ] Verifica las **métricas de la inspección** con una calculadora: 120 + 225 = 345 min; 5 / 44 × 1000 = 113.6; 44 / 0.75 = 58.7.
- [ ] Lee el cierre del acta: **por qué la inspección lo encontró y las 124 pruebas no**. Las pruebas verifican los casos que alguien pensó;
  la inspección obliga a preguntar «¿y si…?» en cada línea.
- [ ] Sigue el rastro hasta el problema de la auditoría: abre [`problema-auditoria.md`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-02/proyecto/00-equipo/problema-auditoria.md).
  La tabla de **síntomas** cita, con enlace, la OBS-01, la RV-01 y el defecto IN-01-D1. Lo que mediste e inspeccionaste hoy ya es evidencia.

> [!IMPORTANT]
> **Punto de control D.** IN-01-D1 se registró como **candidato a hallazgo** y no como hallazgo. ¿Por qué un auditor no lo da por confirmado
> todavía? (Porque el autor no estuvo en la reunión: hay que pedirle su respuesta por escrito y, si es posible, demostrarlo con una prueba
> concurrente. Un hallazgo se confirma con evidencia, no con una lectura.)

## 🚀 Ahora tu proyecto

Aplica a tu proyecto lo que hiciste con el caso guía. Trabajen en la rama de su equipo.

**🔎 Ruta de auditoría.** Mides el proceso que **ya ocurrió** y revisas artefactos que **ya existen**.

- [ ] **1.** Obtén el historial del proyecto que auditan. Si su repositorio tiene ramas `semana-01` a `semana-16` como el de LP2, usa el script
  con `--repo`: `python3 herramientas/medicion/historial.py proyecto/01-procesos/metricas-proceso/datos --repo <ruta-o-url>`.
  Si no, exporta los commits y calcula a mano: `git log --no-merges --reverse --format='%h,%cI,%s' > commits.csv`.
- [ ] **2.** Escribe **al menos cuatro fichas** con la [plantilla de ficha de métrica](../../plantillas/ficha-metrica.md): una de defectos,
  una de densidad, una de *cycle time* y una de *lead time*. Si el proyecto tiene incidencias o un backlog con fechas, úsalas para que el
  *lead time* empiece cuando **se pidió** el cambio.
- [ ] **3.** **Valida los datos** antes de interpretar: ¿las fechas cubren todo el periodo del proyecto? ¿Hay commits en lote? Si no son válidos,
  escribe una observación como la OBS-01.
- [ ] **4.** Adapta el [checklist de aseguramiento](../../plantillas/checklist-aseguramiento.md) ([CSV](../../plantillas/csv/checklist-aseguramiento.csv))
  y haz **una revisión** de un documento de gestión del proyecto auditado con la [plantilla de acta de revisión](../../plantillas/acta-revision.md).
- [ ] **5.** Haz **una inspección** de 30 a 60 líneas de código crítico (donde se guarda dinero, stock o permisos) con la
  [plantilla de acta de inspección](../../plantillas/acta-inspeccion.md) y su [registro de defectos en CSV](../../plantillas/csv/registro-defectos-inspeccion.csv).

**🛠️ Ruta de desarrollo.** Defines **cómo vas a medir** y **cómo vas a asegurar** la calidad de lo que construirás.

- [ ] **1.** Define tus fichas en modo **plan** con la [plantilla de ficha de métrica](../../plantillas/ficha-metrica.md): de dónde saldrá cada
  dato (por ejemplo, fecha de creación y de cierre de cada incidencia en GitHub Issues), con qué frecuencia y qué umbral se comprometen a cumplir.
- [ ] **2.** Acuerden desde hoy las **reglas que harán válidas** sus métricas: commits pequeños y frecuentes, un prefijo para correcciones
  (por ejemplo `Corrige:`) y pull requests enlazados a su incidencia. Son las recomendaciones del §5 del reporte del caso guía.
- [ ] **3.** Adapten el [checklist de aseguramiento](../../plantillas/checklist-aseguramiento.md) a sus artefactos y **apliquen** el checklist
  a lo que ya tienen: el acta del equipo y el mapa de procesos de la semana 1. Registren el resultado con la [plantilla de acta de revisión](../../plantillas/acta-revision.md).
- [ ] **4.** Programen en el calendario del equipo **una inspección** por cada módulo crítico que vayan a construir (planificación con fecha,
  moderador, lector y registrador); la primera la harán en cuanto tengan código.

**Evidencia que debe quedar en el repositorio de tu equipo:**

| Archivo | Contenido mínimo | Ruta |
|---|---|:---:|
| `proyecto/01-procesos/metricas-proceso/fichas-metricas.md` | 4 o más fichas completas, con umbral y limitación | Ambas |
| `proyecto/01-procesos/metricas-proceso/reporte-metricas-proceso.md` y `datos/*.csv` | Valores calculados, lectura con umbral y validez de los datos | Auditoría |
| `proyecto/01-procesos/aseguramiento/checklist-aseguramiento.md` y `.csv` | Ítems con pregunta de verificación y a qué aplican | Ambas |
| `proyecto/01-procesos/aseguramiento/acta-revision-01.md` | Ítems valorados con evidencia, observaciones con severidad, decisión | Ambas |
| `proyecto/01-procesos/aseguramiento/acta-inspeccion-01.md` | Roles, defectos registrados, métricas de la inspección y decisión de salida | Auditoría (desarrollo: la planificación) |
| `proyecto/00-equipo/problema-auditoria.md` | Planteamiento del problema (actividad autónoma) | Ambas |

## 🤝 Dinámica de equipo: «Inspección relámpago» (25 min)

**Objetivo:** vivir una inspección formal con roles reales y medirla. Se inspecciona un fragmento de **30 a 40 líneas** del código de su
proyecto (o, si aún no tienen código, `VentaServiceImpl.crear`, líneas 95–127, del caso guía).

| Rol | Quién | Qué hace |
|---|---|---|
| Moderador | 1 integrante | Cronometra, conduce y decide la salida |
| Lector | 1 integrante | Parafrasea el código bloque por bloque |
| Registrador | 1 integrante | Llena el registro de defectos en el CSV |
| Inspectores | 1 o 2 integrantes | Buscan defectos con los ítems de código del checklist (CA-04, CA-08 a CA-12) |
| Autor | Quien escribió el código (si está) | Responde preguntas; no defiende ni corrige durante la reunión |

1. **(3 min) Planificación.** El moderador elige el fragmento, anota el número de líneas y reparte los ítems del checklist.
2. **(7 min) Preparación individual.** Cada inspector lee en silencio y anota posibles defectos. Nadie habla.
3. **(10 min) Reunión.** El lector parafrasea; cuando alguien ve un defecto, lo dice en una frase y el registrador lo anota con
   ubicación, ítem, clase y severidad. Prohibido discutir **cómo** corregirlo.
4. **(5 min) Métricas y salida.** Calculen el esfuerzo, la densidad (defectos / líneas × 1000) y la tasa (líneas / horas de reunión).
   El moderador decide: aceptado, aceptado con correcciones o reinspección.

> [!TIP]
> Comparen su tasa con la de IN-01 (58.7 líneas por hora). Si la suya fue mucho más alta y encontraron pocos defectos, probablemente fueron
> demasiado rápido. Una inspección vale por lo que obliga a **mirar despacio**.

## 🆘 ¿Te atascaste?

<details>
<summary><b><code>historial.py</code> falla al clonar o tarda mucho</b></summary>

El script clona el repositorio público de LP2 en una carpeta temporal y necesita internet. Si la red de la sala está lenta, clona una sola
vez y pásale la ruta local: `git clone https://github.com/upeu271/271-LP2-corp-sales.git /tmp/lp2` y luego
`python3 herramientas/medicion/historial.py /tmp/metricas-s02 --repo /tmp/lp2`. El script usa las ramas `origin/semana-NN` si no existen en local.
</details>

<details>
<summary><b>El script dice «No existe la rama semana-01»</b></summary>

El repositorio que le pasaste con `--repo` no tiene ramas por semana. El script está hecho para la estructura de LP2. Para tu proyecto,
exporta el historial con `git log --no-merges --reverse --format='%h,%cI,%s'` y aplica las fórmulas de tus fichas en una hoja de cálculo.
</details>

<details>
<summary><b>El CSV se ve con caracteres raros en Excel</b></summary>

Los CSV están en UTF-8. En Excel usa *Datos → Desde texto/CSV* y elige «65001: Unicode (UTF-8)» con separador coma. En LibreOffice,
elige UTF-8 al abrir. No guardes el archivo con otra codificación: romperías el `diff` de reproducibilidad.
</details>

<details>
<summary><b>No sé qué umbral poner en mi ficha</b></summary>

No existe un umbral universal: el caso guía lo declara como «decisión del equipo auditor». Usa una de tres bases y escríbela en la ficha:
el **plan** (como MP-04: 7 días ± 20 %), una **meta** del Charter (por ejemplo, «0 ventas con stock insuficiente») o una **línea base**
medida antes. Lo que no vale es un umbral sin justificación.
</details>

<details>
<summary><b>No distingo revisión de inspección</b></summary>

Pregúntate tres cosas: ¿hubo **preparación individual** obligatoria? ¿Hubo **roles** fijos (moderador, lector, registrador)? ¿Se calcularon
**métricas** del propio proceso de revisión? Si las tres son sí, es una inspección. RV-01 fue una reunión de 40 minutos sin preparación
individual ni métricas: es una revisión. IN-01 tuvo las tres cosas.
</details>

## 🏅 Retos por niveles

### 🥉 Básico · La semana 9 a mano

Con `metricas-proceso.csv` y la punta de la semana 8 (17:24:22), calcula el *cycle time* y el *lead time* de la semana 9
(primer commit 17:31:44, último 17:43:56). Luego di qué lectura (🟢 🟡 🔴) le corresponde a cada uno según las fichas.

<details>
<summary>Pista</summary>

*Cycle time*: 17:43:56 − 17:31:44 = 12 min 12 s ≈ **12.2**. *Lead time*: 17:43:56 − 17:24:22 = 19 min 34 s ≈ **19.6**. Ambos 🔴: el *lead time*
está muy lejos del rango 8 064–12 096 min, y el *cycle time* muestra minutos donde debería haber días.
</details>

### 🥈 Intermedio · Rediseña la ficha MP-04

La limitación de MP-04 dice que el *lead time* debería empezar cuando **se pide** el cambio. El Equipo Puente tenía un Product Backlog en SW1.
Reescribe la ficha para que mida el *lead time* de cada historia de usuario: nueva fórmula, nueva fuente y nueva limitación.

<details>
<summary>Pista</summary>

La fórmula sería «fecha en que la historia se terminó − fecha en que entró al backlog». Pregúntate si el backlog de SW1 guarda esas fechas
o solo el Sprint al que pertenece cada historia. Si solo guarda el Sprint, tu unidad será «Sprints», no minutos, y eso también va en la limitación.
</details>

### 🥇 Avanzado · Aplica CA-04 al reporte, contra la fuente original

El checklist sirve para cualquier artefacto, también para los del Equipo Faro. El reporte de métricas dice que la semana 14 tiene **8 commits**,
**2 correcciones**, un *cycle time* de **28.0 min** y un *lead time* de **40.3 min**. Aplica **CA-04** (¿cada cifra coincide con su fuente?)
sin usar los CSV del equipo: ve directo al historial de LP2 con `git log --format=%cI` y recalcula. ¿Cumple, cumple parcialmente o no cumple?

<details>
<summary>Pista</summary>

```bash
git clone --bare https://github.com/upeu271/271-LP2-corp-sales.git /tmp/lp2.git
git -C /tmp/lp2.git log --no-merges --reverse --format='%h %cI %s' semana-13..semana-14
git -C /tmp/lp2.git log -1 --format=%cI semana-13
```

Cuenta los commits, mira la primera y la última fecha y resta la punta de `semana-13`. Para las correcciones, aplica a mano la regla de
`clasificacion-commits.json` a cada mensaje. Redacta tu valoración como lo haría Julia en un acta: ítem, valoración y evidencia (los comandos
y su salida).
</details>

## ✅ Autoevaluación

<details>
<summary><b>1. ¿Qué diferencia hay entre lead time y cycle time?</b></summary>

El ***cycle time*** mide el trabajo activo: desde que se **empieza** a trabajar hasta que se termina. El ***lead time*** mide desde que se
**pide** el cambio (en el caso guía, desde la entrega anterior) hasta que se entrega; incluye la espera. Por eso el *lead time* no debería ser menor.
</details>

<details>
<summary><b>2. ¿Por qué el lead time de 18.1 minutos del Sistema de Ventas no es válido?</b></summary>

Porque los 57 commits de LP2 ocurrieron en **8.6 horas** de un mismo día, aunque el plan era de 16 semanas (10 080 minutos por entrega).
El historial se registró en lote: el número describe cómo se **registró** el historial, no el ritmo del equipo. Se documentó como OBS-01,
con el criterio de 6.3.7 Medición (los datos deben ser válidos para la necesidad de información).
</details>

<details>
<summary><b>3. ¿Cuáles son los campos imprescindibles de una ficha de métrica y cuál se olvida más?</b></summary>

Propósito, pregunta, fórmula, unidad, fuente de datos, frecuencia, umbral y **limitación**. La limitación es la que más se olvida y la que
dice cuándo **no** confiar en el número (por ejemplo, MP-02 solo cuenta los defectos que alguien corrigió).
</details>

<details>
<summary><b>4. ¿Qué tiene una inspección que no tiene una revisión, y qué encontró IN-01?</b></summary>

Preparación individual obligatoria, roles fijos (moderador, lector, registrador, inspectores, autor), métricas del propio proceso y una
decisión de salida con seguimiento. IN-01 encontró 5 defectos en 44 líneas; el mayor, **IN-01-D1**, es una actualización perdida del stock con
ventas simultáneas que contradice el objetivo OE-2 del Charter.
</details>

<details>
<summary><b>5. Si el sistema tiene 124 pruebas automatizadas que pasan, ¿por qué no detectaron IN-01-D1?</b></summary>

Porque las pruebas verifican los casos que alguien pensó, y ninguna ejecuta ventas **concurrentes** (`VentaRollbackIT` es secuencial: es el
defecto IN-01-D2). La inspección obliga a preguntar «¿y si dos personas ejecutan esto al mismo tiempo?» en cada línea. Pruebas e
inspecciones se complementan; ninguna reemplaza a la otra.
</details>

## 🏠 Actividad autónoma (1 h)

**Determinar el problema a resolver.**

Con lo que encontraron en las semanas 1 y 2, escriban el planteamiento del problema de su proyecto con la
[plantilla de problema de la auditoría](../../plantillas/problema-auditoria.md). Modelo: el
[problema del Equipo Faro](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-02/proyecto/00-equipo/problema-auditoria.md).

Entrega en el repositorio de tu equipo `proyecto/00-equipo/problema-auditoria.md` con:

- [ ] **Situación**: la organización, quién decide y qué decisión debe tomar (en el caso: Rosa decide si lleva el sistema a una segunda tienda).
- [ ] **Problema** en un solo párrafo, que diga qué **falta** (una evaluación objetiva, un proceso definido…) y no qué solución quieren.
- [ ] **Síntomas con evidencia**: al menos **cuatro**, cada uno con enlace a un artefacto de las semanas 1 o 2 (mapa de procesos, reporte de
  métricas, acta de revisión, acta de inspección).
- [ ] **Preguntas** de la auditoría o del desarrollo, una por unidad del curso (procesos, producto, madurez) y una de decisión.
- [ ] **Qué NO es** el problema: al menos dos límites de alcance.
- [ ] Ruta de desarrollo: el problema es el de la **organización** que usará su sistema, y los síntomas salen de la entrevista con el patrocinador.

## 🏁 Cierre

**Ya sé hacer…**

- [ ] Ejecutar `historial.py`, comprobar que el resultado es reproducible con `diff` y leer sus tres CSV.
- [ ] Escribir una ficha de métrica con propósito, fórmula, fuente, umbral y limitación.
- [ ] Explicar la diferencia entre *lead time* y *cycle time*, y calcular ambos a mano.
- [ ] Detectar una métrica engañosa validando su fuente, y registrarla como observación.
- [ ] Distinguir checklist, revisión e inspección; nombrar los roles de una inspección y calcular sus métricas.
- [ ] Plantear el problema que resolverá mi auditoría o mi desarrollo, con síntomas respaldados por evidencia.

**Guarda tu avance:**

```bash
git switch -c semana-02-metricas-aseguramiento
git add proyecto/00-equipo proyecto/01-procesos
git commit -m "Agrega fichas de métricas, checklist, actas de revisión e inspección y el problema"
git push -u origin semana-02-metricas-aseguramiento   # luego abre el pull request en GitHub
```

**La próxima semana:** pasas de la 12207 a la **ISO/IEC 29110**, la norma para entidades muy pequeñas, y su proceso de **Gestión del Proyecto**
(PM). Con el problema que escribiste hoy formularás el **Project Charter** del semestre; tus fichas de métricas y tu checklist serán su
sección de seguimiento y calidad.
