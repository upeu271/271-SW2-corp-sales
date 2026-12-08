# Plantilla · Mapeo del proyecto a CMMI

**Para qué sirve y cuándo se llena (semana 11).** Antes de auditar práctica por práctica, conviene saber dónde mirar. El mapeo a CMMI-DEV v1.3
ubica el proceso del proyecto en las **áreas de proceso** de tu alcance, enlaza la evidencia que ya conoces, da una **estimación preliminar**
por área (fuerte, media o débil) con su argumento y aplica la regla por etapas para decir qué nivel de madurez se **alcanzaría**. Se llena en la
semana 11 y es la entrada de los checklists de gestión (semana 12) e ingeniería (semana 13). En la **ruta de auditoría** mapeas al equipo
auditado; en la **ruta de desarrollo**, a tu propio equipo, al menos en las siete áreas de nivel 2.

## Instrucciones

1. Copia la plantilla a `proyecto/08-madurez-cmmi/mapeo-cmmi.md` y el [CSV vacío](csv/mapeo-cmmi.csv) a `proyecto/08-madurez-cmmi/mapeo-cmmi.csv`.
2. Fija el **alcance** con las filas de madurez de tu matriz de calidad. Usa los nombres y siglas del [glosario del curso](../curso/fuentes.md) y la
   categoría correcta (REQM es de **Gestión de Proyectos**, nivel 2).
3. Escribe qué busca cada área **con tus palabras**. No copies texto del modelo: solo los títulos de metas y prácticas de fuentes §4(d), traducidos.
4. Enlaza **al menos una evidencia** por área, o escribe «ninguna». No rellenes un hueco con una evidencia que no produce esa práctica.
5. Estima cada área: 🟢 fuerte, 🟡 media o 🔴 débil. Toda estimación que no sea fuerte lleva un **argumento con fuente**. Marca ➖ las áreas que no aplican, con la razón.
6. Concluye con la **regla por etapas**: el nivel 2 exige todas las áreas de nivel 2; el 3, además, todas las de nivel 3. No escribas un nivel «oficial»:
   solo SCAMPI clase A produce *ratings*.
7. Llena la tabla de **evidencias a pedir** (auditoría) o de **acciones de fortalecimiento** (desarrollo) para cada área media o débil.
8. Completa la tabla de equivalencias con CMMI V3.0 y deja `PENDIENTE:` donde no puedas verificar.

## Plantilla

```markdown
# Mapeo del proyecto a CMMI-DEV v1.3

| Campo | Valor |
|---|---|
| Modelo | CMMI for Development v1.3 (CMU/SEI-2010-TR-033): 22 áreas de proceso, niveles de madurez 1 a 5 |
| Alcance (matriz de calidad) | <MC-NN: áreas de nivel 2> · <MC-NN: áreas de Ingeniería> |
| Objeto | <proyecto evaluado y dónde está su evidencia> |
| Ruta | <Auditoría / Desarrollo> |
| Elaborado por | <nombre> · revisado por <nombre> |
| Fecha | <dd/mm/aaaa> (semana 11) · Versión <1.0> |

> Estimación **preliminar por área** con la evidencia conocida. La caracterización por práctica (FI, LI, PI, NI, NY) se hace en las semanas 12 a 14.

## 1. Nivel objetivo y áreas que no aplican

<Qué nivel se evalúa y por qué. Áreas que no aplican, con su razón (por ejemplo, SAM si no hay proveedores).>

## 2. Áreas de nivel 2

| Área | Categoría | Qué busca (con nuestras palabras) | Evidencia conocida | Estimación | Argumento |
|---|---|---|---|:---:|---|
| REQM Gestión de Requerimientos | Gestión de Proyectos | <...> | [<archivo>](<enlace>) | <🟢/🟡/🔴> | <fuente> |
| PP Planificación del Proyecto | Gestión de Proyectos | <...> | <...> | <...> | <...> |
| PMC Monitoreo y Control del Proyecto | Gestión de Proyectos | <...> | <...> | <...> | <...> |
| SAM Gestión de Acuerdos con Proveedores | Gestión de Proyectos | <...> | <...> | <... o ➖> | <...> |
| CM Gestión de Configuración | Soporte | <...> | <...> | <...> | <...> |
| PPQA Aseguramiento de la Calidad del Proceso y del Producto | Soporte | <...> | <...> | <...> | <...> |
| MA Medición y Análisis | Soporte | <...> | <...> | <...> | <...> |

## 3. Áreas de Ingeniería (nivel 3)

| Área | Qué busca | Evidencia conocida | Estimación | Argumento |
|---|---|---|:---:|---|
| RD Desarrollo de Requerimientos | <...> | <...> | <...> | <...> |
| TS Solución Técnica | <...> | <...> | <...> | <...> |
| PI Integración de Producto | <...> | <...> | <...> | <...> |
| VER Verificación | <...> | <...> | <...> | <...> |
| VAL Validación | <...> | <...> | <...> | <...> |

## 4. Evidencias a pedir (auditoría) o acciones de fortalecimiento (desarrollo)

| Área | Meta o práctica que preocupa | Artefacto que pediremos / acción | Pregunta de entrevista (para quién) / responsable y fecha |
|---|---|---|---|
| <área> | <SG o SP con su título del curso> | <...> | <...> |

## 5. Equivalencias con CMMI V3.0

| v1.3 | V3.0 | Nota |
|---|---|---|
| REQM + RD | RDM Desarrollo y Gestión de Requerimientos | |
| TS · PI | TS · PI | |
| VER + VAL | VV Verificación y Validación; PR Revisiones entre pares | |
| <otras áreas de tu alcance> | <... o PENDIENTE: ...> | |

## 6. Conclusión preliminar

<Áreas fuertes y débiles; qué nivel se alcanzaría con la regla por etapas y qué área lo impide; qué se verificará en las semanas 12 a 14.>
```

## Ejemplo lleno: caso guía

Resumen fiel del [mapeo del Equipo Faro](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-11/proyecto/08-madurez-cmmi/mapeo-cmmi.md)
(rama `semana-11`, 26/05/2027, versión 1.0; elaboró Helena, revisó Fernanda). Alcance: MC-13 (REQM, PP, PMC, CM, PPQA, MA) y MC-15 (RD, TS, PI, VER, VAL).
La evidencia está en el repositorio de SW1 del Equipo Puente, rama `semana-16`.

| Área | Evidencia conocida (resumen) | Estimación |
|---|---|:---:|
| REQM | Matriz de requerimientos con trazabilidad; registro de cambios SC-001 a SC-003 | 🟢 Alta |
| PP | Charter con EDT, hitos, presupuesto y riesgos; plan OpenUP; planning poker | 🟢 Alta, con la inconsistencia RV-01-O2 (presupuesto de nube) |
| PMC | Métricas de Sprint con burndown y velocidad; riesgos con estado | 🟡 Media: sin historial de revisiones de riesgos con fecha |
| CM | Líneas base, plan de GCS, auditoría de configuración AC-01 a AC-16; Git en LP2 | 🟢 Alta |
| PPQA | Ninguna revisión independiente (mapa 12207: 7.2.3 sin evidencia) | 🔴 Baja |
| MA | Velocidad y burndown; ninguna ficha de métrica; OBS-01 | 🟡 Media-baja |
| SAM | El proyecto no tiene proveedores | ➖ No aplica |
| RD | Entrevista, problema, matriz con criterios de aceptación | 🟢 Alta |
| TS | Documento de arquitectura con DA-01 a DA-06; código de LP2 | 🟡 Media: diseño detallado documentado después de construir |
| PI | Docker Compose, CI de LP2, 20 pruebas de integración | 🟢 Alta |
| VER | 104 pruebas unitarias y 20 de integración; sin registros de revisión del código | 🟡 Media |
| VAL | Sprint Review con la patrocinadora; reporte de pruebas; acta de aceptación | 🟢 Alta |

**Equivalencias V3.0:** REQM + RD → RDM; TS → TS; PI → PI; VER + VAL → VV y PR; niveles 1 a 5 → 0 a 5; SCAMPI A, B, C → *CMMI Appraisal Method*.
`PENDIENTE:` la correspondencia de PP, PMC, CM, PPQA y MA requiere la guía oficial de ISACA.

**Conclusión:** prácticas de nivel 2 fuertes en requerimientos, planificación y configuración, débiles en PPQA y MA. Con una sola área claramente débil,
el nivel 2 **no se alcanzaría**: el nivel lo limita el área más débil, no el promedio. Las semanas 12 a 14 lo verifican práctica por práctica.
