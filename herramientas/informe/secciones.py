"""Estructura del Informe de auditoría de calidad y madurez: 14 secciones con instrucciones, semana y buenas prácticas.

Cada sección se usa en dos documentos:
- la plantilla vacía (instrucciones + marcadores para el equipo), y
- el informe del caso guía (contenido real de `proyecto/` en la rama semana-16, ver caso.py).
Solo se citan fuentes verificadas (ver docs/curso/fuentes.md). Las normas se explican con palabras propias: no se copia su texto.
"""

# Referencias APA 7 (adaptación al español: «y» entre autores, «ed.»). El motor las ordena alfabéticamente.
REFERENCIAS = {
    "apa": "American Psychological Association. (2020). *Publication manual of the American Psychological Association* (7.ª ed.). https://doi.org/10.1037/0000165-000",
    "apa_guia": "American Psychological Association. (2025). *Student paper setup guide* (7.ª ed.). https://apastyle.apa.org/instructional-aids/student-paper-setup-guide.pdf",
    "ck": "Chidamber, S. R., y Kemerer, C. F. (1994). A metrics suite for object oriented design. *IEEE Transactions on Software Engineering, 20*(6), 476–493. https://doi.org/10.1109/32.295895",
    "cmmi": "CMMI Product Team. (2010). *CMMI for Development, Version 1.3* (CMU/SEI-2010-TR-033). Software Engineering Institute, Carnegie Mellon University. https://doi.org/10.1184/R1/6572342",
    "ntp12207": "Instituto Nacional de Calidad. (2016). *Ingeniería de software y sistemas. Procesos del ciclo de vida del software* (NTP-ISO/IEC 12207:2016, 3.ª ed.). INACAL.",
    "iso12207": "International Organization for Standardization e International Electrotechnical Commission. (2008). *Systems and software engineering — Software life cycle processes* (ISO/IEC 12207:2008).",
    "iso25010": "International Organization for Standardization e International Electrotechnical Commission. (2023). *Systems and software engineering — Systems and software Quality Requirements and Evaluation (SQuaRE) — Product quality model* (ISO/IEC 25010:2023). https://www.iso.org/standard/78176.html",
    "iso29110_1": "International Organization for Standardization e International Electrotechnical Commission. (2024). *Systems and software engineering — Lifecycle profiles for very small entities (VSEs) — Part 1-1: Overview* (ISO/IEC 29110-1-1:2024). https://www.iso.org/standard/85337.html",
    "iso29110_5": "International Organization for Standardization e International Electrotechnical Commission. (2025). *Systems and software engineering — Life cycle profiles for very small entities (VSEs) — Part 5-1-2: Software engineering guidelines for the generic Basic profile* (ISO/IEC 29110-5-1-2:2025). https://www.iso.org/standard/82669.html",
    "mccabe": "McCabe, T. J. (1976). A complexity measure. *IEEE Transactions on Software Engineering, SE-2*(4), 308–320. https://doi.org/10.1109/TSE.1976.233837",
    "scampi": "SCAMPI Upgrade Team. (2011). *Standard CMMI Appraisal Method for Process Improvement (SCAMPI) A, Version 1.3: Method definition document* (CMU/SEI-2011-HB-001). Software Engineering Institute, Carnegie Mellon University. https://doi.org/10.1184/R1/6584330",
}

SECCIONES = [
    {
        "id": "introduccion", "titulo": "Introducción", "semanas": "S1–S3",
        "instrucciones": "Presenta la organización y el sistema auditados, el problema que motiva la auditoría, los objetivos, el alcance "
                         "y las limitaciones. Escribe en prosa y en pasado para lo realizado. Extensión: 1.5 a 2 páginas.",
        "sub": [
            ("Organización y Sistema Auditados", "Quién es el cliente de la auditoría, qué sistema se audita, quién lo construyó y con qué evidencia (código, artefactos de gestión, historial)."),
            ("Problema", "Usa `proyecto/00-equipo/problema-auditoria.md`: qué decisión debe tomar el cliente y por qué necesita una auditoría."),
            ("Objetivos", "Objetivo general y específicos del Project Charter (S4–S5). Cada objetivo específico debe ser verificable con una fila de la matriz de calidad."),
            ("Alcance y Limitaciones", "Incluye y no incluye del enunciado de trabajo (S3). Las limitaciones (por ejemplo, métricas del frontend o el historial en lote) se declaran aquí, no se esconden."),
        ],
        "practicas": [("Declara el alcance y las exclusiones como lo pide el enunciado de trabajo del perfil Básico.", "iso29110_5")],
        "elementos": [("tabla", "Alcance de la Auditoría: Qué Incluye y Qué No")],
    },
    {
        "id": "marco", "titulo": "Marco Normativo", "semanas": "S1–S4, S6, S11",
        "instrucciones": "Presenta cada norma o modelo con su versión exacta y explica por qué aplica a esta auditoría. "
                         "Explica con tus palabras: no copies texto de las normas (tienen derechos de autor).",
        "sub": [
            ("Procesos del Ciclo de Vida: NTP-ISO/IEC 12207", "Grupos de procesos y por qué sirven para mapear el ciclo de vida del sistema auditado (S1)."),
            ("Perfil Básico de la ISO/IEC 29110", "Procesos de Gestión del Proyecto (PM) e Implementación de Software (SI): actividades y productos de trabajo (S3–S4)."),
            ("Calidad del Producto: ISO/IEC 25010:2023", "Las 9 características; qué cambió respecto a 2011 y por qué importa declararlo (S6)."),
            ("Madurez: CMMI-DEV v1.3 y SCAMPI", "Representación por etapas, áreas de proceso evaluadas, clases de appraisal y por qué la auditoría es clase C (S11–S12). Incluye la tabla de equivalencias con la versión vigente si la usas."),
        ],
        "practicas": [("Cita la norma peruana y su equivalente internacional con año y número.", "ntp12207"),
                      ("Usa las 9 características de la edición 2023, no las 8 de 2011.", "iso25010"),
                      ("Nombra las áreas de proceso con la nomenclatura de la versión que declares.", "cmmi")],
        "elementos": [("tabla", "Normas y Modelos Aplicados, Versión y Uso en la Auditoría")],
    },
    {
        "id": "organizacion", "titulo": "Organización de la Auditoría", "semanas": "S1, S3–S5",
        "instrucciones": "Muestra que la auditoría fue un proyecto gestionado: equipo y roles, plan y cronograma, Project Charter y matriz de calidad.",
        "sub": [
            ("Equipo Auditor y Roles", "Acta del equipo (S1) y roles de la 29110 asignados (plan §2). Indica la regla de independencia: nadie audita lo que produjo."),
            ("Plan y Cronograma", "Tareas, hitos y entregables E-01 a E-05 (S3); criterio de control y desviación final."),
            ("Project Charter y Matriz de Calidad", "Objetivos, riesgos y la matriz MC-01 a MC-15 con metas (S4–S5)."),
        ],
        "practicas": [("Planifica con tareas, recursos, riesgos y un criterio de control explícito.", "iso29110_5")],
        "elementos": [("tabla", "Matriz de Calidad: Atributos, Metas e Instrumentos")],
    },
    {
        "id": "metodologia", "titulo": "Metodología", "semanas": "S2, S6–S8, S12",
        "instrucciones": "Explica cómo se obtuvo cada conclusión para que otro equipo pueda repetir la auditoría: criterios, fuentes de evidencia, "
                         "instrumentos, escalas de valoración y herramientas con su versión.",
        "sub": [
            ("Criterios y Fuentes de Evidencia", "Qué norma o meta se usó como criterio y de dónde salió cada evidencia (código, artefactos, historial, entrevistas)."),
            ("Instrumentos", "Checklists, actas de revisión e inspección, guías de entrevista."),
            ("Escalas de Valoración", "Escala 0–10 y regla de veto (S8); caracterización FI, LI, PI, NI, NY y regla de agregación (S12); escala de riesgo."),
            ("Herramientas de Medición", "Comandos reproducibles (`medir.sh`, `historial.py`, `valorar.py`, `caracterizar.py`, `concurrencia.sh`, `frontend.sh`) y versiones fijas."),
        ],
        "practicas": [("Define cada métrica con fórmula, fuente y umbral antes de medir.", "ntp12207"),
                      ("Distingue artefactos de afirmaciones y caracteriza con la escala del método.", "scampi")],
        "elementos": [("tabla", "Herramientas de Medición y Qué Mide Cada Una")],
    },
    {
        "id": "procesos", "titulo": "Evaluación de Procesos", "semanas": "S1–S4",
        "instrucciones": "Presenta el mapa de procesos 12207, las métricas de proceso (con su validez) y los instrumentos de aseguramiento aplicados.",
        "sub": [
            ("Mapa de Procesos del Ciclo de Vida", "Procesos con evidencia completa, parcial o ausente y el porcentaje frente a la meta MC-01 (S1)."),
            ("Métricas de Proceso", "Fichas MP-01 a MP-04 y resultados; declara qué métricas no son válidas y por qué (S2)."),
            ("Aseguramiento: Revisión e Inspección", "Resultados de RV-01 e IN-01 y defectos encontrados (S2)."),
        ],
        "practicas": [("Valida que los datos sirvan para la necesidad de información antes de concluir.", "ntp12207")],
        "elementos": [("tabla", "Métricas de Proceso del Sistema Auditado")],
    },
    {
        "id": "producto", "titulo": "Evaluación del Producto", "semanas": "S6–S9",
        "instrucciones": "Recorre la evaluación del producto de principio a fin: modelo priorizado, medición, code smells, refactorización con medición "
                         "antes y después, deuda técnica y valoración. Cada cifra con su fuente.",
        "sub": [
            ("Modelo de Calidad y Atributos Priorizados", "Comparación por pares, pesos y corte (S6)."),
            ("Métricas de Código y Code Smells", "Niveles, resultados de la medición «antes» e inventario priorizado (S7)."),
            ("Refactorización y Deuda Técnica", "Refactorizaciones con pruebas en verde, comparación antes y después y registro de deuda (S8)."),
            ("Valoración", "Puntaje por característica y global, con la regla de veto (S9)."),
        ],
        "practicas": [("Usa las métricas de acoplamiento y cohesión con su definición original.", "ck"),
                      ("Interpreta la complejidad ciclomática como número de caminos independientes.", "mccabe")],
        "elementos": [("figura", "Valoración por Característica de Calidad"),
                      ("figura", "Métricas de Código Antes y Después de la Refactorización")],
    },
    {
        "id": "madurez", "titulo": "Evaluación de Madurez", "semanas": "S11–S13",
        "instrucciones": "Presenta la estimación de madurez por área de proceso con su sustento. Clase C no asigna un nivel oficial: dilo y explica qué áreas impedirían el nivel 2.",
        "sub": [
            ("Mapeo Preliminar", "Estimación inicial por área (S11)."),
            ("Resultado por Área de Proceso", "Resumen FI, LI, PI, NI por área y estado con la regla de agregación (S12–S13)."),
        ],
        "practicas": [("Resume cada área con la regla de agregación del método; no promedies áreas distintas.", "scampi")],
        "elementos": [("figura", "Prácticas Específicas Caracterizadas FI o LI por Área de Proceso")],
    },
    {
        "id": "resultados", "titulo": "Resultados de la Auditoría", "semanas": "S12–S14",
        "instrucciones": "Presenta el porcentaje de cumplimiento de cada checklist (gestión, ingeniería, producto) y el estado final de la matriz de calidad. Los detalles van en los apéndices.",
        "sub": [
            ("Cumplimiento por Checklist", "Gestión (29110 PM y CMMI nivel 2), ingeniería (29110 SI y CMMI) y producto (25010)."),
            ("Estado de la Matriz de Calidad", "Meta, resultado y cumplimiento de MC-01 a MC-15."),
        ],
        "practicas": [("Reporta el porcentaje y también lo que lo rompe: un promedio puede esconder un área sin evidencia.", "scampi")],
        "elementos": [("figura", "Cumplimiento por Checklist frente a su Meta"), ("tabla", "Estado Final de la Matriz de Calidad")],
    },
    {
        "id": "hallazgos", "titulo": "Hallazgos", "semanas": "S14–S15",
        "instrucciones": "Presenta fortalezas, no conformidades (hallazgos) y oportunidades de mejora (observaciones). Cada hallazgo con condición, criterio, "
                         "evidencia, impacto, causa y riesgo (probabilidad × impacto). Escribe sobre prácticas y artefactos, nunca sobre personas.",
        "sub": [
            ("Fortalezas", "Lo que el equipo auditado hace bien, con evidencia: también es un resultado."),
            ("No Conformidades", "Hallazgos ordenados por riesgo."),
            ("Oportunidades de Mejora", "Observaciones sin impacto demostrado."),
        ],
        "practicas": [("Sustenta cada hallazgo con evidencia objetiva que otro pueda verificar.", "scampi")],
        "elementos": [("tabla", "Hallazgos de la Auditoría Ordenados por Riesgo"), ("figura", "Hallazgos por Probabilidad e Impacto")],
    },
    {
        "id": "plan", "titulo": "Plan de Acción", "semanas": "S15",
        "instrucciones": "Recomendaciones priorizadas por riesgo, con responsable (rol del equipo auditado), plazo, esfuerzo y criterio de cierre verificable.",
        "sub": [],
        "practicas": [("Define el criterio de cierre con la misma evidencia que demostró el hallazgo.", "iso29110_5")],
        "elementos": [("tabla", "Plan de Acción Priorizado")],
    },
    {
        "id": "conclusiones", "titulo": "Conclusiones y Lecciones Aprendidas", "semanas": "S16",
        "instrucciones": "Responde los objetivos uno por uno, da la recomendación al cliente y resume las lecciones del equipo auditor. Sin datos nuevos.",
        "sub": [("Conclusiones", "Una conclusión por objetivo específico."), ("Lecciones Aprendidas", "Qué funcionó, qué cambiarían y qué se llevan (S16).")],
        "practicas": [],
        "elementos": [],
    },
]

APENDICES = [
    ("Checklist de Gestión Completo", "Las 48 prácticas CMMI de nivel 2 y los 12 criterios 29110 PM con caracterización, evidencia y debilidad."),
    ("Checklist de Ingeniería Completo", "Las 40 prácticas CMMI de ingeniería y los 12 criterios 29110 SI."),
    ("Checklist del Producto Completo", "Los criterios 25010 con evidencia, incluida la reproducción de defectos."),
    ("Reportes de Herramientas", "Resúmenes de medición (antes y después), valoración y evidencia del frontend."),
    ("Actas de Entrevista", "Preguntas, respuestas resumidas y efecto en la caracterización (sin nombres de personas)."),
]

PALABRAS_CLAVE_EJ = "auditoría de software, ISO/IEC 25010, ISO/IEC 29110, CMMI, SCAMPI"


# Apartado (Heading 2) bajo el que va cada tabla o figura de la plantilla; las que no figuran aquí van al final de su sección.
UBICACION = {
    "Alcance de la Auditoría: Qué Incluye y Qué No": "Alcance y Limitaciones",
    "Normas y Modelos Aplicados, Versión y Uso en la Auditoría": "Procesos del Ciclo de Vida: NTP-ISO/IEC 12207",
    "Matriz de Calidad: Atributos, Metas e Instrumentos": "Project Charter y Matriz de Calidad",
    "Herramientas de Medición y Qué Mide Cada Una": "Herramientas de Medición",
    "Métricas de Proceso del Sistema Auditado": "Métricas de Proceso",
    "Valoración por Característica de Calidad": "Valoración",
    "Métricas de Código Antes y Después de la Refactorización": "Refactorización y Deuda Técnica",
    "Prácticas Específicas Caracterizadas FI o LI por Área de Proceso": "Resultado por Área de Proceso",
    "Cumplimiento por Checklist frente a su Meta": "Cumplimiento por Checklist",
    "Estado Final de la Matriz de Calidad": "Estado de la Matriz de Calidad",
    "Hallazgos de la Auditoría Ordenados por Riesgo": "No Conformidades",
    "Hallazgos por Probabilidad e Impacto": "No Conformidades",
}
