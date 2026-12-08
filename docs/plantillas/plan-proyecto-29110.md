# Plantilla · Plan del proyecto (ISO/IEC 29110)

**Para qué sirve y cuándo se llena (semana 3).** El plan del proyecto es la **salida de PM.1 Planificación del proyecto** del perfil Básico
de la ISO/IEC 29110: responde al enunciado de trabajo con roles, tareas, calendario, recursos, esfuerzo, riesgos, control de versiones,
instrucciones de entrega y la forma de hacer el seguimiento. No está terminado hasta que el **cliente lo acepta**. Se llena en la semana 3
y se actualiza (con nueva versión) cada vez que PM.3 decide replanificar o se aprueba una solicitud de cambio.

## Instrucciones

1. Copia la plantilla a `proyecto/02-gestion-29110/plan-proyecto.md`. Ten a mano tu [enunciado de trabajo](enunciado-trabajo.md).
2. Asigna los **siete roles** de la 29110 a personas reales. En la ruta de auditoría, explica cómo reinterpretas cada rol; un rol sin contenido
   se justifica, no se borra.
3. Escribe una tarea por fila con responsable, semana, entregable y **cómo se verifica**. En la ruta de desarrollo, agrupa las tareas según
   las actividades SI.1 a SI.6.
4. Calcula el esfuerzo con una fórmula visible (personas × horas × semanas) y no inventes costos.
5. Cada riesgo lleva probabilidad e impacto de 1 a 5, exposición (producto) y una respuesta concreta.
6. Fija el **criterio de control** en la sección 9 (umbral de desviación del esfuerzo y atraso máximo de un entregable): PM.3 compara contra él.
7. Pide la aprobación del cliente y registra fecha y nombre en el encabezado.

## Plantilla

````markdown
# Plan del proyecto · <nombre del proyecto>

| Campo | Valor |
|---|---|
| Producto de trabajo (ISO/IEC 29110-5-1-2) | Plan del proyecto: salida de **PM.1 Planificación del proyecto** |
| Entrada | [Enunciado de trabajo](enunciado-trabajo.md) v<1.0> |
| Elaborado por | <nombre> (gerente del proyecto) · revisado por <nombre> (líder técnico) |
| Aprobado por | <nombre> (cliente), <dd/mm/aaaa> |
| Fecha | <dd/mm/aaaa> (semana 3) · Versión <1.0> |

## 1. Descripción del producto

<Resumen o enlace a las secciones 1 a 3 del enunciado de trabajo.>

## 2. Roles de la ISO/IEC 29110 en el equipo

| Rol 29110 | Quién | Qué hace en este proyecto |
|---|---|---|
| Cliente (CUS) | <nombre> | <...> |
| Gerente del proyecto (PM) | <nombre> | <...> |
| Líder técnico (TL) | <nombre> | <...> |
| Analista | <nombre> | <...> |
| Diseñador | <nombre> | <...> |
| Programador | <nombre> | <...> |
| Equipo de trabajo | <nombres> | <...> |

## 3. Tareas, duración y calendario

| ID | Tarea | Responsable | Semanas | Entregable | Verificación / validación |
|---|---|---|:---:|---|---|
| T-01 | <tarea> | <nombre> | <n> | <entregable> | <revisión cruzada, aprobación del cliente, script...> |

```mermaid
gantt
    title <nombre del plan>
    dateFormat YYYY-MM-DD
    axisFormat %d/%m
    section <Unidad o fase>
    T-01 <tarea>   :t1, <aaaa-mm-dd>, 7d
    T-02 <tarea>   :t2, after t1, 7d
    E-01 <hito>    :milestone, <aaaa-mm-dd>, 0d
```

## 4. Recursos

| Recurso | Uso |
|---|---|
| <repositorio, herramientas, accesos> | <para qué> |

## 5. Esfuerzo estimado

| Concepto | Cálculo | Horas-persona |
|---|---|---:|
| <sesiones de práctica> | <personas × h × semanas> | <n> |
| **Total** | | **<n>** |

## 6. Riesgos del proyecto

| ID | Riesgo | Prob. (1–5) | Impacto (1–5) | Exposición | Respuesta |
|---|---|:---:|:---:|:---:|---|
| R-01 | <riesgo> | <p> | <i> | <p × i> | <acción concreta> |

## 7. Estrategia de control de versiones

- <ramas, convención de commits, revisión por pull request, respaldo del repositorio y su frecuencia>

## 8. Instrucciones de entrega

<Qué se entrega, en qué formato, dónde, en qué fecha y cómo se registra la aceptación del cliente.>

## 9. Seguimiento y control

- Registro: [registro de seguimiento](registro-seguimiento.csv) (PM.2), actualizado cada <día> por <nombre>.
- Evaluación (PM.3): cada <día> por <nombre>.
- **Criterio de control:** se replanifica si la desviación acumulada del esfuerzo supera el <n> % de las horas planificadas a la fecha o si un entregable se atrasa más de <plazo>; <quién replanifica y a quién se comunica>. Por debajo, se registra la causa y se mantiene el plan.
````

**Lista de verificación antes del pull request**

- [ ] Los siete roles tienen dueño o justificación.
- [ ] Cada tarea tiene responsable, semana, entregable y verificación, y todas aparecen en el Gantt.
- [ ] El esfuerzo tiene su fórmula y los riesgos su exposición y respuesta.
- [ ] El criterio de control (umbral y atraso máximo) está escrito **en el plan**.
- [ ] El cliente aprobó el plan (nombre y fecha).

## Ejemplo lleno: caso guía

Resumen del [plan del proyecto del Equipo Faro](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-03/proyecto/02-gestion-29110/plan-proyecto.md)
(rama `semana-03`, 01/04/2027, versión 1.0; aprobado por Rosa el 02/04/2027):

| Sección | Valor en el caso guía |
|---|---|
| Roles | Cliente: Rosa · Gerente del proyecto: Fernanda · Líder técnico: Gabriel · Analista: Helena · Diseñador y programador: Iván · Equipo de trabajo: los cinco · Julia, rol de apoyo (evidencias y APA 7) |
| Tareas | 16 (T-01 a T-16), una por semana, de «Conformar el equipo y mapear procesos 12207» a «Informe final y sustentación», con Gantt por unidad e hitos E-01 a E-05 (E-05 el 30/06/2027) |
| Recursos | Repositorio GitHub, JDK 21 y 25+, Maven Wrapper, Python 3, Docker, Microsoft Word, acceso de lectura a LP2 y SW1 |
| Esfuerzo | 5 personas × (2 h de práctica + 1 h autónoma + 2 h de equipo) × 16 semanas = **400 horas-persona**, planificadas a 25 h por tarea (400 ÷ 16); sin costo monetario |
| Riesgos | RA-01 Equipo Puente no responde (12) · RA-02 herramienta que no corre (9) · RA-03 sesgo del auditor (10) · RA-04 refactorización que rompe el sistema (8) · RA-05 falta de tiempo en evaluaciones (12) |
| Control de versiones | Una rama por semana, commits en imperativo, reportes guardados con el artefacto, respaldo cada viernes |
| Entrega | Informe E-05 en Word y PDF; sustentación el 30/06/2027; aceptación en acta firmada por la patrocinadora |
| Seguimiento y control | Criterio de control (§9): se replanifica si la desviación acumulada supera el 10 % de las horas planificadas a la fecha o un entregable se atrasa más de una semana · [Registro de seguimiento](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-03/proyecto/02-gestion-29110/registro-seguimiento.csv) (PM.2 y PM.3) |

> El plan del caso guía deja un `PENDIENTE`: contrastar sus secciones con la cláusula 9 de la ISO/IEC 29110-5-1-2:2025.
