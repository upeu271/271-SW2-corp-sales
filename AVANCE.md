# Avance

Estado del trabajo para poder retomarlo si la sesión se interrumpe. Una semana está **completa** cuando tiene rama publicada,
guía, explicación interactiva, meditación y verificación (build estricto, consola sin errores, ancho de celular y tema oscuro).

| Semana | Rama | Guía | Interactiva | Meditación | Verificada |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 1 | ✅ | ✅ | ✅ | ✅ | ✅ |
| 2 | ✅ | ✅ | ✅ | ✅ | ✅ |
| 3 | ✅ | ✅ | ✅ | ✅ | ✅ |
| 4 | ✅ | ✅ | ✅ | ✅ | ✅ |
| 5 | ✅ | ✅ | ✅ | ✅ | ✅ |
| 6 | ✅ | ✅ | ✅ | ✅ | ✅ |
| 7 | ✅ | ✅ | ✅ | ✅ | ✅ |
| 8 | ✅ | ✅ | ✅ | ✅ | ✅ |
| 9 | ✅ | ✅ | ✅ | ✅ | ✅ |
| 10 | ✅ | ✅ | ✅ | ✅ | ✅ |
| 11 | ✅ | ✅ | ✅ | ✅ | ✅ |
| 12 | ✅ | ✅ | ✅ | ✅ | ✅ |
| 13 | ✅ | ✅ | ✅ | ✅ | ✅ |
| 14 | ✅ | ✅ | ✅ | ✅ | ✅ |
| 15 | ✅ | ✅ | ✅ | ✅ | ✅ |
| 16 | ✅ | ✅ | ✅ | ✅ | ✅ |

## Base

- [x] Repositorio local creado y enlazado por SSH a `git@github.com:upeu271/271-SW2-corp-sales.git`
- [x] Sistema auditado copiado (LP2 `semana-16`, `c74c651`) y compilando: 104 pruebas unitarias + 20 de integración pasan
- [x] Herramientas de medición reproducibles (`herramientas/medicion/medir.sh` e `historial.py`)
- [x] Infraestructura del sitio y publicación inicial
- [x] Semanas 1 a 16: ramas acumulativas publicadas, guías, explicaciones interactivas, meditaciones y plantillas
- [x] Informe APA 7 (`.docx`): plantilla de auditoría, variante de desarrollo y caso guía, generados con script
- [ ] PDF del informe: pendiente de exportar con Word (ver Incidencias en `DECISIONES.md`)

## Resumen final (08/12/2026)

### Ramas publicadas en `origin`

`main`, `gh-pages` (sitio, lo publica el workflow) y `semana-01` a `semana-16`, acumulativas: cada una contiene la anterior
y agrega los artefactos de esa semana en `proyecto/`. Ninguna se publicó con `--force` ni se borró.

### Árbol de archivos nuevos

```text
.github/workflows/deploy.yml        compila MkDocs y publica en gh-pages
curso/generar.mjs                   llena los bloques gen de guías, README, índice, calendario y navegación
docs/
  curso/sesiones/semana-01..16-*.md 16 guías (14 secciones; evaluación en 5, 10, 15 y 16)
  curso/meditaciones/semana-01..16.md
  curso/fuentes.md                  datos verificados de normas y bibliografía
  interactivo/semana-01..16/        explicaciones interactivas (HTML) + assets/ (curso.js, curso.css, calendario.js)
  plantillas/*.md, plantillas/csv/  plantillas con ejemplo del caso y checklists CSV (UTF-8 con BOM)
  plantillas/informe/               plantilla-informe-auditoria-apa7.docx, plantilla-informe-desarrollo-apa7.docx,
                                    informe-caso-guia.docx y README (uso y errores frecuentes de APA 7)
herramientas/
  medicion/                         medir.sh, historial.py, pom.xml de herramientas, Oracle de medición (puerto 1522)
  calidad/                          priorizar.py, valorar.py, caracterizar.py
  auditoria/                        concurrencia.sh, frontend.sh
  informe/                          generar_informe.py, apa.py, secciones*.py, caso.py, figuras.py
  verificar/revisar-html.sh         capturas claro/oscuro a 375 y 1280 px y consola
proyecto/                           (en las ramas semana-NN y en main) 00-equipo … 12-cierre
sistema-auditado/                   instantánea de LP2 semana-16 + prueba de auditoría VentaConcurrenciaAuditoria
README.md (SVG animado), DECISIONES.md, AVANCE.md, PLAN.md
```

### Decisiones tomadas

Están en `DECISIONES.md` (D01–D31), cada una con qué, por qué y cómo revertirla. Las de mayor efecto:
- D07–D08: claves de LP2 no copiadas; la contraseña de desarrollo se deja como objeto auditado.
- D24: la prueba de concurrencia no entra en la suite del Equipo Puente.
- D26: escala de riesgo P × I.
- D28–D30: informe generado con script, convenciones APA en español y variante de desarrollo.
- D31: dos errores del caso convertidos en ejercicio de la semana 15.

### Pendientes marcados

La tabla «Pendientes» de `DECISIONES.md` agrupa las 33 marcas `PENDIENTE:`. Son de cuatro tipos:
- textos de normas de pago por contrastar;
- detalles de CMMI v1.3 y V3.0;
- dos datos bibliográficos;
- reglas del sílabo (puntajes y tiempos).

Además falta exportar los PDF del informe: cierra Word y ejecuta `python3 herramientas/informe/generar_informe.py --pdf`.

### Qué activar en la configuración de GitHub Pages

1. **Settings → Pages → Build and deployment → Source: «Deploy from a branch»**, rama **`gh-pages`**, carpeta **`/ (root)`**.
2. **Settings → Actions → General → Workflow permissions: «Read and write permissions»**. El workflow `deploy.yml` hace push a `gh-pages`
   con el `GITHUB_TOKEN`.
3. Opcional: **Enforce HTTPS** (activado por defecto en `github.io`).

El sitio queda en `https://upeu271.github.io/271-SW2-corp-sales/`.

