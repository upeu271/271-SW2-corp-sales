# Plan de acción

| Campo | Valor |
|---|---|
| Hallazgos | [Registro de hallazgos](hallazgos.md) H-01 a H-09 |
| Dirigido a | Rosa (patrocinadora) y Equipo Puente; los responsables son **roles** del Equipo Puente propuestos por el Equipo Faro, que Rosa confirma |
| Datos | [`plan-accion.csv`](plan-accion.csv) |
| Fecha | 23/06/2027 (semana 15) · Versión 1.0 |

> El auditor **recomienda**; no corrige. Cada acción tiene un criterio de cierre que se puede verificar con la misma evidencia que
> demostró el hallazgo: así la reauditoría es repetir el comando, no confiar en la palabra.

## 1. Orden de atención

Primero los riesgos críticos del **producto** (H-01, H-02), porque afectan la caja y la seguridad desde el primer día de uso; en paralelo,
las dos acciones de proceso más baratas (AC-05 y AC-08, 1 hora cada una), que evitan que vuelvan a aparecer defectos como H-01.

| Acción | Hallazgo | Qué hacer | Responsable | Fecha | Esfuerzo (h) | Criterio de cierre |
|---|---|---|---|---|:---:|---|
| AC-01 | H-01 | Bloquear el producto al descontar stock (bloqueo pesimista o @Version con reintento) y agregar la prueba de concurrencia a la suite | Carla (desarrolladora backend) | 2027-07-09 | 6 | concurrencia.sh pasa en 5 de 5 rondas: stock final 0 y 3 ventas rechazadas |
| AC-02 | H-02 | Retirar la clave y la contraseña del repositorio, generar claves nuevas fuera de git y revisar el historial; agregar un escáner de secretos al flujo | Carla (configuración) | 2027-07-02 | 3 | Búsqueda de secretos sin resultados en todas las ramas; las claves anteriores ya no validan tokens |
| AC-03 | H-03 | Guardar usuario, fecha y motivo obligatorio en cada anulación; pedir el motivo en la interfaz; corregir el acta (OE-4) | Diego (frontend) y Carla (backend) | 2027-07-16 | 5 | Prueba que anula sin motivo recibe 400; la anulación queda con usuario y motivo en la base de datos |
| AC-04 | H-04 | Nombrar un responsable de aseguramiento por iteración que no sea autor, con un checklist breve (usar el de la semana 2) y un registro de no conformidades | Bruno (coordinación) | 2027-07-02 | 2 | Registro con al menos una evaluación por iteración |
| AC-05 | H-05 | Proteger la rama main: todo cambio por pull request con una aprobación | Carla (configuración) | 2027-07-02 | 1 | La API de GitHub muestra pull requests aprobados para cada cambio posterior |
| AC-06 | H-06 | Escribir fichas para los indicadores del Charter (empezando por OE-1) y medirlos en la próxima validación | Bruno (coordinación) | 2027-07-23 | 4 | Fichas publicadas y un valor medido de OE-1 |
| AC-07 | H-07 | Agregar a cada solicitud de cambio la lista de documentos afectados y actualizar el Charter a v1.4 | Ana (análisis) | 2027-07-09 | 2 | Charter v1.4 consistente con LB-01.2 y DA-05 |
| AC-08 | H-08 | Registrar cada acción de retrospectiva con responsable, fecha y estado | Bruno (coordinación) | 2027-07-02 | 1 | Registro con estado de todas las acciones abiertas |
| AC-09 | H-09 | Definir un formato único de errores en el contrato OpenAPI y revisarlo contra el frontend antes de cada entrega | Carla y Diego | 2027-07-23 | 4 | Revisión registrada del contrato; ninguna respuesta de error fuera del formato |

**Esfuerzo total estimado: 28 horas-persona** (estimación del Equipo Faro con la experiencia de la refactorización de la semana 8).

```mermaid
gantt
    title Plan de acción propuesto (julio de 2027)
    dateFormat YYYY-MM-DD
    axisFormat %d/%m
    AC-01 H-01 :crit, 2027-07-03, 2027-07-09
    AC-02 H-02 :crit, 2027-06-26, 2027-07-02
    AC-03 H-03 :2027-07-10, 2027-07-16
    AC-04 H-04 :2027-06-26, 2027-07-02
    AC-05 H-05 :2027-06-26, 2027-07-02
    AC-06 H-06 :2027-07-17, 2027-07-23
    AC-07 H-07 :2027-07-03, 2027-07-09
    AC-08 H-08 :2027-06-26, 2027-07-02
    AC-09 H-09 :2027-07-17, 2027-07-23
```

## 2. Seguimiento

La gerente del Equipo Faro (Fernanda) propone una **reauditoría de cierre** el 30/07/2027 con los mismos scripts:
`herramientas/auditoria/concurrencia.sh` (H-01), búsqueda de secretos en las ramas de LP2 (H-02), y los checklists de las semanas 12 y 13
para las prácticas PPQA, VER SG 2 y MA. Esa reauditoría queda fuera del calendario de este proyecto, que termina el 30/06/2027: se propone como un nuevo enunciado de trabajo.

