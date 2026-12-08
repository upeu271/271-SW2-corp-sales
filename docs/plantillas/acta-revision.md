# Plantilla · Acta de revisión

**Para qué sirve y cuándo se llena (semana 2).** El acta deja el registro de una **revisión**: una reunión breve en la que dos o más personas
aplican el checklist de aseguramiento a un artefacto (casi siempre un documento) y anotan, con evidencia, lo que cumple y lo que no. Es
evidencia de 7.2.6 Revisión del software y de 7.2.3 Aseguramiento de la calidad (ISO/IEC 12207:2008). Se llena por primera vez en la semana 2
y cada vez que se revise un artefacto importante (Charter, requerimientos, arquitectura, informe). En la **ruta de auditoría** revisas los
artefactos del proyecto auditado; en la **ruta de desarrollo**, los tuyos antes de aprobarlos, con un revisor que no sea el autor.

## Instrucciones

1. Copia la plantilla a `proyecto/01-procesos/aseguramiento/acta-revision-NN.md` (una por revisión, numeradas RV-01, RV-02…).
2. Enlaza la **versión exacta** del artefacto revisado (rama o commit), no solo su nombre.
3. Usa solo los ítems del checklist que aplican al artefacto; para cada uno escribe la valoración y la **evidencia** (cita breve o enlace).
4. Cada «No cumple» o «Parcial» se vuelve una observación con severidad (Mayor · Menor · Trivial) y un **acuerdo** concreto.
5. Cierra con una decisión: **Aceptado** · **Aceptado con observaciones** · **Rechazado** (se revisa de nuevo).
6. Duración recomendada: 30 a 60 minutos. Si hace falta mirar el código para responder un ítem, no lo adivines: programa una inspección.

## Plantilla

```markdown
# Acta de revisión RV-<NN> · <artefacto revisado>

| Campo | Valor |
|---|---|
| Tipo | <Revisión técnica / de gestión> (ISO/IEC 12207:2008, 7.2.6 Revisión del software) |
| Artefacto revisado | [<nombre y versión>](<enlace a la rama o commit>) |
| Instrumento | Checklist de aseguramiento, ítems <CA-NN a CA-NN> |
| Fecha y duración | <dd/mm/aaaa> · <minutos> |
| Participantes | <nombre> (conduce), <nombre> (registra), <nombre> (revisor) |
| Autor del artefacto | <nombre o equipo; si participa o no, y por qué> |

## 1. Resultado por ítem

| Ítem | Valoración | Evidencia |
|---|---|---|
| CA-<NN> <criterio> | <✅ Cumple / 🟡 Parcial / ❌ No cumple / ➖ No aplica> | <cita o enlace que lo demuestra> |

## 2. Observaciones

| ID | Observación | Ítem | Severidad | Acuerdo |
|---|---|---|---|---|
| RV-<NN>-O1 | <hecho observado, sin juicios sobre personas> | CA-<NN> | <Mayor / Menor / Trivial> | <qué se pide, a quién y para cuándo> |

## 3. Decisión

**<Aceptado / Aceptado con observaciones / Rechazado>.** <qué pasa con cada observación; si alguna dispara una inspección>

## 4. Lección para el equipo

<qué aprendimos sobre el artefacto o sobre el instrumento>
```

## Ejemplo lleno: caso guía

Resumen fiel del [acta RV-01 del Equipo Faro](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-02/proyecto/01-procesos/aseguramiento/acta-revision-01.md)
(rama `semana-02`). Revisión técnica del [Project Charter v1.3](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/04-charter/project-charter.md)
del Equipo Puente, el 24/03/2027, en 40 minutos, con Helena (conduce), Julia (registra) y Fernanda (revisora). El autor no participó porque
es una revisión de auditoría. Se usaron los ítems de documento CA-01 a CA-07 y CA-12.

| Ítem | Valoración | Evidencia resumida |
|---|---|---|
| CA-01, CA-02, CA-03, CA-07, CA-12 | ✅ Cumple | Versión 1.3, aprobación de la patrocinadora, 16 secciones, indicadores con valor, sin datos sensibles |
| CA-04 Cifras coinciden con su fuente | ❌ No cumple | El Charter cita 12 RF; la matriz vigente tiene 13 RF y 7 RNF |
| CA-05 No contradice otro artefacto | ❌ No cumple | Presupuesta un servidor en la nube; la decisión DA-05 eligió un servidor local |
| CA-06 Trazabilidad | 🟡 Parcial | Los objetivos OE-1 a OE-5 se trazan, pero un RF vigente no aparece en ninguno |

Observaciones: **RV-01-O1** (12 RF en vez de 13, menor), **RV-01-O2** (presupuesto que no refleja DA-05, mayor) y **RV-01-O3** (el objetivo
OE-2, «0 ventas con stock insuficiente», no se verifica con ventas simultáneas en 3 cajas, mayor). Decisión: **aceptado con observaciones**;
RV-01-O3 dispara la inspección IN-01 del código. Lección: una revisión encuentra inconsistencias entre documentos en minutos, pero no
demuestra que el sistema cumpla un objetivo.
