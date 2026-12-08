# Plantilla · Checklist de auditoría del producto (ISO/IEC 25010)

**Para qué sirve y cuándo se llena (semana 14).** Convierte las metas de producto de tu matriz de calidad y los candidatos a hallazgo pendientes
en **criterios auditables** del software entregado (backend, frontend y proceso de pruebas), cada uno con su subcaracterística de la
ISO/IEC 25010:2023, su resultado (sí, no o parcial) y una **evidencia que otro puede repetir**. Es la evidencia de producto de la fase
«Conducir» de tu auditoría (SCAMPI clase C) y alimenta la consolidación de hallazgos de la semana 15. En la **ruta de desarrollo** auditas tu
propio producto contra las metas que prometiste.

## Instrucciones

1. Copia la plantilla a `proyecto/10-producto/checklist-producto.md` y el [CSV sin evaluar](csv/checklist-producto.csv) a
   `proyecto/10-producto/checklist-producto.csv`. El CSV manda: el `.md` resume y explica.
2. Escribe una fila por cada meta de **producto** de tu matriz de calidad y una por cada candidato a hallazgo de producto. Agrega criterios del
   frontend o de la interfaz, aunque la matriz no los tuviera.
3. Redacta cada criterio para que se conteste con **sí o no** mirando una evidencia. Usa los nombres en español del
   [glosario del curso](../curso/fuentes.md) para la característica y la subcaracterística.
4. Para cada criterio busca la evidencia más fuerte: **revisión** (archivo y línea), **herramienta** (comando y archivo de salida) o
   **reproducción** (prueba, script y CSV). Si una evidencia depende de la fecha (por ejemplo, `npm audit`), escribe la fecha.
5. Marca `Sí`, `No` o `Parcial`. Un parcial **no** suma como cumplido. Toda fila que no sea `Sí` lleva la brecha en la evidencia.
6. Resume por característica, y cierra con la tabla de candidatos: cuáles pasan a **hallazgo** y cuáles quedan como **observación**, con la razón.
7. Pide que lo revise alguien que no armó el checklist ni escribió el código evaluado.

## Plantilla

````markdown
# Checklist de auditoría del producto · ISO/IEC 25010:2023

| Campo | Valor |
|---|---|
| Plan | <enlace a tu plan de auditoría> (SCAMPI clase C; evidencia del producto) |
| Criterios | Metas de producto de la matriz de calidad (<MC-xx a MC-yy>) y candidatos <CH-xx a CH-yy> |
| Evidencia nueva | «archivo CSV de la reproducción» («script que la genera») · «resumen del frontend» («script que lo genera») |
| Evidencia previa | <medición, valoración u otros artefactos de semanas anteriores> |
| Datos | `checklist-producto.csv` |
| Auditores | <nombres> · revisó <nombre> |
| Fecha | <dd/mm/aaaa> (semana 14) · Versión <1.0> |

## 1. Resultado

**<n> de <N> criterios se cumplen (<%>).** <Dónde están los incumplimientos y con qué resultado anterior coinciden.>

| Característica | Criterios que se cumplen |
|---|:---:|
| <Adecuación funcional> | <x de y> |
| <Fiabilidad> | <x de y> |
| <Seguridad> | <x de y> |
| <Mantenibilidad> | <x de y> |
| <Eficiencia de desempeño> | <x de y> |

## 2. Detalle

| ID | Componente | Subcaracterística | Criterio | Cumple | Evidencia | Matriz o candidato |
|---|---|---|---|:---:|---|---|
| PR-01 | <Backend · Frontend · Proceso de pruebas> | <Característica: subcaracterística> | <criterio que se contesta con sí o no> | <✅ · ❌ · 🟡> | <archivo, comando o prueba; brecha si no cumple> | <MC-xx, CH-xx o —> |
| PR-02 | <…> | <…> | <…> | <…> | <…> | <…> |

## 3. Reproducción de <ID del defecto>

<Qué encontró la inspección leyendo el código y qué hipótesis se probó.>

```bash
<comando que reproduce el defecto y escribe el CSV>
```

| Ronda | <columnas del CSV de resultados> |
|:---:|---|
| 1 | <…> |

**Lectura:** <qué significa el resultado para el negocio; si es sistemático u ocasional>.

## 4. Candidatos a hallazgo: estado al cierre de la semana 14

| Candidato | Resultado de la auditoría del producto | Pasa a la semana 15 |
|---|---|:---:|
| <CH-xx descripción> | <qué se confirmó y con qué evidencia> | <✅ Hallazgo · 🟡 Observación · retirado> |
````

CSV de la tabla de detalle: [`csv/checklist-producto.csv`](csv/checklist-producto.csv) (columnas
`id,componente,caracteristica,subcaracteristica,criterio,cumple,evidencia,matriz_o_candidato`; trae criterios de ejemplo sin evaluar:
cámbialos por los de tu matriz).

## Ejemplo lleno: caso guía

Resumen fiel del [checklist del producto del Equipo Faro](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-14/proyecto/10-producto/checklist-producto.md)
(rama `semana-14`, versión 1.0 del 18/06/2027; auditaron Iván y Gabriel, revisó Helena; datos en
[`checklist-producto.csv`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-14/proyecto/10-producto/checklist-producto.csv)).

**Resultado: 14 de 20 criterios se cumplen (70 %).** El frontend cumple sus 7 criterios; los incumplimientos están en el backend y en el
proceso de pruebas.

| Característica | Se cumplen | Criterios que no se cumplen |
|---|:---:|---|
| Adecuación funcional | 1 de 2 | PR-01 ventas simultáneas no respetan el stock (MC-10, CH-04) |
| Fiabilidad | 3 de 4 | PR-04 sin prueba de ventas concurrentes en la suite del equipo (CH-04) |
| Seguridad | 5 de 7 | PR-06 clave privada y contraseña versionadas (MC-11, CH-05) · PR-07 anulación sin usuario ni motivo (CH-06) |
| Mantenibilidad | 4 de 6 | PR-11 5 clases con CBO > 20 (MC-06) · PR-13 parcial: ramas 60.3 % frente a 70 % (MC-08, CH-07) |
| Eficiencia de desempeño | 1 de 1 | — (bundle inicial 353.65 kB con aviso a 400 kB) |

Evidencia más fuerte: la reproducción de IN-01-D1 con `herramientas/auditoria/concurrencia.sh`, que dejó
[`concurrencia-in01d1.csv`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-14/proyecto/10-producto/concurrencia-in01d1.csv):
5 de 5 rondas con 8 ventas de 1 unidad sobre stock 5, stock final 4 y 7 unidades sin descontar. La evidencia del frontend salió de
`herramientas/auditoria/frontend.sh` (24 archivos y 126 pruebas en verde, Prettier correcto, `npm audit` con 0 avisos el 08/12/2026).

Decisión de candidatos: **CH-04, CH-05 y CH-06 pasan a hallazgo**; **CH-07 queda como observación**, porque su riesgo real (el escenario sin
prueba) ya está en CH-04.
