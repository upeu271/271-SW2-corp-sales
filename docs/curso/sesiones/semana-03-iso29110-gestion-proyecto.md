# Semana 3 · ISO/IEC 29110: Gestión del Proyecto

<!-- gen:encabezado -->
| Unidad | Semana | Fechas | Rama de inicio | Rama de llegada | Tiempo total |
|---|:---:|---|---|---|---|
| 1. Calidad en los procesos de desarrollo de software | 3 de 16 | 29/03–04/04/2027 | [`semana-02`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-02) | [`semana-03`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-03) | 4 h académicas (2 h teoría + 2 h práctica) + 1 h autónoma |
<!-- /gen:encabezado -->

<!-- gen:meditacion -->
## 🙏 Meditación (3–5 min) · Calcular antes de construir

**Dimensión del carácter:** Ejecución

**Lectura:** Lucas 14:28-30

**Idea central del pasaje:** Jesús pone el ejemplo de alguien que quiere levantar una torre: lo sensato es sentarse primero a calcular el costo y ver si alcanza para terminarla. Quien pone los cimientos sin hacer esa cuenta se queda a medias y se expone a la burla de los demás.

Hoy aprenderás que la ISO/IEC 29110 empieza la gestión de un proyecto con una actividad muy parecida a la de ese constructor: sentarse, leer el enunciado de trabajo y calcular. ¿Cuántas tareas son? ¿Quién hace cada una? ¿Cuántas horas tenemos de verdad? ¿Qué puede salir mal? El Equipo Faro hizo esa cuenta y obtuvo 400 horas-persona y cinco riesgos antes de medir una sola línea de código. Planificar no es burocracia ni desconfianza: es respeto por el trabajo que viene y por las personas que dependen de él. Pero el pasaje también enseña algo sobre la ejecución: el constructor no calcula una vez y se olvida. Cada semana el equipo compara lo planificado con lo real, como cuando descubrió que ya iba 6 horas por encima. Ejecutar con carácter es terminar lo que empiezas, y para terminar hay que saber, a tiempo, cuánto te falta.

**Para dialogar:** ¿Qué proyecto (académico o personal) dejaste a medias por no calcular bien el costo al inicio? ¿Qué cuenta habrías hecho distinta?

**Aplicación práctica:** Esta semana anota cada día, en dos minutos, las horas reales que dedicas al proyecto del curso y compáralas el domingo con las que planificaste.

<sub>Esta meditación forma parte de las [16 meditaciones del curso](../../meditaciones.md).</sub>
<!-- /gen:meditacion -->

## 🎯 Meta de hoy

En las semanas 1 y 2 miraste los procesos del Sistema de Ventas **desde fuera**: el mapa de la 12207 y las métricas de proceso.
Hoy te toca **gestionar tu propio proyecto** con una norma pensada para equipos pequeños como el tuyo: la **ISO/IEC 29110**,
proceso de **Gestión del Proyecto** (PM) del perfil Básico.

Al terminar la sesión, tu equipo tendrá en su repositorio **tres productos de trabajo** de la 29110:

1. El **enunciado de trabajo**: qué pide el cliente, qué se entrega, qué queda fuera y con qué restricciones. Es la entrada de PM.1.
2. El **plan del proyecto**: roles, tareas, calendario, esfuerzo, riesgos, control de versiones y entrega. Es la salida de PM.1.
3. El **registro del estado de avance**: lo planificado frente a lo real, semana a semana, con su evaluación. Es lo que alimenta PM.2 y PM.3.

¿Para qué sirve? El producto de la Unidad 1 es un **Project Charter fundamentado en la 12207 y la 29110**. El Charter de la próxima semana
resume, en una página que firma el patrocinador, lo que hoy dejas planificado: sin enunciado y sin plan, el Charter es una lista de deseos.

## 🔥 Reto de arranque

Caso **hipotético** (lo armamos para la clase), pero muy común en equipos pequeños:

> Tres egresados aceptan hacer el sistema de pedidos de una panadería. El acuerdo es un mensaje de WhatsApp: «un sistema para tomar pedidos,
> lo necesito en dos meses». No escriben qué incluye ni cómo se aceptará. Trabajan mucho y nadie anota horas. En la semana 6 la dueña pregunta
> por el reparto a domicilio, que **ella** daba por incluido. El equipo hace cuentas por primera vez: lleva el doble de horas de las que
> imaginaba y le falta la mitad del trabajo. Nadie sabe desde cuándo van atrasados.

En parejas, durante **6 minutos**:

1. ¿En qué **momento exacto** se pudo evitar la discusión del reparto a domicilio? ¿Con qué documento?
2. ¿En qué semana se habría notado el atraso si alguien hubiera comparado horas planificadas y reales cada semana?
3. Si fueran la dueña, ¿qué tendría que haber **firmado** para que la entrega tuviera un final claro?

> [!NOTE]
> Las tres respuestas son productos de trabajo de la ISO/IEC 29110: el **enunciado de trabajo** (qué incluye y qué no), el **registro del estado
> de avance** evaluado cada semana (PM.2 y PM.3) y el **registro de aceptación** del cierre (PM.4). Hoy verás cómo el Equipo Faro los usa
> en su propio proyecto y descubrirás que, a la semana 3, ya va **6 horas por encima** de lo planificado.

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

### ¿Por qué existe la ISO/IEC 29110?

Normas como la 12207 (43 procesos) o modelos como CMMI se pensaron para organizaciones con muchos proyectos y personas dedicadas a la calidad.
La mayoría de las empresas de software del mundo son **muy pequeñas**: un puñado de personas, un solo producto, sin un área de procesos.
Para ellas aplicar la 12207 completa es como usar el manual de un aeropuerto para organizar un taxi. La ISO/IEC 29110 toma lo esencial y lo
convierte en **dos procesos** y una lista corta de productos de trabajo.

| Dato | Valor | Confianza (ver [fuentes](../fuentes.md)) |
|---|---|---|
| Qué es una **VSE** (*Very Small Entity*, entidad muy pequeña) | Empresa, organización, departamento o proyecto de **hasta 25 personas** | Verificado |
| Visión general de la serie | **ISO/IEC 29110-1-1:2024**, *Overview* | Verificado |
| Guía del perfil Básico | **ISO/IEC 29110-5-1-2:2025**, *Software engineering guidelines for the generic Basic profile*; reemplaza al informe técnico (TR) de 2011 | Verificado |
| Perfiles de la serie | **Entry** (de entrada), **Basic** (Básico), **Intermediate** (Intermedio) y **Advanced** (Avanzado); el Básico es el segundo | Verificado |
| A quién se dirige el perfil Básico | VSE que desarrolla **un solo producto** con **un solo equipo**, sin software crítico de seguridad, con un acuerdo externo o interno | Verificado |
| En el Perú | El TR 29110-5-1-2 fue traducido al español y adoptado como norma técnica peruana | Verificado (secundaria); el código de la NTP queda PENDIENTE |

> [!WARNING]
> Desde 2025 la parte 5-1-2 ya no es un *Technical Report* sino una **norma internacional**, y su título ya no dice «Management and engineering guide».
> Si citas el TR de 2011, di que es la edición anterior.

### Dos procesos: gestionar y construir

El perfil Básico tiene solo dos procesos. En la edición 2025 son la cláusula 6 y la cláusula 7. Los nombres de las actividades se verificaron en
fuentes secundarias basadas en el TR de 2011 (Laporte, O'Connor y García Paucar, 2015); los nombres en español son traducción del curso.

| Proceso | Para qué | Actividades |
|---|---|---|
| **PM** · Gestión del Proyecto (*Project Management*) | Llevar el proyecto de forma sistemática para cumplir sus objetivos de calidad, tiempo y costo | PM.1 Planificación del proyecto · PM.2 Ejecución del plan del proyecto · PM.3 Evaluación y control del proyecto · PM.4 Cierre del proyecto |
| **SI** · Implementación de Software (*Software Implementation*) | Analizar, diseñar, construir, integrar y probar el software según los requisitos | SI.1 Inicio de la implementación · SI.2 Análisis de requisitos del software · SI.3 Diseño arquitectónico y detallado · SI.4 Construcción del software · SI.5 Integración y pruebas del software · SI.6 Entrega del producto |

Hoy es PM; la próxima semana, SI.

### Las cuatro actividades de PM con sus entradas y salidas

Explicado con nuestras palabras, a partir de la descripción del perfil Básico en Laporte et al. (2015) y del caso guía:

| Actividad | Qué se hace | Entra | Sale | En el caso guía |
|---|---|---|---|---|
| **PM.1** Planificación del proyecto | Definir alcance, tareas, responsables, calendario, recursos, esfuerzo y riesgos; el **cliente revisa y acepta** el plan | Enunciado de trabajo | **Plan del proyecto** aceptado | Plan v1.0, aprobado por Rosa el 02/04/2027 |
| **PM.2** Ejecución del plan del proyecto | Hacer las tareas según el plan y **registrar el avance** | Plan del proyecto | **Registro del estado de avance** | `registro-seguimiento.csv`, una fila por tarea y semana |
| **PM.3** Evaluación y control del proyecto | Comparar lo real con lo planificado y decidir: seguir, corregir o replanificar | Plan + registro del estado de avance | Evaluación y acciones (si hacen falta) | +6 h (+8 %): menor al umbral del 10 %, se mantiene el plan |
| **PM.4** Cierre del proyecto | Entregar los productos finales y **obtener la aceptación** del cliente | Configuración del software (lo que construyó SI) | **Registro de aceptación** | Informe E-05 y acta firmada por Rosa (semana 16) |

Tres objetivos de PM que vale la pena memorizar: el plan se elabora **a partir del enunciado de trabajo** y lo **acepta el cliente**; el avance
se **monitorea contra el plan** y queda en el registro del estado de avance; las **solicitudes de cambio** se reciben y se analizan.

```mermaid
flowchart LR
    SOW["Enunciado de trabajo<br/>del cliente"] --> PM1["PM.1<br/>Planificación"]
    PM1 --> PLAN["Plan del proyecto<br/>aceptado por el cliente"]
    PLAN --> PM2["PM.2<br/>Ejecución del plan"]
    PLAN --> SI["Proceso SI<br/>SI.1 a SI.6"]
    PM2 --> REG["Registro del estado<br/>de avance"]
    REG --> PM3["PM.3<br/>Evaluación y control"]
    PM3 -- "desviación aceptable" --> PM2
    PM3 -. "desviación grande: replanificar" .-> PM1
    SI --> CONF["Configuración del software<br/>productos terminados"]
    CONF --> PM4["PM.4<br/>Cierre"]
    PM3 -- "proyecto terminado" --> PM4
    PM4 --> ACE["Registro de aceptación"]
```

> [!NOTE]
> PM y SI no van uno detrás del otro: **corren en paralelo**. El plan de PM.1 guía las actividades de SI (en SI.1 el equipo se compromete con el plan),
> y lo que SI termina vuelve a PM para el cierre. PM es el «tablero de control» y SI es «el motor».
> PENDIENTE: contrastar la lista completa de entradas y salidas de cada actividad con la cláusula 6 de la ISO/IEC 29110-5-1-2:2025 (la vista previa pública no llega a ese texto).

### Roles del perfil Básico

El perfil Básico define **siete roles**. Un rol no es una persona: una persona puede tener varios roles y un rol puede repartirse.

| Rol | Sigla | Responsabilidad, en corto |
|---|:---:|---|
| Cliente (*Customer*) | CUS | Entrega el enunciado de trabajo, acepta el plan y acepta el producto |
| Gerente del proyecto (*Project Manager*) | PM | Planifica, da seguimiento, evalúa, gestiona cambios y cierra |
| Líder técnico (*Technical Leader*) | TL | Dirige la parte técnica y apoya la planificación |
| Analista (*Analyst*) | — | Requisitos y análisis |
| Diseñador (*Designer*) | — | Diseño de la solución |
| Programador (*Programmer*) | — | Construcción y pruebas unitarias |
| Equipo de trabajo (*Work Team*) | — | Todos los que ejecutan las tareas |

PENDIENTE: verificar las siglas de Analista, Diseñador, Programador y Equipo de trabajo. La edición 2025 agrega roles condicionales
(por ejemplo, uno de pruebas en el Anexo B); sus nombres exactos aún no se verificaron.

### Productos de trabajo de PM

El perfil Básico usa **22 productos de trabajo** entre PM y SI (TR de 2011, verificado en fuente secundaria). Los que aparecen en el proceso PM:

| Producto de trabajo | ¿Lo tiene el Equipo Faro a la semana 3? |
|---|---|
| Enunciado de trabajo | ✅ `enunciado-trabajo.md` |
| Plan del proyecto | ✅ `plan-proyecto.md` |
| Registro del estado de avance | ✅ `registro-seguimiento.csv` y `seguimiento.md` |
| Repositorio del proyecto y respaldo del repositorio | ✅ el repositorio de GitHub; el respaldo está planificado (clon de Julia cada viernes) |
| Registro de reunión, resultados de verificación | Parcial: actas de revisión e inspección de la semana 2 |
| Registro de correcciones, solicitud de cambio | Todavía no hubo correcciones ni cambios |
| Configuración del software, registro de aceptación | Llegan en la semana 16 (PM.4) |

### Lo nuevo de la edición 2025

- Pasa de informe técnico a **norma internacional** y reformula muchas tareas para que se entiendan mejor.
- Agrega **tareas condicionales** para productos que el cliente pide de forma opcional (reemplazan la marca «Optional» del TR, que era ambigua).
- Agrega anexos: **A** proceso de soporte del producto, **B** tareas adicionales de pruebas, **C** accesibilidad, **D** seguridad, **E** paquetes de despliegue.
- Alinea sus términos con la ISO/IEC/IEEE 12207 y la ISO/IEC/IEEE 15289.

<!-- gen:enlaces -->
> [!TIP]
> **Explicación interactiva de la semana 3:** [ábrela en GitHub Pages](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-03/)
> o, si clonaste el repositorio, con doble clic en [`docs/interactivo/semana-03/index.html`](../../interactivo/semana-03/index.html).
<!-- /gen:enlaces -->

## 🛠️ Taller guiado: el caso guía

El Equipo Faro tiene una auditoría de 16 semanas por delante. También es un **proyecto**, con cliente (Rosa), entregables y riesgos, así que
se gestiona con la 29110. Todo lo de hoy está en la carpeta `proyecto/02-gestion-29110/` de la rama `semana-03`.

```bash
git fetch origin
git diff semana-02 semana-03 --stat -- proyecto/   # 4 archivos nuevos en 02-gestion-29110/
```

### Bloque A · El enunciado de trabajo (entrada de PM.1)

Abre [`enunciado-trabajo.md`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-03/proyecto/02-gestion-29110/enunciado-trabajo.md).
Lo recolectaron Fernanda y Julia a partir del problema de la auditoría de la semana 2.

- [ ] Ubica las partes: **cliente** (Rosa), **proveedor** (Equipo Faro), producto a entregar (informe de auditoría con plan de acción y sustentación)
  y **objetivo**: que Rosa decida, con información objetiva, si amplía el sistema a una segunda tienda y qué debe corregirse antes.
- [ ] Lee el **alcance** en dos columnas. Fíjate en tres exclusiones que evitan malentendidos como el de la panadería:

  | No incluye | ¿Qué discusión evita? |
  |---|---|
  | Certificación formal en la ISO/IEC 29110 | Que Rosa espere un «sello» |
  | Métricas de código del frontend Angular | Que se reclame por no medir el frontend (es una limitación declarada) |
  | Corrección de todos los defectos encontrados | Que el auditor termine programando el sistema del Equipo Puente |

- [ ] Revisa las **cuatro fuentes de información base**: código (`sistema-auditado/`), historial de LP2 (57 commits), artefactos de SW1 y entrevistas
  (Unidad 3). Esa es la «información base» que pide la actividad autónoma de hoy.
- [ ] Lee los **cinco entregables** con su semana y su criterio de aceptación:

  | ID | Entregable | Semana | Criterio de aceptación |
  |---|---|:---:|---|
  | E-01 | Project Charter de la auditoría | 4 (corregido en 5) | Aprobado por la patrocinadora y el docente |
  | E-02 | Evaluación de calidad del producto | 9 (control en 10) | Cada cifra reproducible con `medir.sh` |
  | E-03 | Checklists de auditoría llenos con evidencias | 12–14 | Cada valoración con su evidencia enlazada |
  | E-04 | Registro de hallazgos con impacto, riesgo y plan de acción | 15 | Cada hallazgo con criterio incumplido y evidencia |
  | E-05 | Informe final (APA 7, Word y PDF) y sustentación | 16 | Cumple la rúbrica del curso y APA 7 |

- [ ] Termina con las **restricciones y supuestos**: 16 semanas, independencia (no se tocan los artefactos del Equipo Puente), confidencialidad
  y un supuesto que puede fallar: el Equipo Puente responde en 3 días hábiles. Ese supuesto reaparece como riesgo RA-01 en el plan.

> [!IMPORTANT]
> **Punto de control A.** Toma el entregable E-02 y explica por qué «cada cifra reproducible con `medir.sh`» es un buen criterio de aceptación
> y «la evaluación está bien hecha» no lo sería. (Uno se comprueba con un sí o un no ejecutando un script; el otro depende de la opinión de quien revisa.)

### Bloque B · El plan del proyecto (salida de PM.1)

Abre [`plan-proyecto.md`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-03/proyecto/02-gestion-29110/plan-proyecto.md).
Lo elaboró Fernanda (gerente del proyecto), lo revisó Gabriel (líder técnico) y lo **aprobó Rosa (cliente) el 02/04/2027**: así se cumple el
objetivo de PM.1 de que el cliente acepte el plan.

- [ ] Lee la nota del encabezado: las secciones siguen la guía del TR de 2011 y quedó un `PENDIENTE` para contrastarlas con la cláusula 9 de la 2025.
- [ ] Mira cómo el equipo **reinterpreta los roles** en un proyecto donde no se construye un sistema nuevo:

  | Rol 29110 | Quién | Qué hace en la auditoría |
  |---|---|---|
  | Cliente (CUS) | Rosa | Aprueba el plan y el Charter, recibe el informe y decide |
  | Gerente del proyecto (PM) | Fernanda | Planifica, da seguimiento, conduce entrevistas y cierra |
  | Líder técnico (TL) | Gabriel | Herramientas de medición, scripts y reportes |
  | Analista | Helena | Analiza procesos (12207, 29110, CMMI) y redacta los criterios de auditoría |
  | Diseñador | Iván | Diseña el modelo de calidad y la matriz de valoración (25010) |
  | Programador | Iván | Ejecuta las refactorizaciones de la semana 8 con las pruebas en verde |
  | Equipo de trabajo | Los cinco | Revisión cruzada de todos los productos |

  Julia queda con un rol de apoyo que la 29110 no nombra (registro de evidencias y formato APA 7). Está bien: la norma define roles mínimos, no prohíbe otros.
- [ ] Cuenta las tareas: son **16** (T-01 a T-16), **una por semana**, cada una con responsable, entregable y forma de verificarla.

  ```bash
  git show semana-03:proyecto/02-gestion-29110/plan-proyecto.md | grep -c "^| T-"     # 16
  ```

- [ ] Abre el diagrama de Gantt del plan en GitHub (se dibuja solo) y comprueba que están las 16 tareas (algunas agrupadas, como T-06 a T-09) y ubica los hitos E-01 (12/04), E-02 (17/05), E-03 (20/06), E-04 (24/06) y E-05 (30/06, el día de la sustentación).
- [ ] Rehaz el cálculo del **esfuerzo**: 5 personas × (2 h de práctica + 1 h autónoma + 2 h de equipo) × 16 semanas = 5 × 5 × 16 = **400 horas-persona**.
  El plan (§5) lo reparte en **25 horas-persona por tarea** (400 ÷ 16): contra esa cifra compara el registro de seguimiento.
- [ ] Revisa los **riesgos** y su exposición (probabilidad × impacto, escala de 1 a 5):

  | ID | Riesgo | Prob. | Impacto | Exposición |
  |---|---|:---:|:---:|:---:|
  | RA-01 | El Equipo Puente no responde a tiempo las solicitudes de evidencia | 3 | 4 | **12** |
  | RA-02 | Una herramienta de medición no se puede ejecutar (JDK, Docker) | 3 | 3 | 9 |
  | RA-03 | Sesgo del auditor: juzgar sin evidencia | 2 | 5 | 10 |
  | RA-04 | La refactorización rompe el sistema | 2 | 4 | 8 |
  | RA-05 | Falta de tiempo en las semanas de evaluación | 4 | 3 | **12** |

  ```bash
  git show semana-03:proyecto/02-gestion-29110/plan-proyecto.md | grep "^| RA-" | awk -F'|' '{print $2, $6}'
  ```

- [ ] Cierra con las secciones 7 a 9: **control de versiones** (una rama por semana, commits en imperativo, respaldo cada viernes),
  **instrucciones de entrega** (informe en Word y PDF, sustentación el 30/06/2027, acta firmada) y **seguimiento**, que incluye el **criterio de control** de PM.3:
  se replanifica si la desviación acumulada del esfuerzo **supera el 10 %** de las horas planificadas a la fecha o si un entregable se atrasa **más de una semana**.

> [!IMPORTANT]
> **Punto de control B.** RA-01 y RA-05 empatan con exposición 12. Si solo pudieras atender uno esta semana, ¿cuál eliges y por qué?
> Pista: mira cuál de los dos tiene una respuesta que se puede empezar **hoy** y cuál depende de otro equipo.

### Bloque C · El registro de seguimiento y la evaluación PM.3

Abre [`registro-seguimiento.csv`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-03/proyecto/02-gestion-29110/registro-seguimiento.csv)
y [`seguimiento.md`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-03/proyecto/02-gestion-29110/seguimiento.md).
Julia registra (PM.2) y Fernanda evalúa cada miércoles (PM.3).

- [ ] Lee las tres filas del registro:

  | Semana | Tarea | Plan (h) | Real (h) | Desviación | Causa |
  |:---:|---|:---:|:---:|:---:|---|
  | 1 | T-01 Conformar el equipo y mapear procesos 12207 | 25 | 27 | +2 h | Buscar evidencias en dos repositorios tomó más de lo previsto |
  | 2 | T-02 Medir el proceso e instrumentar el aseguramiento | 25 | 30 | +5 h | El historial de LP2 obligó a definir reglas de clasificación de commits |
  | 3 | T-03 Formular el enunciado de trabajo y el plan | 25 | 24 | −1 h | — |

- [ ] Calcula tú la desviación acumulada con la terminal (columnas 6 y 7 del CSV):

  ```bash
  git show semana-03:proyecto/02-gestion-29110/registro-seguimiento.csv \
    | awk -F, 'NR>1 {p+=$6; r+=$7} END {printf "plan=%d real=%d desv=%+d h (%+.0f %%)\n", p, r, r-p, (r-p)*100/p}'
  # plan=75 real=81 desv=+6 h (+8 %)
  ```

- [ ] Compara con el estado que reporta `seguimiento.md` al 02/04/2027, tras la aprobación del plan: **3 de 16 tareas terminadas**, 75 h planificadas, 81 h reales, **+6 h (+8 %)**.
- [ ] Lee la **evaluación PM.3**: la desviación es menor al **10 %** que fija el criterio de control del plan (§9); la causa principal (+5 h en T-02) ya quedó
  resuelta en `clasificacion-commits.json` y no se repetirá. Decisión: **se mantiene el plan**.
- [ ] Haz el ejercicio de control: ¿cuántas horas reales podría tomar T-04 (plan 25 h) sin superar el umbral? Con 4 tareas el plan acumulado es 100 h
  y el 10 % son 10 h; ya se llevan +6 h, así que T-04 podría tomar como máximo **29 h** (desviación +10 %, que no *supera* el umbral). Con 30 h
  la desviación sería +11 % y habría que replanificar. Pruébalo en el tablero de la explicación interactiva.

> [!IMPORTANT]
> **Punto de control C.** El criterio de control del plan (§9) tiene **dos** condiciones. Imagina que en la semana 5 la desviación acumulada es solo +4 %,
> pero el Charter corregido (E-01 v1.1) se entrega 8 días tarde. ¿Qué decide PM.3? (Replanificar: se cumple la segunda condición. Por eso el criterio
> se escribe en PM.1, antes de ver los datos, y no se inventa durante la evaluación.)

## 🚀 Ahora tu proyecto

Hoy produces los tres productos de PM para **tu** proyecto. Usen las plantillas de la semana:
[enunciado de trabajo](../../plantillas/enunciado-trabajo.md), [plan del proyecto 29110](../../plantillas/plan-proyecto-29110.md) y
[registro de seguimiento](../../plantillas/registro-seguimiento.md) (con su [CSV vacío](../../plantillas/csv/registro-seguimiento.csv)).

**🔎 Ruta de auditoría.** Su proyecto es **la auditoría misma**, como el Equipo Faro.

- [ ] **1.** Escriban el enunciado de trabajo con su patrocinador como cliente. Tomen el problema de la semana 2 como punto de partida y
  recolecten las fuentes de información base (código, historial, gestión, entrevistas) con su enlace o su forma de acceso.
- [ ] **2.** Escriban el plan: asignen los siete roles (reinterpretados como en el caso guía), las 16 tareas con responsable y verificación,
  el esfuerzo con su cálculo y al menos cinco riesgos con exposición.
- [ ] **3.** Abran el registro de seguimiento y llenen las filas de las semanas 1 a 3 con sus horas **reales** (no las inventen: si no las anotaron,
  estímenlas y escriban «estimado» en la columna de desviación).
- [ ] **4.** Escriban en el plan el **umbral de desviación** que aceptarán sin replanificar y hagan la primera evaluación PM.3.

**🛠️ Ruta de desarrollo.** Su proyecto es el **sistema** que van a construir; los roles 29110 se usan tal como los define la norma.

- [ ] **1.** Pidan al patrocinador la información base y escriban el enunciado de trabajo: necesidad, producto, alcance (incluye / no incluye),
  entregables con criterio de aceptación y restricciones.
- [ ] **2.** Escriban el plan: Cliente, Gerente del proyecto, Líder técnico, Analista, Diseñador, Programador y Equipo de trabajo con nombre;
  tareas organizadas según las actividades SI.1 a SI.6 (las detallarán la próxima semana); calendario, esfuerzo y riesgos del producto
  **y** del proyecto.
- [ ] **3.** Definan la estrategia de control de versiones (ramas, revisiones por pull request, respaldo) y cómo se entregará el software.
- [ ] **4.** Abran el registro de seguimiento con las tareas de las semanas 1 a 3 y fijen el umbral de control.

**Evidencia que debe quedar en el repositorio de tu equipo:**

| Archivo | Contenido mínimo | Ruta |
|---|---|:---:|
| `proyecto/02-gestion-29110/enunciado-trabajo.md` | Cliente, proveedor, producto, objetivo, alcance incluye/no incluye, fuentes de información base, entregables con criterio de aceptación, restricciones y supuestos | Ambas |
| `proyecto/02-gestion-29110/plan-proyecto.md` | Roles 29110, tareas con responsable y verificación, Gantt, recursos, esfuerzo con cálculo, riesgos con exposición, control de versiones, entrega, **umbral de control** y aprobación del cliente | Ambas |
| `proyecto/02-gestion-29110/registro-seguimiento.csv` | Una fila por tarea y semana, con horas planificadas y reales | Ambas |
| `proyecto/02-gestion-29110/seguimiento.md` | Estado a la fecha, desviación acumulada en horas y en % y la evaluación PM.3 con su decisión | Ambas |

## 🤝 Dinámica de equipo: «La reunión de aprobación del plan» (25 min)

**Objetivo:** vivir PM.1 como pasa en la realidad: el plan no está listo hasta que el **cliente** lo acepta. Se juega con el plan de su equipo
(o con el del caso guía, si aún no tienen el suyo).

| Rol | Quién | Qué hace |
|---|---|---|
| Cliente (CUS) | 1 integrante | Hace de patrocinador exigente: pregunta por alcance, fechas, costo y qué pasa si algo falla |
| Gerente del proyecto (PM) | 1 integrante | Presenta el plan y responde; puede comprometer cambios, no inventar cifras |
| Líder técnico (TL) | 1 integrante | Responde lo técnico: herramientas, esfuerzo de las tareas difíciles |
| Analista y diseñador | 1 integrante | Defiende el alcance: lo que entra y lo que no |
| Secretario (equipo de trabajo) | 1 integrante | Escribe el registro de reunión: preguntas, respuestas y cambios acordados |

1. **(3 min)** El cliente lee en silencio el enunciado y el plan y prepara **cinco preguntas**, al menos una de cada tipo: alcance, calendario,
   esfuerzo, riesgo y aceptación.
2. **(12 min)** Reunión. El PM presenta en 2 minutos; luego el cliente pregunta. Cada respuesta debe señalar **una sección del plan**. Si no existe,
   el secretario anota un cambio al plan.
3. **(5 min)** El cliente decide: **aprueba**, **aprueba con cambios** o **no aprueba**, y lo justifica.
4. **(5 min)** El equipo aplica los cambios y sube la nueva versión del plan con el registro de reunión.

> [!TIP]
> Un buen cliente no es el que aprueba rápido, sino el que encuentra la pregunta que el plan no responde. En el caso guía,
> ¿qué pasa si Rosa pregunta «¿y si el Equipo Puente no les entrega nada?»? La respuesta está en RA-01.

## 🆘 ¿Te atascaste?

<details>
<summary><b>¿Cuál es la diferencia entre el enunciado de trabajo y el plan del proyecto?</b></summary>

El enunciado lo «dicta» el **cliente**: qué necesita, qué espera recibir y con qué límites. El plan lo escribe el **equipo** para responder a ese
enunciado: quién hace qué, cuándo, con cuánto esfuerzo y qué riesgos ve. Por eso el enunciado es la **entrada** de PM.1 y el plan, su **salida**.
Si tu plan contradice al enunciado (por ejemplo, entregas algo que el enunciado excluye), uno de los dos está mal.
</details>

<details>
<summary><b>En una auditoría no hay programador. ¿Dejo el rol vacío?</b></summary>

No. Reinterprétalo y explícalo, como el caso guía: el «programador» es quien hace las refactorizaciones demostrativas; el «diseñador», quien diseña
el modelo de calidad. Si de verdad un rol no tiene contenido en tu proyecto, escríbelo con su justificación. Un rol sin dueño y sin explicación
es una pregunta segura del docente.
</details>

<details>
<summary><b>No anotamos las horas de las semanas 1 y 2</b></summary>

Estímenlas con lo que sí tienen (fechas de commits, actas, mensajes del grupo) y márquenlas como **estimadas** en el registro. Desde hoy, anoten
horas reales cada semana. Un registro honesto con dos filas estimadas vale más que uno «perfecto» inventado: si un auditor lo compara con los
commits, lo descubrirá.
</details>

<details>
<summary><b>¿Cómo calculo el porcentaje de desviación?</b></summary>

Desviación % = (horas reales acumuladas − horas planificadas acumuladas) ÷ horas planificadas acumuladas × 100. Usa las tareas que ya tienen
horas reales. En el caso guía: (81 − 75) ÷ 75 × 100 = 8 %. No dividas entre las 400 h del proyecto completo: eso esconde el atraso.
</details>

<details>
<summary><b>El Gantt en Mermaid no se dibuja</b></summary>

Revisa tres cosas: que la primera línea sea `gantt`, que `dateFormat YYYY-MM-DD` coincida con tus fechas y que cada tarea tenga un identificador
único si la usas en `after`. Un carácter `:` o `#` dentro del nombre de la tarea también rompe el diagrama. Copia el bloque del plan del caso
guía y cámbialo de a poco.
</details>

<details>
<summary><b>¿Necesitamos certificarnos en la ISO/IEC 29110?</b></summary>

No. El curso usa la norma como **guía** y como **criterio de auditoría**. La certificación es un proceso formal con un organismo evaluador.
El caso guía lo deja escrito en el enunciado de trabajo: «No incluye: certificación formal en la ISO/IEC 29110».
</details>

## 🏅 Retos por niveles

### 🥉 Básico · Entradas y salidas de memoria

Sin mirar, dibuja el flujo PM.1 → PM.2 → PM.3 → PM.4 y escribe sobre cada flecha el producto de trabajo que pasa. Agrega dónde se conecta SI.

<details>
<summary>Pista</summary>

Enunciado de trabajo → PM.1 → plan del proyecto → PM.2 → registro del estado de avance → PM.3 → (vuelve a PM.2, o a PM.1 si hay que replanificar)
→ PM.4 → registro de aceptación. El plan baja a SI y la configuración del software sube de SI a PM.4. Compáralo con el diagrama de la explicación interactiva.
</details>

### 🥈 Intermedio · ¿Cuándo replanificar?

Imagina que T-04 tomó 32 h. Calcula la nueva desviación acumulada y redacta la evaluación PM.3 que escribiría Fernanda: causa, decisión y acción.

<details>
<summary>Pista</summary>

Plan acumulado: 4 × 25 = 100 h. Real: 81 + 32 = 113 h. Desviación: +13 h, **+13 %**, por encima del 10 %. Una evaluación buena no dice solo
«replanificar»: dice **qué** se replanifica (¿se reduce el alcance de una tarea? ¿se redistribuyen horas de la semana 5?) y quién debe aprobarlo
(el cliente, si cambia un entregable).
</details>

### 🥇 Avanzado · Audita el plan del Equipo Faro

Revisa el plan del caso guía como si fueras el auditor: busca al menos **dos** cosas que un cliente exigente o un auditor observaría
(algo que no se pueda medir, una respuesta a un riesgo que no se pueda verificar, una tarea demasiado grande para controlarla). Para cada una, cita la sección y propone la corrección.

<details>
<summary>Pista</summary>

Pregúntate si el registro de seguimiento permite comprobar **las dos** condiciones del criterio de control (¿tiene una columna con la fecha
comprometida de cada entregable?), si las barras agrupadas del Gantt (T-06 a T-09, T-12 a T-14) dejan ver el atraso de una tarea y si la respuesta
de RA-05 («el informe se llena desde la semana 3») se puede verificar con algún archivo. Escribe cada observación como un hecho con evidencia, no como opinión.
</details>

## ✅ Autoevaluación

<details>
<summary><b>1. ¿Qué es una VSE y qué perfil de la 29110 usa el curso?</b></summary>

Una entidad muy pequeña (empresa, organización, departamento o proyecto) de **hasta 25 personas**. El curso usa el perfil **Básico**
(el segundo de cuatro: Entry, Basic, Intermediate y Advanced), descrito en la ISO/IEC 29110-5-1-2:2025, pensado para un solo equipo que desarrolla un solo producto.
</details>

<details>
<summary><b>2. Nombra las cuatro actividades de PM y el producto de trabajo principal que sale de PM.1 y de PM.2.</b></summary>

PM.1 Planificación del proyecto, PM.2 Ejecución del plan del proyecto, PM.3 Evaluación y control del proyecto y PM.4 Cierre del proyecto.
De PM.1 sale el **plan del proyecto** (aceptado por el cliente); de PM.2, el **registro del estado de avance**.
</details>

<details>
<summary><b>3. ¿Cómo se relacionan los procesos PM y SI?</b></summary>

Corren en paralelo. El plan del proyecto (PM.1) guía las actividades de SI, y en SI.1 el equipo se compromete con él. Lo que SI produce
(la configuración del software) vuelve a PM.4 para entregarlo y obtener la aceptación del cliente.
</details>

<details>
<summary><b>4. ¿Cuál es la desviación del Equipo Faro a la semana 3 y qué decidió en PM.3?</b></summary>

75 h planificadas y 81 reales: **+6 h, +8 %**. Como es menor al umbral del 10 %, **mantiene el plan**. La causa principal (+5 h en T-02)
quedó resuelta con las reglas de `clasificacion-commits.json`.
</details>

<details>
<summary><b>5. ¿Cómo reinterpreta el Equipo Faro los roles de la 29110 en una auditoría?</b></summary>

Rosa es la cliente; Fernanda, gerente del proyecto; Gabriel, líder técnico (herramientas de medición); Helena, analista (procesos y criterios);
Iván, diseñador (modelo de calidad) y programador (refactorizaciones); los cinco son el equipo de trabajo. Julia tiene un rol de apoyo que la norma
no nombra: evidencias y APA 7.
</details>

## 🏠 Actividad autónoma (1 h)

**Recolección de la información base (enunciado de trabajo).**

Entrega en el repositorio de tu equipo:

- [ ] `proyecto/02-gestion-29110/enunciado-trabajo.md` completo, con la tabla de **fuentes de información base**: para cada fuente, qué aporta y
  el enlace o la forma de acceso (ruta de auditoría: código, historial, gestión y entrevistas; ruta de desarrollo: entrevista con el patrocinador,
  documentos del proceso actual, ejemplos de datos).
- [ ] Al menos **una conversación** con el patrocinador (presencial o virtual) resumida en un registro de reunión de media página: fecha, asistentes,
  preguntas y respuestas, acuerdos.
- [ ] La sección **«No incluye»** con al menos tres exclusiones que el patrocinador haya confirmado.
- [ ] Tus horas de la semana anotadas en `registro-seguimiento.csv`.

## 🏁 Cierre

**Ya sé hacer…**

- [ ] Explicar qué es una VSE, por qué existe la ISO/IEC 29110 y qué partes y perfiles usa el curso.
- [ ] Nombrar los procesos PM y SI y las cuatro actividades de PM con sus entradas y salidas.
- [ ] Escribir un enunciado de trabajo con alcance, entregables y criterios de aceptación verificables.
- [ ] Armar un plan del proyecto con roles 29110, tareas, Gantt, esfuerzo y riesgos con exposición.
- [ ] Calcular la desviación acumulada del esfuerzo y decidir en PM.3 si se mantiene el plan o se replanifica.

**Guarda tu avance:**

```bash
git switch -c semana-03-gestion-29110
git add proyecto/02-gestion-29110
git commit -m "Agrega el enunciado de trabajo, el plan del proyecto y el registro de seguimiento 29110"
git push -u origin semana-03-gestion-29110   # luego abre el pull request en GitHub
```

**La próxima semana:** pasas del tablero de control al motor. Verás el proceso de **Implementación de Software** (SI.1 a SI.6) de la 29110,
diseñarás con él el proceso de trabajo de tu equipo y elaborarás el **Project Charter** (E-01), que resume en una página el enunciado y el plan de hoy.
