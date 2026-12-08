# Semana 16 · Proyecto integrador: examen teórico y sustentación

<!-- gen:encabezado -->
| Unidad | Semana | Fechas | Rama de inicio | Rama de llegada | Tiempo total |
|---|:---:|---|---|---|---|
| 3. Modelo de madurez y desarrollo de la auditoría | 16 de 16 | 28/06–04/07/2027 | [`semana-15`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-15) | [`semana-16`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-16) | 4 h académicas (2 h teoría + 2 h práctica) + 1 h autónoma |
<!-- /gen:encabezado -->

<!-- gen:meditacion -->
## 🙏 Meditación (3–5 min) · Acabar la carrera

**Dimensión del carácter:** Constancia en el esfuerzo

**Lectura:** 2 Timoteo 4:7

**Idea central del pasaje:** Al final de su vida, Pablo no mide su camino por lo brillante que fue, sino por tres cosas: peleó, terminó la
carrera y guardó la fe. Lo que cuenta es haber llegado sin abandonar lo que se le confió.

Hace dieciséis semanas el Equipo Faro abrió un mapa de procesos con más preguntas que respuestas. Hoy entrega un informe, sustenta y firma un
acta de aceptación. En el camino hubo semanas que costaron más de lo previsto, una refactorización que creó un duplicado nuevo y una afirmación
que tuvo que corregir. Terminar no fue no equivocarse: fue no soltar la tarea y no soltar la honestidad mientras se cansaba. El pasaje une las
dos cosas. Se puede llegar a la meta habiendo perdido lo importante en el trayecto: maquillando una cifra, callando un hallazgo incómodo,
dejando que otro cargue tu parte. Guardar la fe, en el oficio, es llegar con la evidencia intacta. Y aprender por tu cuenta no termina con
el curso: termina la carrera de este semestre, pero el hábito de revisar tu propio trabajo es el que se queda contigo.

**Para dialogar:** De estas dieciséis semanas, ¿qué esfuerzo pequeño y constante hizo más diferencia en el resultado de tu equipo que cualquier
noche de último minuto?

**Aplicación práctica:** Antes de entregar el informe, escribe con tu equipo una lección aprendida que dependa de la constancia (no del talento)
y comprométete con una práctica concreta que mantendrás en el próximo proyecto, aunque nadie te la exija.

<sub>Esta meditación forma parte de las [16 meditaciones del curso](../../meditaciones.md).</sub>
<!-- /gen:meditacion -->

## 🎯 Meta de hoy

Hoy cierras el curso. Es la evaluación final del **proyecto integrador**: no se evalúa una unidad, sino si tu auditoría (o tu proyecto de
desarrollo) responde, con evidencia, la pregunta con la que empezó en la semana 1. Al terminar la sesión, tu equipo habrá:

1. Rendido el **examen teórico** final: procesos (NTP-ISO/IEC 12207 e ISO/IEC 29110), calidad del producto (ISO/IEC 25010:2023), madurez
   (CMMI-DEV v1.3 y SCAMPI), hallazgos y formato APA 7.
2. Entregado el **informe final en formato APA 7**, en Word y en PDF, construido con la plantilla del curso.
3. **Sustentado** el resultado del proyecto integrador ante el jurado y registrado cada observación, literal, para levantarla.

El informe final es el producto de la Unidad III, *Modelo de madurez y desarrollo de la auditoría*, que vale el **30 %** de la nota final.
En la semana 15 se evaluó su corazón (los hallazgos y el plan de acción); hoy se evalúa completo, junto con la sustentación y el examen.

> [!NOTE]
> El jurado de hoy no te pregunta qué hiciste semana a semana. Te pregunta **qué concluyes, cómo lo sabes y qué debe hacer el cliente**.
> El informe y la sustentación tienen que contestar esas tres preguntas en ese orden.

## 🗺️ Ruta de la sesión

<!-- gen:ruta -->
| Bloque | Duración | Reloj |
|---|:---:|:---:|
| Meditación | 5 min | 0:00 – 0:05 |
| Repaso integrador | 25 min | 0:05 – 0:30 |
| Verificación del producto | 20 min | 0:30 – 0:50 |
| Evaluación escrita o caso práctico | 70 min | 0:50 – 2:00 |
| Exposiciones y sustentación | 100 min | 2:00 – 3:40 |
| Retroalimentación y cierre | 20 min | 3:40 – 4:00 |
<!-- /gen:ruta -->

## 🔁 Repaso integrador

En dieciséis semanas fuiste de **qué procesos existen** a **una recomendación que el cliente puede firmar**. Cada semana dejó un artefacto
que la siguiente usó como materia prima. Todos los enlaces apuntan a la rama `semana-16` del caso guía.

| Sem | Tema | Idea que debes dominar | Cifra del caso guía | Artefacto |
|:---:|---|---|---|---|
| 1 | NTP-ISO/IEC 12207: modelar procesos | Ubicar cada actividad en un proceso y anotar su evidencia | 32 procesos aplicables, 17 con evidencia completa: **53 %** (meta MC-01: 70 %) | [Mapa de procesos](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-16/proyecto/01-procesos/mapa-procesos-12207.md) |
| 2 | Métricas y aseguramiento | Una métrica sin ficha es solo un número; revisión e inspección son instrumentos distintos | *Lead time* no válido (OBS-01); IN-01 encuentra la venta concurrente **IN-01-D1** | [Reporte de métricas](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-16/proyecto/01-procesos/metricas-proceso/reporte-metricas-proceso.md) · [IN-01](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-16/proyecto/01-procesos/aseguramiento/acta-inspeccion-01.md) |
| 3 | ISO/IEC 29110: gestión del proyecto | El enunciado de trabajo entra a PM.1; el plan sale de PM.1; el seguimiento alimenta PM.2 y PM.3 | 16 tareas, **400 h** planificadas, criterio de control del 10 % | [Plan del proyecto](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-16/proyecto/02-gestion-29110/plan-proyecto.md) |
| 4 | ISO/IEC 29110: implementación y Project Charter | La matriz de calidad vuelve medible cada criterio | Matriz MC-01 a MC-15 | [Charter](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-16/proyecto/03-charter/project-charter.md) · [Matriz](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-16/proyecto/03-charter/matriz-calidad.csv) |
| 5 | Evaluación de la Unidad I | Levantar observaciones sin perder la trazabilidad | 5 observaciones (OU1-01 a OU1-05), Charter v1.1 | [Observaciones U1](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-16/proyecto/03-charter/observaciones-u1.md) |
| 6 | ISO/IEC 25010:2023: modelo de calidad | Priorizar por pares y cortar en el 70 % del peso | **4 características, 72.2 %** | [Modelo de calidad](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-16/proyecto/04-calidad-25010/modelo-calidad.md) |
| 7 | Métricas de código y code smells | Umbrales fijados **antes** de medir | **11 smells** en la medición «antes» | [Inventario](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-16/proyecto/05-codigo/inventario-code-smells.md) |
| 8 | Valoración y refactorización | Refactorizar cambia la estructura, no el comportamiento | **11 → 6 smells**, 124 pruebas en verde | [Antes y después](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-16/proyecto/05-codigo/comparacion-antes-despues.md) |
| 9 | Evaluación y resultados 25010 | Agregar con pesos y con regla de veto | Calidad global **6.05, mínimamente aceptable**; seguridad 3.33 | [Resultados](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-16/proyecto/06-valoracion/resultados-valoracion.md) |
| 10 | Evaluación de la Unidad II | Saber dónde estás y qué vas a confirmar | **7 candidatos** a hallazgo (CH-01 a CH-07) | [Reporte de avance](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-16/proyecto/07-avance/reporte-avance-u2.md) |
| 11 | CMMI: niveles e Ingeniería | El mapeo es una estimación, no una caracterización | 6 áreas de nivel 2 y 5 de Ingeniería en el alcance | [Mapeo CMMI](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-16/proyecto/08-madurez-cmmi/mapeo-cmmi.md) |
| 12 | SCAMPI: auditoría de la gestión | Clase C, sin *ratings*; agregación por área | 48 prácticas: **79 %** FI o LI, PPQA 0 %; 29110 PM **75 %** | [Checklist de gestión](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-16/proyecto/09-auditoria/checklist-gestion.md) |
| 13 | SCAMPI: auditoría de la ingeniería | Se prueba, pero no se revisa | 40 prácticas: **82 %**, 0 pull requests; 29110 SI **67 %** | [Checklist de ingeniería](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-16/proyecto/09-auditoria/checklist-ingenieria.md) |
| 14 | SCAMPI: auditoría del software | Demostrar es mejor que afirmar | **14 de 20** criterios; IN-01-D1 en **5 de 5** rondas | [Checklist del producto](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-16/proyecto/10-producto/checklist-producto.md) · [Concurrencia](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-16/proyecto/10-producto/concurrencia-in01d1.csv) |
| 15 | Hallazgos, impacto y riesgo | Condición, criterio, evidencia e impacto; P × I | **9 hallazgos** (4 críticos), plan de **28 h**, **7 de 15** metas | [Hallazgos](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-16/proyecto/11-hallazgos/hallazgos.md) · [Plan de acción](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-16/proyecto/11-hallazgos/plan-accion.md) |
| 16 | Informe final y sustentación | Concluir por objetivo y recomendar al cliente | 400 h planificadas, **432 reales (+8.0 %)**; acta de aceptación firmada | [Acta](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-16/proyecto/12-cierre/acta-aceptacion.md) · [Lecciones](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-16/proyecto/12-cierre/lecciones-aprendidas.md) |

### El hilo conductor: procesos → producto → madurez → hallazgos → plan

El curso entero es **una** cadena de razonamiento. Si la puedes contar en dos minutos, tienes la columna vertebral del informe y de la sustentación.

1. **Procesos (Unidad I).** El mapa 12207 mostró que el Equipo Puente tiene evidencia completa en el 53 % de sus procesos aplicables y un vacío
   en aseguramiento. La 29110 dio la vara para la gestión y la implementación. Y la inspección IN-01 dejó anotado, ya en la semana 2, un defecto
   **posible**: dos ventas simultáneas podían descontar mal el stock (IN-01-D1).
2. **Producto (Unidad II).** La 25010:2023 priorizada con Rosa dio una calidad global de **6.05**: código mantenible (9.54), pero adecuación
   funcional y seguridad castigadas por la regla de veto. Un promedio aceptable con un defecto que vende sin stock.
3. **Madurez (Unidad III).** SCAMPI clase C caracterizó 88 prácticas: **79 %** y **82 %** FI o LI, por encima de la meta. Pero con la regla de
   agregación, PPQA queda en 0 % y la revisión por pares (VER SG 2) no existe. Y la auditoría del producto convirtió lo posible en demostrado:
   8 ventas con stock 5, las 8 registradas, en **5 de 5** rondas.
4. **Hallazgos y plan.** El comité juntó las tres miradas en **9 hallazgos** (4 críticos) y **9 acciones** (28 horas-persona). Los de proceso
   (H-04, H-05) explican por qué los de producto (H-01 a H-03) llegaron a la aceptación sin que nadie los detectara.
5. **Recomendación.** No abrir la segunda tienda hasta cerrar AC-01, AC-02 y AC-03 (14 horas estimadas). Es la respuesta a la pregunta de Rosa.

```mermaid
flowchart LR
    P["Procesos · U1<br/>12207: 53 %<br/>29110 PM 75 % · SI 67 %"] --> Q["Producto · U2<br/>25010: 6.05<br/>14 de 20 criterios"]
    Q --> M["Madurez · U3<br/>CMMI 79 % y 82 %<br/>PPQA 0 % · 0 PR"]
    IN["IN-01-D1<br/>posible (S2)"] -.-> D["Demostrado (S14)<br/>5 de 5 rondas"]
    D --> H
    M --> H["9 hallazgos<br/>4 críticos"]
    H --> A["Plan de acción<br/>9 acciones · 28 h"]
    A --> R["Recomendación a Rosa<br/>AC-01 a AC-03 primero"]
    R --> F["Informe APA 7<br/>y sustentación"]
```

> [!IMPORTANT]
> La lección que más repite el caso: **los promedios esconden**. Un 79 % convive con un área en 0 %, y un 6.05 convive con un defecto que
> vende sin stock. En tu informe, reporta siempre el promedio **y** lo que lo rompe (veto, agregación por área, hallazgo crítico).

### Conceptos que entran en el examen teórico

Repásalos con la terminología de las [fuentes del curso](../fuentes.md).

| Concepto | En una línea | Semanas |
|---|---|:---:|
| NTP-ISO/IEC 12207:2016 | Adopta la ISO/IEC 12207:2008: 7 grupos y 43 procesos. La ISO/IEC/IEEE 12207:2017 tiene 4 grupos y 30 procesos | 1–2 |
| Métrica de proceso | Ficha con fórmula, fuente, umbral y necesidad de información; se valida que los datos sirvan antes de concluir | 2 |
| Revisión e inspección | Instrumentos de aseguramiento distintos; la inspección registra defectos con severidad contra un checklist | 2 |
| ISO/IEC 29110, perfil Básico | Gestión del Proyecto (PM.1 a PM.4) e Implementación de Software (SI.1 a SI.6); productos de trabajo como el enunciado de trabajo y el registro del estado de avance | 3–4 |
| Criterio de control | Umbral que obliga a replanificar; en el caso, 10 % de desviación acumulada del esfuerzo | 3, 16 |
| ISO/IEC 25010:2023 | 9 características y 40 subcaracterísticas; la calidad en uso pasó a la ISO/IEC 25019:2023 | 6 |
| Métricas de código | Complejidad ciclomática (McCabe), acoplamiento CBO y cohesión (Chidamber y Kemerer), duplicación, cobertura | 7 |
| Valoración y veto | Función 0–10 por métrica, agregación ponderada y veto cuando una subcaracterística crítica es inaceptable | 8–9 |
| CMMI-DEV v1.3 | 22 áreas de proceso y 5 niveles de madurez; REQM es de Gestión de Proyectos (nivel 2); Ingeniería: RD, TS, PI, VER, VAL (nivel 3) | 11 |
| SCAMPI v1.3 | Clases A, B y C; solo la A da *ratings*; escala FI, LI, PI, NI, NY; agregación por área | 12–14 |
| Hallazgo | Condición + criterio + evidencia + impacto (obligatorios), más causa y riesgo; sobre prácticas, no personas | 15 |
| Riesgo | Exposición = probabilidad (1–5) × impacto (1–5); crítico ≥ 15, alto 10–14, medio 5–9, bajo ≤ 4 | 15 |
| APA 7, trabajo de estudiante | Portada de estudiante, sin titulillo, doble espacio, cinco niveles de título, tablas y figuras con número y título encima | 16 |

<!-- gen:enlaces -->
> [!TIP]
> **Explicación interactiva de la semana 16:** [ábrela en GitHub Pages](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-16/)
> o, si clonaste el repositorio, con doble clic en [`docs/interactivo/semana-16/index.html`](../../interactivo/semana-16/index.html).
<!-- /gen:enlaces -->

## 📑 El informe final: estructura y plantilla

El informe no se escribe hoy: se **ensambla** con lo que ya tienes en el repositorio. Cada sección tiene una semana de origen y un artefacto que
la alimenta. Las plantillas y su guía están en [`docs/plantillas/informe/`](../../plantillas/informe/README.md):

| Archivo | Para quién |
|---|---|
| [`plantilla-informe-auditoria-apa7.docx`](../../plantillas/informe/plantilla-informe-auditoria-apa7.docx) | **Ruta de auditoría.** Instrucciones en recuadros que borras al llenarla |
| [`plantilla-informe-desarrollo-apa7.docx`](../../plantillas/informe/plantilla-informe-desarrollo-apa7.docx) | **Ruta de desarrollo.** El informe de Ingeniería de Software I más tres secciones de calidad |
| [`informe-caso-guia.docx`](../../plantillas/informe/informe-caso-guia.docx) | Ejemplo completo del Equipo Faro: redacción, tablas, figuras y apéndices |

### Las 14 secciones de la plantilla de auditoría

La plantilla trae una portada de estudiante y un índice automático (Contenido), y después estas 14 secciones:

| # | Sección | Semanas | De dónde sale (caso guía, rama `semana-16`) |
|:---:|---|:---:|---|
| 1 | Resumen (150 a 250 palabras) y palabras clave | 16 | Se escribe al final: problema, objetivo, normas, método, cifras y conclusión |
| 2 | Introducción (sin rótulo, bajo el título repetido) | 1–3 | `00-equipo/problema-auditoria.md`, `02-gestion-29110/enunciado-trabajo.md`, objetivos del Charter |
| 3 | Marco Normativo | 1–4, 6, 11 | Versiones exactas de cada norma, explicadas con tus palabras |
| 4 | Organización de la Auditoría | 1, 3–5 | `acta-equipo.md`, `plan-proyecto.md`, `matriz-calidad.csv` |
| 5 | Metodología | 2, 6–8, 12 | Criterios, instrumentos, escalas (0–10, FI a NY, riesgo) y herramientas con su versión |
| 6 | Evaluación de Procesos | 1–4 | Mapa 12207, fichas y reporte de métricas, actas RV-01 e IN-01 |
| 7 | Evaluación del Producto | 6–9 | Modelo de calidad, medición, refactorización, deuda técnica y valoración |
| 8 | Evaluación de Madurez | 11–13 | Mapeo CMMI y `resumen-gestion-cmmi.csv`, `resumen-ingenieria-cmmi.csv` |
| 9 | Resultados de la Auditoría | 12–14 | Cumplimiento por checklist y `11-hallazgos/estado-matriz.csv` |
| 10 | Hallazgos (fortalezas, no conformidades, oportunidades de mejora) | 14–15 | `hallazgos.csv` y `observaciones.csv` |
| 11 | Plan de Acción | 15 | `plan-accion.csv` |
| 12 | Conclusiones y Lecciones Aprendidas | 16 | Una conclusión por objetivo, la recomendación y `12-cierre/lecciones-aprendidas.md` |
| 13 | Referencias | Todas | Solo lo que citas; orden alfabético y sangría francesa |
| 14 | Apéndices A a E | 12–14 | Checklists completos, reportes de herramientas y actas de entrevista (sin nombres) |

**Cómo llenarla, en siete pasos** (resumen de la [guía de la plantilla](../../plantillas/informe/README.md)):

1. Copia la plantilla con otro nombre; no edites la del repositorio, porque la genera un script.
2. Llena la portada: título, integrantes, afiliación, curso, docente y fecha de entrega.
3. Escribe cada sección siguiendo su recuadro y **bórralo** al terminarla. Empieza por las secciones 6 a 11: ya tienes los datos.
4. Usa los estilos de la plantilla (*Título 1* a *Título 5* y *Normal*); no cambies fuente ni interlineado a mano.
5. Para una tabla o figura nueva, copia un bloque de ejemplo completo (número, título, objeto y nota).
6. Al final, actualiza el índice y los campos (clic derecho → **Actualizar campo**).
7. Exporta a PDF desde Word y comprueba que el PDF tenga las mismas páginas que el `.docx`.

> [!TIP]
> Escribe las **conclusiones** antes que la introducción: una por objetivo (OA-1 a OA-4 en el caso), sin datos nuevos. Si una conclusión no
> responde a un objetivo, sobra; si un objetivo no tiene conclusión, falta.

### Regenerar las figuras y el informe del caso guía

Las seis figuras del caso (valoración por característica, antes y después, madurez por área, cumplimiento por checklist, matriz de riesgo y
concurrencia) se dibujan desde los CSV de la rama `semana-16`, así que nunca se desincronizan de los datos:

```bash
pip install -r herramientas/informe/requirements.txt     # python-docx y matplotlib
python3 herramientas/informe/generar_informe.py           # figuras + las dos plantillas + informe del caso guía
python3 herramientas/informe/generar_informe.py plantilla # solo las dos plantillas
python3 herramientas/informe/generar_informe.py --pdf     # además exporta PDF con Microsoft Word (macOS)
python3 herramientas/informe/figuras.py                   # solo las figuras, en herramientas/informe/figuras/
```

Ejecútalo desde la raíz del repositorio del curso, con la rama `semana-16` disponible (`git fetch origin semana-16`). Para **tu** proyecto,
haz lo mismo con tus datos: cada figura debe salir de un CSV y de un comando, y su nota debe decir de qué archivo y con qué script se obtuvo.
Si cambias un dato, vuelves a generar la figura; nunca la retoques a mano.

## ✅ Lista de verificación del informe

Revisa tu informe **antes** de exportar el PDF. Los criterios son los mismos de la rúbrica.

**Formato APA 7 (trabajo de estudiante)**

- [ ] Portada de estudiante: título en negrita, integrantes, afiliación, curso, docente y fecha, todo centrado. Sin titulillo (*running head*).
- [ ] Número de página arriba a la derecha; la portada es la página 1.
- [ ] Márgenes de 2.54 cm, doble espacio en todo el documento, sangría de 1.27 cm en la primera línea, texto alineado a la izquierda.
- [ ] Resumen de 150 a 250 palabras en un solo párrafo y entre tres y cinco palabras clave.
- [ ] La introducción no lleva el rótulo «Introducción»: empieza bajo el título repetido.
- [ ] Encabezados con los estilos *Título 1* a *Título 5*; el índice está actualizado.
- [ ] Tablas y figuras: número en negrita y título en cursiva **encima**; nota debajo con la fuente de los datos; tablas sin líneas verticales.
- [ ] Cada tabla y figura se menciona en el texto antes de aparecer.
- [ ] Las normas se citan con autor corporativo y año, y en la referencia va su número entre paréntesis después del título.
- [ ] Todo lo citado está en Referencias y todo lo de Referencias está citado. Sangría francesa de 1.27 cm.
- [ ] Ningún párrafo copia el texto de una norma: resumes con tus palabras y das la cláusula.
- [ ] Ningún recuadro de instrucciones sobrevive en el PDF.

**Contenido**

- [ ] Cada objetivo específico tiene una conclusión, y cada conclusión cita una cifra del informe.
- [ ] Cada cifra tiene su fuente (archivo y comando) y, si tiene una limitación, su advertencia escrita al lado.
- [ ] Las tres miradas están: procesos (12207 y 29110), producto (25010) y madurez (CMMI con SCAMPI clase C, sin nivel asignado).
- [ ] Los hallazgos tienen los cuatro elementos obligatorios, están ordenados por riesgo y no nombran personas.
- [ ] El plan de acción tiene responsable (rol), fecha, esfuerzo y criterio de cierre verificable por cada hallazgo.
- [ ] El estado final de la matriz de calidad está completo; las metas incumplidas tienen su hallazgo o su observación.
- [ ] Hay fortalezas con evidencia, no solo problemas.
- [ ] La recomendación al cliente es una decisión concreta, no «mejorar la calidad».
- [ ] Las limitaciones (alcance excluido, datos no válidos, clase C) están declaradas, no escondidas.

## 🎤 Guion de sustentación

El caso guía sustentó el **30/06/2027** con 20 minutos de exposición y 10 de preguntas, ante Rosa, el docente y el Equipo Puente como invitado
([guion del Equipo Faro](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-16/proyecto/12-cierre/guion-sustentacion-final.md)).
Fíjate en el orden: primero el problema del cliente, al final la recomendación, y en medio la cadena procesos → producto → madurez → hallazgos.

| Min | Quién | Qué se dice | Qué se muestra |
|:---:|---|---|---|
| 0–2 | Fernanda | El problema de Rosa: ¿puede confiar en el sistema para abrir la segunda tienda? Alcance y método (SCAMPI clase C) | Enunciado de trabajo y plan de auditoría |
| 2–5 | Helena | Procesos: mapa 12207 (53 %) y métricas válidas e inválidas (OBS-01) | Mapa de procesos y reporte de métricas |
| 5–8 | Iván | Producto: modelo priorizado, medición y refactorización con pruebas en verde | Modelo de calidad y comparación antes y después |
| 8–11 | Gabriel | Valoración 6.05 y **la demostración**: 8 ventas con stock 5 en 5 de 5 rondas | Resultados de la valoración y `concurrencia-in01d1.csv` |
| 11–14 | Helena | Madurez: 79 % y 82 % FI o LI, pero PPQA y VER SG 2 sin evidencia; por qué un promedio no basta | Checklists de gestión e ingeniería |
| 14–17 | Julia | Los 9 hallazgos en la matriz de riesgo y el estado de la matriz de calidad (8 de 15) | Registro de hallazgos |
| 17–20 | Fernanda | Plan de acción (28 h), qué hacer primero y la recomendación a Rosa | Plan de acción |
| 20–30 | Todos | Preguntas del jurado; responde quien expuso esa parte | — |

**La lámina final del caso:** «No abrir la segunda tienda hasta cerrar AC-01, AC-02 y AC-03 (14 horas estimadas del Equipo Puente).»
Las acciones de proceso (AC-04 a AC-09) avanzan en paralelo y se verifican en una reauditoría con los mismos scripts.

> [!WARNING]
> El guion del caso no tiene suplentes ni relator explícito, la misma ausencia que la plantilla del curso corrigió en la Unidad I. Usa la
> [plantilla del guion de sustentación final](../../plantillas/guion-sustentacion-final.md): agrega suplente por bloque, relator de
> observaciones, la lámina de recomendación y un plan B si falla el proyector.
>
> PENDIENTE: el tiempo por equipo (20 + 10 en el caso guía; 15 + 10 en las unidades anteriores) lo confirma el docente según el número de equipos.

**Reglas:** los cinco exponen; tarjeta del docente dos minutos antes del corte; toda cifra con su fuente y, si tiene una limitación, con su
advertencia **escrita en la lámina**; nadie discute una observación del jurado durante la sustentación: el relator la anota literal.

## ❓ Preguntas de práctica del examen teórico

El examen cubre las 16 semanas. Responde en voz alta o por escrito antes de abrir la respuesta modelo.

<details>
<summary><b>1. ¿Por qué el curso usa la NTP-ISO/IEC 12207:2016 y cómo se compara con la edición de 2017?</b></summary>

Porque es la norma técnica peruana vigente que cita el sílabo. Adopta la ISO/IEC 12207:2008, que organiza el ciclo de vida en **7 grupos y
43 procesos**. La ISO/IEC/IEEE 12207:2017 los reorganiza en **4 grupos y 30 procesos**. Un mapa de procesos serio declara qué edición usa y,
si conviene, su equivalencia con la otra.
</details>

<details>
<summary><b>2. El Equipo Puente tiene evidencia completa en el 53 % de sus procesos. ¿Qué significa y qué no significa?</b></summary>

Que de 32 procesos aplicables, 17 tienen evidencia completa (14 parcial y 1 ninguna), por debajo de la meta MC-01 (70 %). **No** significa
que el sistema tenga un 53 % de calidad: mide cobertura de procesos con evidencia, no calidad del producto. Por eso el informe lo presenta
en Evaluación de Procesos y lo vuelve a usar como meta incumplida en Resultados.
</details>

<details>
<summary><b>3. ¿Por qué el <i>lead time</i> de 18.1 minutos no es válido?</b></summary>

Porque los 57 commits de LP2 ocurren en 8.6 horas: el historial se subió en lote y no refleja el ritmo real del trabajo (OBS-01). La métrica
está bien definida, pero sus datos no sirven para la necesidad de información. La regla: validar la fuente de datos antes de concluir, y si
no es válida, decirlo junto a la cifra.
</details>

<details>
<summary><b>4. ¿Qué diferencia hay entre la revisión RV-01 y la inspección IN-01?</b></summary>

Son instrumentos de aseguramiento distintos. La revisión contrasta un producto con criterios y deja observaciones (RV-01 halló dos
inconsistencias de documentos). La inspección es más formal: roles, checklist, registro de defectos con severidad y seguimiento. IN-01 encontró
IN-01-D1, la venta concurrente que doce semanas después se convirtió en H-01.
</details>

<details>
<summary><b>5. Ubica en la ISO/IEC 29110 el enunciado de trabajo, el registro de seguimiento y el acta de aceptación.</b></summary>

Los tres son de Gestión del Proyecto (PM). El enunciado de trabajo es la entrada de **PM.1** Planificación; el registro del estado de avance
se produce en **PM.2** Ejecución y se evalúa en **PM.3** Evaluación y control; el acta de aceptación cierra el proyecto en **PM.4** Cierre.
</details>

<details>
<summary><b>6. El Equipo Faro terminó con 432 horas reales frente a 400 planificadas. ¿Debió replanificar?</b></summary>

No. La desviación es +32 h (+8.0 %), por debajo del criterio de control del 10 % del plan (§9). El criterio dice qué hacer en cada caso:
por debajo del umbral se registra la causa y se mantiene el plan. La semana 4 llegó a +9 % y el equipo la vigiló sin replanificar.
</details>

<details>
<summary><b>7. ¿Qué cambió en la ISO/IEC 25010:2023 respecto de la de 2011?</b></summary>

Tiene **9 características** (antes 8): se agregó **protección** (*safety*); usabilidad pasó a **capacidad de interacción** y portabilidad a
**flexibilidad**; aparecieron subcaracterísticas como inclusividad, autodescriptividad, resistencia y escalabilidad. La calidad en uso salió del
modelo y pasó a la ISO/IEC 25019:2023. Por eso el informe debe declarar la edición.
</details>

<details>
<summary><b>8. ¿Por qué el caso evaluó solo cuatro características?</b></summary>

Porque se priorizaron con Rosa por comparación de pares y se aplicó una regla de corte escrita antes: se evalúan, en orden, las que suman al
menos el 70 % del peso. Adecuación funcional, seguridad, fiabilidad y mantenibilidad suman el **72.2 %**. Las demás no se ignoran: quedan
declaradas como fuera de alcance.
</details>

<details>
<summary><b>9. Mantenibilidad tiene 9.54. ¿Por qué la calidad global es solo 6.05?</b></summary>

Porque la calidad global es ponderada y la regla de veto castiga lo crítico: corrección funcional y confidencialidad valen 0, así que
adecuación funcional queda en 5.00 y seguridad en 3.33 (inaceptable). Un código muy mantenible no compensa un sistema que vende sin stock.
Por eso el 6.05 se informa junto con lo que lo rompe.
</details>

<details>
<summary><b>10. ¿Cómo sabes que una refactorización no cambió el comportamiento?</b></summary>

Porque las mismas 124 pruebas pasan antes y después, y se vuelve a medir: los smells bajaron de 11 a 6. Medir después de refactorizar es
obligatorio: el primer intento de RF-02 creó un duplicado nuevo (`medicion-despues-intento-1/`) y se corrigió sin perder el rastro.
</details>

<details>
<summary><b>11. ¿En qué categoría y nivel está REQM en CMMI-DEV v1.3? ¿Y VER?</b></summary>

REQM es de **Gestión de Proyectos, nivel 2**. VER es de **Ingeniería, nivel 3**, junto con RD, TS, PI y VAL. CMMI-DEV v1.3 tiene 22 áreas de
proceso y 5 niveles: Inicial, Gestionado, Definido, Gestionado cuantitativamente y En optimización.
</details>

<details>
<summary><b>12. ¿Por qué el Equipo Faro no asigna un nivel de madurez al Equipo Puente?</b></summary>

Porque la auditoría es SCAMPI **clase C**: no exige un líder certificado y no admite *ratings*. Solo la clase A los produce. El informe dice qué
áreas impedirían el nivel 2: de las seis de gestión, solo CM queda satisfecha (con debilidades); PPQA no tiene ninguna práctica FI o LI.
</details>

<details>
<summary><b>13. Gestión tiene 79 % de prácticas FI o LI y la meta es 70 %. ¿Se cumple el nivel 2?</b></summary>

La meta MC-13 se cumple, pero eso no equivale a un nivel 2. Con la regla de agregación, un área con alguna práctica PI o NI no queda
satisfecha, y PPQA tiene 2 NI y 2 PI. Un porcentaje global no puede tapar un área vacía: por eso H-04 es crítico (4 × 4 = 16).
</details>

<details>
<summary><b>14. ¿Qué separa un hallazgo de una observación?</b></summary>

El hallazgo incumple un criterio con evidencia **y** tiene impacto en el objetivo del cliente; lleva condición, criterio, evidencia e impacto,
más causa y riesgo. La observación es una brecha menor, sin impacto demostrado o con una meta discutible. Ejemplo: la cobertura de ramas de
60.3 % es O-01, porque el escenario sin prueba que sí causa daño ya es H-01.
</details>

<details>
<summary><b>15. ¿Cómo se cita la ISO/IEC 25010:2023 en APA 7 y dónde va el título de una tabla?</b></summary>

Como documento de organización: autor corporativo, año, título en cursiva y el número de la norma entre paréntesis después del título. En el
texto, por ejemplo, (ISO e IEC, 2023), definiendo la sigla la primera vez. El título de una tabla va **encima**: el número en negrita y, en la
línea siguiente, el título en cursiva; la nota va debajo.
</details>

## 📊 Rúbrica

Evaluación final del proyecto integrador: **informe final**, **sustentación** y **examen teórico**. Se califica sobre **20 puntos**.

| Criterio | Excelente | Bueno | En proceso | Inicial |
|---|---|---|---|---|
| **Informe · 1. Formato APA 7** · 2 pts | **2** · Portada, estilos, tablas, figuras y referencias correctas; sin recuadros de instrucciones | **1.5** · Dos o tres errores menores de formato | **1** · Índice desactualizado o citas sin referencia | **0–0.5** · Sin formato APA |
| **Informe · 2. Evaluación con evidencia** · 3 pts | **3** · Procesos, producto y madurez con cifras trazables a archivos y comandos; limitaciones declaradas | **2** · Una de las tres miradas sin evidencia suficiente | **1** · Cifras sin fuente | **0** · Afirmaciones sin evidencia |
| **Informe · 3. Hallazgos y plan de acción** · 3 pts | **3** · Cuatro elementos en cada hallazgo, ordenados por riesgo; plan con criterios de cierre verificables; matriz cerrada | **2** · Algún hallazgo incompleto o criterio de cierre vago | **1** · Hallazgos como opiniones | **0** · Sin hallazgos |
| **Informe · 4. Conclusiones y recomendación** · 2 pts | **2** · Una conclusión por objetivo, sin datos nuevos; recomendación concreta al cliente; lecciones aprendidas | **1.5** · Falta un objetivo | **1** · Conclusiones genéricas | **0** · Sin conclusiones |
| **Sustentación · 5. Exposición** · 3 pts | **3** · En tiempo; todos exponen mostrando el informe o el repositorio; hilo procesos → producto → madurez → hallazgos → recomendación | **2** · Se pasan del tiempo o un integrante no expone | **1** · Leen láminas; cifras sin fuente | **0** · No exponen |
| **Sustentación · 6. Respuestas al jurado** · 2 pts | **2** · Responden «¿cómo lo saben?» con evidencia; aceptan observaciones sin discutirlas | **1.5** · Una respuesta sin evidencia | **1** · Respuestas vagas | **0** · No responden |
| **7. Examen teórico** · 5 pts | Proporcional al puntaje del examen (por ejemplo, 16 de 20 → 4 pts) | | | |
| **Total** | **20** | | | |

> [!NOTE]
> **Decisión del curso (propuesta).** El sílabo fija el peso del producto de la Unidad III (30 % de la nota final) y la nota mínima (13),
> pero no reparte los puntos entre informe, sustentación y examen: la distribución 10 + 5 + 5 es una propuesta del curso.
> PENDIENTE: confirmar con el sílabo oficial el reparto de puntos de esta evaluación final, cómo se combina con la evaluación de la semana 15
> dentro del 30 % de la Unidad III y qué peso tiene el examen teórico en la nota final.

## 🧾 Levantamiento de observaciones del jurado

La actividad autónoma de la semana 16, según el sílabo, es el **levantamiento de observaciones**. Es el mismo procedimiento de la Unidad I,
ahora sobre el informe final. El caso guía no tiene un registro de observaciones del jurado en su rama; sí tiene las de la patrocinadora en el
[acta de aceptación](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-16/proyecto/12-cierre/acta-aceptacion.md): Rosa posterga la
segunda tienda hasta cerrar AC-01 a AC-03, pide la reauditoría como un nuevo enunciado de trabajo y pide que el informe llegue al Equipo Puente
sin nombres de personas en los hallazgos.

**El procedimiento, con la [plantilla de observaciones](../../plantillas/observaciones-levantamiento.md):**

1. **Durante** la sustentación, el relator anota cada observación literal y su origen (docente, jurado, cliente). Nadie la discute.
2. **En la primera hora** después, el equipo clasifica cada una: **Mayor** si sin corregirla una conclusión deja de ser confiable (cifra
   equivocada, hallazgo sin evidencia, conflicto de independencia); **Menor** si el resultado sigue siendo válido (formato, redacción).
3. Decide si cambia el **alcance** o una **conclusión**. Si cambia una conclusión, cambia también el resumen y la lámina de recomendación.
4. Corrige el informe, súbelo a **versión 1.1** con la fecha y escribe en «Cómo se levantó» qué cambió y en qué sección.
5. Pide la revisión cruzada a un integrante distinto del que corrigió, regenera el PDF y cierra cada observación: *Levantada*, *No procede*
   (con evidencia) o *Pendiente* (con fecha).
6. Entrega en el plazo que fije el docente. PENDIENTE: el plazo oficial para entregar el informe con observaciones levantadas lo fija el sílabo o el docente.

> [!TIP]
> Una observación que se repite en dos equipos casi siempre es de formato APA (índice viejo, tabla con el título debajo, cita sin referencia).
> Revisa la lista de verificación antes de sustentar y llegarás con menos observaciones que levantar.

## 🚀 Ahora tu proyecto

**🔎 Ruta de auditoría.** Ensamblas el informe del sistema que auditaste.

- [ ] Copia la [plantilla de auditoría](../../plantillas/informe/plantilla-informe-auditoria-apa7.docx) y llénala sección por sección con la
  tabla de esta guía; usa el [informe del caso guía](../../plantillas/informe/informe-caso-guia.docx) como ejemplo de redacción.
- [ ] Genera tus figuras desde tus CSV con un script (puedes adaptar `herramientas/informe/figuras.py`) y pon en la nota de cada una su fuente.
- [ ] Cierra la matriz de calidad: MC-14 (o tu meta de calidad del informe) se verifica **en** el informe.
- [ ] Escribe el acta de aceptación y las lecciones aprendidas (PM.4 Cierre del proyecto) y la fila de la semana 16 del seguimiento.
- [ ] Prepara el guion con la [plantilla del guion de sustentación final](../../plantillas/guion-sustentacion-final.md).

**🛠️ Ruta de desarrollo.** Tu informe es el de tu proyecto de software, con la mirada de calidad de este curso.

- [ ] Usa la [plantilla de desarrollo](../../plantillas/informe/plantilla-informe-desarrollo-apa7.docx): reutiliza las secciones del informe
  de Ingeniería de Software I y llena las tres de calidad: *Aseguramiento de la Calidad del Proceso* (semanas 1 a 4), *Calidad del Producto*
  (semanas 6 a 9 y 14) y *Autoevaluación de Madurez* (semanas 11 a 13).
- [ ] La autoevaluación de madurez es una estimación clase C: no te asignes un nivel; di qué áreas lo impedirían.
- [ ] Los hallazgos sobre tu propio proyecto los redacta quien no es autor del artefacto, o el equipo que te auditó.
- [ ] En las conclusiones, distingue lo que ya corregiste (con la evidencia del cierre) de lo que queda en el plan de acción.

**Evidencia que debe quedar en el repositorio de tu equipo:**

| Archivo | Contenido mínimo | Ruta |
|---|---|:---:|
| `informe/informe-final.docx` y `informe-final.pdf` | Informe APA 7 completo, versión 1.0 (y 1.1 tras las observaciones) | Ambas |
| `informe/figuras/` y el script que las genera | Cada figura con su CSV de origen | Ambas |
| `proyecto/12-cierre/guion-sustentacion-final.md` | Bloques con minuto, titular y suplente, recomendación y preguntas preparadas | Ambas |
| `proyecto/12-cierre/observaciones-final.md` | Observaciones del jurado y cómo se levantaron | Ambas |
| `proyecto/12-cierre/acta-aceptacion.md` y `lecciones-aprendidas.md` | Entregables aceptados, esfuerzo final, qué funcionó y qué cambiarían | Ambas |
| `proyecto/02-gestion-29110/registro-seguimiento.csv` | La fila de la semana 16 y el total planificado frente al real | Ambas |

## 🆘 ¿Te atascaste?

<details>
<summary><b>El informe nos sale de 80 páginas y no sabemos qué cortar</b></summary>

El cuerpo cuenta la cadena y los resultados; el detalle va a los **apéndices**. Los checklists completos, los reportes de herramientas y las
actas de entrevista son apéndices A a E en el caso guía. Si una tabla tiene más de veinte filas, probablemente es un apéndice con un resumen en el cuerpo.
</details>

<details>
<summary><b>Word no actualiza los números de tablas y figuras</b></summary>

Los números son campos. Selecciona todo y actualiza los campos (Ctrl+A y F9 en Windows; en macOS, clic derecho → Actualizar campo). Si una
tabla no se numera, es porque escribiste «Tabla 3» a mano: copia de nuevo un bloque de ejemplo de la plantilla.
</details>

<details>
<summary><b><code>generar_informe.py</code> falla con un error de <code>git show</code></b></summary>

El script lee los datos con `git show semana-16:<ruta>`, así que necesita la rama: ejecuta `git fetch origin semana-16` y vuelve a intentarlo
desde la raíz del repositorio. Si el error es de importación, instala las dependencias con `pip install -r herramientas/informe/requirements.txt`.
La opción `--pdf` solo funciona con Microsoft Word en macOS; en otro sistema, exporta el PDF desde Word a mano.
</details>

<details>
<summary><b>No sabemos qué poner en las conclusiones</b></summary>

Copia la lista de objetivos específicos y responde cada uno con una frase y una cifra que ya esté en el informe. Luego escribe la
recomendación: qué debe decidir el cliente y con qué condición. El caso guía lo hace en dos párrafos: OA-1 a OA-4 y la segunda tienda.
</details>

<details>
<summary><b>El jurado nos hizo una observación con la que no estamos de acuerdo</b></summary>

Anótala literal y no la discutas en la sala. Después, revisa la evidencia: si tienes evidencia que la contradice, márcala como *No procede* y
cita esa evidencia; si no la tienes, levántala. El jurado evalúa también cómo recibes una corrección.
</details>

## 🏠 Actividad autónoma (1 h)

**Levantamiento de observaciones.**

Entrega en el repositorio de tu equipo:

- [ ] `observaciones-final.md` con cada observación del jurado, su severidad, cómo se levantó, quién la verificó y su estado.
- [ ] El informe en **versión 1.1** (Word y PDF), con la fecha y el índice actualizados.
- [ ] La fila de la semana 16 en el registro de seguimiento y el acta de aceptación firmada por el cliente (o el docente, en la ruta de desarrollo).
- [ ] Tus lecciones aprendidas: qué funcionó, qué cambiarían y qué se llevan.

## 🏁 Cierre

**Ya sé hacer…**

- [ ] Modelar procesos con la 12207 y auditar la gestión y la implementación con la 29110.
- [ ] Evaluar la calidad de un producto con la 25010:2023: priorizar, medir, refactorizar y valorar con veto.
- [ ] Caracterizar prácticas CMMI con SCAMPI clase C y agregarlas por área sin esconder un área vacía detrás de un promedio.
- [ ] Convertir evidencia en hallazgos, hallazgos en acciones y acciones en una recomendación que el cliente puede firmar.
- [ ] Escribir un informe técnico en APA 7 y sustentarlo con evidencia.

**Guarda tu avance:**

```bash
git switch -c semana-16-cierre
git add informe/ proyecto/12-cierre/ proyecto/02-gestion-29110/
git commit -m "Agrega el informe final, el guion de sustentación y el cierre del proyecto"
git push -u origin semana-16-cierre   # luego abre el pull request en GitHub
```

Compara con el caso guía: `git diff semana-15 semana-16 -- proyecto/` desde el repositorio del curso.

**Fin del curso.** El Equipo Faro terminó como empezó un proyecto bien gestionado: con un acta firmada, un esfuerzo que se puede explicar
(+8.0 %) y una lista honesta de lo que cambiaría. Su última lección también es para ti: las debilidades que encontró en el Equipo Puente
(nadie revisa, nadie asegura) las evitó en su propio trabajo con la revisión cruzada. Lo que aprendiste a auditar, aplícalo primero a tu
propio trabajo. Gracias por estas dieciséis semanas.
