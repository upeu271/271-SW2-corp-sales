# Semana 11 · CMMI: niveles de madurez y áreas de proceso de Ingeniería

<!-- gen:encabezado -->
| Unidad | Semana | Fechas | Rama de inicio | Rama de llegada | Tiempo total |
|---|:---:|---|---|---|---|
| 3. Modelo de madurez y desarrollo de la auditoría | 11 de 16 | 24/05–30/05/2027 | [`semana-10`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-10) | [`semana-11`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-11) | 4 h académicas (2 h teoría + 2 h práctica) + 1 h autónoma |
<!-- /gen:encabezado -->

<!-- gen:meditacion -->
## 🙏 Meditación (3–5 min) · Avanzar hacia la madurez, un nivel a la vez

**Dimensión del carácter:** Ejecución

**Lectura:** Hebreos 6:1

**Idea central del pasaje:** El autor anima a sus lectores a no quedarse dando vueltas sobre los fundamentos que ya conocen, sino a seguir adelante hacia la madurez. Los cimientos no se desprecian: se dan por puestos para poder construir encima.

CMMI piensa parecido. El nivel 3 no se alcanza saltándose el 2: primero hay que planificar, seguir, controlar la configuración y asegurar la calidad de cada proyecto, y solo sobre esa base tiene sentido definir procesos para toda la organización. Esta semana el Equipo Faro descubrió que el Equipo Puente tiene cimientos sólidos (requerimientos, plan y configuración) y una pieza que falta: nadie revisó su trabajo de forma independiente. Esa pieza le impediría subir de nivel, aunque todo lo demás esté bien. El pasaje no pide perfección inmediata; pide no instalarse. Madurar es ejecutar el siguiente paso pendiente, no el más vistoso. En tu aprendizaje autónomo pasa lo mismo: no se trata de saber un poco de todo, sino de identificar con honestidad qué fundamento te falta y trabajarlo hasta que deje de depender del ánimo del día.

**Para dialogar:** ¿Cuál es el «área de proceso débil» de tu forma de estudiar, la que te impide pasar al siguiente nivel aunque lo demás vaya bien?

**Aplicación práctica:** Elige esta semana una sola práctica que hoy haces «cuando te acuerdas» (por ejemplo, revisar el trabajo de un compañero antes del merge) y déjala escrita como regla del equipo, con quién la hace y dónde queda el registro.

<sub>Esta meditación forma parte de las [16 meditaciones del curso](../../meditaciones.md).</sub>
<!-- /gen:meditacion -->

## 🎯 Meta de hoy

En la Unidad 2 evaluaste el **producto** con la ISO/IEC 25010:2023. Hoy empieza la Unidad 3 y cambias de pregunta: ya no «¿qué tan bueno es el
software?», sino **«¿qué tan maduro es el proceso que lo produjo?»**. Para responderla usarás **CMMI-DEV v1.3**, el modelo que nombra el sílabo
(con su tabla de equivalencias a CMMI V3.0).

Al terminar la sesión, tu equipo tendrá en su repositorio el **mapeo del proyecto a CMMI** (`proyecto/08-madurez-cmmi/mapeo-cmmi.md`):

1. Las **áreas de proceso** que entran en tu evaluación (las de nivel 2 y las cinco de Ingeniería), cada una con lo que busca, dicho con tus palabras.
2. La **evidencia que ya conoces** para cada área, con enlace al archivo.
3. Una **estimación preliminar** por área (fuerte, media o débil) con su argumento, y las áreas que **no aplican** con su razón.
4. La **lista de evidencias que vas a pedir** en las auditorías de las semanas 12 a 14.

¿Para qué sirve? El producto de la Unidad 3 es el **informe de auditoría (o de desarrollo) basado en CMMI y SCAMPI**. El mapeo de hoy es su mapa
de ruta: dice qué áreas auditarás, dónde buscarás y qué esperas encontrar. Las semanas 12 y 13 lo convierten en checklists práctica por práctica
y lo confirman o lo corrigen con evidencia.

## 🔥 Reto de arranque

Lee este caso. Es **hipotético** (lo armamos para la clase), pero el malentendido es muy común.

> Una pequeña empresa de software publica en su web: «**Somos CMMI nivel 3**». Un cliente le pide el respaldo y recibe un informe interno:
> el equipo revisó sus propios proyectos con una lista de preguntas, y todas las áreas de Ingeniería salieron «muy bien». Las pruebas
> automatizadas son excelentes y cada requerimiento tiene su caso de prueba. Al preguntar por la **revisión independiente de la calidad**,
> responden: «No la necesitamos, nuestras pruebas son muy buenas». Y al preguntar por los **procesos estándar de la organización**:
> «Cada proyecto trabaja a su manera, pero todos trabajan bien».

En grupos de tres, durante **7 minutos**:

1. ¿Puede una empresa declararse «nivel 3» con una autoevaluación interna? ¿Qué tipo de evaluación haría falta?
2. Si las áreas de Ingeniería están «muy bien», ¿por qué la falta de revisión independiente podría impedir incluso el **nivel 2**?
3. «Cada proyecto trabaja a su manera»: ¿qué parte del nivel 3 contradice esa frase?

> [!NOTE]
> Tres trampas en un solo anuncio. **Uno:** según SCAMPI v1.3, solo la clase A produce *ratings* (niveles) reconocidos, y la dirige un evaluador
> líder certificado; una clase C no admite *ratings* (y desde 2024 solo se aceptan *appraisals* oficiales con CMMI V3.0). **Dos:** en la representación
> por etapas el nivel **no es un promedio**: lo limita el área más débil, y el aseguramiento de la calidad (PPQA) es de nivel 2. **Tres:** el nivel 3
> exige procesos **de la organización**, no solo buenos proyectos. Hoy aprenderás a leer CMMI sin caer en ninguna de las tres.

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

### CMMI-DEV v1.3 en una tabla

| Dato | Valor | Confianza |
|---|---|---|
| Modelo | *CMMI for Development, Version 1.3*, SEI, noviembre de 2010 (CMU/SEI-2010-TR-033) | Verificado |
| Áreas de proceso | **22**, en cuatro categorías: Gestión de Proyectos, Soporte, Ingeniería y Gestión de Procesos | Verificado |
| Niveles de madurez | **1** Inicial · **2** Gestionado · **3** Definido · **4** Gestionado cuantitativamente · **5** En optimización | Verificado |
| Ingeniería | Exactamente **cinco** áreas, todas de nivel 3: RD, TS, PI, VER y VAL | Verificado |
| Cuidado | **REQM** es de la categoría **Gestión de Proyectos** (nivel 2), no de Ingeniería | Verificado |
| Método de evaluación | **SCAMPI v1.3**: clases A, B y C; solo la A produce *ratings* | Verificado |
| Sucesor | CMMI V3.0 (ISACA, 2023): «áreas de práctica» en lugar de «áreas de proceso» | Verificado (secundaria) |

Todo sale de [fuentes verificadas §4](../fuentes.md). Los nombres en español son **traducciones del curso**; cuando cites el modelo, da también el
nombre en inglés. Y recuerda: CMMI tiene derechos de autor; aquí solo usamos nombres, estructura y explicaciones propias.

### Dos representaciones: por etapas y continua

CMMI se puede leer de dos maneras. Las dos usan las **mismas áreas de proceso**; cambia qué se mide.

| | Representación **por etapas** | Representación **continua** |
|---|---|---|
| Qué se califica | La **organización** completa | Cada **área de proceso** por separado |
| Escala | **Niveles de madurez** 1 a 5 | **Niveles de capacidad** de cada área |
| Qué áreas | Un conjunto **predefinido** por nivel: para el 2, las siete de nivel 2; para el 3, esas siete más las once de nivel 3 | Las que **tú eliges**, según tus objetivos de mejora |
| Resultado típico | «La organización está en el nivel 2» | Un **perfil**: «REQM en 2, PPQA en 0, VER en 1…» |
| Sirve para | Compararse con otras organizaciones, cumplir un requisito de contrato | Mejorar primero lo que más duele |

> [!WARNING]
> Los niveles de capacidad de la **V3.0** están verificados: 0 Incompleto, 1 Inicial, 2 Gestionado, 3 Definido.
> PENDIENTE: verificar en CMU/SEI-2010-TR-033 los nombres de los niveles de capacidad de la **v1.3** (fuentes §4 aún no los registra).
> Por eso en el curso usamos la representación **por etapas** para la estimación y la lectura **área por área** para describir el perfil, sin numerarlo.

### Los cinco niveles de madurez y sus áreas

```mermaid
flowchart TB
    N5["5 En optimización<br/>OPM · CAR"] --- N4["4 Gestionado cuantitativamente<br/>OPP · QPM"]
    N4 --- N3["3 Definido<br/>Ingeniería: RD · TS · PI · VER · VAL<br/>IPM · RSKM · DAR · OPD · OPF · OT"]
    N3 --- N2["2 Gestionado<br/>REQM · PP · PMC · SAM · CM · PPQA · MA"]
    N2 --- N1["1 Inicial<br/>sin áreas: el éxito depende de las personas"]
```

| Nivel | Qué cambia, con nuestras palabras | Áreas de proceso (v1.3) |
|---|---|---|
| 1 Inicial | El trabajo sale, pero depende del esfuerzo de personas concretas; nada asegura que se repita | — |
| 2 Gestionado | **Cada proyecto** se planifica, se sigue, controla sus requerimientos y su configuración, mide y asegura su calidad | REQM, PP, PMC, SAM (Gestión de Proyectos) · CM, PPQA, MA (Soporte) |
| 3 Definido | La **organización** tiene procesos estándar que los proyectos adaptan; la ingeniería se hace con método | RD, TS, PI, VER, VAL (Ingeniería) · IPM, RSKM (Gestión de Proyectos) · DAR (Soporte) · OPD, OPF, OT (Gestión de Procesos) |
| 4 Gestionado cuantitativamente | Los procesos se controlan con **objetivos numéricos** de calidad y desempeño | OPP, QPM |
| 5 En optimización | La organización **mejora continuamente** a partir de causas y datos | OPM, CAR |

Suma: 7 + 11 + 2 + 2 = **22 áreas**. La regla por etapas es acumulativa: para el **nivel 2** deben cumplirse **todas** las áreas de nivel 2;
para el **nivel 3**, todas las de nivel 2 **y** todas las de nivel 3. Un área puede declararse **no aplicable** si el proyecto no tiene esa
situación, con la razón escrita (en el caso guía, SAM: el Sistema de Ventas no tiene proveedores).

### Las cinco áreas de Ingeniería (nivel 3)

El sílabo pide identificar en especial **TS, PI y VER**. Esta tabla resume qué busca cada área; los títulos de sus metas y prácticas están en
[fuentes §4(d)](../fuentes.md).

| Área | Nombre (curso · inglés) | Qué busca, con nuestras palabras | Metas específicas (SG) | Prácticas (SP) |
|---|---|---|---|:---:|
| RD | Desarrollo de Requerimientos · *Requirements Development* | Pasar de las necesidades del cliente a requerimientos del producto analizados y validados | SG 1 Desarrollar los requerimientos del cliente · SG 2 Desarrollar los requerimientos del producto · SG 3 Analizar y validar los requerimientos | 10 |
| **TS** | Solución Técnica · *Technical Solution* | Comparar alternativas, elegir una con criterios, diseñarla e implementarla con su documentación | SG 1 Seleccionar las soluciones de los componentes · SG 2 Desarrollar el diseño · SG 3 Implementar el diseño del producto | 8 |
| **PI** | Integración de Producto · *Product Integration* | Armar el producto desde sus componentes con una estrategia, cuidando que las interfaces encajen, y entregarlo | SG 1 Prepararse para la integración · SG 2 Asegurar la compatibilidad de las interfaces · SG 3 Ensamblar los componentes y entregar el producto | 9 |
| **VER** | Verificación · *Verification* | Comprobar que cada producto de trabajo cumple lo especificado, con **revisiones por pares** y pruebas | SG 1 Prepararse para la verificación · SG 2 Realizar revisiones por pares · SG 3 Verificar los productos de trabajo seleccionados | 8 |
| VAL | Validación · *Validation* | Demostrar que el producto sirve para su uso real, en su entorno real | SG 1 Prepararse para la validación · SG 2 Validar el producto o sus componentes | 5 |

> [!IMPORTANT]
> **VER no es solo «hay pruebas».** Tiene una meta entera (SG 2) dedicada a las **revisiones por pares**: prepararlas, conducirlas y analizar
> sus datos. Un equipo con 124 pruebas automatizadas y cero registros de revisión cumple una parte de VER, no toda. Y la sigla **PI** se usa dos
> veces en el curso: Integración de Producto (área) y *Partially Implemented* (escala de SCAMPI). Escribe siempre el contexto.

### Metas y prácticas: específicas y genéricas

Cada área de proceso se organiza igual:

| Componente | Qué es | Ejemplo (REQM) |
|---|---|---|
| **Meta específica (SG)** | Lo que el área debe lograr; es **propia** de esa área | SG 1 Gestionar los requerimientos |
| **Práctica específica (SP)** | Una actividad que normalmente lleva a la meta | SP 1.3 Gestionar los cambios a los requerimientos · SP 1.4 Mantener la trazabilidad bidireccional |
| **Meta genérica (GG)** | Lo que se exige a **todas** las áreas para que la práctica esté **institucionalizada** | GG 2 Institucionalizar un proceso gestionado (*Institutionalize a Managed Process*) |
| **Práctica genérica (GP)** | Una actividad que hace que el proceso no dependa de quién lo ejecute | GP 2.1 a GP 2.10 (para GG 2) · GP 3.1 y 3.2 (para GG 3) |

**Institucionalizar** quiere decir que la práctica sobrevive al cambio de personas: está escrita, tiene responsables, recursos, seguimiento y
alguien la revisa. Un equipo que gestiona cambios «porque Ana se acuerda» hace la SP 1.3, pero no la tiene institucionalizada.

> [!NOTE]
> **Alcance del curso:** caracterizamos solo las **prácticas específicas** (las 48 de las seis áreas de nivel 2 que auditamos y las 40 de Ingeniería),
> como corresponde a una evaluación SCAMPI clase C. Las prácticas genéricas existen y las nombramos, pero no las caracterizamos práctica por práctica.

### Del área al nivel: cómo se decide

```mermaid
flowchart LR
    EV["Evidencia: artefactos y afirmaciones"] --> SP["Práctica específica caracterizada: FI · LI · PI · NI · NY"]
    SP --> SG["Meta: se alcanza o no"]
    SG --> AR["Área: satisfecha o no"]
    AR --> NV["Nivel de madurez: el más alto con todas sus áreas satisfechas"]
```

Hoy trabajas **un escalón más arriba**: una estimación **por área** con la evidencia que ya conoces. Es preliminar a propósito. La escala
FI/LI/PI/NI/NY y las reglas de agregación de SCAMPI ([fuentes §4(e)](../fuentes.md)) entran en la semana 12, práctica por práctica.

### CMMI V3.0: equivalencias que debes conocer

| v1.3 (usamos esta) | V3.0 | Nota |
|---|---|---|
| Áreas de proceso | Áreas de práctica | Cambio de nombre desde la V2.0 |
| REQM + RD | RDM Desarrollo y Gestión de Requerimientos | Una sola área |
| TS · PI | TS · PI | Se mantienen |
| VER + VAL | VV Verificación y Validación · PR Revisiones entre pares | La revisión entre pares se separa |
| Niveles de madurez 1 a 5 | 0 a 5 | Agrega el nivel 0 Incompleto |
| SCAMPI A, B, C | *CMMI Appraisal Method*: Benchmark, Sustainment, Evaluation, Action Plan Reappraisal | Desde 2024 solo se aceptan *appraisals* oficiales con V3.0 |

PENDIENTE: la correspondencia de PP, PMC, CM, PPQA y MA con las áreas de práctica de la V3.0 (la guía oficial de ISACA es de pago).

<!-- gen:enlaces -->
> [!TIP]
> **Explicación interactiva de la semana 11:** [ábrela en GitHub Pages](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-11/)
> o, si clonaste el repositorio, con doble clic en [`docs/interactivo/semana-11/index.html`](../../interactivo/semana-11/index.html).
<!-- /gen:enlaces -->

## 🛠️ Taller guiado: el caso guía

Con la Unidad 2 cerrada, el *Equipo Faro* dedicó la semana 11 a la tarea **T-11 Mapear el proyecto a CMMI**. Helena (procesos) elaboró el mapeo
y Fernanda (auditora líder) lo revisó. Todo está en la rama `semana-11`. Primero mira qué cambió:

```bash
git diff semana-10 semana-11 --stat -- proyecto/
#  proyecto/02-gestion-29110/registro-seguimiento.csv |  1 +
#  proyecto/08-madurez-cmmi/mapeo-cmmi.md             | 72 ++++  (nuevo)
#  proyecto/README.md                                 |  1 +
```

Abre [`mapeo-cmmi.md`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-11/proyecto/08-madurez-cmmi/mapeo-cmmi.md) (versión 1.0, 26/05/2027)
y tenlo a la mano en todo el taller.

### Bloque A · Niveles y representaciones con el caso

- [ ] Lee el encabezado: el **alcance** viene de la matriz de calidad v1.1. Comprueba de dónde sale:

  ```bash
  git show semana-11:proyecto/03-charter/matriz-calidad.csv | grep -E "^MC-1[35]"
  # MC-13,Madurez,Gestión de nivel 2,"CMMI-DEV v1.3 nivel 2: REQM, PP, PMC, CM, PPQA, MA",...,>= 70 %,Checklists + SCAMPI C,Helena,11 a 13
  # MC-15,Madurez,Ingeniería de nivel 3,"CMMI-DEV v1.3 Ingeniería: RD, TS, PI, VER, VAL",...,>= 70 %,Checklists + SCAMPI C,Helena,"11, 13 y 14"
  ```

  Son **11 áreas**: seis de nivel 2 (SAM queda fuera) y las cinco de Ingeniería.
- [ ] Lee la nota bajo el encabezado. El Equipo Faro aclara dos límites antes de opinar: es una **estimación por área**, y como no hay un evaluador
  líder certificado, su método se inspira en **SCAMPI clase C**, que no admite *ratings*. Lo que concluya será «el nivel que se **alcanzaría**», no un nivel oficial.
- [ ] Mira el diagrama de la §1: los cinco niveles y una flecha punteada «¿cumple el 2?». Ubica en la teoría por qué **SAM no aplica** (el proyecto no tiene proveedores)
  y por qué el **nivel 3 queda fuera** como objetivo: además de las cinco de Ingeniería, exige áreas **de la organización** (OPD, OPF, OT…), y el
  Equipo Puente es un solo equipo con un solo proyecto.
- [ ] Responde con tu grupo: ¿qué **representación** usa el mapeo? Tiene una parte de cada una: el **nivel 2** se lee **por etapas** (todas las áreas
  deben cumplirse) y las áreas de **Ingeniería** se leen **una por una**, como un perfil, porque describen cómo se construyó el producto aunque el nivel 3 no sea la meta.

> [!IMPORTANT]
> **Punto de control A.** Explica en dos líneas por qué el Equipo Faro evalúa las cinco áreas de Ingeniería si el nivel 3 está fuera del alcance.
> (Pista: ¿qué decisión debe tomar Rosa y qué parte del proceso afecta directamente al producto que usaría en la segunda tienda?)

### Bloque B · Mapear las evidencias de SW1 a las áreas de proceso

La gestión del Equipo Puente está en el repositorio de SW1, rama `semana-16`. El mapeo enlaza cada evidencia a **un área**. Recorre la tabla y abre
al menos un enlace por área:

| Evidencia del Equipo Puente (SW1, `semana-16`) | Área | Por qué ahí |
|---|---|---|
| [Matriz de requerimientos](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/02-requerimientos/matriz-requerimientos.md): necesidad → requerimiento → historia → caso de prueba | REQM | Trazabilidad bidireccional |
| [Registro de cambios](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/03-configuracion/registro-cambios.csv) SC-001 a SC-003 | REQM (y CM) | Cambios a los requerimientos con decisión |
| [Charter](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/04-charter/project-charter.md) con EDT, hitos, presupuesto y riesgos; [plan OpenUP](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/06-openup/plan-proyecto.md) | PP | Estimaciones y plan |
| [Métricas del Sprint 1](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/05-scrum/sprint-01/metricas.md): velocidad 13 de 15 puntos, burndown | PMC | Avance real frente al plan |
| [Riesgos](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/04-charter/riesgos.csv) R-01 a R-08 con estado | PMC | Seguimiento de riesgos |
| [Líneas base](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/03-configuracion/lineas-base.md), [plan de GCS](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/03-configuracion/plan-gcs.md), [auditoría de configuración](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/06-openup/auditoria-configuracion.md) | CM | Líneas base, cambios e integridad |
| *Ninguna revisión independiente* (mapa 12207: 7.2.3 sin evidencia) | PPQA | — |
| Velocidad y burndown; ninguna ficha de métrica | MA | Se mide, pero sin objetivos de medición |
| [Entrevista](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/02-requerimientos/entrevista-01.md) y [problema](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/02-requerimientos/problema.md) | RD | Obtener necesidades |
| [Documento de arquitectura](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/07-arquitectura/documento-arquitectura.md) con DA-01 a DA-06 y alternativas | **TS** | Alternativas y criterios de selección |
| `compose.yml`, CI de LP2, 20 pruebas de integración | **PI** | Ambiente y ensamblaje |
| 104 pruebas unitarias y 20 de integración; [reporte de ejecución](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/08-pruebas/reporte-ejecucion.md) | **VER** | Verificación contra lo especificado |
| [Acta de aceptación](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/10-integrador/acta-aceptacion.md), Sprint Review con Rosa | VAL | Uso real con la patrocinadora |

- [ ] Comprueba tú mismo tres cifras que cita el mapeo, sin clonar SW1:

  ```bash
  SW1=https://raw.githubusercontent.com/upeu271/271-SW1-corp-sales/semana-16/proyecto
  curl -s $SW1/03-configuracion/registro-cambios.csv | cut -d, -f1,4,9     # SC-001 a SC-003: dos implementadas, una diferida
  curl -s $SW1/04-charter/riesgos.csv | cut -d, -f1 | tail -n +2 | tr '\n' ' '   # R-01 ... R-08
  curl -s $SW1/07-arquitectura/documento-arquitectura.md | grep -o "DA-0[0-9]" | sort -u | tr '\n' ' '   # DA-01 ... DA-06
  ```

- [ ] Cuenta las pruebas del sistema auditado en la medición de la Unidad 2 (son las que el mapeo cita para PI y VER):

  ```bash
  git show semana-11:proyecto/05-codigo/medicion-despues/pruebas.csv | awk -F, 'NR>1 {s[$2]+=$3} END {for (k in s) print k, s[k]}'
  # integracion 20
  # unitaria 104      → 124 pruebas, 0 fallan
  ```

- [ ] **Práctica del sílabo: TS, PI y VER.** Para cada una de las tres, escribe en tu cuaderno qué **meta específica** respalda la evidencia de la tabla
  y cuál queda **sin evidencia** todavía. Por ejemplo, en VER las pruebas respaldan SG 3 (verificar los productos seleccionados), pero ninguna fila
  respalda SG 2 (revisiones por pares). Haz lo mismo con TS (¿el diseño se hizo antes o después de construir?) y con PI (¿hay una estrategia
  de integración escrita o solo un `compose.yml`?).
- [ ] Observa la fila de PPQA: la celda de evidencia **está vacía**. Un mapeo honesto no rellena: deja el hueco a la vista.

> [!IMPORTANT]
> **Punto de control B.** El registro de cambios SC-001 a SC-003 puede respaldar dos áreas. ¿Cuáles, y qué práctica de cada una?
> (REQM SP 1.3 Gestionar los cambios a los requerimientos; CM SP 2.1 Seguir las solicitudes de cambio. Una misma evidencia puede servir a varias
> prácticas; lo que no vale es usarla para una práctica que no produce.)

### Bloque C · La estimación preliminar, con argumentos

Lee las §2 y §3 del mapeo: cada área tiene una estimación con un color y, cuando no es alta, una razón.

| Estimación | Áreas de nivel 2 | Áreas de Ingeniería |
|---|---|---|
| 🟢 Fuerte | REQM, PP (con la inconsistencia RV-01-O2 del presupuesto), CM | RD, PI, VAL |
| 🟡 Media | PMC (el registro de riesgos no guarda el historial de revisiones con fecha), MA (media-baja: no hay fichas de métrica y el historial de LP2 no sirve para medir tiempos, OBS-01) | TS (el diseño detallado se documentó después de construir), VER (sin registros de revisión del código de LP2) |
| 🔴 Débil | PPQA (ninguna evaluación independiente) | — |
| ➖ No aplica | SAM (sin proveedores) | — |

- [ ] Verifica que cada «media» o «débil» tiene **un argumento con fuente**. Por ejemplo, la de PPQA viene del mapa 12207 de la semana 1:

  ```bash
  git show semana-11:proyecto/01-procesos/mapa-procesos-12207.md | grep "7.2.3"
  # | 7.2.3 Aseguramiento de la calidad del software | No hay plan de aseguramiento ni registros de revisión independiente | — | ❌ |
  ```

  Y la de PP, de la revisión RV-01 de la semana 2:

  ```bash
  git show semana-11:proyecto/01-procesos/aseguramiento/acta-revision-01.md | grep "RV-01-O2"
  ```

- [ ] Lee la §5 *Conclusión preliminar* y aplica la regla por etapas: si PPQA no se satisface, **el nivel 2 no se alcanzaría**, aunque REQM, PP y CM sean fuertes.
  El nivel lo limita el área más débil, no el promedio. Pruébalo en el simulador de la página interactiva.
- [ ] Fíjate en lo que el mapeo **no** dice: no caracteriza ninguna práctica con FI, LI, PI o NI, ni da porcentajes. Eso lo haremos en las semanas 12 y 13
  con la evidencia completa y las entrevistas. Hoy solo afirmamos lo que ya podemos sostener; lo demás, **lo verificaremos**.
- [ ] Revisa el costo en el registro de seguimiento: T-11, 25 h planificadas y **26 reales** (+1 h). Acumulado T-01 a T-11: **275 h planificadas y
  293 reales** (+18 h, +6.5 %), bajo el 10 % del criterio de control del plan.

  ```bash
  git show semana-11:proyecto/02-gestion-29110/registro-seguimiento.csv | tail -1
  ```

> [!IMPORTANT]
> **Punto de control C.** Un compañero propone calificar MA como «fuerte» porque el Equipo Puente midió velocidad y burndown en cada Sprint.
> Responde con el argumento del mapeo. (Medir no es lo mismo que gestionar la medición: MA pide **objetivos** de medición y medidas **especificadas**
> antes de recolectar, y no hay ninguna ficha de métrica; además, las marcas de tiempo de LP2 no sirven para medir el ritmo, OBS-01.)

### Bloque D · Preparar qué evidencias pedir

Una estimación preliminar sirve para **planificar la auditoría**: dice dónde mirar con más cuidado. Antes de cerrar, el Equipo Faro anotó qué
pedirá al Equipo Puente para las áreas que no son claramente fuertes.

- [ ] Completa con tu grupo esta tabla (la primera fila es un ejemplo). Para cada área, piensa en un **artefacto** que debería existir si la práctica
  se hizo y en una **pregunta de entrevista** para quien participó en ella:

  | Área | Meta o práctica que preocupa | Artefacto que pediremos | Pregunta de entrevista (para quién) |
  |---|---|---|---|
  | PPQA | SG 1 Evaluar objetivamente procesos y productos | Cualquier registro de revisión hecha por alguien que **no** fue autor | «¿Quién revisaba que siguieran su propio proceso?» (Bruno, Scrum Master) |
  | MA | SP 1.1 Establecer los objetivos de medición | Fichas o definiciones de las métricas de los Sprints | … |
  | PMC | SP 1.3 Monitorear los riesgos | Historial con fecha de las revisiones de `riesgos.csv` (`git log` del archivo) | … |
  | TS | SG 2 Desarrollar el diseño | Versiones de los diagramas anteriores al código | … |
  | VER | SG 2 Realizar revisiones por pares | Comentarios de revisión en *pull requests* o actas de revisión del código | … |
  | PI | SP 1.1 Establecer una estrategia de integración | Documento o sección que diga en qué orden se integró | … |

- [ ] Recuerda las dos clases de evidencia de SCAMPI: **artefactos** (lo que la práctica dejó) y **afirmaciones** (lo que dice alguien que participó).
  Para cada área marca cuál de las dos esperas obtener primero.
- [ ] Guarda la tabla: es la entrada de las entrevistas de gestión (semana 12) y de ingeniería (semana 13).

> [!IMPORTANT]
> **Punto de control D.** ¿Por qué la evidencia de PPQA no puede ser un acta escrita por el mismo equipo que hizo el trabajo revisado?
> (PPQA exige una evaluación **objetiva**: la hace alguien que no es autor del producto ni responsable del proceso evaluado. Si no, es una
> autoevaluación y no cuenta como evidencia de la práctica.)

## 🚀 Ahora tu proyecto

Repite el taller con **tu proyecto**, usando la [plantilla de mapeo a CMMI](../../plantillas/mapeo-cmmi.md) y su
[CSV vacío](../../plantillas/csv/mapeo-cmmi.csv) (una fila por área).

**🔎 Ruta de auditoría.** Mapeas el proceso del **equipo auditado** con la evidencia que ya recolectaste en las Unidades 1 y 2.

- [ ] **1.** Copia la plantilla a `proyecto/08-madurez-cmmi/mapeo-cmmi.md`. Fija el alcance con las filas de madurez de **tu** matriz de calidad.
- [ ] **2.** Para cada una de las seis áreas de nivel 2 que auditas (REQM, PP, PMC, CM, PPQA, MA) y las cinco de Ingeniería, escribe qué busca
  **con tus palabras** y enlaza la evidencia que ya conoces (al menos un enlace por área, o «ninguna» si no la hay).
- [ ] **3.** Da una estimación **fuerte, media o débil** por área. Toda estimación que no sea fuerte lleva un argumento con fuente.
- [ ] **4.** Declara las áreas que **no aplican** (por ejemplo, SAM si no hay proveedores) con la razón.
- [ ] **5.** Concluye con la regla por etapas: ¿se alcanzaría el nivel 2? ¿Qué área lo impide?
- [ ] **6.** Llena la tabla de **evidencias que pedirás** (Bloque D) para las áreas medias y débiles.

**🛠️ Ruta de desarrollo.** Mapeas **tu propio** proceso a las áreas de **nivel 2**: es tu autodiagnóstico antes de que alguien te audite.

- [ ] **1.** Copia la plantilla. En el alcance pon las **siete** áreas de nivel 2; declara SAM como «no aplica» solo si de verdad no contratas nada a terceros
  (una librería de pago o un servicio en la nube con contrato pueden ser «proveedores»).
- [ ] **2.** Para cada área, enlaza el artefacto de tu repositorio que la respalda: backlog o matriz de requerimientos (REQM), plan o Charter (PP),
  tablero y burndown (PMC), ramas, *tags* y *pull requests* (CM), métricas de tu CI (MA).
- [ ] **3.** PPQA es la que casi todos los equipos de desarrollo olvidan. Decide **quién** revisará objetivamente tu proceso y tus productos
  (otro equipo, el docente, un rol rotativo) y **dónde** quedará el registro.
- [ ] **4.** Estima cada área y, para cada área media o débil, escribe la **acción** que harás antes de la semana 13 para fortalecerla.

**Evidencia que debe quedar en el repositorio de tu equipo:**

| Archivo | Contenido mínimo | Ruta |
|---|---|:---:|
| `proyecto/08-madurez-cmmi/mapeo-cmmi.md` | Alcance, áreas con propósito, evidencia enlazada, estimación con argumento, áreas que no aplican, conclusión por etapas | Ambas |
| `proyecto/08-madurez-cmmi/mapeo-cmmi.csv` | Una fila por área con `area,nombre,categoria,nivel,que_busca,evidencia,estimacion,argumento,evidencia_a_pedir` | Ambas |
| Tabla de evidencias a pedir (en el `.md`) | Para cada área media o débil: meta que preocupa, artefacto y pregunta de entrevista | Auditoría |
| Acciones de fortalecimiento (en el `.md`) | Para cada área media o débil de nivel 2: acción, responsable y fecha | Desarrollo |
| `proyecto/02-gestion-29110/registro-seguimiento.csv` | Fila de la semana 11 con horas plan y reales | Ambas |

## 🤝 Dinámica de equipo: «El evaluador líder» (25 min)

**Objetivo:** poner a prueba la estimación del equipo antes de que la pongan a prueba las entrevistas.

| Rol | Quién | Qué hace |
|---|---|---|
| Evaluador(a) líder | 1 integrante | Pide, para cada área «fuerte», **una** evidencia concreta y la práctica que respalda |
| Abogado(a) del auditado | 1 integrante | Defiende al equipo evaluado: busca evidencia a favor de las áreas medias y débiles |
| Guardián(a) de las fuentes | 1 integrante | Comprueba que cada nombre de área, meta y práctica esté en [fuentes §4](../fuentes.md) y que no se cite texto del modelo |
| Secretario(a) | 1 o 2 integrantes | Anota cada estimación que cambia y por qué |

1. **(10 min)** El evaluador recorre las áreas «fuertes». Si en 30 segundos no aparece un enlace que la respalde, baja a «media».
2. **(10 min)** El abogado recorre las «medias» y «débiles». Si encuentra un artefacto que el equipo no conocía, sube, **con el enlace**.
3. **(5 min)** Apliquen la regla por etapas a la estimación final: ¿qué nivel se alcanzaría y qué área lo impide? Compárenlo con el Equipo Faro.

> [!TIP]
> Si al final ninguna estimación cambió, desconfía: o la evidencia era excelente, o nadie la buscó de verdad.

## 🆘 ¿Te atascaste?

<details>
<summary><b>No sé si REQM es de Ingeniería o de Gestión de Proyectos</b></summary>

En CMMI-DEV v1.3, **REQM es de Gestión de Proyectos** y de nivel 2 (Tabla 3.2 del informe técnico). Muchos resúmenes en internet lo ponen en
Ingeniería porque así era en versiones anteriores. La categoría Ingeniería tiene exactamente cinco áreas: RD, TS, PI, VER y VAL. Verifícalo en
[fuentes §4(a)](../fuentes.md).
</details>

<details>
<summary><b>¿Por qué no promediamos las áreas para dar un nivel?</b></summary>

Porque la representación por etapas no funciona así: un nivel se alcanza solo si **todas** sus áreas (y las de los niveles anteriores) están
satisfechas. Seis áreas excelentes y una sin evidencia dan nivel 1. El promedio esconde justamente el área que hay que mejorar.
</details>

<details>
<summary><b>Una evidencia me sirve para dos áreas: ¿la pongo en las dos?</b></summary>

Sí, si respalda una práctica de cada una (el registro de cambios sirve a REQM SP 1.3 y a CM SP 2.1). Lo que no vale es usar una evidencia para una
práctica que no la produce: el burndown no demuestra que haya objetivos de medición (MA SP 1.1).
</details>

<details>
<summary><b>No encuentro evidencia de PPQA en mi proyecto</b></summary>

Es lo más común. Busca cualquier revisión hecha por alguien que **no** fue autor: comentarios de otro equipo en un *pull request*, la revisión del
docente, una lista de verificación aplicada por un rol independiente. Si no hay nada, escríbelo: «ninguna». Un hueco declarado vale más que una
evidencia forzada.
</details>

<details>
<summary><b>¿Puedo poner «nivel 2» como conclusión?</b></summary>

No como nivel oficial: solo un *appraisal* SCAMPI clase A dirigido por un evaluador líder certificado produce *ratings*. Escribe «se alcanzaría» o «no se
alcanzaría» y aclara que es una estimación preliminar con método inspirado en la clase C.
</details>

<details>
<summary><b>El <code>curl</code> no devuelve nada</b></summary>

Revisa la URL: debe ser `raw.githubusercontent.com` (no `github.com/.../blob/...`) y la rama `semana-16`. Si estás detrás de un proxy, abre el
enlace de GitHub en el navegador y cuenta a mano.
</details>

## 🏅 Retos por niveles

### 🥉 Básico · Las 22 en su nivel

Sin mirar, escribe los cinco niveles de madurez y, debajo de cada uno, las siglas de sus áreas. Luego marca las cinco de Ingeniería y la de
Gestión de Proyectos que **no** es de Ingeniería aunque lo parezca.

<details>
<summary>Pista</summary>

Nivel 2: siete (cuatro de Gestión de Proyectos y tres de Soporte). Nivel 3: once (cinco de Ingeniería, dos de Gestión de Proyectos, una de Soporte y
tres de Gestión de Procesos). Niveles 4 y 5: dos cada uno. La «impostora» es REQM.
</details>

### 🥈 Intermedio · Qué meta respalda cada evidencia

Para TS, PI y VER, elige una evidencia del caso guía y di qué **meta específica** respalda (SG 1, SG 2 o SG 3) y por qué. Después nombra, en cada
área, la meta con **menos** evidencia conocida.

<details>
<summary>Pista</summary>

DA-01 a DA-06 con alternativas apuntan a TS SG 1; el `compose.yml` y las pruebas de integración, a PI SG 3; las 124 pruebas, a VER SG 3. Revisa
qué hay para TS SG 2 (diseño antes de construir), PI SG 2 (interfaces) y VER SG 2 (revisiones por pares). Lo verificaremos en la semana 13.
</details>

### 🥇 Avanzado · El plan mínimo para el nivel 2

Imagina que el Equipo Puente quiere alcanzar el nivel 2 en su próximo proyecto. Propón el **conjunto mínimo** de cambios de proceso, uno por área media
o débil de nivel 2, con el artefacto que dejaría como evidencia. Justifica por qué **no** incluyes nada de Ingeniería.

<details>
<summary>Pista</summary>

Por etapas, el nivel 2 solo mira las áreas de nivel 2. Empieza por PPQA (¿quién evalúa objetivamente y dónde queda el registro?), sigue con MA
(objetivos y fichas de métrica antes de medir) y PMC (historial de revisiones de riesgos). Las debilidades de TS o VER importan para el producto, pero
no cambian el nivel 2.
</details>

## ✅ Autoevaluación

<details>
<summary><b>1. ¿Cuáles son los cinco niveles de madurez de CMMI-DEV v1.3 y cuántas áreas tiene cada uno?</b></summary>

1 Inicial (ninguna), 2 Gestionado (7), 3 Definido (11), 4 Gestionado cuantitativamente (2) y 5 En optimización (2): **22** áreas en total.
</details>

<details>
<summary><b>2. ¿En qué se diferencian la representación por etapas y la continua?</b></summary>

Por etapas califica a la **organización** con un **nivel de madurez** y usa un conjunto predefinido de áreas por nivel. La continua califica **cada área**
con un **nivel de capacidad** y deja elegir qué áreas mejorar. Las dos usan las mismas áreas de proceso.
</details>

<details>
<summary><b>3. ¿Qué diferencia hay entre una práctica específica y una genérica?</b></summary>

La **específica** pertenece a una sola área y lleva a una de sus metas (REQM SP 1.4 Mantener la trazabilidad bidireccional). La **genérica** se aplica
a todas las áreas y busca **institucionalizar** el proceso, que no dependa de quién lo ejecuta (GP 2.1 a 2.10 de GG 2; GP 3.1 y 3.2 de GG 3).
</details>

<details>
<summary><b>4. ¿Por qué la estimación preliminar del Equipo Puente dice que el nivel 2 no se alcanzaría?</b></summary>

Porque **PPQA** es débil: no hay ninguna evaluación objetiva (independiente) de procesos ni de productos. Por etapas, el nivel 2 exige **todas** las
áreas de nivel 2 satisfechas; que REQM, PP y CM sean fuertes no compensa el área que falta.
</details>

<details>
<summary><b>5. ¿Qué área de CMMI V3.0 corresponde a VER y VAL, y qué se separa?</b></summary>

**VV Verificación y Validación** agrupa VER y VAL; las **revisiones entre pares** pasan a su propia área, **PR**. Del mismo modo, REQM y RD se unen
en **RDM**.
</details>

## 🏠 Actividad autónoma (1 h)

**Desarrollo del proyecto del semestre: el mapeo a CMMI.**

Entrega en el repositorio de tu equipo:

- [ ] `proyecto/08-madurez-cmmi/mapeo-cmmi.md` con el alcance, una fila por área (propósito, evidencia enlazada, estimación y argumento) y la conclusión
  por etapas.
- [ ] `proyecto/08-madurez-cmmi/mapeo-cmmi.csv` con las mismas filas.
- [ ] La tabla de **evidencias a pedir** (auditoría) o de **acciones de fortalecimiento** (desarrollo) para cada área media o débil.
- [ ] La tabla de equivalencias con CMMI V3.0 para las áreas de tu alcance, con `PENDIENTE:` donde no puedas verificar.
- [ ] La fila de la semana 11 en `registro-seguimiento.csv` y un *pull request* revisado por un integrante que no escribió el mapeo.

## 🏁 Cierre

**Ya sé hacer…**

- [ ] Nombrar los cinco niveles de madurez de CMMI-DEV v1.3 y ubicar en su nivel las 22 áreas de proceso.
- [ ] Explicar la diferencia entre la representación por etapas y la continua, y entre prácticas específicas y genéricas.
- [ ] Identificar las cinco áreas de Ingeniería y reconocer la evidencia de TS, PI y VER en un proyecto real.
- [ ] Mapear evidencias de un proyecto a áreas de proceso y estimar cada área con un argumento.
- [ ] Aplicar la regla por etapas: el nivel lo limita el área más débil, no el promedio.

**Guarda tu avance:**

```bash
git switch -c semana-11-mapeo-cmmi
git add proyecto/08-madurez-cmmi proyecto/02-gestion-29110/registro-seguimiento.csv
git commit -m "Agrega el mapeo preliminar del proyecto a CMMI-DEV v1.3"
git push -u origin semana-11-mapeo-cmmi   # luego abre el pull request en GitHub
```

**La próxima semana:** [semana 12, *SCAMPI: auditoría del ciclo de vida · gestión del proyecto*](semana-12-scampi-auditoria-gestion.md). Convertirás las áreas de nivel 2 del mapeo en un
**checklist práctica por práctica**, conocerás la escala FI/LI/PI/NI/NY y las fases de SCAMPI, y entrevistarás al equipo auditado. Lleva la tabla de
evidencias a pedir: con ella preparas la entrevista.
