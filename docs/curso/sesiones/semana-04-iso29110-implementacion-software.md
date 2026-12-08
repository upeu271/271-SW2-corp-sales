# Semana 4 · ISO/IEC 29110: Implementación de Software (ingeniería)

<!-- gen:encabezado -->
| Unidad | Semana | Fechas | Rama de inicio | Rama de llegada | Tiempo total |
|---|:---:|---|---|---|---|
| 1. Calidad en los procesos de desarrollo de software | 4 de 16 | 05/04–11/04/2027 | [`semana-03`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-03) | [`semana-04`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-04) | 4 h académicas (2 h teoría + 2 h práctica) + 1 h autónoma |
<!-- /gen:encabezado -->

<!-- gen:meditacion -->
## 🙏 Meditación (3–5 min) · Sobre la roca, antes de la lluvia

**Dimensión del carácter:** Ejecución

**Lectura:** Mateo 7:24-27

**Idea central del pasaje:** Jesús compara a quien escucha sus palabras y las practica con alguien que edifica su casa sobre la roca, y a quien solo las escucha con alguien que edifica sobre la arena. Las dos casas se ven iguales hasta que llegan la lluvia, los ríos y el viento: entonces se nota cuál tenía fundamento.

Desde afuera, un Charter bien redactado y uno improvisado se parecen: tienen objetivos, alcance y tablas. La diferencia aparece cuando llega la tormenta: la primera medición que sale en rojo, el patrocinador que pregunta «¿y cómo sé que esto se cumplió?», la sustentación. El Equipo Faro decidió cavar hondo antes de levantar paredes: cada criterio tiene una métrica, una meta que puede fallar y un instrumento que cualquiera puede repetir. Y cuando la inspección dejó una fila en rojo, no movió la meta para salir bien en la foto. Ejecutar no es solo terminar a tiempo; es poner lo que sabes en práctica, aunque cueste tres horas más negociar las metas. En tu aprendizaje autónomo pasa lo mismo: leer la norma es escuchar; construir tu matriz y defenderla es practicar. Lo que hoy pongas en la base es lo que sostendrá tu proyecto en la Unidad 3.

**Para dialogar:** ¿Qué parte de tu proyecto se ve bien, pero todavía está sobre arena? ¿Qué prueba la haría caer?

**Aplicación práctica:** Elige la fila más débil de la matriz de calidad de tu equipo y, antes del viernes, dale una meta medible y un instrumento que otra persona pueda volver a ejecutar.

<sub>Esta meditación forma parte de las [16 meditaciones del curso](../../meditaciones.md).</sub>
<!-- /gen:meditacion -->

## 🎯 Meta de hoy

La [semana pasada](semana-03-iso29110-gestion-proyecto.md) tu equipo planificó **cómo gestionar** su proyecto con el proceso de Gestión del Proyecto (PM) de la ISO/IEC 29110.
Hoy completas la otra mitad del perfil Básico: el proceso de **Implementación de Software (SI)**, el que describe cómo se **produce** el trabajo.
Y cierras la Unidad 1 con el documento que lo resume todo: el **Project Charter con su matriz de calidad**.

Al terminar la sesión, tu equipo tendrá **tres artefactos** en su repositorio:

1. El **proceso SI aplicado**: las seis actividades SI.1–SI.6, cómo las ejecuta tu equipo y, en la ruta de auditoría, qué evidencia esperas
   encontrar del equipo auditado.
2. El **Project Charter v1.0**: propósito, objetivos con indicador, alcance con exclusiones, criterios (las normas), entregables e hitos, riesgos y aprobación.
3. La **matriz de calidad**: cada criterio convertido en una métrica o evidencia, con su meta, su instrumento, su responsable y su semana.

¿Para qué sirve? El producto de la Unidad 1 es un **Project Charter fundamentado en la 12207 y la 29110**, y lo sustentas la próxima semana.
La matriz de calidad es la parte que más se usa después: en la Unidad 2 medirás contra sus filas de producto, en la Unidad 3 auditarás contra
sus filas de proceso y madurez, y el informe final responderá **fila por fila**.

## 🔥 Reto de arranque

Lee este caso. Es **hipotético** (lo armamos para la clase), pero las dos trampas que contiene son muy comunes.

> Una cadena de farmacias contrata una aplicación de pedidos. El contrato dice: «El proveedor entregará un software **de alta calidad**,
> **probado** y **rápido**». Al final, el proveedor muestra un reporte: **85 % de cobertura de pruebas**, todas en verde. La farmacia firma.
> Un mes después, la aplicación cobra dos veces algunos pedidos. Al revisar, se descubre que muchas pruebas llaman al código pero **no comprueban
> ningún resultado**: ejecutan las líneas, por eso suben la cobertura, y nunca pueden fallar. La farmacia reclama; el proveedor responde que cumplió:
> el software «fue probado» y nadie definió qué era «rápido».

En grupos de tres, durante **7 minutos**:

1. ¿Qué parte del contrato permitió que **los dos** tuvieran razón?
2. Reescriban «de alta calidad, probado y rápido» como tres criterios que alguien pueda declarar **cumplidos o no cumplidos** con un dato.
3. La cobertura del 85 % era verdadera. ¿Por qué no sirvió como evidencia de que el software estaba bien probado?

> [!NOTE]
> El problema no fue el código sino el **contrato de calidad**: «alta calidad» y «rápido» se cumplen con cualquier dato, y la cobertura medía
> si se ejecutaron líneas, no si alguien comprobó el resultado. Hoy aprenderás a escribir una **matriz de calidad**: cada criterio con una métrica,
> una meta que pueda fallar y un instrumento que cualquiera pueda volver a correr. Es lo que el Equipo Faro le hizo aprobar a Rosa.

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

### Recordatorio: la ISO/IEC 29110 y sus dos procesos

| Dato | Valor | Confianza |
|---|---|---|
| Norma que usa el curso | **ISO/IEC 29110-5-1-2:2025**, guía de ingeniería de software del perfil **Básico** (93 pp.; antes fue el informe técnico de 2011) | Verificado |
| Para quién | Entidades muy pequeñas (*VSE*): hasta **25 personas**, un solo producto con un solo equipo, sin software crítico de seguridad | Verificado |
| Perfil Básico | El segundo de cuatro: Entrada, **Básico**, Intermedio y Avanzado | Verificado |
| Procesos | **PM** Gestión del Proyecto (semana 3) y **SI** Implementación de Software (hoy) | Verificado |
| Novedades de 2025 | Pasa a norma internacional; tareas **condicionales** en lugar de «opcionales»; anexos de soporte, pruebas adicionales, accesibilidad, seguridad y paquetes de despliegue | Verificado |

> [!WARNING]
> Los nombres de las seis actividades SI se verificaron en fuentes **secundarias** basadas en el informe técnico de 2011 (ver [fuentes](../fuentes.md)).
> El texto de las tareas de la edición 2025 no está en la vista previa pública. Por eso el caso guía dejó escrito:
> `PENDIENTE: contrastar las tareas con la cláusula 8 de la edición 2025`. Si lo citas, cita también ese límite.

PM y SI no van uno detrás del otro: **conversan** todo el tiempo. PM.1 entrega el plan que SI.1 revisa; mientras SI produce, PM.2 y PM.3
registran el avance y corrigen; cuando SI.6 entrega, PM.4 cierra el proyecto.

### Las seis actividades de Implementación de Software

Los nombres en español son los del [glosario del curso](../fuentes.md); el propósito está escrito con nuestras palabras.

| Código | Actividad (curso) | Nombre en inglés | Propósito, en una línea | Productos de trabajo que suele dejar* |
|---|---|---|---|---|
| SI.1 | Inicio de la implementación | *Software Implementation Initiation* | Revisar el plan con todo el equipo y preparar el ambiente antes de producir | Plan del proyecto revisado · Repositorio del proyecto |
| SI.2 | Análisis de requisitos del software | *Software Requirements Analysis* | Obtener los requisitos, **verificarlos** y **validarlos** con el cliente | Especificación de requisitos · Resultados de verificación · Resultados de validación |
| SI.3 | Diseño arquitectónico y detallado | *Software Architectural and Detailed Design* | Diseñar la solución y **trazarla** a los requisitos; preparar las pruebas | Diseño del software · Registro de trazabilidad · Casos y procedimientos de prueba |
| SI.4 | Construcción del software | *Software Construction* | Construir los componentes con sus pruebas unitarias | Componentes de software · Registro de trazabilidad actualizado |
| SI.5 | Integración y pruebas del software | *Software Integration and Tests* | Integrar, probar contra los requisitos y corregir los defectos | Software · Reporte de pruebas · Documentación de usuario y de operación |
| SI.6 | Entrega del producto | *Product Delivery* | Entregar el producto con su documentación y capacitación | Configuración del software · Documentación de mantenimiento |

\* Los 22 productos de trabajo del perfil Básico están en el glosario; la columna es una **lectura del curso** de los diagramas del TR 2011.
PENDIENTE: contrastar qué producto sale de cada actividad con la edición 2025.

```mermaid
flowchart LR
    PM1["PM.1 Plan del proyecto"] --> SI1["SI.1 Inicio"]
    SI1 --> SI2["SI.2 Requisitos"]
    SI2 --> SI3["SI.3 Diseño"]
    SI3 --> SI4["SI.4 Construcción"]
    SI4 --> SI5["SI.5 Integración y pruebas"]
    SI5 --> SI6["SI.6 Entrega"]
    SI6 --> PM4["PM.4 Cierre"]
    SI2 -. "verificar y validar" .-> CL["Cliente"]
    SI5 -. "defectos" .-> SI4
    TR[("Registro de trazabilidad")]
    SI2 --- TR
    SI3 --- TR
    SI4 --- TR
    SI5 --- TR
```

### Verificación y validación viven **dentro** de SI

En la 29110 no hay un proceso aparte de «calidad» que llega al final: la verificación y la validación son **tareas dentro de cada actividad**
y dejan dos productos de trabajo propios, los *Resultados de verificación* y los *Resultados de validación*.

| | Verificación | Validación |
|---|---|---|
| Pregunta | ¿Lo **construimos bien**? (contra lo especificado) | ¿Construimos **lo correcto**? (contra lo que el cliente necesita) |
| Quién | El equipo, alguien distinto del autor | El **cliente** o su representante |
| Ejemplo en SI.2 | Revisar que cada requisito sea claro, comprobable y no contradiga otro | Rosa confirma que esos requisitos resuelven su problema |
| Ejemplo en SI.5 | Las pruebas pasan contra la especificación | Rosa usa el sistema en una prueba de aceptación |
| Evidencia | Acta de revisión, inspección, reporte de pruebas | Acta de validación o de aceptación firmada |

¿Te suena? Son tus actas de **revisión RV-01** e **inspección IN-01** de la semana 2: eran *Resultados de verificación*.

### La trazabilidad: el hilo que une todo

El **Registro de trazabilidad** conecta cada requisito con el diseño que lo resuelve, el componente que lo implementa y la prueba que lo comprueba.
Sirve en las dos direcciones:

- **Hacia adelante:** ¿cada requisito tiene diseño, código y prueba? Si no, algo quedó sin hacer.
- **Hacia atrás:** ¿cada componente responde a un requisito? Si no, alguien construyó algo que nadie pidió.

Un defecto encontrado en SI.5 se corrige en SI.4 (la flecha punteada del diagrama) y la trazabilidad dice **qué más** hay que volver a probar.

### El Project Charter de un proyecto de **auditoría**

El Charter es el documento con el que el patrocinador **autoriza** el proyecto. En una auditoría cambia el contenido de algunas secciones:

| Sección | En un proyecto de desarrollo | En un proyecto de auditoría |
|---|---|---|
| Objetivos | Lo que el sistema permitirá hacer | Lo que la auditoría **determinará** (procesos, producto, madurez, hallazgos) |
| Alcance | Funciones incluidas | Objetos auditados y **exclusiones** explícitas (lo que no se evaluará) |
| Criterios | Criterios de aceptación del sistema | **Criterios de auditoría = las normas** contra las que se compara la evidencia |
| Entregables | Incrementos del software | Instrumentos, evaluaciones, hallazgos e informe |
| Calidad | Requisitos de calidad del sistema | **Matriz de calidad**: qué se medirá, contra qué meta y con qué instrumento |

### La matriz de calidad: el contrato que se puede verificar

Cada fila de la matriz convierte un **criterio** en algo que se puede decidir con un dato. La cadena completa es:

**objeto** (proceso, producto o madurez) → **atributo** (qué cualidad) → **norma o criterio** → **métrica o evidencia** → **meta** → **instrumento** → **responsable y semana**.

Una fila es **fuerte** cuando pasa estas cinco preguntas:

| Pregunta | Fila débil | Fila fuerte |
|---|---|---|
| ¿La meta es **medible**? | «Código de buena calidad» | «Métodos con complejidad ciclomática > 10: **0**» |
| ¿Tiene **instrumento** que otro pueda volver a correr? | «Revisión del equipo» | «`medir.sh` (PMD)» |
| ¿La meta **puede fallar**? | «Cobertura ≥ 0 %» o «se ejecutan pruebas» | «Cobertura de líneas ≥ 80 %» |
| ¿La meta tiene **origen** declarado? | Un número que «suena bien» | El umbral sale de `niveles.json`, que cita su fuente |
| ¿Tiene **dueño y momento**? | «El equipo, al final» | «Gabriel, semanas 7 y 14» |

> [!IMPORTANT]
> **La matriz no se ajusta al resultado: el resultado se compara con la matriz.** Si al medir descubres que no alcanzas una meta, no cambias la meta
> para «salir en verde»: reportas el incumplimiento. Cambiar una meta exige una razón escrita, una nueva versión y la aprobación del patrocinador.

Y recuerda la lección del reto: una métrica **verdadera** puede ser **engañosa**. La cobertura dice qué líneas se ejecutaron, no qué se comprobó;
por eso una matriz seria combina métricas (MC-08 cobertura) con evidencias de otro tipo (MC-10 inspección y pruebas).

<!-- gen:enlaces -->
> [!TIP]
> **Explicación interactiva de la semana 4:** [ábrela en GitHub Pages](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-04/)
> o, si clonaste el repositorio, con doble clic en [`docs/interactivo/semana-04/index.html`](../../interactivo/semana-04/index.html).
<!-- /gen:enlaces -->

## 🛠️ Taller guiado: el caso guía

Con el plan del proyecto aprobado por Rosa el 02/04/2027, el *Equipo Faro* dedicó la semana 4 a la tarea **T-04 Diseñar el proceso de trabajo
(29110 SI) y el Project Charter**. Todo está en la rama `semana-04`. Primero mira qué cambió:

```bash
git diff semana-03 semana-04 --stat -- proyecto/
#  proyecto/02-gestion-29110/proceso-implementacion-si.md   (nuevo)
#  proyecto/03-charter/project-charter.md                   (nuevo)
#  proyecto/03-charter/matriz-calidad.csv                   (nuevo)
#  proyecto/02-gestion-29110/registro-seguimiento.csv       (+1 fila: T-04)
```

### Bloque A · El proceso SI aplicado a los dos equipos

Abre [`proceso-implementacion-si.md`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-04/proyecto/02-gestion-29110/proceso-implementacion-si.md).
Lo elaboró Helena (analista) y lo revisó Gabriel (líder técnico), con dos propósitos: definir cómo el Equipo Faro **produce** sus entregables y
obtener la **línea de referencia** contra la que auditará la ingeniería del Equipo Puente en la semana 13.

- [ ] Lee la tabla de la sección 2 por columnas. Para cada actividad hay dos lecturas, una por equipo:

  | Actividad | Cómo la aplica el **Equipo Faro** (auditor) | Evidencia del **Equipo Puente** (auditado) |
  |---|---|---|
  | SI.1 Inicio de la implementación | Reunión de arranque del 07/04; ambiente de medición con JDK, Docker y `medir.sh` | Plan del proyecto revisado y manual técnico (SW1) |
  | SI.2 Análisis de requisitos del software | Criterios de auditoría y matriz de calidad validados con Rosa | Matriz de requerimientos y entrevista (SW1) |
  | SI.3 Diseño arquitectónico y detallado | Diseño de los instrumentos: modelo de calidad (S6), niveles (S7), checklists (S12–S14) | Documento de arquitectura y diagramas (SW1) |
  | SI.4 Construcción del software | Scripts de medición y refactorizaciones con pruebas (S7–S8) | Código de LP2 con **104 pruebas unitarias** |
  | SI.5 Integración y pruebas del software | Ejecución de las mediciones y revisión cruzada de cada reporte | Casos, reporte de ejecución y registro de defectos (SW1) |
  | SI.6 Entrega del producto | Informe APA 7 y sustentación (S16) | Manual de usuario, capacitación y acta de aceptación (SW1) |

- [ ] Fíjate en cómo se **reinterpreta** SI en una auditoría: el «software» del Equipo Faro son sus instrumentos (scripts, checklists) y su
  «producto entregado» es el informe (E-05). Los requisitos del Equipo Faro son los **criterios de auditoría** que Rosa validó.
- [ ] Abre dos enlaces de evidencia del Equipo Puente (por ejemplo, el [reporte de ejecución](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/08-pruebas/reporte-ejecucion.md)
  y la [matriz de requerimientos](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/02-requerimientos/matriz-requerimientos.md))
  y comprueba que existen. Las seis actividades quedaron en ✅ **a nivel de existencia**.
- [ ] Ahora lee la «Primera lectura» bajo la tabla. Existir no es suficiente. La semana 13 preguntará:
  - ¿Se **verificaron** los requisitos antes de diseñar? (La revisión RV-01 ya encontró que el Charter de SW1 cita 12 RF y la matriz vigente tiene 13.)
  - ¿Los defectos de SI.5 se **trazan** al código corregido?
  - ¿Las pruebas cubren lo que importa? La inspección IN-01 mostró que ni las 19 pruebas de SW1 ni las **124 automatizadas** (104 unitarias + 20 de integración)
    cubren la **venta concurrente**.
- [ ] Revisa la sección 3: el Equipo Faro también usa los **productos de trabajo** de la 29110. Su «Especificación de requisitos» es la matriz de
  calidad del Charter (SI.2), y sus «Resultados de verificación y validación» son las actas de revisión e inspección (SI.2 y SI.5).
- [ ] Cruza los roles con el [plan del proyecto](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-04/proyecto/02-gestion-29110/plan-proyecto.md) §2:
  Rosa es Cliente, Fernanda Gerente del proyecto, Gabriel Líder técnico, Helena Analista, Iván Diseñador y Programador; los cinco son el Equipo de trabajo.

> [!IMPORTANT]
> **Punto de control A.** Elige una actividad SI y escribe una pregunta de auditoría que vaya **más allá de la existencia**, con el archivo de donde
> saldría la respuesta. (Ejemplo para SI.5: «¿Qué porcentaje de los defectos de `registro-defectos.csv` tiene un caso de prueba que los reproduzca?».)

### Bloque B · El Project Charter de la auditoría

Abre [`project-charter.md`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-04/proyecto/03-charter/project-charter.md) (versión 1.0, 07/04/2027).

- [ ] Ubica la **base** del Charter en su encabezado: el enunciado de trabajo, el plan del proyecto y el problema de la auditoría. Un Charter no
  nace de cero: resume y compromete lo que ya se acordó en las semanas 2 y 3.
- [ ] Lee el **propósito** (§1): Rosa debe decidir si lleva el sistema a una **segunda tienda**. Cada sección que sigue debe servir a esa decisión.
- [ ] Revisa los **objetivos** (§2). Cada uno tiene un **indicador de éxito**, no solo una intención:

  | ID | Objetivo | Indicador de éxito (resumen) |
  |---|---|---|
  | OA-1 | Qué procesos se ejecutaron con evidencia | Mapa 12207 y checklists 29110 con el 100 % de los procesos valorados y enlazados |
  | OA-2 | Calidad del producto con la 25010:2023 | Las 12 filas de producto y proceso de la matriz, medidas y reproducibles |
  | OA-3 | Nivel de madurez con CMMI | Prácticas de nivel 2 y de Ingeniería caracterizadas con la escala SCAMPI |
  | OA-4 | Hallazgos accionables | 100 % con criterio, evidencia, impacto, riesgo y acción recomendada |

- [ ] Lee el **alcance** (§3) y subraya las **exclusiones**: certificación, *appraisal* oficial, métricas del frontend, pruebas de carga y de penetración.
  Una exclusión escrita protege al auditor: nadie podrá reclamar después que «no se evaluó el rendimiento».
- [ ] Revisa los **criterios de auditoría** (§5): son las normas. Comprueba que coinciden con [fuentes](../fuentes.md): NTP-ISO/IEC 12207:2016
  (43 procesos, 7 grupos), ISO/IEC 29110-5-1-2:2025 perfil Básico, ISO/IEC 25010:2023 (9 características), CMMI-DEV v1.3 (nivel 2 y RD, TS, PI, VER, VAL)
  y SCAMPI v1.3 inspirado en la clase C, con la escala FI/LI/PI/NI/NY.
- [ ] Revisa los **entregables e hitos** (§4) y compáralos con el enunciado de trabajo de la semana 3:

  | ID | Entregable | Hito | Fecha |
  |---|---|---|---|
  | E-01 | Charter con la matriz de calidad | Sustentación de la Unidad I | 12/04/2027 |
  | E-02 | Evaluación de calidad del producto | Control de la Unidad II | 17/05/2027 |
  | E-03 | Checklists de auditoría llenos | Fin de la recolección de evidencias | 20/06/2027 |
  | E-04 | Registro de hallazgos y plan de acción | Comité de hallazgos | 24/06/2027 |
  | E-05 | Informe final y sustentación | Sustentación final | 30/06/2027 |

- [ ] Lee los **riesgos** (§7): los de mayor exposición son RA-01 (el Equipo Puente no entrega evidencias a tiempo) y RA-05 (falta de tiempo en
  semanas de evaluación), ambos con exposición **12**. Y los **supuestos** (§8): el código auditado es la copia de LP2 `semana-16` (commit `c74c651`)
  y el auditor **no corrige** el sistema auditado.
- [ ] Mira la **aprobación** (§9): Fernanda firma el 07/04, Rosa el **09/04/2027** y la revisión del docente queda para la sustentación del 12/04.
- [ ] Revisa cuánto costó: el registro de seguimiento suma la fila de T-04.

  ```bash
  git show semana-04:proyecto/02-gestion-29110/registro-seguimiento.csv | tail -1
  # 4,2027-04-07,T-04 ...,Terminada,100,25,28,+3 h: acordar las metas de la matriz de calidad con la patrocinadora,...
  ```

  Acumulado de T-01 a T-04: **100 h planificadas y 109 reales (+9 h, +9 %)**. La nueva sección «Estado al 07/04/2027 (semana 4)» de
  [`seguimiento.md`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-04/proyecto/02-gestion-29110/seguimiento.md) lo evalúa (PM.3):
  la desviación **se acerca** al criterio de control del 10 % que fija el plan (§9); se mantiene el plan, pero se vigila T-05.
  Observa la causa de las +3 h: **acordar las metas** con Rosa. Una matriz de calidad se negocia; no la escribe el auditor solo.

> [!IMPORTANT]
> **Punto de control B.** ¿Por qué los criterios de auditoría son **normas** y no la opinión del Equipo Faro? Responde en dos líneas pensando en
> qué podría responder el Equipo Puente ante un hallazgo sin criterio. (Sin criterio, el hallazgo es una opinión y se puede rechazar.)

### Bloque C · La matriz de calidad: el contrato

Abre [`matriz-calidad.csv`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-04/proyecto/03-charter/matriz-calidad.csv) y la vista en
el §6 del Charter.

- [ ] Cuenta las filas por objeto desde la terminal:

  ```bash
  git show semana-04:proyecto/03-charter/matriz-calidad.csv | tail -n +2 | cut -d, -f2 | sort | uniq -c
  #   1 Auditoría
  #   1 Madurez
  #   4 Proceso
  #   8 Producto
  ```

  Son **14 filas**, MC-01 a MC-14: 4 de proceso (12207 y 29110), 8 de producto (25010), 1 de madurez (CMMI) y 1 de la propia auditoría (el informe).
- [ ] Recorre una fila completa de izquierda a derecha y lee la cadena **criterio → métrica → meta → instrumento**:

  | ID | Criterio | Métrica o evidencia | Meta | Instrumento | Responsable · semana |
  |---|---|---|---|---|---|
  | MC-04 | 29110 SI.1–SI.6 | % de tareas SI con evidencia | ≥ 80 % | Checklist de ingeniería | Helena · 13 |
  | MC-05 | 25010 Mantenibilidad: modificabilidad | Métodos con complejidad ciclomática > 10 | 0 | `medir.sh` (PMD) | Gabriel · 7 y 14 |
  | MC-08 | 25010 Mantenibilidad: capacidad de prueba | Cobertura de líneas / ramas | ≥ 80 % / ≥ 70 % | `medir.sh` (JaCoCo) | Gabriel · 7 y 14 |
  | MC-10 | 25010 Adecuación funcional: corrección funcional | Defectos mayores abiertos en reglas de negocio | 0 | Inspección y pruebas | Iván · 2 y 14 |
  | MC-13 | CMMI-DEV v1.3 nivel 2 e Ingeniería | Prácticas caracterizadas FI o LI | ≥ 70 % | Checklists + SCAMPI C | Helena · 11 a 14 |

- [ ] Comprueba el **origen** de las metas de MC-05 a MC-08: el Charter dice que vienen de `niveles.json`, donde cada umbral cita su fuente.

  ```bash
  git show semana-04:herramientas/medicion/niveles.json | grep -E '"(complejidad_ciclomatica|cbo|densidad_duplicacion|cobertura_lineas|cobertura_ramas)"'
  ```

  Verás, por ejemplo, que la complejidad 10 viene de McCabe y del NIST, la cobertura de ramas 55 % es el mínimo del propio `pom.xml` del sistema
  y la meta de la matriz (70 %) es el nivel «bueno», más exigente que lo que el Equipo Puente se exigió.
- [ ] Encuentra las **dos filas que ya están en rojo**. La nota bajo la matriz lo dice: MC-10 pide **0** defectos mayores abiertos en reglas de negocio y
  la inspección de la semana 2 dejó **IN-01-D1** abierto (actualización perdida del stock con ventas simultáneas, severidad mayor). Y MC-01 pide
  ≥ 70 % de procesos con evidencia completa, pero el mapa de la semana 1 da 53 % (lo verás en el punto de control).

  ```bash
  git show semana-04:proyecto/01-procesos/aseguramiento/acta-inspeccion-01.md | grep "IN-01-D1"
  ```

- [ ] Lee la frase que cierra la nota: **«La matriz no se ajusta al resultado: el resultado se compara con la matriz»**. El Equipo Faro podría haber
  escrito la meta de MC-10 como «≤ 1 defecto mayor» y la fila saldría en verde. No lo hizo: Rosa necesita saber que con tres cajas se pueden vender
  dos veces la última unidad.
- [ ] Busca las **evidencias** que no son métricas de herramienta: MC-11 (secretos versionados: revisión del repositorio; recuerda que al copiar
  el código se quitaron las claves RSA de desarrollo) y MC-14 (hallazgos completos: revisión cruzada). Una matriz no tiene por qué ser solo números
  de un script, pero cada fila necesita un instrumento que otra persona pueda repetir.

> [!IMPORTANT]
> **Punto de control C.** Mira MC-01 (% de procesos aplicables con evidencia completa, meta ≥ 70 %, semanas 1 y 12) y el resumen del mapa de la
> semana 1. Comprueba tú la cifra que cita la nota del Charter y responde: ¿qué debe hacer el Equipo Faro con ese dato, cambiar la meta o reportarlo?
> (El mapa da 17 de 32, **53 %**, frente a 70 %. El Charter lo reporta junto con MC-10 y se vuelve a medir en la semana 12; la meta no se toca.)

## 🚀 Ahora tu proyecto

Repite el taller con **tu proyecto**. Hoy cierras el producto de la Unidad 1: lo sustentarás la próxima semana.

**🔎 Ruta de auditoría.** Ya tienes el mapa 12207 (semana 1), las métricas y los instrumentos de aseguramiento (semana 2), y el enunciado de
trabajo y el plan (semana 3).

- [ ] **1.** Con la [plantilla del proceso SI aplicado](../../plantillas/proceso-implementacion-si.md), describe cómo tu equipo ejecuta SI.1–SI.6
  **y** qué evidencia esperas del equipo auditado en cada actividad, con enlace y marca de existencia.
- [ ] **2.** Escribe el Charter con la [plantilla de Project Charter](../../plantillas/project-charter.md): objetivos con indicador, alcance con
  **exclusiones**, criterios de auditoría (las normas, con su versión) y entregables E-01 a E-05 con fecha.
- [ ] **3.** Arma la matriz con la [plantilla de matriz de calidad](../../plantillas/matriz-calidad.md) y su [CSV vacío](../../plantillas/csv/matriz-calidad.csv):
  al menos **10 filas** que cubran proceso, producto y madurez. Cada fila con métrica, meta, instrumento, responsable y semana.
- [ ] **4.** Si alguna medición que ya hiciste (mapa, métricas, inspección) deja una fila en rojo, **escríbelo** bajo la matriz.

**🛠️ Ruta de desarrollo.** Tu Charter autoriza **construir** un sistema; la matriz declara la calidad que vas a **garantizar**.

- [ ] **1.** Con la [plantilla del proceso SI aplicado](../../plantillas/proceso-implementacion-si.md), escribe para cada actividad SI qué
  producto de trabajo dejarás, en qué semana y quién lo **verifica** (alguien distinto del autor).
- [ ] **2.** Escribe el Charter con la [plantilla de Project Charter](../../plantillas/project-charter.md): objetivos del sistema con indicador,
  alcance con exclusiones, criterios de aceptación y entregables.
- [ ] **3.** En la [matriz de calidad](../../plantillas/matriz-calidad.md), elige los **atributos de la ISO/IEC 25010:2023** que vas a garantizar
  (por ejemplo, corrección funcional, capacidad de prueba, confidencialidad) y para cada uno una métrica con meta e instrumento que correrás en tu CI.
  Agrega filas de **proceso** (29110 PM y SI) para que tu propio proceso sea auditable.
- [ ] **4.** Prevé al menos una fila que pueda salir en rojo: si todas tus metas son seguras, no estás comprometiendo nada.

**Evidencia que debe quedar en el repositorio de tu equipo:**

| Archivo | Contenido mínimo | Ruta |
|---|---|:---:|
| `proyecto/02-gestion-29110/proceso-implementacion-si.md` | SI.1–SI.6 con propósito, cómo la aplican y evidencia (o producto previsto); productos de trabajo | Ambas |
| `proyecto/03-charter/project-charter.md` | Propósito, objetivos con indicador, alcance con exclusiones, criterios (normas), entregables con fecha, riesgos, supuestos, aprobación | Ambas |
| `proyecto/03-charter/matriz-calidad.csv` | 10 o más filas con `id,objeto,atributo,norma_criterio,metrica_o_evidencia,meta,instrumento,responsable,semana` | Ambas |
| `proyecto/02-gestion-29110/registro-seguimiento.csv` | Fila de la semana 4 con horas plan y reales | Ambas |
| Pull request del Charter | Revisado por un integrante que no lo escribió y aprobado por el patrocinador (comentario o acta) | Ambas |

## 🤝 Dinámica de equipo: «Rompe la matriz» (25 min)

**Objetivo:** encontrar las filas débiles de la matriz **antes** de que las encuentre el docente en la sustentación.

| Rol | Quién | Qué hace |
|---|---|---|
| Redactor(a) | 1 integrante | Defiende la matriz del equipo, fila por fila |
| Tramposo(a) | 1 integrante | Busca cómo «cumplir» cada meta sin que el producto mejore (pruebas sin aserciones, contar evidencia que no prueba nada) |
| Medidor(a) | 1 integrante | Pregunta por cada fila: «¿con qué comando o documento lo mido y quién lo repite?» |
| Patrocinador(a) | 1 integrante | Pregunta: «¿y esto qué me dice para mi decisión?» |
| Secretario(a) | 1 integrante | Anota cada fila marcada como débil y la corrección acordada |

1. **(10 min)** Ronda rápida: el redactor lee cada fila; tramposo, medidor y patrocinador tienen 30 segundos para atacarla. Una fila cae si
   la meta no es medible, si no tiene instrumento repetible, si se cumple con cualquier dato o si no sirve a la decisión del patrocinador.
2. **(10 min)** Reescriban las filas caídas. Si una fila no se puede salvar, se elimina (mejor 10 filas fuertes que 15 débiles).
3. **(5 min)** Comparen con la matriz del Equipo Faro: ¿cuántas filas tienen de cada objeto? ¿Tienen alguna fila que ya sepan que está en rojo?

> [!TIP]
> Gana el tramposo que logra tumbar más filas **con argumentos**. Cada fila que cae hoy es una pregunta que no te harán en la sustentación.

## 🆘 ¿Te atascaste?

<details>
<summary><b>No sé en qué se diferencia el Charter del plan del proyecto</b></summary>

El **Charter** autoriza el proyecto y fija el compromiso con el patrocinador: propósito, objetivos, alcance, criterios, entregables y calidad esperada.
El **plan del proyecto** (PM.1, semana 3) dice **cómo** se cumplirá: tareas, calendario, roles, riesgos con respuesta y control de versiones. El Charter
cita al plan (por ejemplo, en riesgos) en lugar de copiarlo.
</details>

<details>
<summary><b>En la ruta de auditoría, ¿qué «construye» mi equipo en SI.4?</b></summary>

Tus **instrumentos**: scripts de medición, checklists, la configuración de las herramientas, y en la Unidad 2 las refactorizaciones demostrativas
con sus pruebas. El caso guía lo resuelve así: el «software» del Equipo Faro son sus instrumentos y su «producto entregado» es el informe.
</details>

<details>
<summary><b>Nuestras metas son todas «100 %» o «0»</b></summary>

Una meta extrema no es mala si es alcanzable y tiene sentido (MC-09: 0 pruebas que fallan). Pero si **todas** lo son, revisa su origen: ¿de dónde
sale cada número? El caso guía toma los umbrales de código de `niveles.json`, que cita a McCabe, SonarQube o el propio `pom.xml`. Si una meta es decisión
del equipo, decláralo como tal.
</details>

<details>
<summary><b>Ya medimos y una fila sale en rojo: ¿la quitamos?</b></summary>

No. Una fila en rojo **antes** de empezar es información valiosa: es un hallazgo temprano. El Equipo Faro dejó MC-01 (53 % frente a 70 %) y MC-10 (IN-01-D1) en rojo
y lo escribió debajo de la matriz. Quitar o suavizar la fila sería ajustar la matriz al resultado.
</details>

<details>
<summary><b>No sabemos qué atributos de la 25010 poner (ruta de desarrollo)</b></summary>

Empieza por lo que tu patrocinador no puede permitirse que falle: si el sistema maneja dinero, **corrección funcional** e **integridad**; si guarda datos
personales, **confidencialidad**; si lo mantendrán otros, **capacidad de prueba** y **modificabilidad**. Usa los nombres del glosario del curso en
[fuentes](../fuentes.md). En la semana 6 priorizarás formalmente con el modelo de calidad.
</details>

<details>
<summary><b>El comando <code>cut</code> cuenta mal las filas</b></summary>

`cut -d,` separa por comas, así que una celda con coma interna rompe la cuenta. En tu CSV evita comas dentro de las celdas o enciérralas entre comillas
y cuenta con una hoja de cálculo. `tail -n +2` salta la fila de encabezado.
</details>

## 🏅 Retos por niveles

### 🥉 Básico · Las seis actividades en orden

Sin mirar, escribe SI.1 a SI.6 con su nombre en español y, para cada una, un producto de trabajo que deje. Luego marca dónde se hace **validación con el cliente**.

<details>
<summary>Pista</summary>

Inicio, requisitos, diseño, construcción, integración y pruebas, entrega. La validación con el cliente aparece al menos en los requisitos (SI.2) y
al aceptar el producto. Los productos están en la tabla de la teoría y en el glosario de [fuentes](../fuentes.md).
</details>

### 🥈 Intermedio · Diagnostica tres filas débiles

Estas filas son de una matriz inventada. Di qué pregunta de las cinco falla cada una y reescríbela:
(a) «Seguridad · el sistema es seguro · meta: alta · instrumento: revisión»; (b) «Fiabilidad · pruebas ejecutadas · meta: ≥ 1 · `mvn test`»;
(c) «Capacidad de interacción · usuarios satisfechos · meta: 90 % · —».

<details>
<summary>Pista</summary>

(a) meta no medible e instrumento vago: compárala con MC-11 o MC-12. (b) la meta se cumple con cualquier dato: compárala con MC-09 («pruebas que
**fallan**: 0»). (c) no tiene instrumento: ¿quién encuesta, a cuántos usuarios, con qué preguntas?
</details>

### 🥇 Avanzado · Una fila nueva para la segunda tienda

Rosa quiere usar el sistema en **dos tiendas**. Propón una fila MC-15 que hoy falte en la matriz del Equipo Faro, con objeto, atributo de la 25010,
métrica, meta, instrumento, responsable y semana, y explica por qué no contradice las **exclusiones** del alcance.

<details>
<summary>Pista</summary>

Las pruebas de carga están **excluidas**, así que una fila de capacidad medida con carga no vale. Piensa en algo verificable sin carga: por ejemplo,
una evidencia de **flexibilidad** (instalabilidad) a partir de los archivos de despliegue, o una prueba de concurrencia de dos ventas que compruebe IN-01-D1.
</details>

## ✅ Autoevaluación

<details>
<summary><b>1. ¿Cuáles son las seis actividades del proceso de Implementación de Software de la ISO/IEC 29110 perfil Básico?</b></summary>

SI.1 Inicio de la implementación, SI.2 Análisis de requisitos del software, SI.3 Diseño arquitectónico y detallado, SI.4 Construcción del software,
SI.5 Integración y pruebas del software y SI.6 Entrega del producto. Sus nombres están verificados en fuentes secundarias basadas en el TR de 2011.
</details>

<details>
<summary><b>2. ¿Qué diferencia hay entre verificación y validación, y dónde quedan registradas en la 29110?</b></summary>

La verificación pregunta si se construyó **bien** (contra lo especificado); la validación, si se construyó **lo correcto** (con el cliente). Ambas son tareas
dentro de las actividades SI y dejan sus productos de trabajo: *Resultados de verificación* y *Resultados de validación*.
</details>

<details>
<summary><b>3. ¿Qué cuatro elementos forman la cadena de cada fila de la matriz de calidad?</b></summary>

Criterio (la norma y el atributo) → métrica o evidencia → meta → instrumento. Además, cada fila lleva responsable y semana. Si falta uno, la fila no se puede
decidir con un dato.
</details>

<details>
<summary><b>4. ¿Qué dos filas de la matriz del Equipo Faro ya están en rojo y qué decidió el equipo?</b></summary>

**MC-01** pide ≥ 70 % de procesos con evidencia completa y el mapa de la semana 1 da 53 %. **MC-10** pide **0** defectos mayores abiertos en reglas de negocio y la inspección IN-01 dejó abierto **IN-01-D1** (dos cajas pueden vender la última unidad
a la vez). El equipo mantuvo las dos metas y lo escribió bajo la matriz: «la matriz no se ajusta al resultado: el resultado se compara con la matriz».
</details>

<details>
<summary><b>5. En una auditoría, ¿qué son los «criterios de auditoría» y cuáles usa el Charter del caso guía?</b></summary>

Son la referencia contra la que se compara la evidencia: **las normas**. El Charter usa la NTP-ISO/IEC 12207:2016, la ISO/IEC 29110-5-1-2:2025 perfil Básico,
la ISO/IEC 25010:2023, CMMI-DEV v1.3 (con equivalencias a V3.0) y SCAMPI v1.3 inspirado en la clase C.
</details>

## 🏠 Actividad autónoma (1 h)

**Elaborar el Project Charter del proyecto del semestre.**

Entrega en el repositorio de tu equipo:

- [ ] `proyecto/03-charter/project-charter.md` v1.0 con las nueve secciones de la plantilla, objetivos con **indicador de éxito** y alcance con al menos
  **tres exclusiones** escritas.
- [ ] `proyecto/03-charter/matriz-calidad.csv` con 10 o más filas que cubran proceso, producto y madurez, y la tabla equivalente en el §6 del Charter.
- [ ] Bajo la matriz, una nota con las filas que **ya** sabes que están en rojo (o la razón por la que todavía no puedes medir ninguna).
- [ ] La aprobación del patrocinador (comentario en el pull request o acta firmada) y la fila de la semana 4 en `registro-seguimiento.csv`.
- [ ] Un guion de **5 minutos** para sustentar el Charter: propósito, objetivos, alcance, criterios, entregables y las tres filas más importantes de la matriz.

## 🏁 Cierre

**Ya sé hacer…**

- [ ] Nombrar las seis actividades SI de la ISO/IEC 29110 perfil Básico con su propósito y sus productos de trabajo.
- [ ] Explicar dónde ocurren la verificación y la validación dentro de SI y para qué sirve el registro de trazabilidad.
- [ ] Aplicar el proceso SI a un proyecto de auditoría y a uno de desarrollo.
- [ ] Escribir un Project Charter con objetivos medibles, alcance con exclusiones, criterios de auditoría y entregables.
- [ ] Construir una matriz de calidad cuyas filas se puedan decidir con un dato, y defender una meta en rojo sin ajustarla.

**Guarda tu avance:**

```bash
git switch -c semana-04-charter
git add proyecto/02-gestion-29110 proyecto/03-charter
git commit -m "Agrega el proceso SI aplicado, el Project Charter y la matriz de calidad"
git push -u origin semana-04-charter   # luego abre el pull request en GitHub
```

**La próxima semana:** es la [**evaluación de la Unidad 1**](semana-05-evaluacion-unidad-1.md). Sustentarás el Charter fundamentado en la 12207 y la 29110 (entregable E-01) y lo
corregirás con las observaciones (versión 1.1). Llega con el mapa, las métricas, el plan, el proceso SI y la matriz en el repositorio, y con el guion
ensayado: te preguntarán por qué cada meta es la que es.
