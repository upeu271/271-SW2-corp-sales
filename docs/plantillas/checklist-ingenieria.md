# Plantilla · Checklist de auditoría de ingeniería

**Para qué sirve y cuándo se llena (semana 13).** Es el instrumento de la fase *Conducir* de SCAMPI para la **ingeniería** del proyecto:
caracteriza las 40 prácticas específicas de las cinco áreas de Ingeniería de CMMI-DEV v1.3 (RD, TS, PI, VER, VAL) con la escala FI, LI, PI, NI, NY,
y revisa 12 criterios del proceso de Implementación de Software (SI.1–SI.6) de la ISO/IEC 29110. Se llena en la semana 13, después del checklist
de gestión, y alimenta los hallazgos de la semana 15. En la **ruta de auditoría** se aplica al proyecto auditado; en la **ruta de desarrollo**,
es una autoauditoría de la ingeniería de tu propio proyecto.

## Instrucciones

1. Descarga los dos CSV sin caracterizar: [`checklist-ingenieria-cmmi.csv`](csv/checklist-ingenieria-cmmi.csv) (40 prácticas con su título del curso)
   y [`checklist-ingenieria-29110.csv`](csv/checklist-ingenieria-29110.csv) (SI-01 a SI-12). Guárdalos en `proyecto/09-auditoria/`.
2. Para cada práctica busca la evidencia en los artefactos **y en el código**. Escribe la ruta exacta. Un artefacto vale solo si es **producto
   de la práctica**: un proceso que dice «revisamos» no prueba que se revisó.
3. Caracteriza con `FI`, `LI`, `PI`, `NI` o `NY` (sin emojis ni texto extra en esa columna). Toda caracterización distinta de FI lleva una **debilidad**.
4. Antes de escribir NI, anota **dónde buscaste** (al menos dos lugares). Verifica al menos una práctica **declarada** con un comando reproducible
   y pega el comando y su salida en la sección 4.
5. Genera el resumen con el script del curso (rama `semana-13` del repositorio del curso), no a mano:
   `python3 herramientas/calidad/caracterizar.py proyecto/09-auditoria/checklist-ingenieria-cmmi.csv proyecto/09-auditoria/resumen-ingenieria-cmmi.csv`
6. Llena los criterios SI con `Sí`, `Parcial` o `No` y calcula el porcentaje de «Sí» para la fila de la 29110 SI de tu matriz de calidad.
7. Valida los hallazgos preliminares en una entrevista con la [plantilla del acta de entrevista](acta-entrevista.md) (preguntas abiertas).
8. Si corriges una caracterización, hazlo en un commit propio que diga qué evidencia nueva encontraste.

## Plantilla

```markdown
# Checklist de auditoría de ingeniería · CMMI (RD, TS, PI, VER, VAL) e ISO/IEC 29110 SI

| Campo | Valor |
|---|---|
| Plan | [Plan de auditoría](plan-auditoria.md) (SCAMPI clase C) |
| Criterios | CMMI-DEV v1.3: RD, TS, PI, VER, VAL (40 prácticas específicas) · ISO/IEC 29110-5-1-2 SI.1–SI.6 |
| Evidencia | <artefactos del proyecto (rama, carpeta)>, <código (repositorio, commit)> y entrevista del <dd/mm/aaaa> ([acta](entrevista-ingenieria.md)) |
| Datos | [`checklist-ingenieria-cmmi.csv`](checklist-ingenieria-cmmi.csv) · [`checklist-ingenieria-29110.csv`](checklist-ingenieria-29110.csv) · resumen con `caracterizar.py` |
| Auditores | <nombres> · revisó <nombre> |
| Fecha | <dd/mm/aaaa> (semana 13) · Versión <1.0> |

## 1. Resumen por área (CMMI)

| Área | FI | LI | PI | NI | % FI+LI | Estado |
|---|:---:|:---:|:---:|:---:|:---:|---|
| RD | <n> | <n> | <n> | <n> | <%> | <satisfecha / satisfecha con debilidades / no satisfecha> |
| TS | | | | | | |
| PI | | | | | | |
| VER | | | | | | |
| VAL | | | | | | |
| **Total** | | | | | **<%>** | |

**Meta <MC-xx> (≥ <meta> % de prácticas FI o LI): <%> → <✅ / ❌>.** <Patrón que esconde el promedio: qué áreas fallan y por qué.>

## 2. Detalle por práctica

### <Área>

| Práctica | Título (curso) | Caract. | Evidencia | Debilidad |
|---|---|:---:|---|---|
| SP <x.y> | <título> | <FI / LI / PI / NI / NY> | <ruta o enlace; si es NI, dónde se buscó> | <brecha; «—» si es FI> |

## 3. ISO/IEC 29110 · Implementación del Software (SI)

| ID | Actividad | Criterio | Cumple | Evidencia |
|---|:---:|---|:---:|---|
| SI-01 | SI.1 | <criterio> | <Sí / Parcial / No> | <evidencia> |

**Meta <MC-xx> (≥ <meta> % de criterios SI con evidencia): <n> de 12 = <%> → <✅ / ❌>.**

## 4. Verificación de una práctica declarada

<Qué declara el proyecto y dónde (archivo, sección).>

    <comando reproducible>
    # <salida>

<Conclusión: la práctica declarada dejó o no dejó evidencia.>

## 5. Hallazgos preliminares (para validar)

| ID | Hallazgo preliminar | Criterio | Evidencia | Validado en entrevista |
|---|---|---|---|:---:|
| HP-I1 | <sobre la práctica, no sobre personas> | <área y práctica; actividad SI> | <artefacto o comando> | <✅ / 🟡 / ❌> |
```

## Ejemplo lleno: caso guía

El [checklist de ingeniería del Equipo Faro](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-13/proyecto/09-auditoria/checklist-ingenieria.md)
(rama `semana-13`, Helena y Gabriel, revisó Fernanda, 11/06/2027, versión 1.0) audita el Sistema de Ventas del Equipo Puente con evidencia de SW1
(`semana-16`), del código de LP2 (`sistema-auditado/`) y de la [entrevista](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-13/proyecto/09-auditoria/entrevista-ingenieria.md)
del 09/06/2027.

| Área | FI | LI | PI | NI | % FI+LI | Estado |
|---|:---:|:---:|:---:|:---:|:---:|---|
| RD | 6 | 4 | 0 | 0 | 100 % | satisfecha con debilidades |
| TS | 4 | 3 | 1 | 0 | 88 % | no satisfecha |
| PI | 3 | 3 | 3 | 0 | 67 % | no satisfecha |
| VER | 5 | 0 | 0 | 3 | 62 % | no satisfecha |
| VAL | 4 | 1 | 0 | 0 | 100 % | satisfecha con debilidades |
| **Total** | **22** | **11** | **4** | **3** | **82 %** | |

- **MC-15** (≥ 70 % FI o LI): **82 % ✅**. **MC-04** (≥ 80 % de criterios SI): **8 de 12 = 67 % ❌** (SI-03, SI-04, SI-07 y SI-11 parciales).
- **Práctica declarada verificada (§4):** la Definición de Terminado de SW1 exige *pull requests* aprobados; la API de GitHub devuelve **0** en LP2.
  Por eso VER SP 2.1–2.3 quedan en NI.
- **Corrección documentada:** la primera versión afirmaba que no había especificación de la API; al encontrar el contrato OpenAPI generado con
  springdoc, el commit `c6828a3` pasó RD SP 2.3 a LI y PI SP 2.1 a PI (MC-15 de 80 % a 82 %).
- **Hallazgos preliminares:** HP-I1 sin revisiones por pares · HP-I2 stock no garantizado bajo concurrencia (DA-03, IN-01-D1) · HP-I3 interfaces descritas
  solo desde el código y sin revisión · HP-I4 diseño no actualizado con el código final (🟡).

Datos: [`checklist-ingenieria-cmmi.csv`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-13/proyecto/09-auditoria/checklist-ingenieria-cmmi.csv),
[`checklist-ingenieria-29110.csv`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-13/proyecto/09-auditoria/checklist-ingenieria-29110.csv) y
[`resumen-ingenieria-cmmi.csv`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-13/proyecto/09-auditoria/resumen-ingenieria-cmmi.csv).
