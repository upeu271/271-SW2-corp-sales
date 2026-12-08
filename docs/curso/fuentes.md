# Fuentes verificadas

Esta página reúne los datos de las normas y modelos que usa el curso, **verificados en fuentes oficiales o publicadas** (consulta: 08/12/2026),
con su nivel de confianza. Las normas ISO/IEC y el modelo CMMI tienen derechos de autor: el curso **no reproduce su texto**,
solo nombres, estructura y explicaciones propias. Si una guía afirma algo de una norma, debe poder rastrearse a esta página.

| Marca | Significado |
|---|---|
| **VERIFICADO** | Leído directamente en la fuente citada (vista previa oficial de la norma, informe del SEI, página de ISACA/CMMI Institute, PDF de APA) |
| **VERIFICADO (secundaria)** | Leído en un artículo publicado o un sitio académico, no en la norma |
| **PARCIAL** | Solo parte del dato se confirmó; se indica qué parte |
| **NO ENCONTRADO** | No se pudo confirmar: en el curso aparece como `PENDIENTE:` |

> [!NOTE]
> Acceso: iso.org, el catálogo de INACAL y las páginas HTML de apastyle.apa.org bloquearon la consulta automática. Las vistas previas
> oficiales ISO/IEC se leyeron en las copias del distribuidor VDE-Verlag (las mismas que muestra la OBP de ISO) y los informes del SEI
> en el repositorio KiltHub de Carnegie Mellon.

## Versiones que usa el curso

| Tema | Versión declarada | Por qué |
|---|---|---|
| Procesos del ciclo de vida | **NTP-ISO/IEC 12207:2016** (adopta ISO/IEC 12207:2008: 7 grupos, 43 procesos) | Es la norma técnica peruana vigente que cita el sílabo; se compara con la ISO/IEC/IEEE 12207:2017 (4 grupos, 30 procesos) |
| Entidades muy pequeñas | **ISO/IEC 29110-1-1:2024** (visión general) e **ISO/IEC 29110-5-1-2:2025** (guía de ingeniería de software del perfil Básico) | Sílabo. Las actividades PM.1–PM.4 y SI.1–SI.6 se verificaron en fuentes secundarias basadas en el TR de 2011 |
| Calidad del producto | **ISO/IEC 25010:2023** (9 características, 40 subcaracterísticas) | Sílabo. La calidad en uso pasó a la ISO/IEC 25019:2023 |
| Madurez | **CMMI-DEV v1.3** (nomenclatura de áreas de proceso, niveles y SCAMPI) con tabla de equivalencias a **CMMI V3.0** | El sílabo cita CMMI V3.0 como fuente básica, pero nombra TS, PI y VER y el método SCAMPI, que son de la generación v1.3 |
| Método de evaluación | **SCAMPI v1.3** (clases A, B y C; escala FI/LI/PI/NI/NY) | Sílabo. Desde CMMI V2.0 el método se llama *CMMI Appraisal Method* (Benchmark, Sustainment, Evaluation) |
| Informe | **APA 7.ª edición**, trabajos de estudiantes | Sílabo |

---
## 1. NTP-ISO/IEC 12207 en el Perú

### 1.1 Edición vigente de la NTP

| Dato | Valor | Fuente | Confianza |
|---|---|---|---|
| NTP vigente | **NTP-ISO/IEC 12207:2016**, "Ingeniería de software y sistemas. Procesos del ciclo de vida del software", **3ª edición**; reemplaza a la NTP-ISO/IEC 12207:2006 | CTN-ISSI (comité técnico de normalización, PUCP): https://ctn-issi.pucp.pe/ntp_1 ; resultado de búsqueda del portal de INACAL (tiendavirtual.inacal.gob.pe, PRO=4708: "3ª Edición, Publicado: 2016/07/16") | VERIFICADO (CTN-ISSI). La fecha 2016-07-16 se vio solo en el resultado de búsqueda, porque la página de INACAL redirige |
| Uso obligatorio | R.M. N° 041-2017-PCM aprueba el uso obligatorio de la NTP-ISO/IEC 12207:2016 en las entidades del Sistema Nacional de Informática | Resultados de búsqueda que citan la R.M. (directivas de MINAM, SANIPES y Vivienda en gob.pe) | PARCIAL: la cita aparece en varias directivas públicas; no se abrió el texto de la R.M. |
| Resolución que aprobó la NTP | Se cita la R.D. N° 013-2016-INACAL/DN | Resultados de búsqueda (sni.org.pe, gob.pe) | PARCIAL: el texto no se pudo abrir (HTTP 403) |
| Guía asociada | La R.D. N° 000029-2025-INACAL/DN (10-dic-2025, publicada en El Peruano el 15-dic-2025) aprueba en versión 2025 la "Guía para la NTP-ISO/IEC 12207 (Proceso del ciclo de vida del software)", 1ª ed. (código basado en ISO/IEC TR 15271), y deja sin efecto la NTP-ISO/IEC TR 15271:2007 | https://busquedas.elperuano.pe/dispositivo/NL/2467689-1 | VERIFICADO |
| Edición ISO adoptada | **ISO/IEC 12207:2008** (2ª edición ISO) | Inferencia: una NTP publicada en julio de 2016 no puede adoptar la ISO/IEC/IEEE 12207:2017 (publicada en noviembre de 2017). Además, el encabezado de una copia de la NTP indexada por el buscador dice "© ISO/IEC 2008 - © INACAL 2016" | PARCIAL: muy probable, pero no se leyó en una fuente oficial de INACAL |
| Nombres en español de los procesos según la NTP | — | El texto de la NTP es de pago y no se encontró una fuente fiable | NO ENCONTRADO. Un blog (carlosmayanga.com) describe la NTP 2016 con la estructura antigua de 1995 (procesos principales, de apoyo y organizativos), lo cual es incorrecto. No usarlo. |

Contexto internacional: la ISO/IEC/IEEE 12207:2017 ya fue reemplazada por la **ISO/IEC/IEEE 12207:2026** (2ª edición, abril de 2026), según los resultados de búsqueda de iso.org. Esto no se verificó en la página, que devolvió 403.

### 1.2 ISO/IEC 12207:2008: 7 grupos y 43 procesos

Fuente: índice oficial de ISO/IEC 12207:2008(E) publicado por DIN: https://www.din.de/de/mitwirken/normenausschuesse/nia/veroeffentlichungen/wdc-beuth:din21:108283491/toc-1438434/download **VERIFICADO**

**Cláusula 6, System Life Cycle Processes (procesos del contexto del sistema)**

| Grupo | Procesos (nombre oficial en inglés) |
|---|---|
| 6.1 Agreement Processes | 6.1.1 Acquisition Process; 6.1.2 Supply Process |
| 6.2 Organizational Project-Enabling Processes | 6.2.1 Life Cycle Model Management; 6.2.2 Infrastructure Management; 6.2.3 Project Portfolio Management; 6.2.4 Human Resource Management; 6.2.5 Quality Management |
| 6.3 Project Processes | 6.3.1 Project Planning; 6.3.2 Project Assessment and Control; 6.3.3 Decision Management; 6.3.4 Risk Management; 6.3.5 Configuration Management; 6.3.6 Information Management; 6.3.7 Measurement |
| 6.4 Technical Processes | 6.4.1 Stakeholder Requirements Definition; 6.4.2 System Requirements Analysis; 6.4.3 System Architectural Design; 6.4.4 Implementation; 6.4.5 System Integration; 6.4.6 System Qualification Testing; 6.4.7 Software Installation; 6.4.8 Software Acceptance Support; 6.4.9 Software Operation; 6.4.10 Software Maintenance; 6.4.11 Software Disposal |

**Cláusula 7, Software Specific Processes (procesos específicos del software)**

| Grupo | Procesos |
|---|---|
| 7.1 Software Implementation Processes | 7.1.1 Software Implementation; 7.1.2 Software Requirements Analysis; 7.1.3 Software Architectural Design; 7.1.4 Software Detailed Design; 7.1.5 Software Construction; 7.1.6 Software Integration; 7.1.7 Software Qualification Testing |
| 7.2 Software Support Processes | 7.2.1 Software Documentation Management; 7.2.2 Software Configuration Management; 7.2.3 Software Quality Assurance; 7.2.4 Software Verification; 7.2.5 Software Validation; 7.2.6 Software Review; 7.2.7 Software Audit; 7.2.8 Software Problem Resolution |
| 7.3 Software Reuse Processes | 7.3.1 Domain Engineering; 7.3.2 Reuse Asset Management; 7.3.3 Reuse Program Management |

Totales: 2 + 5 + 7 + 11 = 25 procesos de sistema, más 7 + 8 + 3 = 18 de software, es decir 43 procesos. El Anexo A (normativo) añade el Tailoring Process. Nota: en la 2008 el grupo se llama "Project Processes", no "Technical Management".

### 1.3 ISO/IEC/IEEE 12207:2017: 4 grupos y 30 procesos

Fuente: vista previa oficial (portada, índice y prólogo), https://assets.vde-verlag.de/iec-normen/preview-pdf/info_isoiecieee12207%7Bed1.0%7Den.pdf **VERIFICADO**. El prólogo dice: "This first edition of ISO/IEC/IEEE 12207 cancels and replaces ISO/IEC 12207:2008 (second edition)".

| Grupo | Procesos |
|---|---|
| 6.1 Agreement processes (2) | 6.1.1 Acquisition; 6.1.2 Supply |
| 6.2 Organizational Project-Enabling processes (6) | 6.2.1 Life cycle model management; 6.2.2 Infrastructure Management; 6.2.3 Portfolio Management; 6.2.4 Human Resource Management; 6.2.5 Quality Management; 6.2.6 Knowledge Management |
| 6.3 Technical Management processes (8) | 6.3.1 Project Planning; 6.3.2 Project assessment and control; 6.3.3 Decision Management; 6.3.4 Risk Management; 6.3.5 Configuration Management; 6.3.6 Information Management; 6.3.7 Measurement; 6.3.8 Quality Assurance |
| 6.4 Technical processes (14) | 6.4.1 Business or Mission Analysis; 6.4.2 Stakeholder Needs and Requirements Definition; 6.4.3 System/Software requirements definition; 6.4.4 Architecture Definition; 6.4.5 Design Definition; 6.4.6 System Analysis; 6.4.7 Implementation; 6.4.8 Integration; 6.4.9 Verification; 6.4.10 Transition; 6.4.11 Validation; 6.4.12 Operation; 6.4.13 Maintenance; 6.4.14 Disposal |

Total: 2 + 6 + 8 + 14 = 30. Anexos útiles: el A (normativo) trae el Tailoring process; el H, Application of Agile; el I, Process Mapping from ISO/IEC/IEEE 12207:2008. (Se escribe "IEEE 12207:2008" tal como aparece en el índice.)

---

## 2. ISO/IEC 29110 (VSE: entidades muy pequeñas)

### 2.1 Existencia y títulos

| Norma | Título oficial | Edición y fecha | Reemplaza a | Fuente | Confianza |
|---|---|---|---|---|---|
| ISO/IEC 29110-1-1:2024 | Systems and software engineering — Lifecycle profiles for very small entities (VSEs) — Part 1-1: **Overview** | 1ª ed., 2024-05-15; 14 pp. | ISO/IEC TR 29110-1:2016 (retirada) | https://committee.iso.org/standard/85337.html | VERIFICADO |
| ISO/IEC 29110-5-1-2:2025 | Systems and software engineering — Life cycle profiles for very small entities (VSEs) — Part 5-1-2: **Software engineering guidelines for the generic Basic profile** | 1ª ed. (ahora como International Standard), 2025-02-18; 93 pp. | ISO/IEC TR 29110-5-1-2:2011 (retirado) | https://committee.iso.org/standard/82669.html ; portada de la vista previa: https://assets.vde-verlag.de/iec-normen/preview-pdf/info_isoiec29110-5-1-2%7Bed1.0%7Den.pdf | VERIFICADO |

Atención: el título de 2025 ya **no** es "Management and engineering guide". Ese era el título del TR de 2011: "Software engineering — Lifecycle profiles for Very Small Entities (VSEs) — Part 5-1-2: Management and engineering guide: Generic profile group: Basic profile", 1ª ed., 2011-05-15 (vista previa VDE, VERIFICADO).

Alcance (cláusula 1 de la 2025, VERIFICADO): da guías de gestión e ingeniería para el perfil Básico de software especificado en ISO/IEC 29110-4-1, mediante los procesos de gestión del proyecto e implementación de software. Se aplica a VSE que no desarrollan software crítico de seguridad, a proyectos con acuerdo externo o interno, y a una VSE que desarrolla un solo producto con un solo equipo de trabajo. Una VSE es una entidad de hasta 25 personas (Introducción). El perfil Básico es el segundo de cuatro (Entry, Basic, Intermediate, Advanced).

### 2.2 Procesos y actividades del perfil Básico

Índice de la 2025: cláusula 6, Project management (PM) process, y cláusula 7, Software implementation (SI) process (VERIFICADO). La vista previa no llega al texto de las actividades. Los nombres de las actividades se tomaron del TR de 2011 y de artículos de su editor (Laporte):

| Código | Actividad | Confianza |
|---|---|---|
| PM.1 | Project Planning | VERIFICADO (secundaria) |
| PM.2 | Project Plan Execution | VERIFICADO (secundaria) |
| PM.3 | Project Assessment and Control | VERIFICADO (secundaria) |
| PM.4 | Project Closure | VERIFICADO (secundaria) |
| SI.1 | Software Implementation Initiation | VERIFICADO (secundaria) |
| SI.2 | Software Requirements Analysis | VERIFICADO (secundaria) |
| SI.3 | Software Architectural and Detailed Design | VERIFICADO (secundaria) |
| SI.4 | Software Construction | VERIFICADO (secundaria) |
| SI.5 | Software Integration and Tests | VERIFICADO (secundaria) |
| SI.6 | Product Delivery | VERIFICADO (secundaria) |

Fuentes:
- Laporte, O'Connor y García Paucar (2015), *Software Engineering Standards and Guides for Very Small Entities: Implementation in Two Start-ups*, ENASE 2015, pp. 5-15, DOI 10.5220/0005368500050015: https://www.scitepress.org/papers/2015/53685/53685.pdf . Lista las 4 actividades PM y las 6 SI con esos nombres.
- Laporte, O'Connor y Fanmuy (2013), *International Systems and Software Engineering Standards for Very Small Entities*, CrossTalk, mayo/junio 2013, pp. 28-33: http://doras.dcu.ie/18178/1/CrossTalk-May-June2013.pdf . Las figuras 3 y 4 son los diagramas de procesos del TR.
- El índice del TR 2011 (vista previa VDE) confirma que existen tablas de tareas PM.1 a PM.4 y SI.1 a SI.6 (Tablas 6-9 y 15-20).

La numeración SI.1 a SI.6 sigue el orden en que aparecen en esas figuras y textos.

### 2.3 Roles

| Rol (inglés) | Abreviatura | Confianza |
|---|---|---|
| Customer | CUS | VERIFICADO (secundaria): CrossTalk 2013, Tabla 4 (columna Role: "PM / CUS") |
| Project Manager | PM | VERIFICADO (secundaria): mismo lugar |
| Technical Leader | TL | VERIFICADO (secundaria): guía EPF de la UFSC, rol "Líder Técnico", sigla TL: https://www.inf.ufsc.br/~jean.hauck/guias/29110/ |
| Analyst | AN | PARCIAL: el rol está verificado; la sigla no |
| Designer | DES | PARCIAL: el rol está verificado; la sigla no |
| Programmer | PR | PARCIAL: el rol está verificado; la sigla no |
| Work Team | WT | PARCIAL: el rol está verificado (aparece en "Work Team" en los objetivos PM); la sigla no |

Los 7 roles (Cliente, Equipe de Trabalho, Gerente do Projeto, Líder Técnico, Analista, Designer, Programador) aparecen en el conjunto de roles de la guía de la UFSC (VERIFICADO, secundaria). Una presentación de H. Oktaba (UNAM, 2011) usa siglas en español: CL, AN, DI, PR, AP, LT, ET. Solo se vio en el resultado de búsqueda; el PDF no abrió por un error de certificado. **NO VERIFICADO.**

En la 2025 hay roles adicionales condicionales: el Anexo B añade un rol de pruebas y la 3.36 define "support manager" (VERIFICADO en la vista previa, cláusulas 0.2 y 3). Los nombres exactos de la cláusula 8 de 2025 no se vieron: **NO ENCONTRADO**.

### 2.4 Productos de trabajo del perfil Básico (TR 2011)

Leídos en los diagramas oficiales del TR reproducidos en CrossTalk 2013, Fig. 3 (PM) y Fig. 4 (SI). **VERIFICADO (secundaria)**

- **PM**: Statement of Work, Project Plan, Meeting Record, Verification Results, Project Repository, Project Repository Backup, Progress Status Record, Correction Register, Change Request, Software Configuration, Acceptance Record.
- **SI**: Project Plan, Project Repository, Validation Results, Verification Results, Requirements Specification, Change Request, Test Cases and Test Procedures, Software Design, Traceability Record, Software Components, Product Operation Guide, Software User Documentation, Software, Test Report, Software Configuration, Maintenance Documentation.

En total hay 22 productos de trabajo distintos, lo que coincide con la cifra de "22 work products y 7 roles" del perfil Básico dada por una fuente secundaria (grandlinux.com). La lista detallada de la cláusula 9 de la 2025 no se pudo leer: **NO ENCONTRADO**.

### 2.5 Cambios de la 2025 frente al TR de 2011

Prólogo de ISO/IEC 29110-5-1-2:2025. **VERIFICADO**

- Pasa de Technical Report a International Standard ("technically revised").
- Se reformularon muchas tareas para que se entiendan mejor.
- Se añadieron **tareas condicionales** para productos opcionales pedidos por el cliente (por ejemplo, la guía de operación). Reemplazan la notación "Optional" del TR, que causaba ambigüedad.
- Se añadieron términos en la cláusula 3 para que el documento sea autocontenido.
- Se alinearon términos con ISO/IEC/IEEE 12207 e ISO/IEC/IEEE 15289 actualizadas.
- Se añadieron textos explicativos.
- Anexos nuevos: **A**, Support process (soporte del producto desarrollado); **B**, Additional testing tasks; **C**, Accessibility tasks; **D**, Security addition; **E**, Deployment packages.

### 2.6 Recursos gratuitos

- Las ISO/IEC TR 29110 fueron gratuitas en ISO (ITTF). El sitio standards.iso.org/ittf/PubliclyAvailableStandards ya está cerrado y remite a las tiendas de ISO e IEC, donde los documentos "disponibles gratis" siguen accesibles. VERIFICADO.
- Paquetes de despliegue (Deployment Packages) de Laporte: Requirements Analysis, Architecture and Detailed Design, Construction and Unit Testing, Integration and Tests, Verification and Validation, Version Control, Project Management, Product Delivery, Self-Assessment (9 DP; Fig. 3 de ENASE 2015). El sitio antiguo profs.etsmtl.ca/claporte/... redirige a etsmtl.ca y devuelve 404: **enlace NO VERIFICADO**.
- Perú: el TR 29110-5-1-2 (Guía de gestión e ingeniería) fue traducido al español por Perú y adoptado como norma técnica peruana (ENASE 2015 y CrossTalk 2013, VERIFICADO, secundaria). El código de la NTP (se menciona "NTP 291.100") **NO VERIFICADO**.

---

## 3. ISO/IEC 25010:2023, modelo de calidad del producto

Fuente principal: vista previa oficial de ISO/IEC 25010:2023(E), 2ª edición, 2023-11: https://assets.vde-verlag.de/iec-normen/preview-pdf/info_isoiec25010%7Bed2.0%7Den.pdf . Título: *Systems and software engineering — Systems and software Quality Requirements and Evaluation (SQuaRE) — Product quality model*. Publicada el 2023-11-15 según https://committee.iso.org/standard/78176.html . **VERIFICADO**

### 3.1 Nueve características y sus subcaracterísticas

Nombres exactos según iso25000.com (https://iso25000.com/en/iso-25000-standards/iso-25010), contrastados con el prólogo oficial. **VERIFICADO**

| Característica | Subcaracterísticas |
|---|---|
| Functional suitability | Functional completeness; Functional correctness; Functional appropriateness |
| Performance efficiency | Time behaviour; Resource utilization; Capacity |
| Compatibility | Co-existence; Interoperability |
| Interaction capability | Appropriateness recognizability; Learnability; Operability; User error protection; User engagement; Inclusivity; User assistance; Self-descriptiveness |
| Reliability | Faultlessness; Availability; Fault tolerance; Recoverability |
| Security | Confidentiality; Integrity; Non-repudiation; Accountability; Authenticity; Resistance |
| Maintainability | Modularity; Reusability; Analysability; Modifiability; Testability |
| Flexibility | Adaptability; Scalability; Installability; Replaceability |
| Safety | Operational constraint; Risk identification; Fail safe; Hazard warning; Safe integration |

En total son 9 características y 40 subcaracterísticas. La cláusula 1 oficial dice "composed of nine characteristics (which are further subdivided into subcharacteristics)".

### 3.2 Cambios respecto a 2011

Prólogo oficial, citado casi literalmente. **VERIFICADO**

- "This second edition of ISO/IEC 25010, together with the first edition of ISO/IEC 25002 and the first edition of ISO/IEC 25019, cancels and replaces ISO/IEC 25010:2011".
- Revisa solo la parte del modelo de calidad del producto. Las otras partes pasan a **ISO/IEC 25002** (Quality models overview and usage) e **ISO/IEC 25019** (quality-in-use model). Por tanto, **la calidad en uso se trasladó a ISO/IEC 25019:2023**.
- El objeto del modelo se amplió a varios tipos de producto TIC y de sistema de información.
- Se añadió **Safety** como característica, con las subcaracterísticas operational constraint, risk identification, fail safe, hazard warning y safe integration.
- "Usability and portability have been replaced with interaction capability and flexibility respectively."
- Se añadieron **inclusivity** y **self-descriptiveness** (en interaction capability), **resistance** (en security) y **scalability** (en flexibility).
- "User interface aesthetics and maturity have been replaced with user engagement and faultlessness respectively."
- "Accessibility has been split into inclusivity and user assistance."
- Varias características y subcaracterísticas recibieron nombres y definiciones más precisos.
- El Anexo A (informativo) trae la comparación con el modelo de ISO/IEC 25010:2011.

ISO/IEC 25019:2023 (1ª ed., 2023-11) define el modelo de calidad en uso con tres características. Los nombres de esas tres características no se verificaron: **NO ENCONTRADO**.

---

## 4. CMMI

### 4(a) CMMI-DEV v1.3 (SEI, noviembre de 2010)

Fuente: *CMMI for Development, Version 1.3* (CMMI-DEV, V1.3), CMMI Product Team, Technical Report **CMU/SEI-2010-TR-033** (ESC-TR-2010-033), noviembre de 2010. KiltHub CMU, DOI 10.1184/R1/6572342: https://kilthub.cmu.edu/articles/report/CMMI_for_Development_Version_1_3/6572342 . Se leyeron la portada, la Tabla 3.2 (p. 33-34) y la Figura 3.4 (p. 36). **VERIFICADO**

**Niveles de madurez**: 1 Initial, 2 Managed, 3 Defined, 4 Quantitatively Managed, 5 Optimizing. Están en la Fig. 3.4 y en la presentación del SEI de Phillips (nov. 2010), https://ndia.dtic.mil/wp-content/uploads/2010/CMMI/TuesdayPhillips.pdf , que añade "ML1 Initial: Processes are ad hoc and chaotic". VERIFICADO

**22 áreas de proceso** (Tabla 3.2, "Process Areas, Categories, and Maturity Levels"). VERIFICADO

| Categoría | Área de proceso (abrev.) | ML |
|---|---|---|
| **Engineering** | Product Integration (PI) | 3 |
| | Requirements Development (RD) | 3 |
| | Technical Solution (TS) | 3 |
| | Validation (VAL) | 3 |
| | Verification (VER) | 3 |
| **Project Management** | Project Planning (PP) | 2 |
| | Project Monitoring and Control (PMC) | 2 |
| | Requirements Management (REQM) | 2 |
| | Supplier Agreement Management (SAM) | 2 |
| | Integrated Project Management (IPM) | 3 |
| | Risk Management (RSKM) | 3 |
| | Quantitative Project Management (QPM) | 4 |
| **Support** | Configuration Management (CM) | 2 |
| | Measurement and Analysis (MA) | 2 |
| | Process and Product Quality Assurance (PPQA) | 2 |
| | Decision Analysis and Resolution (DAR) | 3 |
| | Causal Analysis and Resolution (CAR) | 5 |
| **Process Management** | Organizational Process Definition (OPD) | 3 |
| | Organizational Process Focus (OPF) | 3 |
| | Organizational Training (OT) | 3 |
| | Organizational Process Performance (OPP) | 4 |
| | Organizational Performance Management (OPM) | 5 |

**Corrección importante**: en la v1.3, **REQM pertenece a la categoría Project Management**, no a Engineering (Tabla 3.2). La categoría Engineering tiene 5 áreas: PI, RD, TS, VAL y VER. En la v1.3 se renombró OID a OPM (prefacio del informe).

### 4(b) CMMI V3.0 (ISACA / CMMI Institute, 2023)

| Dato | Valor | Fuente | Confianza |
|---|---|---|---|
| Lanzamiento | V2.0 en marzo de 2018; V3.0 el 6 de abril de 2023 | Wikipedia (cita "CMMI Content Changes" del CMMI Institute); thecoresolution.com | VERIFICADO (secundaria) |
| Niveles de madurez | 0 Incomplete, 1 Initial, 2 Managed, 3 Defined, 4 Quantitatively Managed, 5 Optimizing | CMMI Institute (ISACA): https://cmmiinstitute.com/learning/appraisals/levels | VERIFICADO (la página no indica la versión del modelo; corresponde al modelo vigente V2.x/V3.0) |
| Niveles de capacidad | 0 Incomplete, 1 Initial, 2 Managed, 3 Defined | misma página | VERIFICADO |
| Terminología | Desde la V2.0, "Process Areas" pasa a "Practice Areas", organizadas por niveles de práctica | thecoresolution.com, processgroup.com | VERIFICADO (secundaria) |
| Áreas equivalentes a las de ingeniería de la v1.3 | **Requirements Development and Management (RDM)**, que sustituye a RD + REQM; **Technical Solution (TS)**; **Product Integration (PI)**; **Verification and Validation (VV)**, que sustituye a VER + VAL; **Peer Reviews (PR)**, separada de VER | Siglas RDM y PR: processgroup.com (https://processgroup.com/changes-in-cmmi-v3 ; https://processgroup.com/improving-capability-and-performance-with-cmmi-v2-0-what-has-changed/). TS y PR: ISACA Journal 2025 vol. 3 (https://www.isaca.org/en/resources/isaca-journal/issues/2025/volume-3/cmmi-in-the-ai-age). Los nombres VV, PI, TS, RDM y PR como áreas: thecoresolution.com. Las siglas VV y PI aparecen en mapeos de prácticas ("VV 2.1", "PI 2.2") | PARCIAL: los nombres y siglas se confirmaron en fuentes secundarias; la guía oficial de ISACA requiere registro. El artículo del ISACA Journal mezcla siglas de la v1.3 (VER, RSKM), así que no es fiable para siglas de la V3.0. |
| En la V3.0, TS y PI | Son áreas del dominio Development; RDM, VV y PR están entre las áreas "core" | thecoresolution.com | VERIFICADO (secundaria) |
| Nuevas en la V3.0 | Data Management (DM), Data Quality (DQ), Workforce Empowerment (WE). Además, Enabling Virtual Solution Delivery (EVSD) se renombra Enabling Virtual Work (EVW) | processgroup.com, thecoresolution.com | VERIFICADO (secundaria) |
| Método de evaluación V2.0/V3.0 | Ya no se llama SCAMPI. El documento es el **"CMMI Appraisal Method Definition Document"** (MDD) y define 4 tipos de appraisal: **Benchmark** (validez 3 años), **Sustainment** (2 años), **Evaluation** ("Does not apply") y **Action Plan Reappraisal** (misma validez que el appraisal previo) | https://cmmiinstitute.com/learning/appraisals/types ; https://cmmiinstitute.com/store/cmmi-v3-0-method-definition-document | VERIFICADO |
| Sigla "CAM" | Wikipedia dice que desde la V2.0 los appraisals usan el "CMMI Appraisal Method (CAM)", que reemplazó a SCAMPI y ARC | Wikipedia | PARCIAL: la sigla CAM no aparece en las páginas del CMMI Institute consultadas |
| Desde el 1-ene-2024 | Solo se aceptan appraisals CMMI V3.0 | thecoresolution.com | VERIFICADO (secundaria) |

### 4(c) SCAMPI v1.3 (SEI, 2011)

Fuente: *Standard CMMI Appraisal Method for Process Improvement (SCAMPI) A, Version 1.3: Method Definition Document*, SCAMPI Upgrade Team, Handbook **CMU/SEI-2011-HB-001**, marzo de 2011. KiltHub, DOI 10.1184/R1/6584330: https://kilthub.cmu.edu/articles/report/Standard_CMMI_Appraisal_Method_for_Process_Improvement_SCAMPI_A_Version_1_3_Method_Definition_Document/6584330 . **VERIFICADO**

**Clases A, B y C**: *Appraisal Requirements for CMMI Version 1.3 (ARC, V1.3)*, CMU/SEI-2011-TR-006, abril de 2011, Tabla 1: https://www.sei.cmu.edu/documents/866/2011_005_001_15383.pdf . VERIFICADO

| Requisito | Clase A | Clase B | Clase C |
|---|---|---|---|
| Evidencia objetiva | Artifacts and affirmations | Artifacts and affirmations | Artifacts and/or affirmations |
| Ratings | Goal ratings required | Not allowed | Not allowed |
| Cobertura de la unidad organizacional | Required | Not required | Not required |
| Líder del equipo | Certified lead appraiser | Person trained and experienced | Person trained and experienced |

El ARC dice: "Class A methods ... are the only methods considered suitable for providing ratings for benchmarking. The SEI will only record ratings generated by SCAMPI A appraisals". Según el extracto del MDD 1.3a del CMMI Institute, los ratings de SCAMPI A valen hasta 3 años.

**Fases** (índice del MDD v1.3, VERIFICADO):
1. **Plan and Prepare for Appraisal**: 1.1 Analyze Requirements; 1.2 Develop Appraisal Plan; 1.3 Select and Prepare Team; 1.4 Obtain and Inventory Initial Objective Evidence; 1.5 Prepare for Appraisal Conduct.
2. **Conduct Appraisal**: 2.1 Prepare Participants; 2.2 Examine Objective Evidence; 2.3 Document Objective Evidence; 2.4 Verify Objective Evidence; 2.5 Validate Preliminary Findings; 2.6 Generate Appraisal Results.
3. **Report Results**: 3.1 Deliver Appraisal Results; 3.2 Package and Archive Appraisal Assets.

**Escala de caracterización de prácticas**: MDD v1.3, actividad 2.4.2, p. 145. VERIFICADO

| Etiqueta | Significado (resumen fiel) |
|---|---|
| Fully Implemented (FI) | Hay artefactos y/o afirmaciones suficientes y adecuados, y no se registran debilidades |
| Largely Implemented (LI) | Hay artefactos y/o afirmaciones suficientes y adecuados, y se registran una o más debilidades |
| Partially Implemented (PI) | Faltan datos o son inadecuados, pero algunos sugieren implementación parcial, con debilidades. También aplica cuando los datos son contradictorios |
| Not Implemented (NI) | Faltan datos o son inadecuados y no sustentan la implementación; hay debilidades |
| Not Yet (NY) | La unidad básica o función de soporte aún no llega a la etapa del trabajo en que debería implementar la práctica |

La p. 146 trae las reglas de agregación a nivel de unidad organizacional (por ejemplo, "All FI or NY, with at least one FI" da FI).


### 4(d) Metas y prácticas específicas de las áreas evaluadas (CMMI-DEV v1.3)

Fuente: tabla *Specific Goal and Practice Summary* de cada área de proceso en CMU/SEI-2010-TR-033 (PDF oficial del SEI, copia archivada en la Wayback Machine de `www.sei.cmu.edu/reports/10tr033.pdf`; KiltHub solo conserva el registro de metadatos). Solo los **títulos**; el curso explica cada práctica con sus propias palabras. **VERIFICADO**

| Área (p. impresa) | Metas y prácticas específicas |
|---|---|
| REQM (p. 342) | **SG 1** Manage Requirements · SP 1.1 Understand Requirements · SP 1.2 Obtain Commitment to Requirements · SP 1.3 Manage Requirements Changes · SP 1.4 Maintain Bidirectional Traceability of Requirements · SP 1.5 Ensure Alignment Between Project Work and Requirements |
| PP (p. 283) | **SG 1** Establish Estimates · SP 1.1 Estimate the Scope of the Project · SP 1.2 Establish Estimates of Work Product and Task Attributes · SP 1.3 Define Project Lifecycle Phases · SP 1.4 Estimate Effort and Cost · **SG 2** Develop a Project Plan · SP 2.1 Establish the Budget and Schedule · SP 2.2 Identify Project Risks · SP 2.3 Plan Data Management · SP 2.4 Plan the Project's Resources · SP 2.5 Plan Needed Knowledge and Skills · SP 2.6 Plan Stakeholder Involvement · SP 2.7 Establish the Project Plan · **SG 3** Obtain Commitment to the Plan · SP 3.1 Review Plans That Affect the Project · SP 3.2 Reconcile Work and Resource Levels · SP 3.3 Obtain Plan Commitment |
| PMC (p. 272) | **SG 1** Monitor the Project Against the Plan · SP 1.1 Monitor Project Planning Parameters · SP 1.2 Monitor Commitments · SP 1.3 Monitor Project Risks · SP 1.4 Monitor Data Management · SP 1.5 Monitor Stakeholder Involvement · SP 1.6 Conduct Progress Reviews · SP 1.7 Conduct Milestone Reviews · **SG 2** Manage Corrective Action to Closure · SP 2.1 Analyze Issues · SP 2.2 Take Corrective Action · SP 2.3 Manage Corrective Actions |
| CM (p. 140) | **SG 1** Establish Baselines · SP 1.1 Identify Configuration Items · SP 1.2 Establish a Configuration Management System · SP 1.3 Create or Release Baselines · **SG 2** Track and Control Changes · SP 2.1 Track Change Requests · SP 2.2 Control Configuration Items · **SG 3** Establish Integrity · SP 3.1 Establish Configuration Management Records · SP 3.2 Perform Configuration Audits |
| PPQA (p. 303) | **SG 1** Objectively Evaluate Processes and Work Products · SP 1.1 Objectively Evaluate Processes · SP 1.2 Objectively Evaluate Work Products · **SG 2** Provide Objective Insight · SP 2.1 Communicate and Resolve Noncompliance Issues · SP 2.2 Establish Records |
| MA (p. 176) | **SG 1** Align Measurement and Analysis Activities · SP 1.1 Establish Measurement Objectives · SP 1.2 Specify Measures · SP 1.3 Specify Data Collection and Storage Procedures · SP 1.4 Specify Analysis Procedures · **SG 2** Provide Measurement Results · SP 2.1 Obtain Measurement Data · SP 2.2 Analyze Measurement Data · SP 2.3 Store Data and Results · SP 2.4 Communicate Results |
| RD (p. 328) | **SG 1** Develop Customer Requirements · SP 1.1 Elicit Needs · SP 1.2 Transform Stakeholder Needs into Customer Requirements · **SG 2** Develop Product Requirements · SP 2.1 Establish Product and Product Component Requirements · SP 2.2 Allocate Product Component Requirements · SP 2.3 Identify Interface Requirements · **SG 3** Analyze and Validate Requirements · SP 3.1 Establish Operational Concepts and Scenarios · SP 3.2 Establish a Definition of Required Functionality and Quality Attributes · SP 3.3 Analyze Requirements · SP 3.4 Analyze Requirements to Achieve Balance · SP 3.5 Validate Requirements |
| TS (p. 375) | **SG 1** Select Product Component Solutions · SP 1.1 Develop Alternative Solutions and Selection Criteria · SP 1.2 Select Product Component Solutions · **SG 2** Develop the Design · SP 2.1 Design the Product or Product Component · SP 2.2 Establish a Technical Data Package · SP 2.3 Design Interfaces Using Criteria · SP 2.4 Perform Make, Buy, or Reuse Analyses · **SG 3** Implement the Product Design · SP 3.1 Implement the Design · SP 3.2 Develop Product Support Documentation |
| PI (p. 259) | **SG 1** Prepare for Product Integration · SP 1.1 Establish an Integration Strategy · SP 1.2 Establish the Product Integration Environment · SP 1.3 Establish Product Integration Procedures and Criteria · **SG 2** Ensure Interface Compatibility · SP 2.1 Review Interface Descriptions for Completeness · SP 2.2 Manage Interfaces · **SG 3** Assemble Product Components and Deliver the Product · SP 3.1 Confirm Readiness of Product Components for Integration · SP 3.2 Assemble Product Components · SP 3.3 Evaluate Assembled Product Components · SP 3.4 Package and Deliver the Product or Product Component |
| VER (p. 403) | **SG 1** Prepare for Verification · SP 1.1 Select Work Products for Verification · SP 1.2 Establish the Verification Environment · SP 1.3 Establish Verification Procedures and Criteria · **SG 2** Perform Peer Reviews · SP 2.1 Prepare for Peer Reviews · SP 2.2 Conduct Peer Reviews · SP 2.3 Analyze Peer Review Data · **SG 3** Verify Selected Work Products · SP 3.1 Perform Verification · SP 3.2 Analyze Verification Results |
| VAL (p. 394) | **SG 1** Prepare for Validation · SP 1.1 Select Products for Validation · SP 1.2 Establish the Validation Environment · SP 1.3 Establish Validation Procedures and Criteria · **SG 2** Validate Product or Product Components · SP 2.1 Perform Validation · SP 2.2 Analyze Validation Results |

Prácticas genéricas (GG 2 *Institutionalize a Managed Process*: GP 2.1–2.10; GG 3 *Institutionalize a Defined Process*: GP 3.1–3.2) verificadas en el mismo informe; el curso evalúa solo las prácticas específicas (alcance de SCAMPI clase C).

### 4(e) SCAMPI A v1.3: caracterización y agregación

Fuente: CMU/SEI-2011-HB-001, actividad 2.4.2 (p. impresa 145–146) y 2.4.1 (p. 142–143); copia archivada del PDF oficial del SEI. **VERIFICADO** (resumen con palabras del curso).

| Caracterización | Cuándo se usa |
|---|---|
| FI Totalmente implementada | Hay evidencia suficiente y adecuada (artefactos y/o afirmaciones) y no se anota ninguna debilidad |
| LI Mayormente implementada | La evidencia es suficiente y adecuada, pero se anotan una o más debilidades |
| PI Parcialmente implementada | Falta evidencia o es inadecuada, aunque algunos aspectos sí se implementan; o la evidencia se contradice |
| NI No implementada | Falta evidencia o es inadecuada y no permite concluir que la práctica se implemente |
| NY Aún no | La unidad todavía no llegó a la etapa en que le toca implementar la práctica |

- Un artefacto vale solo si es producto de la práctica; una afirmación vale solo si la hace alguien que participó en ella. Toda caracterización distinta de FI lleva una declaración de la brecha.
- Agregación a la unidad organizacional (por consenso del equipo): todas FI/NY → FI; todas LI/FI/NY → LI; mezcla de FI/LI con PI/NI → LI o PI según el impacto de las debilidades; todas PI/NI/NY → PI; todas NI/NY → NI.
- Fase 2 *Conduct Appraisal*: 2.1 Prepare Participants · 2.2 Examine Objective Evidence · 2.3 Document Objective Evidence · 2.4 Verify Objective Evidence · 2.5 Validate Preliminary Findings · 2.6 Generate Appraisal Results. Fase 3 *Report Results*: 3.1 Deliver Appraisal Results · 3.2 Package and Archive Appraisal Assets.
- En la v1.3 el MDD habla de *basic units* y *support functions* (no de «proyectos»).

---

## 5. APA 7, formato de trabajo de estudiante

Fuente: American Psychological Association (2025), *Student paper setup guide* (7th ed.), actualizado el 8-oct-2025: https://apastyle.apa.org/instructional-aids/student-paper-setup-guide.pdf . **VERIFICADO**. Las páginas HTML de apastyle.apa.org se cargaron vacías.

| Punto | Lo que dice APA | Confianza |
|---|---|---|
| Márgenes | "Use 1-in. margins on all sides of the page" | VERIFICADO |
| Fuente | "Use a legible font. Many fonts are acceptable, including 12-point Aptos, 11-point Calibri, 11-point Arial, 12-point Times New Roman, and 11-point Georgia." Times New Roman 12 es **una opción, no una obligación** | VERIFICADO |
| Interlineado | Doble espacio en todo el trabajo, incluidas citas en bloque y referencias; sin líneas en blanco extra antes o después de títulos ni espacio extra entre párrafos | VERIFICADO |
| Sangría | Alinear a la izquierda con margen derecho irregular (sin justificar); sangría de primera línea de 0.5 in. con tabulador o con formato de párrafo | VERIFICADO |
| Número de página | Arriba a la derecha en todas las páginas; la portada es la página 1 | VERIFICADO |
| Encabezado corto (running head) | "Student papers do not require a running head on any page" | VERIFICADO |
| Portada de estudiante | Título del trabajo (en negrita, centrado, 3 o 4 líneas desde arriba, con una línea extra antes de los autores); nombres de los autores; afiliación (departamento y universidad); número y nombre del curso; nombre del instructor; fecha de entrega (en el formato de fecha del país); número de página 1. Todo centrado y a doble espacio | VERIFICADO |
| Tablas y figuras | Número en **negrita** ("Table 1", "Figure 1"); título en *cursiva* en la línea siguiente; ambos alineados a la izquierda y **encima** de la tabla o figura. La nota es opcional, va **debajo**, empieza con "*Note.*" en cursiva y usa doble espacio. El cuerpo de la tabla puede ir a espacio simple, 1.5 o doble | VERIFICADO |
| Referencias | Empiezan en página nueva; la etiqueta "References" va en negrita y centrada; doble espacio; **sangría francesa de 0.5 in.** creada con el procesador de texto | VERIFICADO |
| Títulos (niveles) | 1: centrado y negrita; 2: alineado a la izquierda y negrita; 3: a la izquierda, negrita y cursiva; 4: con sangría, negrita y punto final; 5: con sangría, negrita, cursiva y punto final | VERIFICADO |

**Referencia de una norma ISO (ejemplo oficial de APA)**: https://apastyle.apa.org/style-grammar-guidelines/references/examples/iso-standard-references

> International Organization for Standardization. (2018). *Occupational health and safety management systems—Requirements with guidance for use* (ISO Standard No. 45001:2018). https://www.iso.org/standard/63787.html

- Estructura: autor corporativo (la organización), año, título y número de norma entre paréntesis después del título, sin cursiva. Sigue el formato de "reports" (Publication Manual, sección 10.4). Para la mayoría de normas, la fecha es el año en que entró en vigor.
- Confianza: **PARCIAL**. El texto del ejemplo (autor, año, título, "(ISO Standard No. 45001:2018)") y las notas se leyeron en el extracto que devolvió el buscador, porque la página HTML se cargó vacía. Que el título vaya en cursiva lo indica la regla general de APA para obras independientes; el formato visual no se vio. La URL exacta del ejemplo (iso.org/standard/63787) no se confirmó.
- Ejemplo adaptado al curso (aplicando el patrón, no es un ejemplo oficial de APA):
  > International Organization for Standardization & International Electrotechnical Commission. (2023). *Systems and software engineering — Systems and software Quality Requirements and Evaluation (SQuaRE) — Product quality model* (ISO/IEC Standard No. 25010:2023). https://www.iso.org/standard/78176.html

---

## Resumen de lo que no se pudo verificar

1. Los nombres en español de los procesos de la NTP-ISO/IEC 12207:2016 (la NTP es de pago).
2. La confirmación oficial de INACAL de que la NTP 2016 adopta ISO/IEC 12207:2008. Es muy probable por las fechas.
3. Las siglas AN, DES, PR y WT de los roles 29110, y el contenido de las cláusulas 6 a 9 de la 29110-5-1-2:2025 (actividades, roles y productos de la nueva edición).
4. Los nombres de las 3 características de calidad en uso de ISO/IEC 25019:2023.
5. La lista oficial completa de áreas de práctica de CMMI V3.0 con siglas, que solo está en la guía de ISACA con registro. VV, PI y RDM se confirmaron en fuentes secundarias.
6. La cursiva del título en el ejemplo APA de norma ISO y la URL del ejemplo, porque la página HTML de APA no cargó.

## Glosario del curso: nombres en español

Los nombres oficiales de las normas están en inglés. Estos son los nombres en español que usa **todo** el curso (guías, caso guía,
páginas interactivas y plantillas). Son **traducciones del curso**: cuando cites la norma, da también el nombre en inglés.
PENDIENTE: contrastar con los nombres de las versiones en español publicadas (NTP-ISO/IEC 12207:2016, NTP de la 29110 y la versión en español de la ISO/IEC 25010), que son de pago.

### ISO/IEC 25010:2023 (calidad del producto)

| Característica (inglés) | En el curso | Subcaracterísticas en el curso |
|---|---|---|
| Functional suitability | Adecuación funcional | completitud funcional · corrección funcional · pertinencia funcional |
| Performance efficiency | Eficiencia de desempeño | comportamiento temporal · utilización de recursos · capacidad |
| Compatibility | Compatibilidad | coexistencia · interoperabilidad |
| Interaction capability | Capacidad de interacción | reconocibilidad de adecuación · aprendizaje · operabilidad · protección contra errores del usuario · involucramiento del usuario · inclusividad · asistencia al usuario · autodescriptividad |
| Reliability | Fiabilidad | ausencia de fallos · disponibilidad · tolerancia a fallos · recuperabilidad |
| Security | Seguridad | confidencialidad · integridad · no repudio · responsabilidad (rendición de cuentas) · autenticidad · resistencia |
| Maintainability | Mantenibilidad | modularidad · reusabilidad · analizabilidad · modificabilidad · capacidad de prueba |
| Flexibility | Flexibilidad | adaptabilidad · escalabilidad · instalabilidad · reemplazabilidad |
| Safety | Protección (seguridad física, *safety*) | restricción operativa · identificación de riesgos · a prueba de fallos · advertencia de peligro · integración segura |

### ISO/IEC 29110-5-1-2 (perfil Básico)

| Código | En el curso | Código | En el curso |
|---|---|---|---|
| PM | Gestión del Proyecto | SI | Implementación de Software |
| PM.1 | Planificación del proyecto | SI.1 | Inicio de la implementación |
| PM.2 | Ejecución del plan del proyecto | SI.2 | Análisis de requisitos del software |
| PM.3 | Evaluación y control del proyecto | SI.3 | Diseño arquitectónico y detallado |
| PM.4 | Cierre del proyecto | SI.4 | Construcción del software |
| | | SI.5 | Integración y pruebas del software |
| | | SI.6 | Entrega del producto |

**Roles:** Cliente (CUS), Gerente del proyecto (PM), Líder técnico (TL), Analista, Diseñador, Programador y Equipo de trabajo
(las siglas AN, DES, PR y WT: PENDIENTE de verificar).

**Productos de trabajo (22):** Enunciado de trabajo · Plan del proyecto · Registro de reunión · Resultados de verificación ·
Resultados de validación · Repositorio del proyecto · Respaldo del repositorio · Registro del estado de avance · Registro de correcciones ·
Solicitud de cambio · Configuración del software · Registro de aceptación · Especificación de requisitos · Diseño del software ·
Registro de trazabilidad · Componentes de software · Software · Casos y procedimientos de prueba · Reporte de pruebas ·
Guía de operación del producto · Documentación de usuario del software · Documentación de mantenimiento.

### CMMI

| v1.3 (nomenclatura del sílabo) | En el curso | Equivalente en CMMI V3.0 (PARCIAL) |
|---|---|---|
| Maturity levels 1–5 | 1 Inicial · 2 Gestionado · 3 Definido · 4 Gestionado cuantitativamente · 5 En optimización | Agrega el nivel 0 Incompleto |
| Requirements Development (RD) | Desarrollo de Requerimientos | Requirements Development and Management (RDM), junto con REQM |
| Technical Solution (TS) | Solución Técnica | Technical Solution (TS) |
| Product Integration (PI) | Integración de Producto | Product Integration (PI) |
| Verification (VER) | Verificación | Verification and Validation (VV) y Peer Reviews (PR) |
| Validation (VAL) | Validación | Verification and Validation (VV) |
| Requirements Management (REQM), categoría Gestión de Proyectos | Gestión de Requerimientos | RDM |
| SCAMPI A, B, C | SCAMPI clase A, B, C | CMMI Appraisal Method: Benchmark, Sustainment, Evaluation, Action Plan Reappraisal |
| FI · LI · PI · NI · NY | Totalmente · Mayormente · Parcialmente · No implementada · Aún no | — |

> [!WARNING]
> En CMMI-DEV v1.3, **REQM pertenece a la categoría Gestión de Proyectos (nivel 2)**, no a Ingeniería. La categoría Ingeniería tiene
> exactamente cinco áreas, todas de nivel 3: RD, TS, PI, VER y VAL. Cuidado también con la sigla **PI**: es Integración de Producto
> (área de proceso) y también *Partially Implemented* (escala de SCAMPI).


---

## Referencias (APA 7)

- American Psychological Association. (2020). *Publication manual of the American Psychological Association* (7th ed.). https://doi.org/10.1037/0000165-000
- American Psychological Association. (2025). *Student paper setup guide* (7th ed.). https://apastyle.apa.org/instructional-aids/student-paper-setup-guide.pdf
- Chidamber, S. R., & Kemerer, C. F. (1994). A metrics suite for object oriented design. *IEEE Transactions on Software Engineering, 20*(6), 476–493. https://doi.org/10.1109/32.295895
- CMMI Product Team. (2010). *CMMI for Development, Version 1.3* (CMU/SEI-2010-TR-033). Software Engineering Institute, Carnegie Mellon University. https://doi.org/10.1184/R1/6572342
- Instituto Nacional de Calidad. (2016). *Ingeniería de software y sistemas. Procesos del ciclo de vida del software* (NTP-ISO/IEC 12207:2016, 3.ª ed.). INACAL.
- International Organization for Standardization & International Electrotechnical Commission. (2008). *Systems and software engineering — Software life cycle processes* (ISO/IEC Standard No. 12207:2008).
- International Organization for Standardization & International Electrotechnical Commission. (2023). *Systems and software engineering — Systems and software Quality Requirements and Evaluation (SQuaRE) — Product quality model* (ISO/IEC Standard No. 25010:2023). https://www.iso.org/standard/78176.html
- International Organization for Standardization & International Electrotechnical Commission. (2024). *Systems and software engineering — Lifecycle profiles for very small entities (VSEs) — Part 1-1: Overview* (ISO/IEC Standard No. 29110-1-1:2024). https://www.iso.org/standard/85337.html
- International Organization for Standardization & International Electrotechnical Commission. (2025). *Systems and software engineering — Life cycle profiles for very small entities (VSEs) — Part 5-1-2: Software engineering guidelines for the generic Basic profile* (ISO/IEC Standard No. 29110-5-1-2:2025). https://www.iso.org/standard/82669.html
- Laporte, C. Y., O'Connor, R. V., & García Paucar, L. H. (2015). Software engineering standards and guides for very small entities: Implementation in two start-ups. En *Proceedings of the 10th International Conference on Evaluation of Novel Approaches to Software Engineering* (pp. 5–15). SCITEPRESS. https://doi.org/10.5220/0005368500050015
- Laporte, C. Y., O'Connor, R. V., & Fanmuy, G. (2013). International systems and software engineering standards for very small entities. *CrossTalk, 26*(3), 28–33. http://doras.dcu.ie/18178/1/CrossTalk-May-June2013.pdf
- McCabe, T. J. (1976). A complexity measure. *IEEE Transactions on Software Engineering, SE-2*(4), 308–320. https://doi.org/10.1109/TSE.1976.233837
- SCAMPI Upgrade Team. (2011). *Standard CMMI Appraisal Method for Process Improvement (SCAMPI) A, Version 1.3: Method definition document* (CMU/SEI-2011-HB-001). Software Engineering Institute, Carnegie Mellon University. https://doi.org/10.1184/R1/6584330
- Watson, A. H., & McCabe, T. J. (1996). *Structured testing: A testing methodology using the cyclomatic complexity metric* (NIST Special Publication 500-235). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.SP.500-235

PENDIENTE: verificar el número de volumen de CrossTalk (mayo/junio de 2013) y el DOI de Watson y McCabe (1996) en la fuente.
