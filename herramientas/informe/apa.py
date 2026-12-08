"""Motor APA 7 (trabajos de estudiantes) sobre python-docx.

Define estilos reales de Word (Normal, Heading 1-5, etiquetas y títulos de tabla y figura,
referencias, instrucciones) y funciones para escribir el documento con ellos.
Fuente del formato: apastyle.apa.org (Paper format, Headings, Tables and figures, References).
"""
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Inches, Pt, RGBColor

FUENTE = "Times New Roman"
IDIOMA = "es-PE"
SANGRIA = Inches(0.5)  # 1.27 cm


# ---------------------------------------------------------------- utilidades XML
def _idioma(rpr):
    lang = rpr.find(qn("w:lang"))
    if lang is None:
        lang = OxmlElement("w:lang")
        rpr.append(lang)
    lang.set(qn("w:val"), IDIOMA)
    lang.set(qn("w:eastAsia"), IDIOMA)


def _fuente(style):
    style.font.name = FUENTE
    style.font.size = Pt(12)
    style.font.color.rgb = RGBColor(0, 0, 0)
    rpr = style.element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rfonts.set(qn(a), FUENTE)
    _idioma(rpr)


def _doble(pf, primera=None, izquierda=None, colgante=None):
    pf.line_spacing_rule = WD_LINE_SPACING.DOUBLE
    pf.space_before = Pt(0)
    pf.space_after = Pt(0)
    if primera is not None:
        pf.first_line_indent = primera
    if izquierda is not None:
        pf.left_indent = izquierda
    if colgante is not None:
        pf.left_indent = colgante
        pf.first_line_indent = -colgante


def _campo(parrafo, instr, texto="1"):
    """Inserta un campo de Word (PAGE, SEQ, TOC…) con un resultado provisional."""
    def r(tipo):
        run = parrafo.add_run()
        fc = OxmlElement("w:fldChar")
        fc.set(qn("w:fldCharType"), tipo)
        if tipo == "begin":
            fc.set(qn("w:dirty"), "true")
        run._r.append(fc)
        return run
    r("begin")
    run = parrafo.add_run()
    it = OxmlElement("w:instrText")
    it.set(qn("xml:space"), "preserve")
    it.text = f" {instr} "
    run._r.append(it)
    r("separate")
    res = parrafo.add_run(texto)
    r("end")
    return res


# ---------------------------------------------------------------- estilos
def crear_documento():
    doc = Document()
    # Página carta, márgenes de 1 pulgada (2.54 cm)
    s = doc.sections[0]
    s.page_width, s.page_height = Inches(8.5), Inches(11)
    for m in ("top_margin", "bottom_margin", "left_margin", "right_margin"):
        setattr(s, m, Inches(1))
    s.header_distance = s.footer_distance = Inches(0.5)

    st = doc.styles
    normal = st["Normal"]
    _fuente(normal)
    _doble(normal.paragraph_format, primera=SANGRIA)
    normal.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    normal.paragraph_format.widow_control = True

    # Títulos APA niveles 1 a 5
    niveles = {
        1: dict(centro=True, negrita=True, cursiva=False, sangria=None, enlinea=False),
        2: dict(centro=False, negrita=True, cursiva=False, sangria=None, enlinea=False),
        3: dict(centro=False, negrita=True, cursiva=True, sangria=None, enlinea=False),
        4: dict(centro=False, negrita=True, cursiva=False, sangria=SANGRIA, enlinea=True),
        5: dict(centro=False, negrita=True, cursiva=True, sangria=SANGRIA, enlinea=True),
    }
    for n, cfg in niveles.items():
        h = st[f"Heading {n}"]
        _fuente(h)
        h.font.bold = cfg["negrita"]
        h.font.italic = cfg["cursiva"]
        pf = h.paragraph_format
        _doble(pf, primera=cfg["sangria"] or Inches(0))
        pf.left_indent = Inches(0)
        pf.alignment = WD_ALIGN_PARAGRAPH.CENTER if cfg["centro"] else WD_ALIGN_PARAGRAPH.LEFT
        pf.keep_with_next = True
        pf.page_break_before = False

    def nuevo(nombre, base="Normal", tipo=WD_STYLE_TYPE.PARAGRAPH):
        try:
            return st[nombre]
        except KeyError:
            e = st.add_style(nombre, tipo)
            if tipo == WD_STYLE_TYPE.PARAGRAPH:
                e.base_style = st[base]
            e.quick_style = True
            return e

    # Portada
    for nombre, negrita in (("Portada título", True), ("Portada dato", False)):
        e = nuevo(nombre)
        e.font.bold = negrita
        _doble(e.paragraph_format, primera=Inches(0))
        e.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER

    # Sin sangría (resumen, palabras clave, notas)
    e = nuevo("Sin sangría")
    _doble(e.paragraph_format, primera=Inches(0))

    # Rótulo centrado en negrita (Resumen, Referencias, Apéndice, Contenido)
    e = nuevo("Rótulo de sección")
    e.font.bold = True
    _doble(e.paragraph_format, primera=Inches(0))
    e.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    e.paragraph_format.keep_with_next = True

    # Tablas y figuras: número (negrita) y título (cursiva), arriba
    e = nuevo("Número de tabla o figura")
    e.font.bold = True
    _doble(e.paragraph_format, primera=Inches(0))
    e.paragraph_format.keep_with_next = True
    e = nuevo("Título de tabla o figura")
    e.font.italic = True
    _doble(e.paragraph_format, primera=Inches(0))
    e.paragraph_format.keep_with_next = True
    e = nuevo("Nota de tabla o figura")
    _doble(e.paragraph_format, primera=Inches(0))
    e = nuevo("Celda de tabla")
    _doble(e.paragraph_format, primera=Inches(0))
    e.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    e.paragraph_format.space_before = Pt(3)
    e.paragraph_format.space_after = Pt(3)
    e.font.size = Pt(11)
    e = nuevo("Figura")
    _doble(e.paragraph_format, primera=Inches(0))
    e.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    e.paragraph_format.keep_with_next = True

    # Referencias con sangría francesa de 1.27 cm
    e = nuevo("Referencia")
    _doble(e.paragraph_format, colgante=SANGRIA)

    # Instrucciones de la plantilla (se borran al entregar)
    e = nuevo("Instrucción de plantilla")
    e.font.italic = True
    e.font.size = Pt(11)
    e.font.color.rgb = RGBColor(0x1F, 0x4E, 0x79)
    pf = e.paragraph_format
    pf.line_spacing_rule = WD_LINE_SPACING.SINGLE
    pf.space_before = Pt(4)
    pf.space_after = Pt(4)
    pf.first_line_indent = Inches(0)
    pf.left_indent = Inches(0.25)
    ppr = e.element.get_or_add_pPr()
    bdr = OxmlElement("w:pBdr")
    izq = OxmlElement("w:left")
    for k, v in (("w:val", "single"), ("w:sz", "18"), ("w:space", "8"), ("w:color", "1F4E79")):
        izq.set(qn(k), v)
    bdr.append(izq)
    ppr.append(bdr)
    shd = OxmlElement("w:shd")
    for k, v in (("w:val", "clear"), ("w:color", "auto"), ("w:fill", "EAF1F8")):
        shd.set(qn(k), v)
    ppr.append(shd)

    # Lista con viñetas a doble espacio
    lb = st["List Bullet"]
    _fuente(lb)
    _doble(lb.paragraph_format)
    lb.paragraph_format.first_line_indent = None
    ln = st["List Number"]
    _fuente(ln)
    _doble(ln.paragraph_format)
    ln.paragraph_format.first_line_indent = None

    # TOC: estilos de índice
    for n in (1, 2, 3):
        try:
            t = st[f"TOC {n}"]
        except KeyError:
            t = st.add_style(f"TOC {n}", WD_STYLE_TYPE.PARAGRAPH)
            t.base_style = normal
        _fuente(t)
        _doble(t.paragraph_format, primera=Inches(0), izquierda=Inches(0.25 * (n - 1)))

    # Encabezado: solo número de página arriba a la derecha (sin running head)
    hdr = s.header
    p = hdr.paragraphs[0]
    p.style = st["Sin sangría"]
    p.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    _campo(p, "PAGE", "1")
    return doc


# ---------------------------------------------------------------- escritura
class Informe:
    def __init__(self):
        self.doc = crear_documento()
        self.n_tabla = 0
        self.n_figura = 0

    # Texto con **negrita** y *cursiva* mínimas
    def _runs(self, p, texto):
        import re
        partes = re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*)", texto)
        for parte in partes:
            if not parte:
                continue
            if parte.startswith("**"):
                p.add_run(parte[2:-2]).bold = True
            elif parte.startswith("*"):
                p.add_run(parte[1:-1]).italic = True
            else:
                p.add_run(parte)
        return p

    def parrafo(self, texto, estilo="Normal"):
        return self._runs(self.doc.add_paragraph(style=estilo), texto)

    def titulo(self, texto, nivel=1):
        if nivel in (4, 5):
            # APA: el título va en línea con el párrafo; se usa el separador de estilo de Word
            # (marca de párrafo oculta) para que el índice lo reconozca.
            p = self.doc.add_paragraph(style=f"Heading {nivel}")
            p.add_run(texto if texto.endswith(".") else texto + ".")
            ppr = p._p.get_or_add_pPr()
            rpr = ppr.find(qn("w:rPr"))
            if rpr is None:
                rpr = OxmlElement("w:rPr")
                ppr.append(rpr)
            for tag in ("w:vanish", "w:specVanish"):
                rpr.append(OxmlElement(tag))
            return p
        return self.doc.add_paragraph(texto, style=f"Heading {nivel}")

    def en_linea(self, titulo, texto, nivel=4):
        """Título de nivel 4 o 5 seguido del texto del párrafo en la misma línea."""
        self.titulo(titulo, nivel)
        p = self.doc.add_paragraph(style="Normal")
        p.paragraph_format.first_line_indent = Inches(0)
        p.add_run(" ")
        return self._runs(p, texto)

    def instruccion(self, texto):
        return self.parrafo(texto, "Instrucción de plantilla")

    def vinetas(self, items, estilo="List Bullet"):
        for i in items:
            self._runs(self.doc.add_paragraph(style=estilo), i)

    def salto(self):
        self.doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

    def rotulo(self, texto, salto=True):
        p = self.doc.add_paragraph(texto, style="Rótulo de sección")
        p.paragraph_format.page_break_before = salto
        return p

    def _rotulo_numerado(self, tipo, titulo):
        p = self.doc.add_paragraph(style="Número de tabla o figura")
        p.add_run(f"{tipo} ")
        n = self.n_tabla if tipo == "Tabla" else self.n_figura
        _campo(p, f"SEQ {tipo} \\* ARABIC", str(n))
        self.doc.add_paragraph(titulo, style="Título de tabla o figura")

    def tabla(self, titulo, encabezados, filas, nota=None, anchos=None):
        self.n_tabla += 1
        self._rotulo_numerado("Tabla", titulo)
        t = self.doc.add_table(rows=1 + len(filas), cols=len(encabezados))
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        t.autofit = True
        self._bordes_apa(t)
        for j, h in enumerate(encabezados):
            c = t.rows[0].cells[j]
            c.paragraphs[0].style = self.doc.styles["Celda de tabla"]
            c.paragraphs[0].add_run(h).bold = True
        for i, fila in enumerate(filas, start=1):
            for j, v in enumerate(fila):
                c = t.rows[i].cells[j]
                c.paragraphs[0].style = self.doc.styles["Celda de tabla"]
                self._runs(c.paragraphs[0], str(v))
        # repetir encabezado si la tabla cruza de página
        trpr = t.rows[0]._tr.get_or_add_trPr()
        th = OxmlElement("w:tblHeader")
        th.set(qn("w:val"), "true")
        trpr.append(th)
        if anchos:
            for fila in t.rows:
                for j, w in enumerate(anchos):
                    fila.cells[j].width = Cm(w)
        if nota:
            self.nota(nota)
        else:
            self.doc.add_paragraph(style="Sin sangría")
        return t

    def nota(self, texto):
        p = self.doc.add_paragraph(style="Nota de tabla o figura")
        p.add_run("Nota.").italic = True
        p.add_run(" ")
        self._runs(p, texto)

    def figura(self, titulo, imagen=None, nota=None, ancho_cm=15.5, marcador=None):
        """Figura APA. Si no hay imagen, deja un marcador rotulado con lo que hay que capturar."""
        self.n_figura += 1
        self._rotulo_numerado("Figura", titulo)
        if imagen:
            p = self.doc.add_paragraph(style="Figura")
            p.add_run().add_picture(str(imagen), width=Cm(ancho_cm))
        else:
            t = self.doc.add_table(rows=1, cols=1)
            t.alignment = WD_TABLE_ALIGNMENT.CENTER
            c = t.rows[0].cells[0]
            c.width = Cm(ancho_cm)
            self._borde_marcador(t)
            p = c.paragraphs[0]
            p.style = self.doc.styles["Celda de tabla"]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.add_run("[ Insertar imagen aquí ]").bold = True
            if marcador:
                q = c.add_paragraph(style="Celda de tabla")
                q.alignment = WD_ALIGN_PARAGRAPH.CENTER
                q.add_run(marcador).italic = True
        if nota:
            self.nota(nota)
        else:
            self.doc.add_paragraph(style="Sin sangría")

    @staticmethod
    def _bordes_apa(tabla):
        """Solo líneas horizontales: arriba, bajo el encabezado y abajo; sin verticales."""
        tblpr = tabla._tbl.tblPr
        b = OxmlElement("w:tblBorders")
        for lado, val in (("top", "single"), ("left", "nil"), ("bottom", "single"), ("right", "nil"),
                          ("insideH", "nil"), ("insideV", "nil")):
            e = OxmlElement(f"w:{lado}")
            e.set(qn("w:val"), val)
            if val != "nil":
                e.set(qn("w:sz"), "8")
                e.set(qn("w:color"), "000000")
            b.append(e)
        tblpr.append(b)
        for c in tabla.rows[0].cells:
            tcpr = c._tc.get_or_add_tcPr()
            cb = OxmlElement("w:tcBorders")
            bot = OxmlElement("w:bottom")
            bot.set(qn("w:val"), "single")
            bot.set(qn("w:sz"), "8")
            bot.set(qn("w:color"), "000000")
            cb.append(bot)
            tcpr.append(cb)

    @staticmethod
    def _borde_marcador(tabla):
        tblpr = tabla._tbl.tblPr
        b = OxmlElement("w:tblBorders")
        for lado in ("top", "left", "bottom", "right"):
            e = OxmlElement(f"w:{lado}")
            e.set(qn("w:val"), "dashed")
            e.set(qn("w:sz"), "8")
            e.set(qn("w:color"), "7F7F7F")
            b.append(e)
        tblpr.append(b)

    def referencias(self, refs):
        self.rotulo("Referencias")
        for r in sorted(refs, key=lambda x: x.lower()):
            self.parrafo(r, "Referencia")

    def indice(self):
        self.rotulo("Contenido")
        p = self.doc.add_paragraph(style="Sin sangría")
        _campo(p, 'TOC \\o "1-3" \\h \\z \\u',
               "Haz clic derecho aquí y elige «Actualizar campo» para generar el índice.")

    def guardar(self, ruta):
        self.doc.core_properties.language = IDIOMA
        self.doc.save(str(ruta))
