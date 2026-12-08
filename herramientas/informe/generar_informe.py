"""Genera el informe de auditoría de calidad y madurez (APA 7, trabajo de estudiantes): plantilla, caso guía y variante de desarrollo.

Uso (desde la raíz del repositorio, con la rama semana-16 disponible en git):
    pip install -r herramientas/informe/requirements.txt
    python3 herramientas/informe/generar_informe.py            # figuras, plantillas e informe del caso
    python3 herramientas/informe/generar_informe.py plantilla  # solo las dos plantillas
    python3 herramientas/informe/generar_informe.py --pdf      # además exporta PDF con Microsoft Word (macOS)

Salida en docs/plantillas/informe/:
    plantilla-informe-auditoria-apa7.docx   ruta de auditoría (14 secciones, secciones.py)
    plantilla-informe-desarrollo-apa7.docx  ruta de desarrollo (informe de SW1 + secciones de calidad, secciones_desarrollo.py)
    informe-caso-guia.docx                  informe del Equipo Faro lleno con los CSV de la rama semana-16 (caso.py)
El formato se define con estilos reales de Word en apa.py (adaptado de SW1).
"""
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))

from apa import Informe  # noqa: E402
import secciones as auditoria  # noqa: E402
import secciones_desarrollo as desarrollo  # noqa: E402

REFERENCIAS = {**desarrollo.REFERENCIAS, **auditoria.REFERENCIAS}

RAIZ = AQUI.parents[1]
SALIDA = RAIZ / "docs" / "plantillas" / "informe"


def portada(inf, titulo, autores, fecha):
    d = inf.doc
    for _ in range(3):
        d.add_paragraph(style="Portada dato")
    inf.parrafo(titulo, "Portada título")
    d.add_paragraph(style="Portada dato")
    for linea in [autores,
                  "Escuela Profesional de Ingeniería de Sistemas, Facultad de Ingeniería y Arquitectura, Universidad Peruana Unión",
                  "Ingeniería de Software II",
                  "Docente: Noe Wilber Tipo Mamani",
                  fecha]:
        inf.parrafo(linea, "Portada dato")


def plantilla(mod=auditoria, aviso=None):
    SECCIONES, APENDICES, PALABRAS_CLAVE_EJ = mod.SECCIONES, mod.APENDICES, mod.PALABRAS_CLAVE_EJ
    inf = Informe()
    titulo = "Título del Informe en Negrita y con Mayúsculas en las Palabras Principales"
    portada(inf, titulo, "Nombre Apellido, Nombre Apellido, Nombre Apellido",
            "Día de mes de año")
    inf.instruccion("Portada de estudiante (APA 7): título en negrita, autores, afiliación, curso, docente y fecha, todo centrado "
                    "y a doble espacio. Sin encabezado corto (running head): solo el número de página arriba a la derecha. "
                    "Borra todos los recuadros azules de instrucciones antes de entregar.")

    if aviso:
        inf.instruccion(aviso)
    inf.indice()
    inf.instruccion("El índice se genera solo porque cada título usa un estilo de Word (Título 1, 2 y 3). "
                    "Para actualizarlo: clic derecho sobre el índice → Actualizar campo → Actualizar toda la tabla.")

    inf.rotulo("Resumen")
    inf.instruccion("Semana en que se trabaja: S16. Un solo párrafo sin sangría de 150 a 250 palabras: problema, objetivo, "
                    "normas aplicadas, método, resultados medibles (cifras) y conclusión principal. Se escribe al final.")
    inf.parrafo("Escribe aquí el resumen.", "Sin sangría")
    p = inf.doc.add_paragraph(style="Normal")
    p.add_run("Palabras clave:").italic = True
    p.add_run(f" {PALABRAS_CLAVE_EJ}")
    inf.instruccion("Entre tres y cinco palabras clave, en minúsculas y separadas por comas, con sangría de primera línea.")

    # APA: el título del trabajo se repite al inicio del texto y la introducción no lleva el rótulo «Introducción».
    inf.rotulo(titulo)
    usadas = set()
    for s in SECCIONES:
        if s["id"] != "introduccion":
            inf.titulo(s["titulo"], 1)
        else:
            inf.instruccion("Introducción (sin rótulo, como pide APA 7): empieza directamente bajo el título del trabajo. "
                            "Sus apartados usan títulos de nivel 2.")
        inf.instruccion(f"Semana en que se trabaja: {s['semanas']}. {s['instrucciones']}")
        if s["practicas"]:
            refs = []
            for texto, clave in s["practicas"]:
                usadas.add(clave)
                refs.append(f"{texto} ({cita(clave)})")
            inf.instruccion("Buenas prácticas: " + " ".join(refs))
        elementos = list(s["elementos"])
        ubicacion = getattr(mod, "UBICACION", None)
        for sub, instr in s["sub"]:
            inf.titulo(sub, 2)
            inf.instruccion(instr)
            inf.parrafo("Escribe aquí el contenido de este apartado.")
            if ubicacion is None:
                if elementos:
                    agregar_elemento(inf, *elementos.pop(0))
                continue
            for e in [e for e in elementos if ubicacion.get(e[1]) == sub]:
                agregar_elemento(inf, *e)
                elementos.remove(e)
        for tipo, nombre in elementos:
            agregar_elemento(inf, tipo, nombre)

    inf.referencias([REFERENCIAS[k] for k in sorted(usadas | {"apa"})])
    inf.instruccion("Las normas se citan como documentos de organización: autor corporativo, año, título en cursiva y número de la norma "
                    "entre paréntesis (por ejemplo, ISO/IEC 25010:2023). En el texto: (ISO e IEC, 2023); la primera vez puedes definir la sigla.")
    inf.instruccion("Lista de referencias: orden alfabético por primer autor, sangría francesa de 1.27 cm, doble espacio y DOI o URL "
                    "cuando exista. Solo incluye lo que citaste en el texto, y cita en el texto todo lo que aparece aquí.")

    for i, (nombre, instr) in enumerate(APENDICES):
        letra = "ABCDEFGH"[i]
        inf.rotulo(f"Apéndice {letra}")
        inf.parrafo(nombre, "Rótulo de sección").paragraph_format.page_break_before = False
        inf.instruccion(instr + f" En el texto se menciona como «ver Apéndice {letra}».")
        inf.parrafo("Contenido del apéndice.")
    return inf


def cita(clave):
    """Cita narrativa corta a partir de la referencia (autor, año)."""
    ref = REFERENCIAS[clave].replace(" (Ed.).", "")
    autor, resto = ref.split(". (", 1)
    anio = resto.split(")", 1)[0]
    autor = autor.replace(", y ", " y ")
    if autor.startswith("International Organization for Standardization e"):
        autor = "ISO e IEC"
    elif autor.startswith("Instituto Nacional de Calidad"):
        autor = "INACAL"
    if "," in autor and " y " in autor:  # dos autores: apellidos
        partes = [a.strip().split(",")[0] for a in autor.split(" y ")]
        autor = " y ".join(partes)
    elif "," in autor and not autor.startswith(("International", "American", "Project", "Eclipse", "Conventional", "CMMI", "SCAMPI")):
        autor = autor.split(",")[0]
    if anio.startswith("20") or anio.startswith("19"):
        anio = anio.split(",")[0]
    return f"{autor}, {anio}"


def agregar_elemento(inf, tipo, nombre):
    if tipo == "tabla":
        inf.parrafo(f"Menciona la tabla en el texto antes de que aparezca (por ejemplo, «como muestra la Tabla {inf.n_tabla + 1}»).")
        inf.tabla(nombre, ["Columna 1", "Columna 2", "Columna 3"],
                  [["Dato", "Dato", "Dato"], ["Dato", "Dato", "Dato"]],
                  nota="Explica abreviaturas o la fuente de los datos. Si la tabla es del equipo, no hace falta citar la fuente.")
    else:
        inf.parrafo(f"Menciona la figura en el texto antes de que aparezca (por ejemplo, «la Figura {inf.n_figura + 1} muestra…»).")
        inf.figura(nombre, marcador=MARCADORES.get(nombre, "Inserta aquí la figura (PNG de 300 ppp). Si sale de tus CSV, genérala con un script, como herramientas/informe/figuras.py, para poder regenerarla cuando cambien los datos."),
                   nota="Explica cómo leer la figura. Si la figura es de otra fuente, cítala aquí.")


MARCADORES = {
    "Pull Request con Revisión de Código Aprobada":
        "Captura: GitHub → pestaña Pull requests → abre un PR cerrado → pestaña Conversation, mostrando título, descripción "
        "(plantilla de PR), el comentario del revisor y el estado «Approved» y «Merged».",
    "Ejecución de la Integración Continua":
        "Captura: GitHub → pestaña Actions → la ejecución del flujo para ese PR con todos los pasos en verde.",
    "Tablero del Sprint 1":
        "Captura: GitHub Projects (o el tablero que usen) a mitad del Sprint, con las columnas Por hacer, En curso, "
        "En revisión y Terminado, y el límite de trabajo en curso visible.",
    "Prototipo de la Pantalla de Venta":
        "Captura de la pantalla de venta del prototipo de alta fidelidad (o del sistema), con una venta de ejemplo.",
}


def exportar_pdf(docx):
    """Abre el .docx en Microsoft Word (macOS), actualiza campos (índice, numeración) y guarda PDF."""
    pdf = docx.with_suffix(".pdf")
    script = f'''
    tell application "Microsoft Word"
        activate
        open POSIX file "{docx}"
        repeat 60 times
            if (count of documents) > 0 then exit repeat
            delay 1
        end repeat
        delay 2
        set d to active document
        repeat with t in (get tables of contents of d)
            update t
        end repeat
        update fields of (text object of d)
        repeat with t in (get tables of contents of d)
            update t
        end repeat
        save d
        save as d file name (POSIX file "{pdf}" as string) file format format PDF
        close d saving no
    end tell'''
    subprocess.run(["osascript", "-e", script], check=True)
    return pdf


def main(args):
    SALIDA.mkdir(parents=True, exist_ok=True)
    import figuras
    for f in (figuras.valoracion, figuras.antes_despues, figuras.madurez, figuras.cumplimiento, figuras.riesgo, figuras.concurrencia):
        f()
    hechos = []
    solo_plantilla = "plantilla" in args
    ruta = SALIDA / "plantilla-informe-auditoria-apa7.docx"
    plantilla(auditoria).guardar(ruta)
    hechos.append(ruta)
    ruta = SALIDA / "plantilla-informe-desarrollo-apa7.docx"
    plantilla(desarrollo, aviso="Variante para la ruta de desarrollo: reutiliza el informe de Ingeniería de Software I (sus rutas "
              "proyecto/ y docs/plantillas/ son las del repositorio upeu271/271-SW1-corp-sales) y agrega las secciones de calidad de este "
              "curso: Aseguramiento de la Calidad del Proceso, Calidad del Producto y Autoevaluación de Madurez.").guardar(ruta)
    hechos.append(ruta)
    if not solo_plantilla:
        from caso import informe_caso
        ruta = SALIDA / "informe-caso-guia.docx"
        informe_caso().guardar(ruta)
        hechos.append(ruta)
    for r in hechos:
        print("escrito:", r.relative_to(RAIZ))
        if "--pdf" in args:
            print("pdf:", exportar_pdf(r).relative_to(RAIZ))


if __name__ == "__main__":
    main(sys.argv[1:])
