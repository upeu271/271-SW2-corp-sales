# Plantilla · Registro de hallazgos

**Para qué sirve y cuándo se llena (semana 15).** Las auditorías de las semanas 12 a 14 dejan prácticas caracterizadas, criterios
incumplidos y candidatos a hallazgo. El registro de hallazgos los **consolida**: cada hallazgo con su condición, su criterio, su
evidencia y su impacto (los cuatro elementos obligatorios), más la causa y el riesgo (probabilidad × impacto). También separa lo que no
alcanza a ser hallazgo (**observaciones**) y cierra el estado de la matriz de calidad. Es la entrada directa del informe final de la
semana 16 y del [plan de acción](plan-accion.md). Sirve en las **dos rutas**: en auditoría registras los hallazgos del sistema auditado;
en desarrollo, los de la auditoría que otro equipo (o un integrante independiente) hizo de tu propio proyecto.

## Instrucciones

1. Copia la plantilla a `proyecto/11-hallazgos/hallazgos.md` y el [CSV vacío](csv/hallazgos.csv) a `proyecto/11-hallazgos/hallazgos.csv`.
2. Parte de tus candidatos (CH-xx), de las prácticas PI o NI de tus checklists y de cada meta **incumplida** de tu matriz de calidad.
   Cada uno termina como hallazgo, como observación o con una razón escrita para descartarlo.
3. Escribe la **condición** con hechos y cifras («8 ventas con stock 5»), no con adjetivos («el sistema es inseguro»).
4. El **criterio** es algo que otro puede consultar: una práctica CMMI, un proceso de la 12207, una actividad de la 29110, una
   subcaracterística de la 25010, un objetivo del Charter del equipo auditado o una meta de tu matriz.
5. La **evidencia** debe permitir que otra persona repita la comprobación: ruta del archivo, comando, consulta o pregunta de la entrevista.
6. El **impacto** responde «¿qué le pasa al cliente si no se corrige?». La **causa** explica por qué ocurre (no repite la condición).
7. Califica probabilidad e impacto de 1 a 5 y multiplica. Usa una escala de niveles **escrita antes** de calificar
   (en el caso guía: crítico ≥ 15, alto 10–14, medio 5–9, bajo ≤ 4) y ordena la tabla por exposición.
8. Escribe hallazgos sobre **prácticas y artefactos**, nunca sobre personas. Apruébalos en un comité (todos los auditores) y anota la fecha.

## Plantilla

```markdown
# Registro de hallazgos de la auditoría

| Campo | Valor |
|---|---|
| Fuentes | <checklists de las semanas 12 a 14, candidatos CH-xx> |
| Datos | [`hallazgos.csv`](hallazgos.csv) · [`observaciones.csv`](observaciones.csv) · [`estado-matriz.csv`](estado-matriz.csv) |
| Comité de hallazgos | <integrantes>, <dd/mm/aaaa>; <cómo se aprobó cada hallazgo> |
| Fecha | <dd/mm/aaaa> (semana 15) · Versión <1.0> |

**Escala de riesgo (exposición = P × I):** crítico ≥ <15> · alto <10–14> · medio <5–9> · bajo ≤ <4>.

## Hallazgos

| ID | Tipo | Hallazgo | P | I | Riesgo | Origen |
|---|---|---|:---:|:---:|:---:|---|
| H-<NN> | <Producto/Proceso> | <título en una línea> | <1–5> | <1–5> | <nivel (P × I)> | <CH-xx, práctica o meta> |

### H-<NN> · <título>

| | |
|---|---|
| Condición | <qué se encontró, con cifras> |
| Criterio | <norma, práctica, objetivo o meta que no se cumple> |
| Evidencia | <archivo, comando o entrevista que otro puede repetir> |
| Causa | <por qué ocurre> |
| Impacto | <qué le pasa al cliente si no se corrige> |
| Riesgo | Probabilidad <P> × impacto <I> = **<P × I> (<nivel>)** |

## Observaciones

| ID | Observación | Evidencia | Origen |
|---|---|---|---|
| O-<NN> | <brecha menor, sin impacto demostrado o con un criterio discutible> | <evidencia> | <origen> |

## Estado final de la matriz de calidad

**<n> de <total> metas se cumplen.**

| ID | Atributo | Meta | Resultado | Cumple | Evidencia |
|---|---|---|---|:---:|---|
| MC-<NN> | <atributo> | <meta> | <resultado> | <✅/❌/🟡> | <archivo> |
```

El CSV vacío tiene estas columnas: `id, tipo, titulo, condicion, criterio, evidencia, causa, impacto, probabilidad, impacto_nivel,
exposicion, nivel_riesgo, origen`. Para las observaciones usa un CSV aparte con `id, observacion, evidencia, origen`.

## Ejemplo lleno: caso guía

Resumen fiel del [registro de hallazgos del Equipo Faro](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-15/proyecto/11-hallazgos/hallazgos.md)
y su [CSV](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-15/proyecto/11-hallazgos/hallazgos.csv) (rama `semana-15`, 23/06/2027;
comité de hallazgos del 21/06/2027 con los cinco auditores).

| ID | Tipo | Hallazgo | P | I | Riesgo |
|---|---|---|:---:|:---:|:---:|
| H-01 | Producto | Ventas simultáneas venden más unidades de las que hay | 4 | 5 | 🔴 Crítico (20) |
| H-02 | Producto | Secretos versionados en un repositorio público | 4 | 5 | 🔴 Crítico (20) |
| H-04 | Proceso | No hay aseguramiento de la calidad independiente | 4 | 4 | 🔴 Crítico (16) |
| H-05 | Proceso | La revisión por pares declarada no se practica | 4 | 4 | 🔴 Crítico (16) |
| H-03 | Producto | Las anulaciones no registran quién ni por qué, y el acta las declara conformes | 3 | 4 | 🟠 Alto (12) |
| H-06 | Proceso | La medición no tiene objetivos ni fichas, y sus datos no sirven para el ritmo | 3 | 3 | 🟡 Medio (9) |
| H-07 a H-09 | Proceso | Documentos de gestión desalineados · acciones correctivas sin cierre · interfaces sin revisión | 3 | 2 | 🟡 Medio (6) |

Así queda escrito un hallazgo completo:

| | H-01 · Ventas simultáneas venden más unidades de las que hay |
|---|---|
| Condición | Con stock 5 y 8 ventas simultáneas de 1 unidad, se registran las 8 y el stock queda en 4 (5 de 5 rondas) |
| Criterio | ISO/IEC 25010:2023 adecuación funcional, corrección funcional; decisión DA-03 de SW1; CMMI TS SP 3.1; meta MC-10 |
| Evidencia | `proyecto/10-producto/concurrencia-in01d1.csv`; acta de inspección IN-01 (IN-01-D1); entrevista de ingeniería, pregunta 2 |
| Causa | `descontarStock` lee, compara y escribe el stock sin bloqueo ni control de versión; el escenario de dos cajas no se analizó ni se probó |
| Impacto | Ventas de productos inexistentes e inventario que no cuadra con la caja |
| Riesgo | 4 × 5 = **20 (crítico)** |

Además hay cuatro observaciones (O-01 cobertura de ramas 60.3 % frente a 70 %; O-02 cinco clases con CBO > 20 frente a 2; O-03 registro de
riesgos sin historial de revisiones; O-04 diagramas de diseño desactualizados) y el estado final de la matriz: **7 de 15 metas se cumplen**.
