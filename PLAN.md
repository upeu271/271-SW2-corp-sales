# Plan de trabajo · Ingeniería de Software II (SW2)

## 1. Qué se reutiliza de los repositorios de referencia

Se leyeron `upeu271/271-LP2-corp-sales` (rama `main` y ramas `semana-01` a `semana-16`) y `upeu271/271-SW1-corp-sales`
(rama `main` y ramas `semana-NN`). **SW1 es el modelo más cercano**: también es un curso de artefactos, con MkDocs Material.

| Elemento | De dónde | Decisión en SW2 |
|---|---|---|
| `mkdocs.yml`, `overrides/main.html`, `overrides/hooks.py` (pone `markdown="1"` a `<details>`), `requirements.txt` | SW1 | **Tal cual**, cambiando nombre, URL y menú |
| `.github/workflows/deploy.yml` (MkDocs → `gh-pages` con commit normal, sin `--force`, con `generar.mjs --check`) | SW1 | **Tal cual** |
| `curso/calendario.json` + `curso/generar.mjs` (índice, README, portada, menú, bloques de cada guía, `calendario.js`) | SW1 | **Adaptados**: textos del curso, 1 h autónoma, competencia general, columna «Dimensión del carácter» en el índice de meditaciones |
| `docs/interactivo/assets/curso.css` y `curso.js` (tema, progreso en `localStorage` con `try/catch`, recorrido, quiz, pestañas, listas ordenables) | SW1 | **Reutilizados** con el prefijo `sw2-sales:` |
| `docs/interactivo/index.html` (portada con mapa de 16 semanas y progreso) | SW1 | **Adaptada** |
| Formato de guía con bloques `<!-- gen:encabezado/meditacion/ruta/enlaces -->` y 14 secciones | SW1 | **Mismo formato**, contenido nuevo |
| Meditaciones `docs/curso/meditaciones/semana-NN.md` (solo la referencia bíblica) | SW1 | **Mismo formato** + línea «Dimensión del carácter» |
| `herramientas/informe/` (python-docx, estilos APA 7, recuadros de instrucciones, exportación a PDF con Word) | SW1 | **Adaptado** al informe de auditoría; se agrega la variante de desarrollo |
| `README.md` con insignias, botón de simulación, `recorrido.svg` animado y tabla generada | SW1 | **Mismo estilo**, recorrido 12207/29110 → 25010 → CMMI → SCAMPI → informe |
| Ramas `semana-NN` acumulativas que solo tocan `proyecto/` | SW1 | **Misma convención**; aquí también tocan `sistema-auditado/` (refactorización de la semana 8) |
| Código `sales-backend`, `sales-frontend`, `deploy` | LP2 `semana-16` | **Copiado** a `sistema-auditado/` (objeto de la auditoría); ver `sistema-auditado/ORIGEN.md` |
| Artefactos de gestión del Sistema de Ventas (Charter, backlog, actas, cambios, pruebas) | SW1 `semana-16` | **No se copian**: se citan como **evidencia** de la auditoría (enlaces a la rama de SW1) |
| Sitio Jekyll de LP2 (`_config.yml`, `Gemfile`, `pages.yml`) | LP2 | **No aplica**: el encargo pide MkDocs Material |
| `docs/proyecto-sello/`, sílabo de LP2, `PLANTILLA.md` | LP2 | **No aplica** |
| `docs/curso/fuentes.md` (fuentes verificadas) | SW1 | **Mismo propósito**, con las normas de SW2 |

### Inconsistencias encontradas en las referencias (no replicadas)

1. LP2 publica con **Jekyll** en `main`, pero sus ramas `semana-NN` conservan un `mkdocs.yml` antiguo con marcadores `{{...}}`. SW2 usa MkDocs (como SW1).
2. LP2 **versiona una clave privada RSA** de desarrollo (`sales-backend/src/main/resources/keys/dev-private.pem`). No se copió; se genera con `herramientas/medicion/preparar-claves.sh` y es un hallazgo de la auditoría.
3. El historial de LP2 tiene sus 57 commits en **8.6 horas** del 07/12/2026, aunque el plan es de 16 semanas: las métricas de tiempo del proceso no son válidas. Se usa como caso de «métrica engañosa» (semana 2) y como hallazgo (semana 15).
4. SW1 dejó `__pycache__/` y un archivo temporal de Word (`~$antilla-informe-apa7.docx`) en su árbol de trabajo; aquí `.gitignore` los excluye.

## 2. Ramas

- `main`: infraestructura, material del curso (guías, interactivos, plantillas, informe) y el caso guía final (se fusiona cada `semana-NN` verificada).
- `semana-01` … `semana-16`: nacen del commit base (sistema auditado + herramientas) y son acumulativas. Solo cambian `proyecto/` y, desde la semana 8, `sistema-auditado/sales-backend/`.

## 3. Árbol objetivo

```text
proyecto/                          # caso guía: auditoría de calidad y madurez del Sistema de Ventas
  README.md                        # estado del caso en la rama
  00-equipo/                       # S1 acta del equipo auditor
  01-procesos/                     # S1 mapa de procesos 12207 · S2 métricas e instrumentos de aseguramiento
  02-gestion-29110/                # S3 enunciado de trabajo y plan del proyecto (PM)
  03-charter/                      # S4 proceso SI y Project Charter con matriz de calidad · S5 versión corregida
  04-modelo-calidad/               # S6 modelo de calidad 25010 y priorización
  05-codigo/                       # S7 niveles, mediciones e inventario de code smells · S8 refactorización y deuda técnica
  06-evaluacion/                   # S9 valoración y resultados · S10 avance integrado
  07-madurez/                      # S11 mapeo CMMI
  08-auditoria/                    # S12–S15 plan, checklists, entrevistas, hallazgos
  09-informe/                      # S16 informe consolidado y guion
sistema-auditado/                  # código auditado (instantánea de LP2)
herramientas/medicion/             # medir.sh, historial.py y reglas
herramientas/informe/              # generador del informe APA 7 (.docx y .pdf) y de sus figuras
curso/                             # calendario.json y generar.mjs
docs/                              # sitio: guías, meditaciones, interactivos, plantillas, informe
```

## 4. Caso guía

- **Organización auditada:** *Minimarket El Puente* (ficticia, la misma de SW1); patrocinadora: Rosa, gerente.
- **Proyecto auditado:** el Sistema de Ventas. Evidencia de **producto**: `sistema-auditado/` (código, pruebas, CI). Evidencia de **gestión**: los artefactos de SW1. Evidencia de **proceso de construcción**: el historial de git de LP2.
- **Equipo auditor (ficticio):** *Equipo Faro*: Fernanda (auditora líder), Gabriel (métricas y herramientas), Helena (procesos 12207/29110), Iván (producto 25010) y Julia (documentación y APA). Solo nombres de pila.
- **Ruta del caso guía:** auditoría. Las guías explican también la ruta de desarrollo.

| Semana | Artefactos nuevos o modificados en `proyecto/` |
|:---:|---|
| 1 | Acta del equipo auditor; mapa de procesos del ciclo de vida (12207) del Sistema de Ventas |
| 2 | Métricas de proceso (fichas + datos reales del historial de LP2); checklist de aseguramiento; actas de revisión e inspección |
| 3 | Enunciado de trabajo de la auditoría; plan del proyecto (29110 PM) |
| 4 | Proceso de desarrollo según 29110 SI; Project Charter con matriz de calidad |
| 5 | Observaciones de la evaluación; Charter v1.1; guion de sustentación |
| 6 | Modelo de calidad 25010:2023 del caso; priorización por pares |
| 7 | Niveles de métricas; medición «antes»; inventario de code smells |
| 8 | Formato y criterios de valoración; 3 refactorizaciones reales (RF-01 a RF-03) con medición «después»; registro de deuda técnica |
| 9 | Mediciones tomadas; valoración por característica; documento de resultados |
| 10 | Reporte de avance integrado U2 |
| 11 | Mapeo a niveles de madurez y áreas de Ingeniería de CMMI |
| 12 | Plan de auditoría, guía de entrevista, checklist de gestión (29110 PM) lleno |
| 13 | Checklist de ingeniería (29110 SI) lleno |
| 14 | Checklist del producto (25010) con mantenibilidad |
| 15 | Registro de hallazgos con impacto y riesgo; plan de acción |
| 16 | Informe final consolidado y guion de sustentación |

## 5. Orden de ejecución

1. Estructura base, herramientas de medición y publicación inicial.
2. Semana 1 completa (rama, guía, HTML, meditación, verificación, push).
3. Artefactos del caso de las semanas 2 a 16, una rama a la vez (con mediciones reales).
4. Guías, HTML y meditaciones de las semanas 2 a 16 (en paralelo, con revisión de cada entrega).
5. Plantillas e informe APA 7.
6. Verificación final y resumen en `AVANCE.md`.

Estado al 08/12/2026: los pasos 1 a 6 están hechos; solo falta exportar los PDF del informe (paso 5).

## 6. Vacíos encontrados

- No hay `mkdocs`, `pandoc` ni LibreOffice instalados: MkDocs se instala en un entorno virtual temporal; el PDF se exporta con Microsoft Word (instalado). Al cierre, Word no respondió a la automatización (diálogo abierto) y el PDF quedó pendiente.
- La máquina tiene JDK 17 por defecto; el sistema necesita **JDK 21** (instalado) y la herramienta CK necesita **JDK 25+** (hay JDK 26).
- Las pruebas de integración necesitan Oracle: se usa un contenedor desechable en el puerto 1522 para no tocar el Oracle de desarrollo de LP2 (puerto 1521, en uso).
- El texto de las normas ISO/IEC y del modelo CMMI es de pago: se verifican nombres y estructura en fuentes oficiales públicas; lo que no se pueda verificar queda como `PENDIENTE:`.
