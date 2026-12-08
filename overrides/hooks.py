"""Ajustes de MkDocs para que un mismo .md se vea igual en GitHub y en el sitio.

GitHub interpreta Markdown dentro de <details>; Python-Markdown solo lo hace si el
bloque lleva markdown="1" (extensión md_in_html). Este hook lo agrega al compilar,
así las guías quedan limpias en el repositorio.
"""
import re

_DETAILS = re.compile(r"<details(?![^>]*\bmarkdown=)([^>]*)>")


def on_page_markdown(markdown, page, config, files):
    return _DETAILS.sub(r'<details markdown="1"\1>', markdown)
