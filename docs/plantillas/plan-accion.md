# Plantilla · Plan de acción

**Para qué sirve y cuándo se llena (semana 15).** Un hallazgo sin acción es solo una queja. El plan de acción propone, para **cada**
hallazgo del [registro de hallazgos](registro-hallazgos.md), qué hacer, quién lo haría (un rol del equipo auditado, que el cliente confirma),
para cuándo, con cuánto esfuerzo y, sobre todo, con qué **criterio de cierre**: la comprobación que demostrará que el hallazgo se levantó.
El orden lo da el riesgo (probabilidad × impacto), ajustado por el costo de cada acción. El auditor **recomienda**; no corrige. Sirve en las
**dos rutas**: en auditoría lo diriges al cliente y al equipo auditado; en desarrollo es tu propio compromiso de mejora.

## Instrucciones

1. Copia la plantilla a `proyecto/11-hallazgos/plan-accion.md` y el [CSV vacío](csv/plan-accion.csv) a `proyecto/11-hallazgos/plan-accion.csv`.
2. Escribe al menos una acción por hallazgo (AC-xx ↔ H-xx). Las observaciones pueden tener acción, pero no es obligatorio.
3. Ordena: primero los riesgos críticos que afectan al cliente desde el primer día; luego las acciones baratas que evitan que el
   problema vuelva (por ejemplo, proteger una rama cuesta 1 hora).
4. La **acción** ataca la **causa** del hallazgo, no solo su síntoma (corregir un defecto y agregar la prueba que lo habría detectado).
5. El **responsable** es un rol del equipo auditado, propuesto por ti y confirmado por el cliente. Nunca un auditor.
6. El **criterio de cierre** se verifica con la **misma evidencia** que demostró el hallazgo: así la reauditoría es repetir el comando.
   Evita criterios como «mejorar la seguridad» o «capacitar al equipo».
7. Suma el esfuerzo (horas-persona) y di de dónde sale la estimación. Propón cuándo y cómo se reauditará.

## Plantilla

```markdown
# Plan de acción

| Campo | Valor |
|---|---|
| Hallazgos | [Registro de hallazgos](hallazgos.md) H-01 a H-<NN> |
| Dirigido a | <cliente y equipo auditado>; los responsables son roles que <cliente> confirma |
| Datos | [`plan-accion.csv`](plan-accion.csv) |
| Fecha | <dd/mm/aaaa> (semana 15) · Versión <1.0> |

## Orden de atención

<Por qué este orden: riesgo, costo y dependencias.>

| Acción | Hallazgo | Qué hacer | Responsable | Fecha | Esfuerzo (h) | Criterio de cierre |
|---|---|---|---|---|:---:|---|
| AC-<NN> | H-<NN> | <acción que ataca la causa> | <rol del equipo auditado> | <aaaa-mm-dd> | <h> | <comprobación repetible> |

**Esfuerzo total estimado: <n> horas-persona** (<de dónde sale la estimación>).

## Seguimiento

<Cuándo y cómo se reaudita; qué comandos o checklists se repiten.>
```

## Ejemplo lleno: caso guía

Resumen fiel del [plan de acción del Equipo Faro](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-15/proyecto/11-hallazgos/plan-accion.md)
y su [CSV](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-15/proyecto/11-hallazgos/plan-accion.csv) (rama `semana-15`, 23/06/2027).
Nueve acciones, una por hallazgo, con un esfuerzo total estimado de **28 horas-persona**.

| Acción | Hallazgo | Qué hacer (resumen) | Fecha | h | Criterio de cierre |
|---|---|---|---|:---:|---|
| AC-02 | H-02 | Retirar la clave y la contraseña, generar claves nuevas fuera de git y agregar un escáner de secretos | 2027-07-02 | 3 | Búsqueda de secretos sin resultados en todas las ramas; las claves anteriores ya no validan tokens |
| AC-05 | H-05 | Proteger la rama `main`: todo cambio por pull request con una aprobación | 2027-07-02 | 1 | La API de GitHub muestra pull requests aprobados para cada cambio posterior |
| AC-08 | H-08 | Registrar cada acción de retrospectiva con responsable, fecha y estado | 2027-07-02 | 1 | Registro con estado de todas las acciones abiertas |
| AC-04 | H-04 | Responsable de aseguramiento por iteración que no sea autor, con checklist y registro de no conformidades | 2027-07-02 | 2 | Registro con al menos una evaluación por iteración |
| AC-01 | H-01 | Bloquear el producto al descontar stock y agregar la prueba de concurrencia a la suite | 2027-07-09 | 6 | `concurrencia.sh` pasa en 5 de 5 rondas: stock final 0 y 3 ventas rechazadas |
| AC-07 | H-07 | Lista de documentos afectados en cada solicitud de cambio; Charter v1.4 | 2027-07-09 | 2 | Charter v1.4 consistente con LB-01.2 y DA-05 |
| AC-03 | H-03 | Guardar usuario, fecha y motivo obligatorio en cada anulación; corregir el acta | 2027-07-16 | 5 | Anular sin motivo recibe 400; la anulación queda con usuario y motivo en la base de datos |
| AC-06 | H-06 | Fichas para los indicadores del Charter, empezando por OE-1 | 2027-07-23 | 4 | Fichas publicadas y un valor medido de OE-1 |
| AC-09 | H-09 | Formato único de errores en el contrato OpenAPI, revisado contra el frontend | 2027-07-23 | 4 | Revisión registrada del contrato; ninguna respuesta de error fuera del formato |

Fíjate en el criterio de cierre de AC-01: es el **mismo** script que demostró H-01, con el resultado que esperaría la regla de negocio
(5 ventas, 3 rechazadas, stock 0). El plan propone una reauditoría de cierre el 30/07/2027, fuera del calendario del proyecto, como un nuevo enunciado de trabajo.
