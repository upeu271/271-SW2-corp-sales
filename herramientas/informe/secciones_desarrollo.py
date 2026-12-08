"""Variante «Informe de desarrollo de software» (ruta de desarrollo): reutiliza la estructura del informe de
Ingeniería de Software I (repositorio upeu271/271-SW1-corp-sales) y le agrega las secciones de calidad de SW2.

Estructura original de SW1: secciones con instrucciones, semana y buenas prácticas.

Cada sección se usa en dos documentos:
- la plantilla vacía (instrucciones + marcadores para el equipo), y
- el informe del caso guía (contenido real de `proyecto/`).
Solo se citan fuentes verificables (ver docs/curso/fuentes.md).
"""

# Referencias APA 7 usadas en las recomendaciones (orden alfabético lo aplica el motor)
from secciones import REFERENCIAS as _REF_SW2  # noqa: E402

REFERENCIAS = {**_REF_SW2,
    "apa": "American Psychological Association. (2020). *Publication manual of the American Psychological Association* (7.ª ed.). https://doi.org/10.1037/0000165-000",
    "anderson": "Anderson, D. J. (2010). *Kanban: Successful evolutionary change for your technology business*. Blue Hole Press.",
    "beck": "Beck, K., y Andres, C. (2004). *Extreme programming explained: Embrace change* (2.ª ed.). Addison-Wesley.",
    "brown": "Brown, S. (s. f.). *The C4 model for visualising software architecture*. https://c4model.com/",
    "chacon": "Chacon, S., y Straub, B. (2014). *Pro Git* (2.ª ed.). Apress. https://git-scm.com/book/es/v2",
    "cohn": "Cohn, M. (2004). *User stories applied: For agile software development*. Addison-Wesley.",
    "commits": "Conventional Commits. (s. f.). *Conventional Commits 1.0.0*. https://www.conventionalcommits.org/en/v1.0.0/",
    "iso29148": "International Organization for Standardization. (2018). *Systems and software engineering — Life cycle processes — Requirements engineering* (ISO/IEC/IEEE 29148:2018). https://www.iso.org/standard/72089.html",
    "iso29119": "International Organization for Standardization. (2022a). *Software and systems engineering — Software testing — Part 1: General concepts* (ISO/IEC/IEEE 29119-1:2022). https://www.iso.org/standard/81291.html",
    "iso42010": "International Organization for Standardization. (2022b). *Software, systems and enterprise — Architecture description* (ISO/IEC/IEEE 42010:2022). https://www.iso.org/standard/74393.html",
    "kroll": "Kroll, P., y MacIsaac, B. (2006). *Agility and discipline made easy: Practices from OpenUP and RUP*. Addison-Wesley.",
    "nielsen": "Nielsen, J. (1994). *10 usability heuristics for user interface design*. Nielsen Norman Group. https://www.nngroup.com/articles/ten-usability-heuristics/",
    "openup": "Eclipse Foundation. (2012). *OpenUP* (versión 1.5.1.5) [Proceso publicado con Eclipse Process Framework]. https://archive.eclipse.org/epf/downloads/OpenUP/published/openup_published_1.5.1.5_20121212/openup/process.openup.base/deliveryprocesses/openup_lifecycle_EE511F3A.html",
    "pmbok": "Project Management Institute. (2025). *A guide to the project management body of knowledge (PMBOK guide)* (8.ª ed.). https://www.pmi.org/standards/pmbok",
    "scrum": "Schwaber, K., y Sutherland, J. (2020). *La guía de Scrum: La guía definitiva de Scrum: Las reglas del juego*. https://scrumguides.org/docs/scrumguide/v2020/2020-Scrum-Guide-Spanish-Latin-South-American.pdf",
    "swebok": "Washizaki, H. (Ed.). (2024). *Guide to the software engineering body of knowledge (SWEBOK Guide)* (versión 4.0). IEEE Computer Society. https://www.computer.org/education/bodies-of-knowledge/software-engineering",
    "wake": "Wake, B. (2003, 17 de agosto). *INVEST in good stories, and SMART tasks*. XP123. https://xp123.com/invest-in-good-stories-and-smart-tasks/",
}

# Cada sección: (nivel 1) título, semanas, instrucciones, subtítulos de nivel 2 con instrucción,
# buenas prácticas (texto con cita) y elementos (tablas o figuras) que se esperan.
SECCIONES = [
    {
        "id": "introduccion", "titulo": "Introducción", "semanas": "S2–S4",
        "instrucciones": "Presenta la organización, el problema, los objetivos, el alcance y la justificación. "
                         "Escribe en prosa (no en viñetas) y en tiempo pasado para lo realizado. Extensión: 2 a 3 páginas.",
        "sub": [
            ("Contexto de la Organización", "Describe la organización, su proceso actual y los interesados. Fuente: entrevista y observación (S2)."),
            ("Problema", "Usa el enunciado del problema de `proyecto/02-requerimientos/problema.md`: qué ocurre, a quién afecta, cuál es el impacto y cómo sería una solución exitosa."),
            ("Objetivos", "Copia el objetivo general y los objetivos específicos del Project Charter (S4–S6). Cada objetivo específico debe ser medible."),
            ("Alcance", "Resume qué incluye y qué excluye el proyecto (sección de alcance del Charter). Las exclusiones son tan importantes como lo incluido."),
            ("Justificación", "Explica por qué el proyecto vale la pena para la organización (beneficio medible) y para el equipo."),
        ],
        "practicas": [("Redacta objetivos específicos, medibles y con plazo, y traza cada uno a los requerimientos que lo cumplen.", "pmbok")],
        "elementos": [("tabla", "Objetivos Específicos y Requerimientos que los Cumplen")],
    },
    {
        "id": "marco", "titulo": "Marco de Trabajo", "semanas": "S1, S6, S7, S12",
        "instrucciones": "Explica qué áreas de conocimiento de SWEBOK aplicó el equipo, cómo usó Scrum y cómo lo adaptó a OpenUP, y por qué los eligió. "
                         "Cita las fuentes oficiales; no copies párrafos: explica con tus palabras.",
        "sub": [
            ("Áreas de SWEBOK Aplicadas", "Resume el mapa de áreas (S1): cuáles aplicaron con alta, media o baja intensidad y con qué artefacto."),
            ("Scrum", "Describe responsabilidades, eventos y artefactos tal como los usó el equipo (S6–S7)."),
            ("OpenUP", "Describe fases, hitos y cómo se ubicaron los Sprints en las iteraciones (S12)."),
            ("Justificación de la Elección", "Usa la comparación Scrum, Kanban y XP (S7) y la comparación OpenUP–Scrum (S12)."),
        ],
        "practicas": [("Usa los nombres oficiales de las áreas de conocimiento de la versión 4.0.", "swebok"),
                      ("Respeta los nombres de responsabilidades, eventos y artefactos de la Guía de Scrum.", "scrum"),
                      ("Nombra las fases e hitos de OpenUP como en su publicación oficial.", "openup")],
        "elementos": [("tabla", "Áreas de Conocimiento de SWEBOK Aplicadas al Proyecto"),
                      ("tabla", "Comparación de Scrum, Kanban y XP con Criterios Ponderados")],
    },
    {
        "id": "organizacion", "titulo": "Organización del Proyecto", "semanas": "S1, S5, S6, S12",
        "instrucciones": "Presenta al equipo, sus roles, acuerdos de trabajo, la matriz de responsabilidades y el plan de comunicación. "
                         "Usa solo nombres de pila o los que el equipo autorice; no publiques datos personales (DNI, teléfonos).",
        "sub": [
            ("Conformación del Equipo y Roles", "Acta de constitución (S1) y roles Scrum (S6) y OpenUP (S12)."),
            ("Acuerdos de Trabajo", "Copia los acuerdos del acta y cómo cambiaron tras las retrospectivas."),
            ("Matriz de Responsabilidades", "Tabla entregable × persona con R (responsable), A (aprueba), C (consultado), I (informado)."),
            ("Plan de Comunicación", "Qué se comunica, a quién, con qué frecuencia y por qué medio (Charter v1.1)."),
        ],
        "practicas": [("En Scrum, el Product Owner y el Scrum Master son responsabilidades, no cargos; evita que una misma persona tenga ambas.", "scrum")],
        "elementos": [("tabla", "Roles del Equipo en Scrum y en OpenUP"), ("tabla", "Matriz de Responsabilidades")],
    },
    {
        "id": "gestion", "titulo": "Gestión del Proyecto", "semanas": "S4–S6",
        "instrucciones": "Resume el Project Charter y presenta la EDT, el cronograma con hitos, la estimación, los costos y el registro de riesgos. "
                         "El Charter completo va en un apéndice; aquí solo lo esencial.",
        "sub": [
            ("Project Charter", "Propósito, objetivos, alcance, hitos y criterios de éxito; indica la versión aprobada y quién la firmó."),
            ("Estructura de Desglose del Trabajo", "Entregables y paquetes de trabajo (sustantivos, no actividades). Figura de la EDT."),
            ("Cronograma e Hitos", "Hitos con fecha prevista y real."),
            ("Estimación y Costos", "Horas por entregable, costo por hora y contingencia."),
            ("Registro de Riesgos", "Riesgos con probabilidad, impacto, nivel y respuesta; cómo cambiaron durante el proyecto."),
        ],
        "practicas": [("La EDT descompone entregables, no actividades; el 100 % del trabajo debe estar en ella.", "pmbok")],
        "elementos": [("figura", "Estructura de Desglose del Trabajo del Proyecto"),
                      ("tabla", "Hitos del Proyecto: Fecha Prevista y Real"),
                      ("tabla", "Registro de Riesgos al Cierre del Proyecto")],
    },
    {
        "id": "requerimientos", "titulo": "Requerimientos", "semanas": "S2, S3, S8, S9, S13",
        "instrucciones": "Describe cómo obtuviste los requerimientos, la especificación, los requerimientos funcionales y no funcionales, "
                         "las historias de usuario con criterios de aceptación, la matriz de trazabilidad y el control de cambios.",
        "sub": [
            ("Técnicas de Obtención", "Entrevistas, observación y revisión de documentos: con quién, cuándo y qué se obtuvo."),
            ("Requerimientos Funcionales y No Funcionales", "Tabla resumida; la matriz completa va en un apéndice. Cada requerimiento debe ser verificable."),
            ("Historias de Usuario", "Formato Como/Quiero/Para, criterios Dado/Cuando/Entonces y verificación INVEST."),
            ("Matriz de Trazabilidad", "Necesidad → requerimiento → historia → caso de prueba."),
            ("Control de Cambios", "Solicitudes de cambio, decisión del comité y líneas base."),
        ],
        "practicas": [("Un buen requerimiento es necesario, no ambiguo, verificable y trazable.", "iso29148"),
                      ("Las historias de usuario son recordatorios de una conversación; sus criterios de aceptación las vuelven verificables.", "cohn"),
                      ("Verifica cada historia con INVEST: independiente, negociable, valiosa, estimable, pequeña y comprobable.", "wake")],
        "elementos": [("tabla", "Requerimientos Funcionales y No Funcionales"),
                      ("tabla", "Solicitudes de Cambio y Decisión del Comité")],
    },
    {
        "id": "diseno", "titulo": "Análisis y Diseño", "semanas": "S2, S14",
        "instrucciones": "Incluye todos los diagramas como figuras APA, generados desde código (Mermaid o PlantUML) guardado en `proyecto/diagramas/`. "
                         "Cada figura se menciona en el texto antes de aparecer y lleva una nota que explique cómo leerla.",
        "sub": [
            ("Casos de Uso y Actividades", "Diagrama de casos de uso y un diagrama de actividades del proceso de venta."),
            ("Modelo de Dominio y Diagrama de Clases", "Conceptos del negocio y su refinamiento en clases."),
            ("Diagramas de Secuencia y de Estados", "Al menos la secuencia de registrar una venta y los estados de una venta."),
            ("Componentes y Despliegue", "Cómo se organiza el software y dónde se ejecuta."),
            ("Arquitectura: Vistas y Decisiones", "Vistas usadas y decisiones de arquitectura con su justificación."),
            ("Modelo Entidad-Relación y Diccionario de Datos", "Diagrama ER y tabla con cada atributo: tipo, restricción y descripción."),
        ],
        "practicas": [("Describe la arquitectura con vistas dirigidas a interesados concretos y registra las decisiones con su justificación.", "iso42010"),
                      ("Empieza por el contexto y los contenedores antes de bajar a componentes y código.", "brown")],
        "elementos": [("figura", "Diagrama de Casos de Uso del Sistema de Ventas"),
                      ("figura", "Diagrama de Clases"),
                      ("figura", "Diagrama de Secuencia: Registrar una Venta"),
                      ("figura", "Modelo Entidad-Relación"),
                      ("tabla", "Diccionario de Datos")],
    },
    {
        "id": "prototipos", "titulo": "Prototipos", "semanas": "S8–S10",
        "instrucciones": "Presenta el mapa de navegación, los wireframes y el prototipo de alta fidelidad, y cómo se validaron con usuarios reales "
                         "(quién, cuándo, qué tarea, resultado).",
        "sub": [
            ("Mapa de Navegación", "Pantallas y cómo se pasa de una a otra."),
            ("Wireframes y Prototipo de Alta Fidelidad", "Capturas de las pantallas principales."),
            ("Validación con Usuarios", "Prueba de usabilidad: tarea, tiempo, errores y cambios que generó."),
        ],
        "practicas": [("Revisa los prototipos con heurísticas de usabilidad antes de probarlos con usuarios.", "nielsen")],
        "elementos": [("figura", "Mapa de Navegación del Sistema"),
                      ("figura", "Prototipo de la Pantalla de Venta")],
    },
    {
        "id": "construccion", "titulo": "Construcción", "semanas": "S3, S9–S11",
        "instrucciones": "Describe los estándares de código, la estrategia de ramas, la convención de commits, el flujo de pull requests con revisión de código "
                         "y la integración continua. Las capturas son evidencia: rotúlalas como figuras.",
        "sub": [
            ("Estándares de Código", "Convenciones de nombres, formato y revisión."),
            ("Estrategia de Ramas y Convención de Commits", "Ramas principales, ramas de trabajo y formato de mensajes."),
            ("Pull Requests y Revisión de Código", "Flujo de un cambio desde la rama hasta su integración, con capturas."),
            ("Integración Continua", "Qué se verifica automáticamente en cada cambio."),
        ],
        "practicas": [("Usa ramas de corta duración e integra con frecuencia.", "chacon"),
                      ("Escribe mensajes de commit con un tipo y una descripción clara del cambio.", "commits"),
                      ("Integra continuamente y mantén el código siempre en estado de funcionar.", "beck")],
        "elementos": [("figura", "Pull Request con Revisión de Código Aprobada"),
                      ("figura", "Ejecución de la Integración Continua")],
    },
    {
        "id": "agil", "titulo": "Gestión Ágil", "semanas": "S8–S11",
        "instrucciones": "Presenta el Product Backlog, los Sprint Backlogs, el tablero, las evidencias de Daily, Review y Retrospectiva, el burndown y la velocidad. "
                         "Incluye la distribución de horas por persona.",
        "sub": [
            ("Product Backlog y Sprint Backlog", "Orden, estimación y Objetivo de cada Sprint."),
            ("Tablero y Eventos", "Captura del tablero y resumen de Daily, Review y Retrospectiva."),
            ("Métricas", "Burndown de cada Sprint y velocidad."),
            ("Mejora Continua", "Acciones de las retrospectivas y su resultado."),
        ],
        "practicas": [("Cada Sprint tiene un Objetivo; el Increment cumple la Definición de Terminado.", "scrum"),
                      ("Limita el trabajo en curso para mejorar el flujo.", "anderson")],
        "elementos": [("tabla", "Product Backlog Ordenado y Estimado"),
                      ("figura", "Tablero del Sprint 1"),
                      ("figura", "Burndown del Sprint 1"),
                      ("tabla", "Velocidad por Sprint")],
    },
    {
        "id": "openup", "titulo": "Adaptación a OpenUP", "semanas": "S12–S15",
        "instrucciones": "Explica las fases, iteraciones e hitos del proyecto y los entregables por disciplina. "
                         "Muestra el plan del proyecto, un plan de iteración y una evaluación de iteración.",
        "sub": [
            ("Fases, Iteraciones e Hitos", "Tabla con fechas y evidencia de cada hito."),
            ("Entregables por Disciplina", "Qué producto de trabajo de OpenUP corresponde a cada artefacto del proyecto."),
            ("Seguimiento", "Plan de iteración, lista de elementos de trabajo y evaluación."),
        ],
        "practicas": [("Ataca primero los riesgos y estabiliza la arquitectura antes de la construcción.", "kroll")],
        "elementos": [("figura", "Ciclo de Vida del Proyecto con Fases e Hitos de OpenUP"),
                      ("tabla", "Entregables del Proyecto por Disciplina de OpenUP")],
    },
    {
        "id": "pruebas", "titulo": "Pruebas", "semanas": "S3, S15",
        "instrucciones": "Presenta el plan de pruebas, los casos de prueba, los resultados de la ejecución, el registro de defectos y los criterios de aceptación.",
        "sub": [
            ("Plan de Pruebas", "Alcance, niveles, ambiente, criterios de entrada y salida."),
            ("Casos de Prueba y Resultados", "Casos trazados a requerimientos y su resultado."),
            ("Registro de Defectos", "Defectos encontrados, severidad y estado."),
            ("Criterios de Aceptación", "Cómo se comprobó que el producto cumple lo acordado."),
        ],
        "practicas": [("Distingue niveles de prueba y documenta casos con datos de entrada, pasos y resultado esperado.", "iso29119")],
        "elementos": [("tabla", "Resultados de la Ejecución de los Casos de Prueba"),
                      ("tabla", "Registro de Defectos")],
    },
    {
        "id": "despliegue", "titulo": "Despliegue y Entrega", "semanas": "S15–S16",
        "instrucciones": "Describe los ambientes, la guía de instalación resumida y el acta de aceptación firmada.",
        "sub": [
            ("Ambientes", "Desarrollo, pruebas y producción."),
            ("Instalación", "Pasos resumidos; el manual técnico va en un apéndice."),
            ("Acta de Aceptación", "Quién aceptó, cuándo y con qué observaciones."),
        ],
        "practicas": [("La fase de Transición termina con el hito de liberación del producto.", "openup")],
        "elementos": [("tabla", "Ambientes del Sistema")],
    },
    {
        "id": "calidad_procesos", "titulo": "Aseguramiento de la Calidad del Proceso", "semanas": "SW2: S1–S4",
        "instrucciones": "Muestra cómo aseguró el equipo la calidad de su propio proceso: mapa de procesos 12207 del proyecto, métricas de "
                         "proceso con ficha, revisiones e inspecciones, y la autoevaluación con la ISO/IEC 29110 (PM y SI).",
        "sub": [
            ("Mapa de Procesos del Ciclo de Vida", "Procesos de la NTP-ISO/IEC 12207 que ejecutó el equipo y con qué evidencia (SW2, S1)."),
            ("Métricas de Proceso", "Fichas con fórmula, fuente y umbral (defectos, lead time, cycle time) y sus resultados (SW2, S2)."),
            ("Revisiones e Inspecciones", "Actas y defectos encontrados antes de entregar (SW2, S2)."),
            ("Autoevaluación con la ISO/IEC 29110", "Checklists PM y SI aplicados al propio proyecto (SW2, S3–S4 y S12–S13)."),
        ],
        "practicas": [("Define cada métrica con fórmula y umbral antes de medir.", "ntp12207"),
                      ("Usa las actividades PM y SI del perfil Básico como lista de verificación.", "iso29110_5")],
        "elementos": [("tabla", "Métricas de Proceso del Proyecto")],
    },
    {
        "id": "calidad_producto", "titulo": "Calidad del Producto", "semanas": "SW2: S6–S9, S14",
        "instrucciones": "Evalúa tu propio producto con la ISO/IEC 25010:2023: modelo priorizado, métricas de código, code smells, "
                         "refactorización con pruebas en verde antes y después, deuda técnica y valoración.",
        "sub": [
            ("Modelo de Calidad", "Características priorizadas por pares con el cliente y sus métricas (SW2, S6)."),
            ("Métricas y Refactorización", "Medición antes y después, code smells y deuda técnica (SW2, S7–S8)."),
            ("Valoración", "Puntaje por característica con criterios explícitos (SW2, S9)."),
        ],
        "practicas": [("Usa las 9 características de la edición 2023.", "iso25010")],
        "elementos": [("figura", "Valoración por Característica de Calidad"), ("figura", "Métricas de Código Antes y Después")],
    },
    {
        "id": "madurez", "titulo": "Autoevaluación de Madurez", "semanas": "SW2: S11–S13",
        "instrucciones": "Caracteriza con la escala de SCAMPI (FI, LI, PI, NI, NY) las prácticas específicas de nivel 2 de CMMI que aplicó el "
                         "equipo y declara las brechas. Es una autoevaluación: no asigna un nivel oficial.",
        "sub": [],
        "practicas": [("Distingue artefactos de afirmaciones al caracterizar.", "scampi")],
        "elementos": [("tabla", "Prácticas de Nivel 2 Caracterizadas por Área")],
    },
    {
        "id": "conclusiones", "titulo": "Conclusiones, Recomendaciones y Lecciones Aprendidas", "semanas": "S16",
        "instrucciones": "Una conclusión por objetivo específico, con evidencia medible. Las recomendaciones deben ser accionables. "
                         "Las lecciones aprendidas salen de las retrospectivas y evaluaciones de iteración.",
        "sub": [
            ("Conclusiones", "Responde: ¿se cumplió cada objetivo? ¿Con qué evidencia?"),
            ("Recomendaciones", "Para la organización y para futuros equipos."),
            ("Lecciones Aprendidas", "Qué haría distinto el equipo y por qué."),
        ],
        "practicas": [],
        "elementos": [("tabla", "Cumplimiento de los Objetivos Específicos")],
    },
]

APENDICES = [
    ("Manual de Usuario", "Instrucciones para cada rol (vendedor, supervisora, gerente) con capturas. Usa la plantilla `docs/plantillas/manual-usuario.md`."),
    ("Manual Técnico", "Requisitos, instalación, configuración, respaldo y estructura del código."),
    ("Actas", "Acta de constitución del equipo, actas de reunión, actas de Sprint Review y Retrospectiva, acta de aceptación."),
    ("Glosario", "Términos del negocio y técnicos con su definición."),
    ("Evidencias", "Matriz de requerimientos completa, Project Charter completo y capturas adicionales."),
]

PALABRAS_CLAVE_EJ = "ingeniería de software, Scrum, OpenUP, requerimientos, sistema de ventas"
