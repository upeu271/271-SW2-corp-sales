# Semana 12 · SCAMPI: auditoría del ciclo de vida · gestión del proyecto

<!-- gen:encabezado -->
| Unidad | Semana | Fechas | Rama de inicio | Rama de llegada | Tiempo total |
|---|:---:|---|---|---|---|
| 3. Modelo de madurez y desarrollo de la auditoría | 12 de 16 | 31/05–06/06/2027 | [`semana-11`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-11) | [`semana-12`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-12) | 4 h académicas (2 h teoría + 2 h práctica) + 1 h autónoma |
<!-- /gen:encabezado -->

<!-- gen:meditacion -->
## 🙏 Meditación (3–5 min) · Juzgar sin mirar a quién

**Dimensión del carácter:** Firmeza de propósito

**Lectura:** Deuteronomio 1:16-17

**Idea central del pasaje:** Moisés encarga a los jueces de Israel escuchar con la misma atención al pequeño y al grande, sin favoritismos y sin miedo a nadie, porque el juicio pertenece a Dios. Y les deja una salida honesta: el caso que los supere, que se lo lleven a él.

Esta semana el Equipo Faro caracterizó 48 prácticas de un equipo que conoce y aprecia. Habría sido fácil ser blando con quien cae bien («seguro lo hicieron, aunque no quedó escrito») o duro con quien incomoda. El pasaje pide otra cosa: la misma regla para todos. Por eso una afirmación sin artefacto no convierte una práctica en FI, aunque venga de alguien honesto, y por eso el informe habla de prácticas y no de personas. «No tengan miedo de nadie» también vale para el auditor: decir que PPQA está en 0 % cuando el global luce un 79 % exige firmeza. Y cuando una práctica no se deja caracterizar con claridad, el texto enseña humildad: se lleva al consenso del equipo, no se decide a solas. Aprender por tu cuenta tiene la misma exigencia: aplícate a ti la regla que aplicas a otros.

**Para dialogar:** ¿En qué práctica de tu proyecto te costaría más poner la misma caracterización que le pondrías a un equipo desconocido? ¿Por qué?

**Aplicación práctica:** Antes de cerrar tu checklist, pide a un compañero que caracterice a ciegas tres prácticas con la misma evidencia que tú usaste, y discutan cada diferencia hasta llegar a un consenso.

<sub>Esta meditación forma parte de las [16 meditaciones del curso](../../meditaciones.md).</sub>
<!-- /gen:meditacion -->

## 🎯 Meta de hoy

En la semana 11 tu equipo hizo un **mapeo preliminar** a CMMI: miró cada área de proceso y estimó «alta», «media» o «baja» con la evidencia
que ya conocía. Una estimación por área no se puede defender ante nadie. Hoy bajas al detalle que exige una auditoría: **práctica por práctica**,
con evidencia escrita y con la escala del método SCAMPI.

Al terminar la sesión, tu equipo tendrá en su repositorio:

1. Un **plan de auditoría** con la clase de SCAMPI que aplica, las fases con su calendario, las **reglas de evidencia** y quién puede ser entrevistado sobre qué.
2. Un **checklist de gestión** con las prácticas específicas de las seis áreas de nivel 2 (REQM, PP, PMC, CM, PPQA, MA) caracterizadas
   como FI, LI, PI, NI o NY, cada una con su evidencia y, si no es FI, con su **debilidad**; más los criterios de la **ISO/IEC 29110 PM**.
3. Un **resumen por área** generado por un script, que responde las metas de la matriz de calidad (en el caso guía, MC-03 y MC-13).
4. Un **acta de entrevista** que confirma o refuta los **hallazgos preliminares** con afirmaciones de quienes hicieron el trabajo.

¿Para qué sirve? El producto de la Unidad 3 es la **auditoría del ciclo de vida**: gestión (hoy), ingeniería (semana 13) y producto (semana 14),
consolidada en hallazgos en la semana 15 y en el informe final de la 16. Lo que caracterices hoy es la mitad de la respuesta a la pregunta
«¿este equipo trabaja como una organización de nivel 2?».

## 🔥 Reto de arranque

El Equipo Faro termina el checklist de gestión del Equipo Puente y Gabriel propone este titular para Rosa:

> «El Equipo Puente tiene implementadas el **79 %** de las prácticas de gestión de CMMI nivel 2. La meta era 70 %: **se cumple**.»

Helena, que revisó el mismo checklist, propone otro:

> «De las **seis** áreas de nivel 2, solo **una** (Gestión de Configuración) alcanza sus metas, y con debilidades. Aseguramiento de la Calidad
> (PPQA) tiene **0 %** de prácticas implementadas. Con estos resultados, el proyecto no pasaría una evaluación de nivel 2.»

En grupos de tres, durante **7 minutos**:

1. ¿Alguno de los dos miente? Los dos usan los mismos 48 datos.
2. ¿Cómo puede un 79 % convivir con «cinco de seis áreas no satisfechas»? Piensa en cuántas prácticas tiene PP (14) y cuántas PPQA (4).
3. Si fueras Rosa y quisieras llevar el sistema a una segunda tienda, ¿qué titular te ayudaría más a decidir?

> [!NOTE]
> Ninguno miente. El 79 % es el indicador que pide la meta **MC-13** y hay que reportarlo. Pero un porcentaje global **compensa**: las 13 prácticas
> implementadas de PP tapan las 4 de PPQA que no lo están. CMMI no se aprueba por promedio: se aprueba **área por área**, y un área con una
> práctica débil no alcanza sus metas. Hoy aprenderás a caracterizar, a agregar y a escribir el resultado de modo que el porcentaje no esconda nada.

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

### SCAMPI: el método para evaluar contra CMMI

**SCAMPI** (*Standard CMMI Appraisal Method for Process Improvement*) v1.3 es el método del SEI para evaluar una organización contra CMMI-DEV v1.3.
El documento que lo define es el *Method Definition Document* (CMU/SEI-2011-HB-001) y las clases las fija el ARC v1.3 ([fuentes §4(c)](../fuentes.md)).

| | Clase A | Clase B | Clase C |
|---|---|---|---|
| Evidencia objetiva | Artefactos **y** afirmaciones | Artefactos **y** afirmaciones | Artefactos **y/o** afirmaciones |
| ¿Da calificación (*rating*) de metas o de nivel? | Sí, es obligatoria | No se permite | No se permite |
| Cobertura de toda la unidad organizacional | Obligatoria | No | No |
| Líder | Líder evaluador **certificado** | Persona formada y con experiencia | Persona formada y con experiencia |

El Equipo Faro aplica una evaluación **inspirada en SCAMPI clase C**: Fernanda se formó en el curso, pero no es líder certificada. Por eso su
informe **no puede** decir «el Equipo Puente es nivel 2» ni «no es nivel 2»; sí puede decir qué prácticas están implementadas y qué áreas
**impedirían** el nivel 2. Desde la V2.0, CMMI ya no usa el nombre SCAMPI: el método se llama *CMMI Appraisal Method* y sus tipos son
Benchmark, Sustainment, Evaluation y Action Plan Reappraisal ([fuentes §4(b)](../fuentes.md)). El curso usa SCAMPI v1.3 porque trabaja con CMMI-DEV v1.3.

### Las tres fases

| Fase (MDD v1.3) | Procesos | En el caso guía |
|---|---|---|
| **1 Planificar y preparar** | 1.1 Analizar requisitos · 1.2 Desarrollar el plan · 1.3 Seleccionar y preparar al equipo · 1.4 Obtener e inventariar la evidencia inicial · 1.5 Preparar la conducción | Semana 12: plan de auditoría; inventario de lo revisado en las semanas 1 a 11 |
| **2 Conducir** | 2.1 Preparar a los participantes · 2.2 Examinar la evidencia · 2.3 Documentarla · 2.4 Verificarla (caracterizar) · 2.5 Validar los hallazgos preliminares · 2.6 Generar resultados | Semanas 12 a 15: checklists de gestión, ingeniería y producto; entrevistas; hallazgos consolidados |
| **3 Reportar resultados** | 3.1 Entregar los resultados · 3.2 Empaquetar y archivar | Semana 16: informe APA 7 y sustentación ante Rosa |

```mermaid
flowchart LR
    subgraph F1["1 Planificar y preparar · S12"]
        A["Clase C y alcance"] --> B["Plan de auditoría"] --> C["Inventario de evidencias S1 a S11"]
    end
    subgraph F2["2 Conducir · S12 a S15"]
        D["Examinar y documentar: checklists"] --> E["Verificar: caracterizar FI LI PI NI NY"]
        E --> G["Validar hallazgos preliminares: entrevistas"]
        G --> H["Generar resultados: agregación por área"]
    end
    subgraph F3["3 Reportar · S16"]
        I["Informe y sustentación"] --> J["Archivar evidencias"]
    end
    C --> D
    H --> I
```

### Dos tipos de evidencia objetiva

| Tipo | Qué es | Vale solo si… | Ejemplo válido | Ejemplo que **no** vale |
|---|---|---|---|---|
| **Artefacto** | Un producto tangible de la práctica: documento, registro, CSV, commit, acta | Es **resultado de la práctica** que se evalúa | `riesgos.csv` con R-01 a R-08 prueba que se **identificaron** riesgos (PP SP 2.2) | El mismo `riesgos.csv` no prueba que se **monitorearan** con fecha (PMC SP 1.3): solo guarda el estado final |
| **Afirmación** | Lo que dice, en entrevista o por escrito, alguien sobre cómo se hizo el trabajo | La da alguien que **participó** en la práctica | El coordinador del proyecto explica cómo se medía el avance (PMC, MA) | La patrocinadora opina sobre la calidad del código (TS): no participó en esa práctica |

> [!IMPORTANT]
> En clase C basta un tipo de evidencia, pero una **afirmación sin artefacto** es débil: si alguien dice «sí lo hacíamos» y no hay registro, la
> práctica no pasa de **PI**. El Equipo Faro busca los dos tipos cuando una práctica es candidata a hallazgo.

### Caracterizar una práctica: FI, LI, PI, NI, NY

| Caracterización | En el curso | Cuándo ([fuentes §4(e)](../fuentes.md)) | ¿Lleva debilidad? |
|:---:|---|---|:---:|
| **FI** | Totalmente implementada | Evidencia suficiente y adecuada, sin debilidades | No |
| **LI** | Mayormente implementada | Evidencia suficiente y adecuada, con una o más debilidades | Sí |
| **PI** | Parcialmente implementada | Falta evidencia o es inadecuada, aunque algunos aspectos se implementan; o la evidencia se **contradice** | Sí |
| **NI** | No implementada | Falta evidencia y no permite concluir que la práctica se haga | Sí |
| **NY** | Aún no | El proyecto todavía no llegó a la etapa en que le toca la práctica | — |

La **debilidad** es la brecha entre lo que hizo el equipo y lo que espera el modelo, escrita sobre la práctica y nunca sobre una persona:
«las acciones correctivas no tienen fecha de cierre», no «Bruno no las cerró». Cuidado con la sigla: **PI** es *Partially Implemented* en la escala
y también **Integración de Producto** como área de proceso (semana 13).

### Agregar: de las prácticas al área

SCAMPI agrega por **consenso del equipo**: si todas son FI (o NY), el área queda FI; si todas son FI o LI, queda LI; si hay mezcla con PI o NI,
el equipo **juzga** el impacto de las debilidades. El plan del Equipo Faro (§5) fija una regla más estricta y sin juicio, que es la que aplica
el script `caracterizar.py`:

| Prácticas del área | Estado del área (regla del curso) |
|---|---|
| Todas FI (o NY) | ✅ Satisfecha |
| Solo FI y LI | 🟡 Satisfecha con debilidades |
| Al menos una PI o NI | ❌ No satisfecha |

Y aparte, el **porcentaje FI + LI** (sin contar NY), que es el indicador de MC-13. Los dos datos se reportan juntos, porque miden cosas distintas:
el porcentaje dice **cuánto** se hace; el estado por área dice **si alcanza** para el nivel.

### ISO/IEC 29110 PM: el mismo proyecto, otra vara

El checklist también revisa la **Gestión del Proyecto (PM)** del perfil Básico de la ISO/IEC 29110: PM.1 Planificación, PM.2 Ejecución del plan,
PM.3 Evaluación y control y PM.4 Cierre (semana 3). Allí no se usa la escala de SCAMPI sino **Sí / Parcial / No**, y la meta **MC-03** pide que al
menos el 80 % de los criterios tenga evidencia completa.

<!-- gen:enlaces -->
> [!TIP]
> **Explicación interactiva de la semana 12:** [ábrela en GitHub Pages](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-12/)
> o, si clonaste el repositorio, con doble clic en [`docs/interactivo/semana-12/index.html`](../../interactivo/semana-12/index.html).
<!-- /gen:enlaces -->

## 🛠️ Taller guiado: el caso guía

El *Equipo Faro* dedicó la semana 12 a la tarea **T-12 Auditar la gestión del proyecto (29110 PM)**. Fernanda y Helena caracterizaron; Julia revisó.
Todo está en la rama `semana-12`:

```bash
git diff semana-11 semana-12 --stat
#  herramientas/calidad/caracterizar.py               (nuevo)
#  proyecto/09-auditoria/plan-auditoria.md            (nuevo)
#  proyecto/09-auditoria/checklist-gestion.md         (nuevo)
#  proyecto/09-auditoria/checklist-gestion-cmmi.csv   (nuevo: 48 prácticas)
#  proyecto/09-auditoria/checklist-gestion-29110.csv  (nuevo: PM-01 a PM-12)
#  proyecto/09-auditoria/resumen-gestion-cmmi.csv     (nuevo: lo genera el script)
#  proyecto/09-auditoria/entrevista-gestion.md        (nuevo)
#  proyecto/02-gestion-29110/registro-seguimiento.csv (+1 fila: T-12)
```

### Bloque A · El plan de auditoría y las reglas de evidencia

Abre [`plan-auditoria.md`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-12/proyecto/09-auditoria/plan-auditoria.md).

- [ ] Lee el encabezado: **método** (SCAMPI v1.3 como referencia, clase C), **unidad evaluada** (el proyecto del Equipo Puente: una sola
  *basic unit*, sin funciones de soporte separadas), **alcance** (MC-13 gestión, MC-15 ingeniería, 29110 PM y SI, 25010) y **líder**. ¿Qué frase
  justifica que sea clase C y no A?
- [ ] Revisa la §1, fases y calendario. La fase 2 dura cuatro semanas: gestión (S12), ingeniería (S13), producto (S14) y resultados (S15).
  La fase 3 es el informe de la semana 16.
- [ ] Lee las cuatro **reglas de evidencia** (§2). Escribe al margen un ejemplo propio de cada una con artefactos de SW1.
- [ ] Mira la §3, participantes: cada integrante del Equipo Puente puede afirmar solo sobre las áreas en que trabajó (el coordinador sobre PP, PMC
  y MA; la analista sobre REQM, RD y VAL; la responsable de configuración sobre CM, TS y PI; la tester sobre VER, VAL y PPQA).
- [ ] Lee la §4, confidencialidad e independencia: los hallazgos hablan de **prácticas**; ningún auditor revisa lo que él mismo produjo; las afirmaciones
  van al informe **sin el nombre** de quien las dijo.

> [!IMPORTANT]
> **Punto de control A.** Para cada una de estas evidencias, di si vale y para qué práctica: (1) `riesgos.csv` para PMC SP 1.3; (2) la opinión de la
> patrocinadora sobre la arquitectura para TS; (3) las firmas del acta del equipo para PP SP 3.3. (1 vale solo en parte: tiene el estado final,
> no el historial, por eso queda LI; 2 no vale: no participó en la práctica; 3 vale: es producto de obtener el compromiso con el plan.)

### Bloque B · Caracterizar las prácticas y ejecutar `caracterizar.py`

Abre [`checklist-gestion.md`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-12/proyecto/09-auditoria/checklist-gestion.md) y su versión
en datos, [`checklist-gestion-cmmi.csv`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-12/proyecto/09-auditoria/checklist-gestion-cmmi.csv)
(columnas `area,practica,titulo_curso,caracterizacion,evidencia,debilidad`). La evidencia viene del repositorio de SW1, rama `semana-16`.

- [ ] Comprueba **tres** caracterizaciones abriendo la evidencia en SW1. No se cree a un checklist: se abre su evidencia.

  | Práctica | Caract. | Evidencia en SW1 | Qué debes ver |
  |---|:---:|---|---|
  | PP SP 2.2 Identificar los riesgos | FI | [`04-charter/riesgos.csv`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/04-charter/riesgos.csv) | R-01 a R-08 con probabilidad, impacto, respuesta y responsable |
  | PMC SP 1.3 Monitorear los riesgos | LI | el mismo `riesgos.csv` | Una sola columna `estado` con el valor final: no hay revisiones con fecha |
  | CM SP 3.2 Auditorías de configuración | LI | [`06-openup/auditoria-configuracion.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/06-openup/auditoria-configuracion.md) | AC-01 a AC-16 revisan ramas y líneas base, no el contenido: `dev-private.pem` sigue en el repositorio público de LP2 |

- [ ] Lee las prácticas **PI** y **NI**. Hay ocho PI y dos NI. Fíjate en la razón de cada una: REQM SP 1.5 es PI porque la evidencia **se
  contradice** (el [Charter v1.3](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/04-charter/project-charter.md) cita 12 RF y un
  servidor en la nube, mientras la línea base tiene 13 RF y la decisión DA-05 descartó la nube); PPQA SP 1.1 y 2.1 son NI porque **no existe** ningún
  registro de evaluación independiente ni de no conformidades.
- [ ] Ejecuta el script en tu clon del caso guía, en la rama de la semana (acepta el CSV con o sin BOM, así que puedes editarlo en Excel):

  ```bash
  git switch semana-12
  python3 herramientas/calidad/caracterizar.py proyecto/09-auditoria/checklist-gestion-cmmi.csv \
    proyecto/09-auditoria/resumen-gestion-cmmi.csv
  #       area         FI         LI         PI         NI         NY  pct_FI_LI     estado
  #       REQM          3          1          1          0          0         80 no satisfecha
  #         PP         10          3          1          0          0         93 no satisfecha
  #        PMC          6          3          1          0          0         90 no satisfecha
  #         CM          6          1          0          0          0        100 satisfecha con debilidades
  #       PPQA          0          0          2          2          0          0 no satisfecha
  #         MA          1          4          3          0          0         62 no satisfecha
  #      Total         26         12          8          2          0         79
  git status --short proyecto/09-auditoria   # sin salida = el mismo resumen del Equipo Faro
  ```

- [ ] Lee el script ([`caracterizar.py`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-12/herramientas/calidad/caracterizar.py), 60 líneas):
  la función `estado()` aplica la regla del plan (§5) y el porcentaje excluye las NY. Si una celda trae una caracterización que no es de la escala,
  el script se detiene y te dice en qué fila.
- [ ] Ahora la idea central de la semana. Responde con los números del resumen:

  | Pregunta | Respuesta |
  |---|---|
  | ¿Se cumple MC-13 (≥ 70 % de prácticas FI o LI)? | **Sí**: 38 de 48 = **79 %** ✅ |
  | ¿Cuántas áreas quedan satisfechas? | **Una**: CM, y **con debilidades** (SP 3.2) |
  | ¿Cuál es la peor? | **PPQA: 0 %** (2 PI y 2 NI) |
  | ¿Por qué PP, con 93 %, queda «no satisfecha»? | Por una sola PI: SP 2.5, competencias registradas sin plan para cubrir las que faltan |

  **El porcentaje global (79 %) esconde que cinco de las seis áreas no quedan satisfechas.** El checklist del Equipo Faro lo escribe justo debajo
  de la tabla, y su gráfico por área deja ver la barra de PPQA en cero.
- [ ] Revisa la parte 29110 en [`checklist-gestion-29110.csv`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-12/proyecto/09-auditoria/checklist-gestion-29110.csv):
  12 criterios PM-01 a PM-12. Nueve «Sí», dos «Parcial» (PM-08 acciones correctivas, PM-09 seguimiento de riesgos) y un «No» (PM-10 consistencia
  entre productos de trabajo). **MC-03: 9 de 12 = 75 % frente a ≥ 80 % → ❌ no se cumple.** Los tres incumplimientos están en **PM.3 Evaluación y control**.

> [!IMPORTANT]
> **Punto de control B.** Cambia en una copia del CSV la caracterización de PPQA SP 1.2 de PI a LI y vuelve a correr el script. ¿Cambia el estado de
> PPQA? ¿Y el total? (No cambia el estado: siguen dos NI. El total pasa a 39 de 48 = 81 %.) Concluye: subir el porcentaje no basta; hay que eliminar
> las PI y NI de **cada** área.

### Bloque C · La entrevista de validación

Abre [`entrevista-gestion.md`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-12/proyecto/09-auditoria/entrevista-gestion.md). Es la fase
2.5 de SCAMPI: **validar los hallazgos preliminares** con quienes hicieron el trabajo.

- [ ] Revisa el encabezado: los entrevistados aparecen por **rol** («coordinación, análisis y configuración»), no por nombre. Fernanda conduce,
  Helena pregunta, Julia registra.
- [ ] Lee las seis preguntas y decide, antes de mirar la columna «Efecto», si cada respuesta **confirma**, **refuta** o **no basta**:

  | # | Pregunta (resumen) | Respuesta (resumen) | Práctica | Efecto |
  |:---:|---|---|---|---|
  | 1 | ¿Alguien distinto del autor revisaba? | Cada uno revisaba lo suyo | PPQA SP 1.2 | Confirma HP-G1 |
  | 2 | ¿Cómo decidían qué medir? | Velocidad y burndown porque Scrum lo pide; los indicadores del Charter no | MA SP 1.1–1.2 | Confirma HP-G2 |
  | 3 | ¿Por qué el Charter cita 12 RF y nube? | Se aprobó antes de SC-002 y del servidor local; no se actualizó | REQM SP 1.5 | Confirma HP-G3 |
  | 4 | ¿Cómo sabían que una acción se cumplió? | Lo comentábamos en la siguiente retrospectiva | PMC SP 2.3 | **No basta**: afirmación sin artefacto, queda PI |
  | 5 | ¿La auditoría de configuración revisó el contenido? | Ramas, etiquetas y líneas base, no cada archivo | CM SP 3.2 | Confirma HP-G5 |
  | 6 | ¿Los riesgos se revisaban con fecha? | En la daily; en el CSV solo el estado final | PMC SP 1.3 | Confirma la debilidad (LI) |

- [ ] Aplica la regla de quién puede afirmar: la pregunta 5 solo vale si responde quien tuvo a cargo la configuración; la 6, quien coordinó el
  seguimiento. Una respuesta de la patrocinadora sobre la auditoría de configuración no se registraría como afirmación.
- [ ] Lee la línea final: el Equipo Puente **revisó el resumen** al día siguiente y no pidió cambios. Así se valida un acta.

> [!WARNING]
> El checklist es un documento de trabajo y su tabla de hallazgos preliminares menciona quién confirmó cada uno. El **informe final** (semana 16) no
> puede hacerlo: el plan (§4) exige que las afirmaciones se registren sin el nombre del entrevistado. Al consolidar, escribe «el coordinador
> del proyecto afirmó…» o, mejor, «en la entrevista se confirmó…».

> [!IMPORTANT]
> **Punto de control C.** Un integrante te dice en el pasillo: «Las acciones de la retrospectiva siempre se cerraron, te lo aseguro». ¿Sube PMC
> SP 2.3 a LI? (No con esa sola afirmación: necesitas un artefacto que muestre el cierre de **cada** acción. Si existe, cítalo y reconsidera la
> caracterización por consenso.)

### Bloque D · Hallazgos preliminares HP-G1 a HP-G5

En la §4 del checklist, las prácticas débiles se agrupan en **hallazgos preliminares**. Un hallazgo no es una práctica: es una brecha con criterio,
evidencia y efecto, que puede cubrir varias prácticas.

| ID | Hallazgo preliminar | Criterio | Validado |
|---|---|---|:---:|
| HP-G1 | No hay aseguramiento de la calidad independiente de procesos ni de productos | PPQA SP 1.1, 1.2, 2.1; 12207 7.2.3 | ✅ |
| HP-G2 | La medición no tiene objetivos, fichas ni procedimientos; los indicadores del Charter no se midieron | MA SP 1.2–1.4, 2.1 | ✅ |
| HP-G3 | Los documentos de gestión no se mantienen alineados con los requerimientos y decisiones vigentes | REQM SP 1.5; 29110 PM.3 | ✅ |
| HP-G4 | Las acciones correctivas no se siguen hasta su cierre | PMC SP 2.2–2.3 | 🟡 afirmación sin artefacto |
| HP-G5 | La auditoría de configuración no revisa el contenido: hay una clave privada versionada | CM SP 3.2 | ✅ |

- [ ] Relaciona cada hallazgo con las áreas «no satisfechas» del resumen. ¿Qué área no satisfecha **no** tiene hallazgo propio? (PP, por SP 2.5;
  el Equipo Faro la dejó como debilidad menor. Discute si merece un hallazgo.)
- [ ] Ordena los hallazgos por su efecto en una evaluación de nivel 2. HP-G1 va primero: sin PPQA no hay nivel 2, y es la práctica que habría
  detectado HP-G3 y HP-G5 a tiempo.
- [ ] Revisa el costo en el registro de seguimiento: T-12, 25 h planificadas y **30 reales** (+5 h por caracterizar 48 prácticas con evidencia). La
  acción para la semana 13: repartir las prácticas de ingeniería entre **dos** auditores.

  ```bash
  git show semana-12:proyecto/02-gestion-29110/registro-seguimiento.csv | tail -1
  ```

> [!IMPORTANT]
> **Punto de control D.** Escribe el primer párrafo que leería Rosa sobre la gestión (máximo cuatro líneas). Debe dar el 79 % **y** decir cuántas
> áreas quedan satisfechas, nombrar PPQA y decir que MC-03 no se cumple. Compáralo con los dos titulares del reto de arranque.

## 🚀 Ahora tu proyecto

Usa las plantillas: [plan de auditoría](../../plantillas/plan-auditoria.md), [checklist de gestión](../../plantillas/checklist-gestion.md)
(con sus CSV vacíos: [CMMI, 48 prácticas](../../plantillas/csv/checklist-gestion-cmmi.csv) y [29110 PM, 12 criterios](../../plantillas/csv/checklist-gestion-29110.csv))
y [acta de entrevista](../../plantillas/acta-entrevista.md). El script `caracterizar.py` del caso guía funciona con tu CSV si conservas las columnas
`area` y `caracterizacion`.

**🔎 Ruta de auditoría.** Auditas la gestión del proyecto del equipo auditado.

- [ ] **1.** Escribe el plan: clase C (justifica por qué), fases con las fechas de las semanas 12 a 16, reglas de evidencia y la tabla de quién puede
  afirmar sobre qué área.
- [ ] **2.** Caracteriza las 48 prácticas con la evidencia del repositorio auditado. Cada celda de evidencia con **ruta o enlace**; cada caracterización
  distinta de FI, con su **debilidad**. Usa NY solo si el proyecto aún no llegó a esa etapa, y explícalo.
- [ ] **3.** Ejecuta el script y copia el resumen al checklist. Escribe debajo, en una frase, cuántas áreas quedan satisfechas y cuál es la peor.
- [ ] **4.** Redacta 3 a 6 hallazgos preliminares y valídalos en una entrevista de 30 a 45 minutos con quienes hicieron el trabajo. El acta,
  sin nombres en las conclusiones; pide al equipo auditado que la revise.

**🛠️ Ruta de desarrollo.** **Autoauditas** la gestión de tu propio proyecto: es la versión más exigente, porque eres juez y parte.

- [ ] **1.** Haz el mismo plan, pero declara la falta de independencia como limitación y compénsala: cada área la caracteriza el integrante
  que **menos** participó en ella, y otro equipo del curso valida tus hallazgos.
- [ ] **2.** Caracteriza con lo que está **en el repositorio**, no con lo que recuerdas haber hecho. Si una práctica se hizo pero no dejó artefacto,
  es PI aunque te duela.
- [ ] **3.** Ejecuta el script y, por cada área no satisfecha, escribe una acción de mejora concreta con responsable y fecha (por ejemplo, una ficha
  de métrica para MA o una revisión cruzada de pull requests para PPQA).
- [ ] **4.** Pide al equipo par que te entreviste con tus hallazgos preliminares: ellos registran el acta.

**Evidencia que debe quedar en el repositorio de tu equipo:**

| Archivo | Contenido mínimo | Ruta |
|---|---|:---:|
| `proyecto/09-auditoria/plan-auditoria.md` | Clase y justificación, fases con calendario, reglas de evidencia, participantes, confidencialidad | Ambas |
| `proyecto/09-auditoria/checklist-gestion-cmmi.csv` | 48 prácticas con caracterización, evidencia enlazada y debilidad en toda práctica que no sea FI | Ambas |
| `proyecto/09-auditoria/checklist-gestion-29110.csv` | PM-01 a PM-12 con Sí / Parcial / No y evidencia | Ambas |
| `proyecto/09-auditoria/resumen-gestion-cmmi.csv` | Generado por el script, con el comando escrito en el checklist | Ambas |
| `proyecto/09-auditoria/checklist-gestion.md` | Resumen por área, respuesta a las metas de la matriz, hallazgos preliminares | Ambas |
| `proyecto/09-auditoria/entrevista-gestion.md` | Preguntas, respuestas resumidas, práctica y efecto; validación del acta | Ambas |
| `proyecto/02-gestion-29110/registro-seguimiento.csv` | Fila de la semana 12 con horas plan y reales | Ambas |

## 🤝 Dinámica de equipo: «Caracterización a ciegas» (25 min)

**Objetivo:** comprobar que la caracterización depende de la evidencia y no de quién caracteriza.

| Rol | Quién | Qué hace |
|---|---|---|
| Auditor(a) A | 1 integrante | Caracteriza 6 prácticas elegidas por el facilitador, solo con la evidencia |
| Auditor(a) B | 1 integrante | Caracteriza las mismas 6 por separado, sin hablar con A |
| Facilitador(a) | 1 integrante | Elige 2 prácticas de PP, 2 de PMC y 2 de MA; cronometra; conduce el consenso |
| Abogado(a) del auditado | 1 integrante | Defiende al equipo auditado: «eso sí lo hacíamos», «la debilidad es injusta» |
| Secretario(a) | 1 integrante | Registra las diferencias A/B, la decisión final y su razón |

1. **(8 min)** A y B caracterizan por separado y escriben la debilidad de cada práctica que no sea FI.
2. **(10 min)** Se comparan. Cada diferencia se resuelve **por consenso** con la evidencia en pantalla. El abogado puede aportar afirmaciones,
   pero solo cuentan si vienen de alguien que participó y, para subir de PI, si hay un artefacto.
3. **(7 min)** El secretario cuenta cuántas de las 6 coincidieron al inicio. Si fueron menos de 4, la regla de evidencia del plan no es lo bastante
   clara: reescríbanla.

> [!TIP]
> SCAMPI pide consenso porque dos auditores honestos pueden leer distinto la misma evidencia. El desacuerdo no es un fracaso: es la señal de que una
> regla del plan necesita precisión.

## 🆘 ¿Te atascaste?

<details>
<summary><b><code>caracterizar.py</code> dice «Caracterización inválida»</b></summary>

La columna `caracterizacion` solo admite FI, LI, PI, NI o NY, en mayúsculas. Revisa celdas con emoji (🟢 FI), espacios internos, minúsculas o vacías.
El script ya tolera el BOM que agrega Excel al guardar como «CSV UTF-8» y los espacios al inicio y al final de la celda.
</details>

<details>
<summary><b>El script falla con <code>KeyError: 'caracterizacion'</code></b></summary>

El CSV no tiene la cabecera esperada o Excel lo guardó con punto y coma. Abre el archivo en un editor de texto: la primera línea debe empezar con
`area,practica,...` separada por comas. En Excel en español, usa «Datos → Desde texto/CSV» para abrirlo y guárdalo como «CSV UTF-8 (delimitado por comas)».
</details>

<details>
<summary><b>No sé si poner LI o PI</b></summary>

Pregúntate si la evidencia **alcanza** para decir que la práctica se hace. Si alcanza y hay algo mejorable, es LI. Si falta evidencia, es inadecuada o
se contradice, es PI. Ejemplo del caso: PMC SP 1.3 es LI (los riesgos se siguieron, aunque sin historial con fecha); REQM SP 1.5 es PI (los documentos
se contradicen).
</details>

<details>
<summary><b>Nuestro proyecto no tiene alguna práctica porque aún no llegamos ahí</b></summary>

Eso es NY, y el script la excluye del porcentaje. Pero úsala con cuidado: NY es para la **etapa** del trabajo («aún no hay entrega»), no para lo que el
equipo decidió no hacer. Si una práctica debía hacerse y no se hizo, es NI.
</details>

<details>
<summary><b>El porcentaje global se cumple y aun así casi todas las áreas salen «no satisfechas». ¿Hicimos algo mal?</b></summary>

No. Es el mismo resultado del caso guía (79 % y una sola área satisfecha). Reporta los dos datos: el porcentaje responde la meta de la matriz; el estado por
área dice si alcanza para el nivel. Lo incorrecto sería reportar solo uno.
</details>

<details>
<summary><b>En la ruta de desarrollo, ¿puedo corregir una práctica antes de caracterizarla?</b></summary>

Caracteriza **primero** el estado real con fecha y versión. Luego corrige y registra la mejora; en la siguiente evaluación se verá el cambio. Si corriges antes,
pierdes la línea base y nadie podrá saber cuánto mejoraste.
</details>

## 🏅 Retos por niveles

### 🥉 Básico · Agrega MA a mano

Sin usar el script, toma las 8 prácticas de MA del CSV (1 FI, 4 LI, 3 PI) y calcula el porcentaje FI + LI y el estado del área. Luego di qué
prácticas tendrían que cambiar, y a qué, para que MA quede «satisfecha con debilidades».

<details>
<summary>Pista</summary>

(1 + 4) / 8 = 62.5 %, que el script redondea a 62. Hay PI, así que queda «no satisfecha». Para quedar «satisfecha con debilidades», SP 1.2, 1.3 y 1.4
tendrían que llegar al menos a LI: fichas de cada medida, un procedimiento de recolección y uno de análisis escritos **antes** de medir.
</details>

### 🥈 Intermedio · La regla del curso frente a la de SCAMPI

La regla del plan (§5) marca un área como «no satisfecha» con una sola PI. SCAMPI deja ese caso al **juicio** del equipo según el impacto de las
debilidades. Con el resumen del caso, ¿qué áreas podrían discutirse con la regla de SCAMPI y cuáles no? Argumenta una.

<details>
<summary>Pista</summary>

PP (10 FI, 3 LI, 1 PI) y PMC (6 FI, 3 LI, 1 PI) tienen una sola PI entre muchas FI: un equipo podría argumentar LI si la debilidad tiene poco impacto.
PPQA (2 PI y 2 NI) no admite discusión. Escribe tu argumento con el impacto de la debilidad concreta (por ejemplo, PP SP 2.5) y recuerda que el plan del
caso eligió la regla estricta **antes** de ver los datos: cambiarla ahora sería ajustar la vara al resultado.
</details>

### 🥇 Avanzado · Segunda mirada a HP-G4

HP-G4 es el único hallazgo que la entrevista no validó del todo. Abre la retrospectiva del
[Sprint 1](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/05-scrum/sprint-01/retrospectiva.md) y los
[eventos del Sprint 2](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/05-scrum/sprint-02/eventos.md) de SW1. ¿Qué dicen
sobre las acciones de mejora, sus responsables y su cierre? ¿Confirman o refutan la evidencia con la que se caracterizaron PMC SP 2.2 y SP 2.3?
Si tu conclusión cambia una caracterización, calcula el efecto en el estado de PMC y redacta la nota de cambio para el checklist.

<details>
<summary>Pista</summary>

Busca la tabla de acciones de mejora del Sprint 1 (columnas de responsable y de cómo se verificará) y, en el Sprint 2, la tabla que revisa si cada acción se
cumplió. Mira también si la acción nueva que se agrega allí tiene un cierre posterior. Recuerda la regla: un artefacto que contradice una afirmación o una
caracterización **gana**, y el cambio se decide por consenso y se versiona. Fíjate en que PMC solo tiene una PI: si cambiara, cambiaría también el estado del área.
</details>

## ✅ Autoevaluación

<details>
<summary><b>1. ¿Por qué la auditoría del Equipo Faro es de clase C y qué no puede afirmar por eso?</b></summary>

Porque la líder no es una líder evaluadora certificada: el plan lo dice en su encabezado. La clase C no admite calificaciones: el informe
no puede decir «es nivel 2» o «no es nivel 2», pero sí qué prácticas están implementadas y qué áreas impedirían el nivel.
</details>

<details>
<summary><b>2. ¿Qué dos tipos de evidencia objetiva usa SCAMPI y cuándo vale cada uno?</b></summary>

Artefactos, que valen si son producto de la práctica evaluada, y afirmaciones, que valen si las da alguien que participó en la práctica. Una afirmación
sin artefacto no alcanza para FI ni LI.
</details>

<details>
<summary><b>3. ¿Qué diferencia hay entre LI y PI?</b></summary>

En LI la evidencia es suficiente y adecuada, pero hay alguna debilidad. En PI falta evidencia, es inadecuada o se contradice, aunque algunos aspectos se
implementan. Ejemplo: PMC SP 1.3 (LI) frente a REQM SP 1.5 (PI, documentos contradictorios).
</details>

<details>
<summary><b>4. El caso guía tiene 79 % de prácticas FI o LI. ¿Por qué no basta para decir que la gestión está bien?</b></summary>

Porque el porcentaje compensa entre áreas: con la regla de agregación, cinco de las seis áreas tienen al menos una PI o NI y quedan no satisfechas; solo CM
queda satisfecha, con debilidades, y PPQA tiene 0 %. CMMI exige que **cada** área alcance sus metas.
</details>

<details>
<summary><b>5. ¿Se cumple la meta MC-03 de la ISO/IEC 29110 PM? ¿Dónde están las fallas?</b></summary>

No: 9 de 12 criterios con evidencia completa = 75 %, frente a ≥ 80 %. Los incumplimientos (PM-08 y PM-09 parciales, PM-10 sin evidencia) están todos en
PM.3 Evaluación y control.
</details>

## 🏠 Actividad autónoma (1 h)

**Desarrollo del proyecto del semestre: auditoría de la gestión.**

Entrega en el repositorio de tu equipo:

- [ ] `proyecto/09-auditoria/checklist-gestion-cmmi.csv` con las 48 prácticas caracterizadas, evidencia enlazada y debilidad en cada práctica que no sea FI.
- [ ] `proyecto/09-auditoria/resumen-gestion-cmmi.csv` generado por el script, y el comando escrito en `checklist-gestion.md`.
- [ ] `proyecto/09-auditoria/checklist-gestion-29110.csv` con PM-01 a PM-12 y el porcentaje para tu meta de gestión.
- [ ] Un párrafo en `checklist-gestion.md` que reporte **a la vez** el porcentaje global y cuántas áreas quedan satisfechas.
- [ ] La fila de la semana 12 en `registro-seguimiento.csv`.

## 🏁 Cierre

**Ya sé hacer…**

- [ ] Distinguir las clases A, B y C de SCAMPI y justificar cuál aplica a mi auditoría.
- [ ] Ubicar mi trabajo en las tres fases de SCAMPI con su calendario.
- [ ] Decidir si un artefacto o una afirmación vale como evidencia de una práctica.
- [ ] Caracterizar una práctica como FI, LI, PI, NI o NY y escribir su debilidad sin nombrar personas.
- [ ] Agregar las prácticas por área con un script y explicar por qué el porcentaje global no basta.
- [ ] Validar hallazgos preliminares en una entrevista y registrar el efecto de cada respuesta.

**Guarda tu avance:**

```bash
git switch -c semana-12-auditoria-gestion
git add proyecto/09-auditoria proyecto/02-gestion-29110/registro-seguimiento.csv
git commit -m "Agrega el plan de auditoría y el checklist de gestión caracterizado con SCAMPI"
git push -u origin semana-12-auditoria-gestion   # luego abre el pull request en GitHub
```

**La próxima semana:** la misma auditoría, ahora sobre **ingeniería** (semana 13): las áreas RD, TS, PI, VER y VAL de CMMI y la
**Implementación de Software (SI)** de la ISO/IEC 29110. Reutilizarás el plan, el script y el formato del checklist, y la entrevista será con quienes
construyeron el sistema. Trae listo el plan de hoy: la fase 2 continúa.
