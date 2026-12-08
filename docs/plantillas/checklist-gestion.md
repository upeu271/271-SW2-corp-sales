# Plantilla · Checklist de auditoría de gestión (CMMI nivel 2 e ISO/IEC 29110 PM)

**Para qué sirve y cuándo se llena (semana 12).** Es el instrumento de la fase 2 de SCAMPI para la **gestión del proyecto**: caracteriza cada
práctica específica de las seis áreas de nivel 2 de CMMI-DEV v1.3 (REQM, PP, PMC, CM, PPQA y MA: 48 prácticas) con la escala FI, LI, PI, NI, NY,
y revisa 12 criterios de la Gestión del Proyecto (PM) de la ISO/IEC 29110. Su resumen por área responde las metas de madurez y de gestión de la
matriz de calidad, y sus prácticas débiles se convierten en **hallazgos preliminares** que se validan en la entrevista. En la **ruta de auditoría**
se aplica al proyecto auditado; en la **ruta de desarrollo**, al propio.

## Instrucciones

1. Descarga los CSV vacíos: [CMMI, 48 prácticas](csv/checklist-gestion-cmmi.csv) y [29110 PM, 12 criterios](csv/checklist-gestion-29110.csv)
   (UTF-8 con BOM, separados por comas). Guárdalos en `proyecto/09-auditoria/`.
2. En el CSV de CMMI, la columna `evidencia_esperada` te orienta (es una explicación del curso, no el texto del modelo). Llena `caracterizacion`
   (solo FI, LI, PI, NI o NY), `evidencia` (ruta o enlace al artefacto, o la pregunta del acta) y `debilidad` (obligatoria si no es FI; «—» si es FI).
3. Ejecuta el resumen con el script del caso guía (necesita las columnas `area` y `caracterizacion`; falla si alguna celda queda vacía):
   `python3 herramientas/calidad/caracterizar.py proyecto/09-auditoria/checklist-gestion-cmmi.csv proyecto/09-auditoria/resumen-gestion-cmmi.csv`
4. En el CSV de 29110, valora cada criterio con **Sí / Parcial / No** y la evidencia. Calcula el porcentaje de «Sí».
5. Copia los resúmenes al documento y escribe, en la misma frase, el porcentaje global **y** cuántas áreas quedan satisfechas.
6. Agrupa las prácticas débiles en 3 a 6 hallazgos preliminares y llévalos a la entrevista de validación.

## Plantilla

```markdown
# Checklist de auditoría de gestión · CMMI nivel 2 e ISO/IEC 29110 PM

| Campo | Valor |
|---|---|
| Plan | [Plan de auditoría](plan-auditoria.md) (SCAMPI clase <C>) |
| Criterios | CMMI-DEV v1.3: REQM, PP, PMC, CM, PPQA, MA (48 prácticas específicas) · ISO/IEC 29110-5-1-2 PM.1–PM.4 |
| Evidencia | <repositorio, rama y carpeta auditados> y entrevistas del <fecha> ([acta](entrevista-gestion.md)) |
| Datos | [`checklist-gestion-cmmi.csv`](checklist-gestion-cmmi.csv) · [`checklist-gestion-29110.csv`](checklist-gestion-29110.csv) · resumen con `<comando>` |
| Auditores | <nombres> · revisó <nombre> |
| Fecha | <dd/mm/aaaa> (semana 12) · Versión <1.0> |

## 1. Resumen por área (CMMI)

| Área | FI | LI | PI | NI | % FI+LI | Estado |
|---|:---:|:---:|:---:|:---:|:---:|---|
| REQM | <n> | <n> | <n> | <n> | <%> | <estado> |
| PP | | | | | | |
| PMC | | | | | | |
| CM | | | | | | |
| PPQA | | | | | | |
| MA | | | | | | |
| **Total** | | | | | **<%>** | |

**Meta <MC-xx> (<meta>): <resultado> → <✅/❌>.** <Cuántas áreas quedan satisfechas y cuál es la peor.>

## 2. Detalle por práctica

### <Área>

| Práctica | Título (curso) | Caract. | Evidencia | Debilidad |
|---|---|:---:|---|---|
| SP <x.y> | <título> | <FI/LI/PI/NI/NY> | <ruta o enlace> | <brecha, o —> |

## 3. ISO/IEC 29110 · Gestión del Proyecto (PM)

| ID | Actividad | Criterio | Cumple | Evidencia |
|---|:---:|---|:---:|---|
| PM-01 | PM.1 | <criterio> | <Sí/Parcial/No> | <evidencia> |

**Meta <MC-xx> (<meta>): <n> de 12 = <%> → <✅/❌>.** <En qué actividad están los incumplimientos.>

## 4. Hallazgos preliminares de gestión (para validar)

| ID | Hallazgo preliminar | Criterio | Evidencia | Validado en entrevista |
|---|---|---|---|:---:|
| HP-G1 | <brecha, sobre prácticas y no sobre personas> | <área y SP> | <artefacto> | <✅ / 🟡 / ❌> |
```

## Ejemplo lleno: caso guía

El [checklist de gestión del Equipo Faro](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-12/proyecto/09-auditoria/checklist-gestion.md)
(rama `semana-12`, Fernanda y Helena, revisó Julia, 04/06/2027) caracteriza las 48 prácticas con evidencia del repositorio de SW1 (rama `semana-16`).
Sus datos están en [`checklist-gestion-cmmi.csv`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-12/proyecto/09-auditoria/checklist-gestion-cmmi.csv)
y el resumen lo genera `caracterizar.py`:

| Área | FI | LI | PI | NI | % FI+LI | Estado |
|---|:---:|:---:|:---:|:---:|:---:|---|
| REQM | 3 | 1 | 1 | 0 | 80 % | no satisfecha |
| PP | 10 | 3 | 1 | 0 | 93 % | no satisfecha |
| PMC | 6 | 3 | 1 | 0 | 90 % | no satisfecha |
| CM | 6 | 1 | 0 | 0 | 100 % | satisfecha con debilidades |
| PPQA | 0 | 0 | 2 | 2 | 0 % | no satisfecha |
| MA | 1 | 4 | 3 | 0 | 62 % | no satisfecha |
| **Total** | **26** | **12** | **8** | **2** | **79 %** | |

- **MC-13** (≥ 70 % FI o LI): 79 % → ✅. Pero solo CM queda satisfecha (con debilidades) y PPQA tiene 0 %.
- **MC-03** (≥ 80 % de criterios PM con evidencia, [`checklist-gestion-29110.csv`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-12/proyecto/09-auditoria/checklist-gestion-29110.csv)):
  9 de 12 = 75 % → ❌. PM-08 y PM-09 parciales y PM-10 sin evidencia, todos en PM.3 Evaluación y control.
- **Hallazgos preliminares:** HP-G1 sin aseguramiento independiente (PPQA), HP-G2 medición sin objetivos ni fichas (MA), HP-G3 documentos de gestión
  desalineados (REQM SP 1.5), HP-G4 acciones correctivas sin seguimiento hasta el cierre (PMC SP 2.2–2.3, solo con afirmación) y HP-G5 auditoría de
  configuración que no revisa el contenido (CM SP 3.2).
