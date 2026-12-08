# Registro de hallazgos de la auditoría

| Campo | Valor |
|---|---|
| Producto | E-04 Hallazgos y plan de acción (entrada del informe final) |
| Fuentes | [Checklist de gestión](../09-auditoria/checklist-gestion.md) · [de ingeniería](../09-auditoria/checklist-ingenieria.md) · [del producto](../10-producto/checklist-producto.md) · [candidatos CH-01 a CH-07](../07-avance/reporte-avance-u2.md) |
| Datos | [`hallazgos.csv`](hallazgos.csv) · [`observaciones.csv`](observaciones.csv) · [`plan-accion.csv`](plan-accion.csv) · [`estado-matriz.csv`](estado-matriz.csv) |
| Comité de hallazgos | Los cinco integrantes del Equipo Faro, 21/06/2027; cada hallazgo se aprobó por consenso tras revisar su evidencia |
| Fecha | 23/06/2027 (semana 15) · Versión 1.0 |

## 1. Cómo se escribe un hallazgo

Cada hallazgo tiene cuatro elementos obligatorios (meta MC-14) y dos de apoyo:

| Elemento | Pregunta | Ejemplo (H-01) |
|---|---|---|
| **Condición** | ¿Qué encontramos? | 8 ventas registradas con stock 5 |
| **Criterio** | ¿Contra qué lo comparamos? | 25010 corrección funcional; DA-03 de SW1 |
| **Evidencia** | ¿Cómo lo puede comprobar otro? | `concurrencia.sh` y su CSV |
| **Impacto** | ¿Qué le pasa a Rosa si no se corrige? | Inventario que no cuadra con la caja |
| Causa | ¿Por qué ocurre? | Lectura y escritura del stock sin bloqueo |
| Riesgo | Probabilidad × impacto (1–5 cada uno) | 4 × 5 = 20, crítico |

**Hallazgo u observación:** es **hallazgo** si incumple un criterio con evidencia y tiene impacto en el objetivo del cliente; es
**observación** si la brecha es menor, no tiene impacto demostrado o la meta misma es discutible.

**Niveles de riesgo (exposición = P × I):** 🔴 crítico ≥ 15 · 🟠 alto 10–14 · 🟡 medio 5–9 · 🟢 bajo ≤ 4 (decisión del equipo auditor: usa la misma exposición P × I que el registro de riesgos del plan §6, que no definía niveles).

## 2. Hallazgos

| ID | Tipo | Hallazgo | P | I | Riesgo | Origen |
|---|---|---|:---:|:---:|:---:|---|
| H-01 | Producto | Ventas simultáneas venden más unidades de las que hay | 4 | 5 | 🔴 Crítico (20) | CH-04 |
| H-02 | Producto | Secretos versionados en un repositorio público | 4 | 5 | 🔴 Crítico (20) | CH-05 |
| H-03 | Producto | Las anulaciones no registran quién ni por qué, y el acta las declara conformes | 3 | 4 | 🟠 Alto (12) | CH-06 |
| H-04 | Proceso | No hay aseguramiento de la calidad independiente | 4 | 4 | 🔴 Crítico (16) | CH-01 |
| H-05 | Proceso | La revisión por pares declarada no se practica | 4 | 4 | 🔴 Crítico (16) | HP-I1 |
| H-06 | Proceso | La medición no tiene objetivos ni fichas, y sus datos no sirven para el ritmo | 3 | 3 | 🟡 Medio (9) | CH-02 |
| H-07 | Proceso | Los documentos de gestión no se mantienen alineados | 3 | 2 | 🟡 Medio (6) | CH-03 |
| H-08 | Proceso | Las acciones correctivas no se siguen hasta su cierre | 3 | 2 | 🟡 Medio (6) | HP-G4 |
| H-09 | Proceso | Las interfaces se describen solo desde el código y nadie las revisa | 3 | 2 | 🟡 Medio (6) | HP-I3 |

```mermaid
quadrantChart
    title Hallazgos por probabilidad e impacto
    x-axis Probabilidad baja --> Probabilidad alta
    y-axis Impacto bajo --> Impacto alto
    quadrant-1 Atender primero
    quadrant-2 Vigilar el impacto
    quadrant-3 Aceptar o planificar
    quadrant-4 Reducir la frecuencia
    H-01: [0.70, 0.90]
    H-02: [0.74, 0.86]
    H-03: [0.50, 0.70]
    H-04: [0.70, 0.70]
    H-05: [0.74, 0.66]
    H-06: [0.50, 0.50]
    H-07: [0.50, 0.30]
    H-08: [0.54, 0.26]
    H-09: [0.58, 0.22]
```

### H-01 · Ventas simultáneas venden más unidades de las que hay

| | |
|---|---|
| Condición | Con stock 5 y 8 ventas simultáneas de 1 unidad, se registran las 8 y el stock queda en 4 (5 de 5 rondas) |
| Criterio | ISO/IEC 25010:2023 Adecuación funcional, corrección funcional; decisión DA-03 de SW1; CMMI TS SP 3.1; MC-10 |
| Evidencia | proyecto/10-producto/concurrencia-in01d1.csv; acta-inspeccion-01.md (IN-01-D1); entrevista de ingeniería, pregunta 2 |
| Causa | descontarStock lee, compara y escribe el stock sin bloqueo ni control de versión; el escenario de dos cajas no se analizó ni se probó |
| Impacto | Ventas de productos inexistentes, inventario que no cuadra con la caja y decisiones de compra con datos falsos (necesidad N-03 de Rosa) |
| Riesgo | Probabilidad 4 × impacto 5 = **20 (crítico)** |

### H-02 · Secretos versionados en un repositorio público

| | |
|---|---|
| Condición | La rama semana-16 de LP2 contiene la clave privada keys/dev-private.pem y la contraseña 123456 en application-dev.yml |
| Criterio | ISO/IEC 25010:2023 Seguridad, confidencialidad; CMMI CM SP 3.2; MC-11 |
| Evidencia | Repositorio público upeu271/271-LP2-corp-sales (API de GitHub); evidencias-manuales.csv; entrevista de gestión, pregunta 5 |
| Causa | La auditoría de configuración revisa ramas y líneas base, no el contenido de los archivos |
| Impacto | Cualquiera puede firmar tokens válidos si esa clave llega a producción y conocer la contraseña de desarrollo |
| Riesgo | Probabilidad 4 × impacto 5 = **20 (crítico)** |

### H-03 · Las anulaciones no registran quién ni por qué, y el acta las declara conformes

| | |
|---|---|
| Condición | PATCH /api/v1/ventas/{id}/anular recibe solo el id; la interfaz no pide motivo; el acta de aceptación marca OE-4 ✅ |
| Criterio | ISO/IEC 25010:2023 Seguridad, responsabilidad; objetivo OE-4 del Charter de SW1; CMMI VAL SP 2.2 |
| Evidencia | VentaController.anular; venta-detalle.ts; SW1 10-integrador/acta-aceptacion.md |
| Causa | El requerimiento se validó con el resultado de 2 anulaciones y no con lo que el sistema guarda |
| Impacto | Una anulación indebida (por ejemplo, para cubrir un faltante de caja) no se puede rastrear |
| Riesgo | Probabilidad 3 × impacto 4 = **12 (alto)** |

### H-04 · No hay aseguramiento de la calidad independiente

| | |
|---|---|
| Condición | Ningún proceso ni producto fue evaluado por alguien distinto de su autor; no hay registro de no conformidades |
| Criterio | CMMI PPQA SP 1.1, 1.2, 2.1, 2.2; NTP-ISO/IEC 12207 7.2.3; MC-13 |
| Evidencia | checklist-gestion.md (PPQA: 2 NI, 2 PI); mapa de procesos 12207; entrevista de gestión, pregunta 1 |
| Causa | El equipo asumió que la sustentación del docente era el control de calidad |
| Impacto | Los defectos H-01 a H-03 llegaron a la aceptación sin que nadie los detectara |
| Riesgo | Probabilidad 4 × impacto 4 = **16 (crítico)** |

### H-05 · La revisión por pares declarada no se practica

| | |
|---|---|
| Condición | La Definición de Terminado exige un pull request aprobado por otro integrante; LP2 tiene 0 pull requests |
| Criterio | CMMI VER SP 2.1, 2.2, 2.3; ISO/IEC 29110 SI.4; MC-15 |
| Evidencia | checklist-ingenieria.md §4 (consulta a la API de GitHub); proceso-scrum.md §7 de SW1; entrevista de ingeniería, pregunta 1 |
| Causa | La regla se escribió para la sustentación, sin una herramienta que la obligue (protección de la rama main) |
| Impacto | IN-01-D1 se habría podido detectar en una revisión, como lo detectó la inspección IN-01 |
| Riesgo | Probabilidad 4 × impacto 4 = **16 (crítico)** |

### H-06 · La medición no tiene objetivos ni fichas, y sus datos no sirven para el ritmo

| | |
|---|---|
| Condición | Solo se miden velocidad y burndown; los indicadores del Charter no tienen datos; los 57 commits de LP2 ocurren en 8.6 horas |
| Criterio | CMMI MA SP 1.1–1.4, 2.1; NTP-ISO/IEC 12207 6.3.7 |
| Evidencia | reporte-metricas-proceso.md (OBS-01); checklist-gestion.md (MA: 3 PI); entrevista de gestión, pregunta 2 |
| Causa | Se midió lo que Scrum pide, sin derivar medidas de los objetivos |
| Impacto | El equipo no puede demostrar con datos si cumplió OE-1 (venta en ≤ 1 minuto) |
| Riesgo | Probabilidad 3 × impacto 3 = **9 (medio)** |

### H-07 · Los documentos de gestión no se mantienen alineados

| | |
|---|---|
| Condición | El Charter v1.3 cita 12 RF (la línea base tiene 13) y presupuesta un servidor en la nube descartado por DA-05 |
| Criterio | CMMI REQM SP 1.5; ISO/IEC 29110 PM.3 |
| Evidencia | acta-revision-01.md (RV-01-O1, RV-01-O2); entrevista de gestión, pregunta 3 |
| Causa | Los cambios aprobados (SC-002, DA-05) no tenían una lista de documentos afectados |
| Impacto | Un lector externo (financiador, nuevo integrante) planifica con datos que ya no valen |
| Riesgo | Probabilidad 3 × impacto 2 = **6 (medio)** |

### H-08 · Las acciones correctivas no se siguen hasta su cierre

| | |
|---|---|
| Condición | Las acciones de las retrospectivas no tienen responsable ni fecha; no hay registro de su cierre |
| Criterio | CMMI PMC SP 2.2, 2.3; ISO/IEC 29110 PM.3 |
| Evidencia | checklist-gestion.md (PMC SP 2.3 PI); entrevista de gestión, pregunta 4 |
| Causa | Se confía en la memoria de la siguiente retrospectiva |
| Impacto | Los mismos problemas pueden repetirse sin que nadie lo note |
| Riesgo | Probabilidad 3 × impacto 2 = **6 (medio)** |

### H-09 · Las interfaces se describen solo desde el código y nadie las revisa

| | |
|---|---|
| Condición | El contrato OpenAPI se genera del código; el formato de errores se corrigió tres veces |
| Criterio | CMMI TS SP 2.3, PI SP 2.1, 2.2; ISO/IEC 29110 SI.2 |
| Evidencia | checklist-ingenieria.md; reporte-metricas-proceso.md §3; entrevista de ingeniería, pregunta 3 |
| Causa | No hay criterios de diseño de la API ni revisión del contrato contra el frontend |
| Impacto | Errores que el usuario ve como mensajes genéricos o pantallas vacías |
| Riesgo | Probabilidad 3 × impacto 2 = **6 (medio)** |

## 3. Observaciones

| ID | Observación | Evidencia | Origen |
|---|---|---|---|
| O-01 | Cobertura de ramas 60.3 % frente a la meta de 70 % (MC-08) | checklist-producto.csv PR-13 | CH-07 |
| O-02 | Cinco clases con CBO > 20 frente a la meta de 2 (MC-06); son controladores y servicios que dependen de Spring | medicion-despues/clases.csv | MC-06 |
| O-03 | El registro de riesgos guarda solo el estado final, sin revisiones con fecha (PMC SP 1.3) | checklist-gestion.md | — |
| O-04 | Los diagramas de diseño no se actualizaron con el código final (TS SP 2.2) | checklist-ingenieria.md; entrevista de ingeniería, pregunta 4 | HP-I4 |

## 4. Estado final de la matriz de calidad

**7 de 15 metas se cumplen.** Las de producto mantienen el resultado de la semana 9 (4 de 8); las de proceso muestran que el
Equipo Puente gestiona y prueba bien, pero no asegura ni revisa.

| ID | Atributo | Meta | Resultado | Cumple | Evidencia |
|---|---|---|---|:---:|---|
| MC-01 | Cobertura de procesos 12207 | ≥ 70 % | 53 % | ❌ | mapa-procesos-12207.md |
| MC-02 | Validez de las métricas de proceso | 4 fichas reproducibles | 4 fichas; tiempos no válidos (OBS-01) | ✅ | fichas-metricas.md |
| MC-03 | Gestión del proyecto (29110 PM) | ≥ 80 % | 75 % | ❌ | checklist-gestion.md |
| MC-04 | Implementación del software (29110 SI) | ≥ 80 % | 67 % | ❌ | checklist-ingenieria.md |
| MC-05 | Mantenibilidad: complejidad | 0 métodos CC > 10 | 0 | ✅ | medicion-despues |
| MC-06 | Mantenibilidad: modularidad | ≤ 2 clases CBO > 20 | 5 | ❌ | medicion-despues |
| MC-07 | Mantenibilidad: duplicación | < 3 % | 0 % | ✅ | medicion-despues |
| MC-08 | Mantenibilidad: capacidad de prueba | ≥ 80 % / ≥ 70 % | 85.7 % / 60.3 % | ❌ | medicion-despues |
| MC-09 | Fiabilidad: ausencia de fallos | 0 pruebas fallidas | 0 | ✅ | medicion-despues |
| MC-10 | Corrección funcional | 0 defectos mayores | 1 (H-01) | ❌ | concurrencia-in01d1.csv |
| MC-11 | Seguridad: confidencialidad | 0 secretos | 2 (H-02) | ❌ | evidencias-manuales.csv |
| MC-12 | Seguridad: integridad | 0 SpotBugs alta | 0 | ✅ | medicion-despues |
| MC-13 | Gestión de nivel 2 (CMMI) | ≥ 70 % FI o LI | 79 % | ✅ | checklist-gestion.md |
| MC-14 | Calidad del informe | 100 % de hallazgos con 4 elementos | 9 de 9 en este registro; se verifica en el informe (S16) | 🟡 | hallazgos.csv |
| MC-15 | Ingeniería (CMMI) | ≥ 70 % FI o LI | 82 % | ✅ | checklist-ingenieria.md |
