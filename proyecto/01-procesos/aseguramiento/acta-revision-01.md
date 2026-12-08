# Acta de revisión RV-01 · Project Charter del Sistema de Ventas

| Campo | Valor |
|---|---|
| Tipo | Revisión técnica de un documento de gestión (ISO/IEC 12207:2008, 7.2.6 Revisión del software) |
| Artefacto revisado | [Project Charter v1.3](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/04-charter/project-charter.md) del Equipo Puente (SW1, rama `semana-16`) |
| Instrumento | [Checklist de aseguramiento](checklist-aseguramiento.md), ítems de documento (CA-01 a CA-07 y CA-12) |
| Fecha y duración | 24/03/2027 · 40 minutos |
| Participantes | Helena (conduce), Julia (registra), Fernanda (revisora) |
| Autor del artefacto | Equipo Puente (no participa: la revisión es de auditoría, no de autor) |

## 1. Resultado por ítem

| Ítem | Valoración | Evidencia |
|---|---|---|
| CA-01 Versión y fecha | ✅ Cumple | Encabezado: «Versión 1.3 — corrige porcentajes, calendario de Sprints y plan de comunicación…» |
| CA-02 Responsable y revisor | ✅ Cumple | §14 Aprobación con firma de la patrocinadora |
| CA-03 Secciones completas | ✅ Cumple | 16 secciones, de Propósito a Marco de trabajo Scrum |
| CA-04 Cifras coinciden con su fuente | ❌ No cumple | §4 dice «los **12 RF** y 7 RNF de la línea base LB-01.1», pero la [matriz de requerimientos](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/02-requerimientos/matriz-requerimientos.csv) vigente tiene **13 RF** y 7 RNF |
| CA-05 No contradice otro artefacto | ❌ No cumple | §9 presupuesta «Servidor en la nube (4 meses), 4 × S/ 60», pero la decisión DA-05 del [documento de arquitectura](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/07-arquitectura/documento-arquitectura.md) eligió un **servidor local** por el riesgo R-05 |
| CA-06 Trazabilidad | 🟡 Parcial | Cada objetivo OE-1 a OE-5 se traza a una necesidad y a requerimientos; la observación CA-04 indica que hay un RF vigente que no está en ninguna línea de la tabla de objetivos |
| CA-07 Criterios medibles | ✅ Cumple | Indicadores con valor: «≤ 1 min», «0 ventas con stock insuficiente», «≤ 10 min», «100 %», «350 productos» |
| CA-12 Sin datos sensibles | ✅ Cumple | Solo nombres de pila de personas ficticias |

## 2. Observaciones

| ID | Observación | Ítem | Severidad | Acuerdo |
|---|---|---|---|---|
| RV-01-O1 | El alcance cita 12 RF cuando la línea base vigente tiene 13 | CA-04 | Menor | Pedir al Equipo Puente que actualice §4 y traza el RF faltante a un objetivo |
| RV-01-O2 | El presupuesto no refleja la decisión DA-05 (servidor local) | CA-05 | Mayor: el costo y el riesgo de operación cambian | Pedir la versión 1.4 del Charter con el costo del servidor local y su respaldo |
| RV-01-O3 | El objetivo OE-2 («**0** ventas registradas con stock insuficiente») no tiene una prueba que lo verifique en condiciones de **ventas simultáneas** (3 cajas) | CA-07 | Mayor | Verificarlo en el código: se programa la inspección [IN-01](acta-inspeccion-01.md) |

## 3. Decisión

**Aceptado con observaciones.** Las tres observaciones pasan al registro de la auditoría; RV-01-O3 dispara una inspección del código.

## 4. Lección para el equipo auditor

Una revisión encuentra **inconsistencias entre documentos** en minutos porque compara cifras con su fuente. No demuestra que el sistema
cumpla un objetivo: para eso hace falta mirar el código o probarlo (inspección, semana 2; mediciones, Unidad 2).
