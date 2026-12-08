"""Informe final del caso guía (Equipo Faro): auditoría de calidad y madurez del Sistema de Ventas.

Las tablas se leen de los CSV del proyecto con `git show semana-16:<ruta>`, así el informe no se desincroniza del repositorio.
Las figuras se generan antes con herramientas/informe/figuras.py (generar_informe.py lo llama).
"""
import csv
import io
import subprocess
from pathlib import Path

from apa import Informe
from secciones import REFERENCIAS

RAIZ = Path(__file__).resolve().parents[2]
RAMA = "semana-16"
FIG = Path(__file__).resolve().parent / "figuras"


def leer(ruta):
    return subprocess.run(["git", "-C", str(RAIZ), "show", f"{RAMA}:{ruta}"],
                          capture_output=True, text=True, check=True).stdout.lstrip("﻿")


def filas(ruta):
    return list(csv.DictReader(io.StringIO(leer(ruta))))


def fig(nombre):
    p = FIG / f"{nombre}.png"
    return p if p.exists() else None


def informe_caso():
    inf = Informe()
    titulo = "Auditoría de Calidad y Madurez del Sistema de Ventas del Minimarket El Puente"
    from generar_informe import portada
    portada(inf, titulo, "Fernanda, Gabriel, Helena, Iván y Julia (Equipo Faro)", "30 de junio de 2027")
    p = inf.doc.add_paragraph(style="Portada dato")
    p.add_run("Caso guía ficticio del curso: la organización y las personas no son reales.").italic = True

    inf.indice()

    mapa = {"aplicables": 32, "completos": 17}
    mat = {r["id"]: r for r in filas("proyecto/11-hallazgos/estado-matriz.csv")}
    cumplen = sum(r["cumple"] == "✅" for r in mat.values())
    hall = filas("proyecto/11-hallazgos/hallazgos.csv")
    criticos = [h for h in hall if h["nivel_riesgo"] == "Crítico"]
    car = {r["caracteristica"]: r for r in filas("proyecto/06-valoracion/despues/valoracion-caracteristicas.csv")
           if r["subcaracteristica"] in ("(característica)", "(ponderada)")}
    conc = filas("proyecto/10-producto/concurrencia-in01d1.csv")
    seg = filas("proyecto/02-gestion-29110/registro-seguimiento.csv")
    h_plan = sum(float(r["horas_plan"]) for r in seg)
    h_real = sum(float(r["horas_real"]) for r in seg)

    # ------------------------------------------------------------ Resumen
    inf.rotulo("Resumen")
    inf.parrafo(
        "El Minimarket El Puente quiere llevar su Sistema de Ventas a una segunda tienda y necesitaba una evaluación objetiva del producto y "
        "del proceso con que se construyó. Este informe presenta la auditoría de calidad y madurez que realizó el Equipo Faro durante 16 semanas. "
        "Se mapearon los procesos del ciclo de vida con la NTP-ISO/IEC 12207, se auditaron la gestión y la implementación con el perfil Básico de la "
        "ISO/IEC 29110, se evaluó el producto con la ISO/IEC 25010:2023 y se caracterizaron 88 prácticas específicas de CMMI-DEV v1.3 con un método "
        "inspirado en SCAMPI clase C. Todas las mediciones se obtuvieron con scripts reproducibles. La calidad global del producto fue "
        f"{float(car['Calidad global']['puntaje']):.2f} sobre 10 (mínimamente aceptable): la mantenibilidad es excelente "
        f"({float(car['Mantenibilidad']['puntaje']):.2f}), pero la corrección funcional y la seguridad quedaron vetadas. Una prueba de concurrencia "
        f"reprodujo en {len(conc)} de {len(conc)} rondas la venta de 8 unidades con 5 en stock. En madurez, el 79 % y el 82 % de las prácticas de "
        "gestión e ingeniería tienen evidencia, pero el aseguramiento de la calidad y la revisión por pares no existen. Se registraron "
        f"{len(hall)} hallazgos ({len(criticos)} críticos) y un plan de acción de 28 horas. Se recomienda no abrir la segunda tienda hasta "
        "cerrar los tres hallazgos del producto.", "Sin sangría")
    p = inf.doc.add_paragraph(style="Normal")
    p.add_run("Palabras clave:").italic = True
    p.add_run(" auditoría de software, ISO/IEC 25010, ISO/IEC 29110, CMMI, SCAMPI")

    inf.rotulo(titulo)
    # ------------------------------------------------------------ Introducción (sin rótulo, APA 7)
    inf.parrafo(
        "Este informe responde a una pregunta de negocio: ¿puede la gerente del Minimarket El Puente confiar en su Sistema de Ventas, y en el "
        "equipo que lo construyó, para abrir una segunda tienda? Para responderla, el Equipo Faro auditó el producto, su proceso de construcción "
        "y la madurez de ese proceso con normas reconocidas y con evidencia que cualquiera puede volver a obtener.")
    inf.titulo("Organización y Sistema Auditados", 2)
    inf.parrafo(
        "El Minimarket El Puente opera una tienda con tres cajas y cuatro vendedores. Su Sistema de Ventas es una aplicación web con un backend en "
        "Spring Boot sobre Oracle y un frontend en Angular, construida por el Equipo Puente: el código en el curso de Lenguaje de Programación II "
        "y la gestión del proyecto en Ingeniería de Software I. La auditoría usó tres fuentes de evidencia: el código (copiado en "
        "sistema-auditado/ del repositorio), los artefactos de gestión del Equipo Puente y el historial de git del código.")
    inf.titulo("Problema", 2)
    inf.parrafo(
        "La patrocinadora, Rosa, no tenía una evaluación objetiva, basada en normas y con evidencia, de la calidad del sistema ni de la madurez "
        "del proceso con que se construyó, y debía decidir si lo ampliaba a una segunda tienda. Desde la semana 2 había síntomas: el aseguramiento "
        "de la calidad no tenía registros, tres de las cinco correcciones del historial eran del manejo de errores y una inspección del código "
        "detectó que dos ventas simultáneas podían vender stock inexistente.")
    inf.titulo("Objetivos", 2)
    inf.parrafo(
        "El objetivo general fue evaluar la calidad del proceso y del producto del Sistema de Ventas y estimar la madurez del proceso, para "
        "entregar a la patrocinadora hallazgos accionables. La Tabla 1 presenta los objetivos específicos y cómo se verificó cada uno.")
    inf.tabla("Objetivos Específicos de la Auditoría y Criterio de Verificación",
              ["Objetivo", "Descripción", "Se verifica con"],
              [["OA-1", "Determinar qué procesos del ciclo de vida se ejecutaron con evidencia", "Mapa 12207 y checklists 29110 (MC-01, MC-03, MC-04)"],
               ["OA-2", "Evaluar la calidad del producto con la ISO/IEC 25010:2023", "Filas de producto MC-05 a MC-12 medidas y reproducibles"],
               ["OA-3", "Estimar la madurez del proceso con CMMI", "Caracterización SCAMPI de las áreas de MC-13 y MC-15"],
               ["OA-4", "Entregar hallazgos accionables", "100 % de hallazgos con criterio, evidencia, impacto, riesgo y acción (MC-14)"]],
              nota="Tomado del Project Charter de la auditoría, versión 1.1.", anchos=[1.6, 7.5, 6.9])
    inf.titulo("Alcance y Limitaciones", 2)
    inf.parrafo(
        "Como muestra la Tabla 2, la auditoría cubrió los procesos del proyecto, la calidad del producto con mediciones del backend y la madurez "
        "estimada, y excluyó expresamente la certificación, un appraisal oficial y la corrección de los defectos, que corresponde al Equipo Puente. "
        "Dos limitaciones condicionan la lectura: las marcas de tiempo del historial de git no sirven para medir el ritmo del proceso, porque sus "
        "57 commits ocurren en 8.6 horas de un mismo día, y del frontend solo se reunió evidencia de funcionamiento, no métricas de código.")
    inf.tabla("Alcance de la Auditoría: Qué Incluye y Qué No",
              ["Incluye", "No incluye"],
              [["Procesos del ciclo de vida del proyecto (NTP-ISO/IEC 12207:2016)", "Procesos de la organización fuera del proyecto"],
               ["Gestión del proyecto e implementación (ISO/IEC 29110-5-1-2:2025)", "Certificación formal en la ISO/IEC 29110"],
               ["Calidad del producto (ISO/IEC 25010:2023) con mediciones del backend", "Métricas de código del frontend"],
               ["Madurez estimada con CMMI-DEV v1.3", "Un appraisal oficial con calificación (SCAMPI clase A)"],
               ["Refactorización demostrativa de hasta tres code smells", "Corrección de todos los defectos encontrados"]],
              nota="Adaptado del enunciado de trabajo, sección 3.", anchos=[8, 8])

    # ------------------------------------------------------------ Marco normativo
    inf.titulo("Marco Normativo", 1)
    inf.parrafo(
        "La auditoría combinó cuatro referentes, cada uno para una pregunta distinta (Tabla 3). Se declaró la versión de cada uno porque las "
        "ediciones cambian: la ISO/IEC 25010:2023, por ejemplo, tiene nueve características de calidad del producto, mientras que la edición "
        "de 2011 tenía ocho y además incluía la calidad en uso.")
    inf.tabla("Normas y Modelos Aplicados, Versión y Uso en la Auditoría",
              ["Referente", "Versión", "Para qué se usó"],
              [["NTP-ISO/IEC 12207", "2016 (equivale a ISO/IEC 12207:2008)", "Mapear los procesos del ciclo de vida y sus evidencias (S1); fichas de métricas de proceso (S2)"],
               ["ISO/IEC 29110 perfil Básico", "Partes 1-1:2024 y 5-1-2:2025", "Gestionar la propia auditoría y auditar la gestión (PM) e implementación (SI) del Equipo Puente"],
               ["ISO/IEC 25010", "2023", "Modelo de calidad del producto, priorización y valoración"],
               ["CMMI-DEV y SCAMPI", "v1.3 (2010) y SCAMPI A v1.3 (2011)", "Áreas de proceso de nivel 2 e ingeniería; escala FI, LI, PI, NI, NY"]],
              nota="Las normas se citan con su número y año; su texto no se reproduce por derechos de autor.", anchos=[3.8, 4.4, 7.8])
    inf.titulo("Procesos del Ciclo de Vida: NTP-ISO/IEC 12207", 2)
    inf.parrafo(
        "La NTP-ISO/IEC 12207:2016 (Instituto Nacional de Calidad [INACAL], 2016), adopción peruana de la ISO/IEC 12207:2008 (International "
        "Organization for Standardization e International Electrotechnical Commission [ISO e IEC], 2008), organiza los procesos del ciclo de vida "
        "del software en grupos de acuerdo, de la organización, del proyecto, técnicos y de implementación y soporte del software. Sirvió como "
        "mapa para preguntar qué procesos ejecutó el Equipo Puente y con qué evidencia.")
    inf.titulo("Perfil Básico de la ISO/IEC 29110", 2)
    inf.parrafo(
        "La ISO/IEC 29110 define perfiles para entidades muy pequeñas (ISO e IEC, 2024). Su guía del perfil Básico (ISO e IEC, 2025) describe dos "
        "procesos: Gestión del Proyecto, con las actividades PM.1 a PM.4, e Implementación de Software, con SI.1 a SI.6. El Equipo Faro lo usó en "
        "dos sentidos: para gestionar su propia auditoría como un proyecto y como criterio para auditar al Equipo Puente.")
    inf.titulo("Calidad del Producto: ISO/IEC 25010:2023", 2)
    inf.parrafo(
        "La ISO/IEC 25010:2023 (ISO e IEC, 2023) define nueve características de calidad del producto, entre ellas adecuación funcional, "
        "seguridad, fiabilidad y mantenibilidad, cada una con subcaracterísticas. La calidad en uso dejó de estar en esta norma. El equipo "
        "priorizó cuatro características con la patrocinadora y derivó de sus subcaracterísticas las métricas de la matriz de calidad.")
    inf.titulo("Madurez: CMMI-DEV v1.3 y SCAMPI", 2)
    inf.parrafo(
        "CMMI-DEV v1.3 (CMMI Product Team, 2010) organiza las buenas prácticas en áreas de proceso con metas y prácticas específicas; en su "
        "representación por etapas, el nivel 2 exige las áreas de gestión de proyectos y de soporte (REQM, PP, PMC, CM, PPQA, MA y SAM), y el "
        "nivel 3 agrega, entre otras, las cinco de ingeniería (RD, TS, PI, VER y VAL). El método SCAMPI (SCAMPI Upgrade Team, 2011) define cómo "
        "caracterizar cada práctica con evidencia. Como ningún integrante es líder certificado, la auditoría siguió un método de clase C, que no "
        "asigna niveles oficiales. SAM no aplicó porque el proyecto no tuvo proveedores.")

    # ------------------------------------------------------------ Organización
    inf.titulo("Organización de la Auditoría", 1)
    inf.titulo("Equipo Auditor y Roles", 2)
    inf.parrafo(
        "El Equipo Faro tuvo cinco integrantes con roles de la ISO/IEC 29110: Fernanda fue gerente del proyecto y auditora líder; Gabriel, líder "
        "técnico de las herramientas de medición; Helena, analista de procesos; Iván, diseñador del modelo de calidad y responsable de la "
        "refactorización; y Julia, responsable de las evidencias y del formato APA. Una regla de independencia se aplicó en todo el proyecto: "
        "nadie valoró ni auditó un producto que hubiera hecho; por eso la valoración de la refactorización la hizo Gabriel y no Iván.")
    inf.titulo("Plan y Cronograma", 2)
    inf.parrafo(
        f"El plan definió 16 tareas de 25 horas-persona cada una (400 horas) y cinco entregables, del Project Charter (E-01) al informe final "
        f"(E-05). Su criterio de control pedía replanificar si la desviación acumulada superaba el 10 %. El proyecto cerró con {h_real:.0f} horas "
        f"reales frente a {h_plan:.0f} planificadas (+{100 * (h_real - h_plan) / h_plan:.1f} %), por debajo del umbral, por lo que no se replanificó.")
    inf.titulo("Project Charter y Matriz de Calidad", 2)
    inf.parrafo(
        "El Project Charter fijó los objetivos y riesgos, y su matriz de calidad tradujo cada objetivo en metas verificables (Tabla 4). Esa matriz "
        "es el criterio con el que este informe declara si algo cumple o no.")
    mc = filas("proyecto/03-charter/matriz-calidad.csv")
    inf.tabla("Matriz de Calidad: Atributos, Metas e Instrumentos",
              ["ID", "Atributo", "Métrica o evidencia", "Meta", "Instrumento"],
              [[r["id"], r["atributo"], r["metrica_o_evidencia"], r["meta"].replace(">=", "≥").replace("<=", "≤"), r["instrumento"]] for r in mc],
              nota="Matriz de calidad del Project Charter, versión 1.1.", anchos=[1.4, 3.6, 5.2, 2.4, 3.4])

    # ------------------------------------------------------------ Metodología
    inf.titulo("Metodología", 1)
    inf.titulo("Criterios y Fuentes de Evidencia", 2)
    inf.parrafo(
        "Cada conclusión compara una condición encontrada con un criterio: una cláusula de las normas, una práctica de CMMI o una meta de la "
        "matriz de calidad. La evidencia se obtuvo de tres fuentes: el código del sistema, los artefactos de gestión del Equipo Puente y dos "
        "entrevistas de validación. Siguiendo a SCAMPI Upgrade Team (2011), se distinguieron los artefactos, que son productos de la práctica, "
        "de las afirmaciones, que solo valen si las da alguien que participó en ella.")
    inf.titulo("Instrumentos", 2)
    inf.parrafo(
        "Se aplicaron un checklist de aseguramiento, una revisión y una inspección del código (semana 2), los checklists de gestión, ingeniería y "
        "producto (semanas 12 a 14) y dos actas de entrevista. Los checklists completos están en los apéndices A a C.")
    inf.titulo("Escalas de Valoración", 2)
    inf.parrafo(
        "El producto se valoró de 0 a 10 por métrica, con el promedio por subcaracterística y característica y un promedio ponderado global. Una "
        "regla de veto impide que una característica supere 6.9 si falla la corrección funcional o la confidencialidad. Las prácticas de CMMI se "
        "caracterizaron con la escala de SCAMPI: totalmente (FI), mayormente (LI), parcialmente (PI) o no implementada (NI), y aún no (NY). Un "
        "área queda satisfecha solo si todas sus prácticas son FI o LI. El riesgo de cada hallazgo es probabilidad por impacto, de 1 a 5 cada uno.")
    inf.titulo("Herramientas de Medición", 2)
    inf.parrafo("La Tabla 5 resume las herramientas. Todas se ejecutan con un comando desde la raíz del repositorio y con versiones fijas.")
    inf.tabla("Herramientas de Medición y Qué Mide Cada Una",
              ["Comando", "Qué mide o produce", "Semana"],
              [["historial.py", "Métricas de proceso desde el historial de git (defectos, lead time, cycle time)", "S2"],
               ["priorizar.py", "Pesos de las características por comparación por pares", "S6"],
               ["medir.sh", "PMD, CPD, Checkstyle, SpotBugs, CK y JaCoCo sobre el backend", "S7–S8"],
               ["valorar.py", "Puntajes 0–10 por característica y calidad global", "S9"],
               ["caracterizar.py", "Resumen FI, LI, PI, NI por área con la regla de agregación", "S12–S13"],
               ["concurrencia.sh", "Reproducción de ventas simultáneas contra Oracle", "S14"],
               ["frontend.sh", "Pruebas, compilación, presupuesto y dependencias del frontend", "S14"]],
              nota="Las rutas son herramientas/medicion/, herramientas/calidad/ y herramientas/auditoria/.", anchos=[3.4, 10.2, 2.4])

    # ------------------------------------------------------------ Procesos
    inf.titulo("Evaluación de Procesos", 1)
    inf.titulo("Mapa de Procesos del Ciclo de Vida", 2)
    inf.parrafo(
        f"De los 43 procesos de la norma, {mapa['aplicables']} aplicaban al proyecto. {mapa['completos']} tuvieron evidencia completa, 14 parcial y "
        f"uno ninguna: el aseguramiento de la calidad del software. El {100 * mapa['completos'] / mapa['aplicables']:.0f} % con evidencia completa "
        "quedó por debajo de la meta MC-01 (70 %). Los procesos parciales se concentraron en la gestión de decisiones, riesgos, información y "
        "medición, y en la resolución de problemas, que solo se registró al final de las pruebas.")
    inf.titulo("Métricas de Proceso", 2)
    rp = {r["metrica"]: r for r in filas("proyecto/01-procesos/metricas-proceso/datos/resumen-proceso.csv")}
    inf.parrafo(
        "El equipo definió cuatro fichas de métricas con fórmula, fuente y umbral, y las calculó con el historial de git (Tabla 6). Las métricas "
        "de defectos son útiles con cautela; las de tiempo no son válidas para este historial, porque los commits se hicieron en lote: un lead "
        "time de minutos describe cómo se registró el historial, no cómo trabajó el equipo. Esta observación (OBS-01) se confirmó en la auditoría.")
    inf.tabla("Métricas de Proceso del Sistema Auditado",
              ["Métrica", "Valor", "Lectura"],
              [["Commits analizados (sin merges)", rp["commits"]["valor"], "—"],
               ["MP-01 Correcciones", "5", "Dentro del umbral salvo la semana 14 (2)"],
               ["MP-02 Densidad de defectos", "0.85 por KLOC", "Baja, pero solo cuenta lo corregido"],
               ["MP-03 Cycle time promedio", "19.1 min", "No válido: commits en lote"],
               ["MP-04 Lead time promedio", "18.1 min", "No válido: plan de 7 días por entrega"]],
              nota="Datos de proyecto/01-procesos/metricas-proceso/, calculados con historial.py.", anchos=[6, 3.5, 6.5])
    inf.titulo("Aseguramiento: Revisión e Inspección", 2)
    inf.parrafo(
        "La revisión RV-01 encontró que el Project Charter del Equipo Puente citaba 12 requerimientos funcionales cuando la línea base tenía 13, y "
        "presupuestaba un servidor en la nube que una decisión de arquitectura había descartado. La inspección IN-01 del método de venta encontró "
        "cinco defectos; el más grave, IN-01-D1, es que dos ventas simultáneas del mismo producto pueden descontar el stock una sola vez.")

    # ------------------------------------------------------------ Producto
    inf.titulo("Evaluación del Producto", 1)
    inf.titulo("Modelo de Calidad y Atributos Priorizados", 2)
    pr = filas("proyecto/04-calidad-25010/prioridad-caracteristicas.csv")
    inf.parrafo(
        "Con la patrocinadora se compararon por pares las nueve características (36 comparaciones). Las cuatro primeras suman "
        f"{pr[3]['acumulado_pct']} % del peso y superan el corte del 70 %: " +
        ", ".join(f"{r['caracteristica'].lower()} ({r['peso_pct']} %)" for r in pr[:4]) +
        ". El modelo de calidad bajó esas características a doce subcaracterísticas y a las filas MC-05 a MC-12 de la matriz.")
    inf.titulo("Métricas de Código y Code Smells", 2)
    inf.parrafo(
        "La medición inicial del backend (74 clases, 2 198 líneas de código) mostró complejidad baja (ningún método con complejidad ciclomática "
        "mayor que 10), acoplamiento alto en seis clases (CBO mayor que 20, según la métrica de Chidamber y Kemerer, 1994), 0.32 % de duplicación "
        "y 124 pruebas en verde con 85.8 % de cobertura de líneas y 60.3 % de ramas. Se inventariaron 11 code smells y se priorizaron por impacto "
        "y esfuerzo; la clase GlobalExceptionHandler concentraba cuatro.")
    inf.titulo("Refactorización y Deuda Técnica", 2)
    inf.parrafo(
        "Se hicieron tres refactorizaciones, una por commit y con las 124 pruebas en verde antes y después: RF-01 extrajo el formato del cuerpo de "
        "error, RF-02 separó los manejadores de errores del protocolo HTTP y RF-03 extrajo la creación del detalle de la venta. La medición "
        "posterior reveló que RF-02 había creado un duplicado nuevo, que se corrigió en otro commit. La Figura 1 compara las métricas antes y "
        "después: los code smells bajaron de 11 a 6 y la duplicación a 0 %, mientras la cobertura no cambió. La deuda técnica restante suma 44 "
        "horas abiertas en nueve partidas.")
    inf.figura("Métricas de Código Antes y Después de la Refactorización", imagen=fig("antes-despues"),
               nota="Cada panel tiene su propia escala. Datos de medicion-antes/resumen.csv y medicion-despues/resumen.csv, generados con medir.sh.")
    inf.titulo("Valoración", 2)
    inf.parrafo(
        f"La Figura 2 muestra la valoración por característica. La mantenibilidad es excelente ({float(car['Mantenibilidad']['puntaje']):.2f}) y "
        f"la fiabilidad satisfactoria ({float(car['Fiabilidad']['puntaje']):.2f}), pero la adecuación funcional "
        f"({float(car['Adecuación funcional']['puntaje']):.2f}) y la seguridad ({float(car['Seguridad']['puntaje']):.2f}) caen por el defecto de "
        f"concurrencia, los secretos versionados y las anulaciones sin registro de quién las hizo. La calidad global fue "
        f"{float(car['Calidad global']['puntaje']):.2f}, mínimamente aceptable. La refactorización mejoró la mantenibilidad en 0.09 puntos y la "
        "calidad global en 0.01: los riesgos del producto no estaban en su estructura, sino en su corrección y su seguridad.")
    inf.figura("Valoración por Característica de Calidad", imagen=fig("valoracion-caracteristicas"),
               nota="Escala de 0 a 10; la línea punteada marca 7 (satisfactorio). Datos de 06-valoracion/, calculados con valorar.py.")

    # ------------------------------------------------------------ Madurez
    inf.titulo("Evaluación de Madurez", 1)
    inf.titulo("Mapeo Preliminar", 2)
    inf.parrafo(
        "En la semana 11 se ubicó cada artefacto del Equipo Puente en su área de proceso. La estimación preliminar ubicó como fuertes REQM, PP, "
        "CM, RD, PI y VAL; como medias PMC, MA, TS y VER; y como débil PPQA. La auditoría de las semanas 12 y 13 la contrastó práctica por práctica.")
    inf.titulo("Resultado por Área de Proceso", 2)
    inf.parrafo(
        "Se caracterizaron 48 prácticas específicas de gestión y 40 de ingeniería (Figura 3). El 79 % de las de gestión y el 82 % de las de "
        "ingeniería son FI o LI, por encima de la meta del 70 %. Sin embargo, con la regla de agregación solo CM, RD y VAL quedan satisfechas, y "
        "con debilidades. PPQA no tiene ninguna práctica implementada y las tres prácticas de revisión por pares (VER) carecen de evidencia: la "
        "Definición de Terminado del Equipo Puente exige un pull request aprobado, pero el repositorio no tiene ninguno. Un appraisal de nivel 2 "
        "no se aprobaría mientras PPQA siga así.")
    inf.figura("Prácticas Específicas Caracterizadas FI o LI por Área de Proceso", imagen=fig("madurez-areas"),
               nota="Gestión arriba (nivel 2) e ingeniería abajo. FI = totalmente, LI = mayormente, PI = parcialmente, NI = no implementada. "
                    "Datos de resumen-gestion-cmmi.csv y resumen-ingenieria-cmmi.csv, calculados con caracterizar.py.")

    # ------------------------------------------------------------ Resultados
    inf.titulo("Resultados de la Auditoría", 1)
    inf.titulo("Cumplimiento por Checklist", 2)
    inf.parrafo(
        "La Figura 4 reúne el cumplimiento de cada checklist frente a su meta. Los dos checklists de CMMI cumplen; los de la ISO/IEC 29110 no: "
        "la gestión llega a 75 % (meta 80 %) porque no cierra las acciones correctivas ni mantiene alineados sus documentos, y la implementación "
        "a 67 % por la falta de revisiones, el diseño desactualizado y la entrega con secretos. El producto cumple 14 de 20 criterios: el frontend "
        "cumple los siete suyos (126 pruebas en verde y ninguna vulnerabilidad conocida en sus dependencias).")
    inf.figura("Cumplimiento por Checklist frente a su Meta", imagen=fig("cumplimiento-checklists"),
               nota="La raya negra marca la meta de la matriz de calidad; el checklist del producto no tiene meta global.")
    inf.titulo("Estado de la Matriz de Calidad", 2)
    inf.parrafo(f"De las 15 metas de la matriz, {cumplen} se cumplen (Tabla 7).")
    inf.tabla("Estado Final de la Matriz de Calidad",
              ["ID", "Atributo", "Meta", "Resultado", "Cumple"],
              [[r["id"], r["atributo"], r["meta"], r["resultado"], {"✅": "Sí", "❌": "No", "🟡": "Parcial"}[r["cumple"]]] for r in mat.values()],
              nota="MC-14 se verificó en este informe: los 9 hallazgos tienen sus cuatro elementos obligatorios. En la semana 15 figuraba como parcial.", anchos=[1.4, 5, 3.6, 4.6, 1.4])

    # ------------------------------------------------------------ Hallazgos
    inf.titulo("Hallazgos", 1)
    inf.titulo("Fortalezas", 2)
    inf.vinetas([
        "La gestión de la configuración es sólida: elementos identificados, líneas base y cambios con comité (CM satisfecha con debilidades).",
        "Las pruebas son sistemáticas: plan con criterios de salida, 19 casos en dos ejecuciones y defectos registrados con causa.",
        "El código es mantenible: complejidad baja, duplicación nula y 124 pruebas automatizadas que permitieron refactorizar con seguridad.",
        "Las decisiones de arquitectura están documentadas con alternativas y razones.",
    ])
    inf.titulo("No Conformidades", 2)
    inf.parrafo(
        f"Se registraron {len(hall)} hallazgos (Tabla 8), {len(criticos)} de riesgo crítico. Los tres del producto (H-01 a H-03) afectan la caja "
        "desde el primer día de uso; los de proceso explican por qué esos defectos llegaron a la aceptación sin que nadie los detectara. La "
        "Figura 5 los ubica por probabilidad e impacto.")
    inf.tabla("Hallazgos de la Auditoría Ordenados por Riesgo",
              ["ID", "Hallazgo", "Criterio", "Riesgo"],
              [[h["id"], h["titulo"], h["criterio"].split(";")[0], f"{h['exposicion']} ({h['nivel_riesgo'].lower()})"]
               for h in sorted(hall, key=lambda x: -int(x["exposicion"]))],
              nota="Riesgo = probabilidad × impacto (1–5 cada uno): crítico ≥ 15, alto 10–14, medio 5–9. Condición, evidencia, causa e impacto "
                   "de cada hallazgo en proyecto/11-hallazgos/hallazgos.md.", anchos=[1.4, 6.6, 5.6, 2.4])
    inf.figura("Hallazgos por Probabilidad e Impacto", imagen=fig("matriz-riesgo"),
               nota="Los círculos naranjas tienen riesgo alto o crítico (≥ 10).")
    h1 = hall[0]
    inf.en_linea("H-01: Ventas Simultáneas Venden Más Unidades de las que Hay.",
                 f"{h1['condicion']}. El criterio es la corrección funcional de la ISO/IEC 25010:2023 y la decisión de arquitectura del propio "
                 f"equipo de registrar la venta y el descuento de stock como una sola operación. {h1['causa'][0].upper() + h1['causa'][1:]}. "
                 f"Impacto: {h1['impacto'][0].lower() + h1['impacto'][1:]}.")
    inf.figura("Ventas Registradas frente al Stock Disponible en la Prueba de Concurrencia", imagen=fig("concurrencia"),
               nota="Ocho ventas simultáneas de una unidad sobre un stock de cinco, en cinco rondas. Datos de concurrencia-in01d1.csv, obtenidos con concurrencia.sh.")
    inf.titulo("Oportunidades de Mejora", 2)
    inf.vinetas([f"{o['observacion']} ({o['id']})." for o in filas("proyecto/11-hallazgos/observaciones.csv")])

    # ------------------------------------------------------------ Plan de acción
    inf.titulo("Plan de Acción", 1)
    pa = filas("proyecto/11-hallazgos/plan-accion.csv")
    inf.parrafo(
        f"El plan propone {len(pa)} acciones con un esfuerzo total de {sum(float(a['esfuerzo_h']) for a in pa):.0f} horas del Equipo Puente "
        "(Tabla 9). Primero se atienden los riesgos críticos del producto; en paralelo, las dos acciones de proceso más baratas, que evitan que "
        "defectos como H-01 vuelvan a aparecer. Cada acción tiene un criterio de cierre que se verifica con la misma evidencia que demostró el "
        "hallazgo, de modo que la reauditoría consista en repetir los comandos.")
    inf.tabla("Plan de Acción Priorizado",
              ["Acción", "Hallazgo", "Qué hacer", "Responsable", "Fecha", "Horas"],
              [[a["id"], a["hallazgo"], a["accion"], a["responsable"], a["fecha_compromiso"], a["esfuerzo_h"]] for a in pa],
              nota="Responsables del Equipo Puente propuestos por el auditor y confirmados por la patrocinadora en el comité de hallazgos.",
              anchos=[1.4, 1.5, 7, 3, 2, 1.1])

    # ------------------------------------------------------------ Conclusiones
    inf.titulo("Conclusiones y Lecciones Aprendidas", 1)
    inf.titulo("Conclusiones", 2)
    inf.parrafo(
        "Sobre los procesos (OA-1), el Equipo Puente ejecutó con evidencia completa el 53 % de los procesos aplicables de la 12207 y no cumplió "
        "las metas de la 29110: gestiona y prueba bien, pero no asegura la calidad de forma independiente ni cierra el ciclo de sus acciones "
        "correctivas. Sobre el producto (OA-2), la calidad global es mínimamente aceptable: el código es mantenible, pero el sistema vende stock "
        "inexistente con ventas simultáneas, versiona secretos en un repositorio público y no registra quién anula una venta. Sobre la madurez "
        "(OA-3), los porcentajes de prácticas con evidencia superan la meta, pero PPQA y la revisión por pares impedirían un nivel 2. Sobre la "
        "utilidad (OA-4), los nueve hallazgos tienen criterio, evidencia, impacto, riesgo y una acción con criterio de cierre.")
    inf.parrafo(
        "La recomendación a la patrocinadora es no abrir la segunda tienda hasta cerrar las acciones AC-01 a AC-03, estimadas en 14 horas. "
        "Con más tiendas y más cajas, H-01 dejaría de ser un riesgo para convertirse en una diferencia diaria de inventario.")
    inf.titulo("Lecciones Aprendidas", 2)
    inf.parrafo(
        "Demostrar es mejor que afirmar: el defecto de concurrencia pasó de posible a indiscutible cuando una prueba lo reprodujo. Los promedios "
        "esconden: un 79 % de prácticas con evidencia convive con un área sin ninguna, y un 6.05 global convive con un defecto que vende sin "
        "stock. Y conviene buscar antes de escribir «no existe»: en la semana 13 el equipo afirmó que no había especificación de la API y debió "
        "corregirlo al encontrar el contrato generado desde el código. Las mismas debilidades que se encontraron en el Equipo Puente se "
        "evitaron en esta auditoría con la revisión cruzada de cada producto.")

    # ------------------------------------------------------------ Referencias y apéndices
    inf.referencias([REFERENCIAS[k] for k in ("apa", "ck", "cmmi", "ntp12207", "iso12207", "iso25010", "iso29110_1", "iso29110_5", "scampi")])

    def apendice(letra, nombre, texto, tablas):
        inf.rotulo(f"Apéndice {letra}")
        inf.parrafo(nombre, "Rótulo de sección").paragraph_format.page_break_before = False
        inf.parrafo(texto)
        for t in tablas:
            inf.tabla(*t)

    icon = {"FI": "FI", "LI": "LI", "PI": "PI", "NI": "NI", "NY": "NY"}

    def tabla_cmmi(ruta, titulo):
        return (titulo, ["Área", "Práctica", "Título", "Caract.", "Debilidad"],
                [[r["area"], r["practica"], r["titulo_curso"], icon[r["caracterizacion"]], r["debilidad"]] for r in filas(ruta)],
                "Títulos de las prácticas traducidos por el curso a partir de CMMI-DEV v1.3. La evidencia de cada práctica está en el CSV.",
                [1.4, 1.6, 4.6, 1.4, 7])

    def tabla_29110(ruta, titulo):
        return (titulo, ["ID", "Actividad", "Criterio", "Cumple", "Evidencia"],
                [[r["id"], r["actividad"], r["criterio"], r["cumple"], r["evidencia"]] for r in filas(ruta)], None, [1.4, 1.8, 6, 1.5, 5.3])

    apendice("A", "Checklist de Gestión Completo",
             "Caracterización de las 48 prácticas específicas de nivel 2 y de los 12 criterios de Gestión del Proyecto (proyecto/09-auditoria/).",
             [tabla_cmmi("proyecto/09-auditoria/checklist-gestion-cmmi.csv", "Prácticas Específicas de Gestión (CMMI Nivel 2)"),
              tabla_29110("proyecto/09-auditoria/checklist-gestion-29110.csv", "Criterios de Gestión del Proyecto (ISO/IEC 29110 PM)")])
    apendice("B", "Checklist de Ingeniería Completo",
             "Caracterización de las 40 prácticas específicas de ingeniería y de los 12 criterios de Implementación de Software.",
             [tabla_cmmi("proyecto/09-auditoria/checklist-ingenieria-cmmi.csv", "Prácticas Específicas de Ingeniería (CMMI)"),
              tabla_29110("proyecto/09-auditoria/checklist-ingenieria-29110.csv", "Criterios de Implementación de Software (ISO/IEC 29110 SI)")])
    apendice("C", "Checklist del Producto Completo", "Criterios 25010 del backend, del frontend y del proceso de pruebas (proyecto/10-producto/).",
             [("Criterios de Calidad del Producto (ISO/IEC 25010:2023)", ["ID", "Componente", "Subcaracterística", "Criterio", "Cumple"],
               [[r["id"], r["componente"], f"{r['caracteristica']}: {r['subcaracteristica'].lower()}", r["criterio"], r["cumple"]]
                for r in filas("proyecto/10-producto/checklist-producto.csv")], None, [1.4, 2.4, 4.6, 6.2, 1.4])])
    ra = {r["metrica"]: r for r in filas("proyecto/05-codigo/medicion-antes/resumen.csv")}
    rd = {r["metrica"]: r for r in filas("proyecto/05-codigo/medicion-despues/resumen.csv")}
    fe = filas("proyecto/10-producto/frontend/resumen-frontend.csv")
    apendice("D", "Reportes de Herramientas", "Resúmenes generados por medir.sh (backend) y frontend.sh (frontend). Los reportes crudos están en el repositorio.",
             [("Resumen de la Medición del Backend Antes y Después", ["Métrica", "Antes", "Después", "Unidad"],
               [[k, ra[k]["valor"], rd[k]["valor"], ra[k]["unidad"]] for k in ra if k in rd], "Generado con medir.sh --integracion.", [7, 2.6, 2.6, 3.8]),
              ("Evidencia del Frontend", ["Métrica", "Valor", "Unidad", "Fuente"],
               [[r["metrica"], r["valor"], r["unidad"], r["fuente"]] for r in fe], "npm audit depende de la fecha de consulta.", [5.6, 2.4, 2, 6])])
    inf.rotulo("Apéndice E")
    inf.parrafo("Actas de Entrevista", "Rótulo de sección").paragraph_format.page_break_before = False
    inf.parrafo(
        "Se realizaron dos entrevistas de validación por videollamada: la de gestión, el 2 de junio de 2027, y la de ingeniería, el 9 de junio "
        "de 2027. Por la regla de confidencialidad del plan de auditoría, aquí no se nombra a los entrevistados. Las actas completas, con cada "
        "pregunta, el resumen de la respuesta, la práctica que afecta y su efecto en la caracterización, están en "
        "proyecto/09-auditoria/entrevista-gestion.md y entrevista-ingenieria.md.")
    return inf
