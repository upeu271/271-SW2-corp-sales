
<h1 align="center">Ingeniería de Software II · Sistema de Ventas</h1>

<h3 align="center">Evalúa la calidad y la madurez de un proyecto de software real:<br />sus procesos, su producto y su ciclo de vida, hasta auditarlo con evidencia</h3>

<p align="center">UPeU · EP Ingeniería de Sistemas · Ciclo 7 · Semestre 2027-1 · Docente: Noe Wilber Tipo Mamani</p>

<p align="center">
  <img src="https://img.shields.io/badge/NTP_ISO%2FIEC-12207-0B63C5?style=flat-square" alt="NTP ISO/IEC 12207" />
  <img src="https://img.shields.io/badge/ISO%2FIEC-29110-0B63C5?style=flat-square" alt="ISO/IEC 29110" />
  <img src="https://img.shields.io/badge/ISO%2FIEC-25010%3A2023-157347?style=flat-square" alt="ISO/IEC 25010:2023" />
  <img src="https://img.shields.io/badge/CMMI-SCAMPI-6D28D9?style=flat-square" alt="CMMI y SCAMPI" />
  <img src="https://img.shields.io/badge/Informe-APA_7-B45309?style=flat-square" alt="Informe APA 7" />
  <img src="https://img.shields.io/badge/Sitio-MkDocs_Material-526CFE?style=flat-square&logo=materialformkdocs&logoColor=white" alt="MkDocs Material" />
</p>

<p align="center">
  <a href="https://upeu271.github.io/271-SW2-corp-sales/interactivo/"><img src="https://img.shields.io/badge/%E2%96%B6%20Abrir%20la%20simulaci%C3%B3n%20interactiva-0B63C5?style=for-the-badge" alt="▶ Abrir la simulación interactiva" /></a>
</p>

<p align="center">
  <a href="#el-recorrido">Recorrido</a> &nbsp;·&nbsp;
  <a href="#dos-rutas-para-tu-proyecto">Dos rutas</a> &nbsp;·&nbsp;
  <a href="#cómo-trabajar">Cómo trabajar</a> &nbsp;·&nbsp;
  <a href="#las-16-semanas">16 semanas</a> &nbsp;·&nbsp;
  <a href="#evaluación">Evaluación</a> &nbsp;·&nbsp;
  <a href="docs/curso/README.md">Índice del curso</a> &nbsp;·&nbsp;
  <a href="docs/plantillas/README.md">Plantillas</a> &nbsp;·&nbsp;
  <a href="docs/meditaciones.md">Meditaciones</a>
</p>

---

## Propósito

En Lenguaje de Programación II **programaste** el Sistema de Ventas. En Ingeniería de Software I lo **gestionaste** como un proyecto.
Ahora te toca la pregunta más difícil: **¿qué tan bueno es, y qué tan maduro es el equipo que lo hizo?**

Este curso trata de **evaluar con evidencia**. Vas a medir la calidad de los **procesos** (NTP ISO/IEC 12207 e ISO/IEC 29110),
la calidad del **producto** (ISO/IEC 25010:2023) y la **madurez** (CMMI), y vas a auditar el ciclo de vida con el método **SCAMPI**.
Nada se afirma «a ojo»: cada cifra sale de una herramienta que se ejecuta sobre el código real, guardada en el repositorio,
y cada hallazgo apunta a su evidencia.

> [!NOTE]
> **Resultado de aprendizaje de la asignatura.** Evalúas la calidad de los procesos y del producto de un proyecto de desarrollo
> de software aplicando la NTP ISO/IEC 12207, la ISO/IEC 29110, la ISO/IEC 25010 y el modelo de madurez CMMI, auditando su ciclo
> de vida mediante el método SCAMPI.

**Producto del curso:** un **informe de auditoría de calidad y madurez** (o un informe de desarrollo, según tu ruta) en formato
**APA 7**, sustentado en la semana 16 ([plantilla Word y PDF](docs/plantillas/informe/README.md)).

> [!IMPORTANT]
> A diferencia de Ingeniería de Software I, aquí la **mantenibilidad, la refactorización y la deuda técnica sí forman parte del curso**:
> en la semana 8 el caso guía refactoriza código real con las pruebas pasando antes y después.

## El recorrido

<p align="center">
  <img src="docs/assets/recorrido.svg" width="100%" alt="Animación: una ficha recorre cinco estaciones —procesos 12207 y 29110, producto 25010, madurez CMMI, auditoría SCAMPI e informe— y en cada una se ilumina el artefacto que produce el equipo." />
</p>

<details>
<summary><b>El mismo recorrido en Mermaid (alternativa accesible)</b></summary>
<br />

```mermaid
flowchart LR
    subgraph U1["Unidad 1 · Calidad de los procesos"]
        A["⚙️ NTP ISO/IEC 12207 · ISO/IEC 29110<br/>S1–S5<br/>mapa de procesos · métricas de proceso<br/>Project Charter · matriz de calidad"]
    end
    subgraph U2["Unidad 2 · Calidad del producto"]
        B["🔬 ISO/IEC 25010:2023<br/>S6–S10<br/>modelo de calidad · métricas de código<br/>code smells · refactorización · valoración"]
    end
    subgraph U3["Unidad 3 · Madurez y auditoría"]
        C["📶 CMMI<br/>S11<br/>niveles · TS · PI · VER"] --> D["🔎 Auditoría SCAMPI<br/>S12–S15<br/>checklists · evidencias · hallazgos"] --> E["📄 Informe<br/>S16<br/>APA 7 · plan de acción"]
    end
    A --> B --> C
```

</details>

## Dos rutas para tu proyecto

Tu equipo elige una ruta en la semana 1 y la mantiene todo el semestre. Las dos aplican las mismas normas y llegan al mismo tipo de informe.

| | 🔎 Ruta de **auditoría** | 🛠️ Ruta de **desarrollo** |
|---|---|---|
| Qué haces | Auditas un proyecto de software que ya existe (el de un curso anterior, uno de tu trabajo o de una organización cercana) | Desarrollas un sistema pequeño aplicando las normas desde el primer día |
| Unidad 1 | Mapeas sus procesos (12207), mides su historial y formulas el Charter de la auditoría (29110) | Diseñas tu proceso (12207 y 29110) y formulas el Charter del desarrollo |
| Unidad 2 | Mides su código, inventarías code smells, refactorizas y valoras su calidad (25010) | Mides tu propio código, refactorizas y valoras tu calidad (25010) |
| Unidad 3 | Auditas su ciclo de vida con checklists, entrevistas y evidencias (CMMI, SCAMPI) | Te audita otro equipo con los mismos checklists; tú respondes a sus hallazgos |
| Informe final | **Informe de auditoría de calidad y madurez** | **Informe de desarrollo de software** con secciones de calidad |

El **caso guía** de este repositorio sigue la ruta de auditoría: el *Equipo Faro* audita el Sistema de Ventas del *Minimarket El Puente*
(ficticio). El sistema auditado es **real**: es el código de [`sistema-auditado/`](sistema-auditado/ORIGEN.md), copiado de LP2.

## Cómo trabajar

**Requisitos:** Git, un editor de Markdown (VS Code o IntelliJ IDEA) y un navegador. Para medir código: **JDK 21**, Maven Wrapper (incluido)
y Python 3; para la cohesión con CK, un JDK 25 o superior; para las pruebas de integración, Docker. Para el informe, Microsoft Word o LibreOffice.

- [ ] **1. Clona el repositorio**

  ```bash
  git clone git@github.com:upeu271/271-SW2-corp-sales.git
  cd 271-SW2-corp-sales
  ```

- [ ] **2. Cámbiate a la rama de la semana** (cada rama tiene los artefactos del caso guía al final de esa sesión)

  ```bash
  git switch semana-01
  ls proyecto/
  ```

- [ ] **3. Compara semanas** para ver cómo crece la auditoría

  ```bash
  git diff semana-07 semana-08 --stat              # qué archivos cambiaron (incluye la refactorización)
  git diff semana-07 semana-08 -- proyecto/         # el detalle de los artefactos
  ```

- [ ] **4. Reproduce las mediciones** del caso guía sobre el código auditado

  ```bash
  herramientas/medicion/medir.sh /tmp/mi-medicion              # PMD, CPD, Checkstyle, SpotBugs, CK y JaCoCo
  python3 herramientas/medicion/historial.py /tmp/mi-proceso    # métricas de proceso desde el historial de git
  ```

- [ ] **5. Sigue la guía de la semana** en el [sitio del curso](https://upeu271.github.io/271-SW2-corp-sales/) o en [`docs/curso/`](docs/curso/README.md)
- [ ] **6. Aplica lo mismo a tu proyecto** con las [plantillas](docs/plantillas/README.md) y súbelo al repositorio de tu equipo

> [!TIP]
> Para ver el sitio en tu equipo: `pip install -r requirements.txt` y luego `mkdocs serve`.
> Si cambias fechas o la duración de las sesiones, edita solo `curso/calendario.json` y ejecuta `node curso/generar.mjs`.

## Las 16 semanas

<!-- gen:semanas -->
| Sem | Fechas | Tema | Rama | Guía | Interactiva | Meditación |
|:---:|---|---|---|---|---|---|
| 1 | 15/03–21/03/2027 | NTP ISO/IEC 12207: modelamiento de procesos del ciclo de vida del software | [`semana-01`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-01) | [Guía](docs/curso/sesiones/semana-01-iso12207-modelamiento-procesos.md) | [▶ Abrir](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-01/) | [De corazón, aunque nadie revise](docs/curso/meditaciones/semana-01.md) |
| 2 | 22/03–28/03/2027 | NTP ISO/IEC 12207: métricas de proceso e instrumentos de aseguramiento de la calidad | [`semana-02`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-02) | [Guía](docs/curso/sesiones/semana-02-iso12207-metricas-aseguramiento.md) | [▶ Abrir](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-02/) | [Balanzas justas](docs/curso/meditaciones/semana-02.md) |
| 3 | 29/03–04/04/2027 | ISO/IEC 29110: Gestión del Proyecto | [`semana-03`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-03) | [Guía](docs/curso/sesiones/semana-03-iso29110-gestion-proyecto.md) | [▶ Abrir](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-03/) | [Calcular antes de construir](docs/curso/meditaciones/semana-03.md) |
| 4 | 05/04–11/04/2027 | ISO/IEC 29110: Implementación de Software (ingeniería) | [`semana-04`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-04) | [Guía](docs/curso/sesiones/semana-04-iso29110-implementacion-software.md) | [▶ Abrir](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-04/) | [Sobre la roca, antes de la lluvia](docs/curso/meditaciones/semana-04.md) |
| 5 | 12/04–18/04/2027 | **Evaluación de la Unidad I** | [`semana-05`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-05) | [Guía](docs/curso/sesiones/semana-05-evaluacion-unidad-1.md) | [▶ Abrir](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-05/) | [El oído que escucha la corrección](docs/curso/meditaciones/semana-05.md) |
| 6 | 19/04–25/04/2027 | ISO/IEC 25010: modelo de calidad, características internas y externas | [`semana-06`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-06) | [Guía](docs/curso/sesiones/semana-06-iso25010-modelo-calidad.md) | [▶ Abrir](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-06/) | [Lo primero, primero](docs/curso/meditaciones/semana-06.md) |
| 7 | 26/04–02/05/2027 | ISO/IEC 25010: métricas de código fuente y code smells | [`semana-07`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-07) | [Guía](docs/curso/sesiones/semana-07-iso25010-metricas-code-smells.md) | [▶ Abrir](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-07/) | [Examinar nuestros caminos](docs/curso/meditaciones/semana-07.md) |
| 8 | 03/05–09/05/2027 | ISO/IEC 25010: criterios de valoración y refactorización | [`semana-08`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-08) | [Guía](docs/curso/sesiones/semana-08-iso25010-valoracion-refactorizacion.md) | [▶ Abrir](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-08/) | [Renovar por dentro y comprobarlo](docs/curso/meditaciones/semana-08.md) |
| 9 | 10/05–16/05/2027 | ISO/IEC 25010: evaluación del software y documentación de resultados | [`semana-09`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-09) | [Guía](docs/curso/sesiones/semana-09-iso25010-evaluacion-resultados.md) | [▶ Abrir](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-09/) | [Hablar verdad con el prójimo](docs/curso/meditaciones/semana-09.md) |
| 10 | 17/05–23/05/2027 | **Evaluación de la Unidad II** | [`semana-10`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-10) | [Guía](docs/curso/sesiones/semana-10-evaluacion-unidad-2.md) | [▶ Abrir](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-10/) | [A mitad del camino](docs/curso/meditaciones/semana-10.md) |
| 11 | 24/05–30/05/2027 | CMMI: niveles de madurez y áreas de proceso de Ingeniería | [`semana-11`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-11) | [Guía](docs/curso/sesiones/semana-11-cmmi-niveles-ingenieria.md) | [▶ Abrir](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-11/) | [Avanzar hacia la madurez, un nivel a la vez](docs/curso/meditaciones/semana-11.md) |
| 12 | 31/05–06/06/2027 | SCAMPI: auditoría del ciclo de vida · gestión del proyecto | [`semana-12`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-12) | [Guía](docs/curso/sesiones/semana-12-scampi-auditoria-gestion.md) | [▶ Abrir](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-12/) | [Juzgar sin mirar a quién](docs/curso/meditaciones/semana-12.md) |
| 13 | 07/06–13/06/2027 | SCAMPI: auditoría del ciclo de vida · ingeniería | [`semana-13`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-13) | [Guía](docs/curso/sesiones/semana-13-scampi-auditoria-ingenieria.md) | [▶ Abrir](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-13/) | [Oír antes de responder](docs/curso/meditaciones/semana-13.md) |
| 14 | 14/06–20/06/2027 | SCAMPI: auditoría del software | [`semana-14`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-14) | [Guía](docs/curso/sesiones/semana-14-scampi-auditoria-software.md) | [▶ Abrir](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-14/) | [Pesas justas, inventario que cuadra](docs/curso/meditaciones/semana-14.md) |
| 15 | 21/06–27/06/2027 | **Evaluación de la Unidad III** | [`semana-15`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-15) | [Guía](docs/curso/sesiones/semana-15-evaluacion-unidad-3.md) | [▶ Abrir](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-15/) | [Las heridas del amigo fiel](docs/curso/meditaciones/semana-15.md) |
| 16 | 28/06–04/07/2027 | **Proyecto integrador: examen teórico y sustentación** | [`semana-16`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-16) | [Guía](docs/curso/sesiones/semana-16-proyecto-integrador-sustentacion.md) | [▶ Abrir](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-16/) | [Acabar la carrera](docs/curso/meditaciones/semana-16.md) |
<!-- /gen:semanas -->

## Evaluación

| Componente | Producto de la unidad | Sesiones | Total |
|---|:---:|:---:|:---:|
| Unidad 1 · Calidad en los procesos de desarrollo de software: **Project Charter** fundamentado en la 12207 y la 29110 | 20 % | 5 % | 25 % |
| Unidad 2 · Calidad del software con ISO/IEC 25010: **avance con la evaluación de calidad** del producto | 20 % | 5 % | 25 % |
| Unidad 3 · Modelo de madurez y desarrollo de la auditoría: **informe de auditoría (o de desarrollo)** basado en CMMI y SCAMPI | 30 % | 10 % | 40 % |
| Competencia general: Carácter y aprendizaje autónomo | — | — | 10 % |
| **Total** | | | **100 %** |

Nota mínima aprobatoria: **13**. Las evaluaciones son en las semanas **5**, **10**, **15** y **16** (examen teórico y sustentación del proyecto integrador).
La Unidad 3 es un curso articulado de Misión, Extensión Cultural y Proyección Social.

## Estructura del repositorio

```text
271-SW2-corp-sales/
├── proyecto/                 # caso guía: la auditoría del Sistema de Ventas (crece semana a semana)
├── sistema-auditado/         # el código auditado (instantánea de LP2); se refactoriza en la semana 8
├── herramientas/
│   ├── medicion/             # medir.sh, historial.py, reglas y umbrales (cifras reproducibles)
│   └── informe/              # generador del informe APA 7 (.docx y .pdf) y de sus gráficos
├── curso/
│   ├── calendario.json       # fuente única de fechas, duración y URL
│   └── generar.mjs           # regenera índices, tablas y menús
├── docs/                     # sitio MkDocs (una sola fuente para GitHub y Pages)
│   ├── curso/sesiones/       # una guía por semana
│   ├── curso/meditaciones/   # una meditación por semana
│   ├── interactivo/          # explicaciones interactivas en HTML (abren con doble clic)
│   ├── plantillas/           # checklists, formatos e informe APA 7 (Word y PDF)
│   └── assets/               # recorrido.svg y estilos del sitio
├── mkdocs.yml · overrides/   # configuración del sitio
└── .github/                  # publicación en gh-pages
```

## Créditos

Curso de la Universidad Peruana Unión, EP Ingeniería de Sistemas. El sistema auditado proviene de
[Lenguaje de Programación II](https://github.com/upeu271/271-LP2-corp-sales) y su gestión de
[Ingeniería de Software I](https://github.com/upeu271/271-SW1-corp-sales). La organización del caso, *Minimarket El Puente*, y los equipos son ficticios.
Las normas ISO/IEC y el modelo CMMI tienen derechos de autor: aquí se explican con palabras propias y se citan; consulta las fuentes oficiales en
[Fuentes verificadas](docs/curso/fuentes.md).
