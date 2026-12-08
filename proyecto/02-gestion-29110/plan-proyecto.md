# Plan del proyecto · Auditoría de calidad y madurez del Sistema de Ventas

| Campo | Valor |
|---|---|
| Producto de trabajo (ISO/IEC 29110-5-1-2) | Plan del proyecto: salida de **PM.1 Planificación del proyecto** |
| Entrada | [Enunciado de trabajo](enunciado-trabajo.md) v1.0 |
| Elaborado por | Fernanda (gerente del proyecto) · revisado por Gabriel (líder técnico) |
| Aprobado por | Rosa (cliente), 02/04/2027 |
| Fecha | 01/04/2027 (semana 3) · Versión 1.1 del 14/04/2027 (semana 5): T-09 y RA-06 por la observación OU1-04 |

> Las secciones siguen el contenido del Plan del proyecto que describe la guía del perfil Básico (versión TR 2011).
> PENDIENTE: contrastar la lista de secciones con la cláusula 9 de la ISO/IEC 29110-5-1-2:2025 (no disponible en la vista previa pública).

## 1. Descripción del producto

Ver el [enunciado de trabajo](enunciado-trabajo.md) §1–§3: informe de auditoría de calidad y madurez con plan de acción (entregables E-01 a E-05).

## 2. Roles de la ISO/IEC 29110 en el equipo

El perfil Básico define siete roles. En un proyecto de **auditoría** no hay programación de un sistema nuevo, así que algunos roles se reinterpretan:

| Rol 29110 | Quién | Qué hace en la auditoría |
|---|---|---|
| Cliente (CUS) | Rosa | Aprueba el plan y el Charter, recibe el informe y decide |
| Gerente del proyecto (PM) | Fernanda | Planifica, da seguimiento, conduce entrevistas y cierra el proyecto |
| Líder técnico (TL) | Gabriel | Dirige la parte técnica: herramientas de medición, scripts y reportes |
| Analista | Helena | Analiza los procesos (12207, 29110, CMMI) y redacta los criterios de auditoría |
| Diseñador | Iván | Diseña el modelo de calidad y la matriz de valoración (25010) |
| Programador | Iván | Ejecuta las refactorizaciones de la semana 8 con las pruebas en verde |
| Equipo de trabajo | Los cinco | Revisión cruzada de todos los productos |

Julia es responsable del registro de evidencias y del formato APA 7 (rol de apoyo que la 29110 no nombra).

## 3. Tareas, duración y calendario

| ID | Tarea | Responsable | Semanas | Entregable | Verificación / validación |
|---|---|---|:---:|---|---|
| T-01 | Conformar el equipo y mapear procesos 12207 | Helena | 1 | Acta, mapa de procesos | Revisión del docente |
| T-02 | Medir el proceso e instrumentar el aseguramiento | Gabriel | 2 | Fichas, reporte, checklist, actas | Revisión cruzada |
| T-03 | Formular el enunciado de trabajo y el plan | Fernanda | 3 | Este plan | Aprobación del cliente |
| T-04 | Diseñar el proceso de trabajo (29110 SI) y el Project Charter | Fernanda, Helena | 4 | E-01 | Revisión cruzada + docente |
| T-05 | Sustentar y corregir el Charter | Fernanda | 5 | E-01 v1.1 | Evaluación de la Unidad I |
| T-06 | Modelo de calidad y priorización 25010 | Iván | 6 | Modelo de calidad | Validación con el cliente |
| T-07 | Medir el código e inventariar code smells | Gabriel | 7 | Mediciones «antes», inventario | Reproducción con `medir.sh` |
| T-08 | Criterios de valoración y refactorización | Iván | 8 | Fichas RF, mediciones «después», deuda técnica | Pruebas en verde antes y después |
| T-09 | Valorar y documentar resultados 25010 | Gabriel, Julia (Iván solo aporta los datos: OU1-04) | 9 | E-02 | Revisión cruzada |
| T-10 | Control de avance de la Unidad II | Fernanda | 10 | Reporte de avance | Evaluación de la Unidad II |
| T-11 | Mapear el proyecto a CMMI | Helena | 11 | Mapeo de madurez | Revisión cruzada |
| T-12 | Auditar la gestión del proyecto (29110 PM) | Fernanda, Helena | 12 | Checklist de gestión | Entrevista de validación |
| T-13 | Auditar la ingeniería (29110 SI) | Helena, Gabriel | 13 | Checklist de ingeniería | Entrevista de validación |
| T-14 | Auditar el producto (25010) | Iván, Gabriel | 14 | Checklist del producto | Reproducción con `medir.sh` |
| T-15 | Consolidar hallazgos, impacto y riesgo | Fernanda | 15 | E-04 | Comité de hallazgos |
| T-16 | Informe final y sustentación | Julia, Fernanda | 16 | E-05 | Evaluación final |

```mermaid
gantt
    title Plan de la auditoría (semestre 2027-1)
    dateFormat YYYY-MM-DD
    axisFormat %d/%m
    section Unidad I · Procesos
    T-01 Mapa de procesos        :t1, 2027-03-15, 7d
    T-02 Métricas y aseguramiento :t2, after t1, 7d
    T-03 Enunciado y plan        :t3, after t2, 7d
    T-04 Proceso SI y Charter    :t4, after t3, 7d
    T-05 Sustentación U1         :t5, after t4, 7d
    E-01 Charter sustentado      :milestone, 2027-04-12, 0d
    section Unidad II · Producto
    T-06 a T-09 Evaluación 25010 :t6, 2027-04-19, 28d
    T-10 Control de avance U2    :t10, after t6, 7d
    E-02 Evaluación de calidad   :milestone, 2027-05-17, 0d
    section Unidad III · Auditoría
    T-11 Mapeo CMMI              :t11, 2027-05-24, 7d
    T-12 a T-14 Checklists       :t12, after t11, 21d
    E-03 Checklists              :milestone, 2027-06-20, 0d
    T-15 Hallazgos               :t15, 2027-06-21, 7d
    E-04 Hallazgos y plan        :milestone, 2027-06-24, 0d
    T-16 Informe final           :t16, 2027-06-28, 3d
    E-05 Informe y sustentación  :milestone, 2027-06-30, 0d
```

## 4. Recursos

| Recurso | Uso |
|---|---|
| Repositorio GitHub `upeu271/271-SW2-corp-sales` | Repositorio del proyecto (producto de trabajo de la 29110) |
| JDK 21, JDK 25+, Maven Wrapper, Python 3, Docker | Mediciones reproducibles (`medir.sh`, `historial.py`) |
| Microsoft Word | Informe APA 7 |
| Acceso de lectura a los repositorios de LP2 y SW1 | Evidencias |

## 5. Esfuerzo estimado

| Concepto | Cálculo | Horas-persona |
|---|---|---:|
| Sesiones de clase dedicadas al proyecto (práctica) | 5 personas × 2 h × 16 semanas | 160 |
| Trabajo autónomo | 5 personas × 1 h × 16 semanas | 80 |
| Trabajo de equipo fuera de clase | 5 personas × 2 h × 16 semanas | 160 |
| **Total** | | **400** |

Cada tarea se planifica con **25 horas-persona** (400 h / 16 tareas); el registro de seguimiento compara contra esa cifra.

No hay costo monetario: el proyecto es académico y las herramientas son libres.

## 6. Riesgos del proyecto

| ID | Riesgo | Prob. (1–5) | Impacto (1–5) | Exposición | Respuesta |
|---|---|:---:|:---:|:---:|---|
| RA-01 | El Equipo Puente no responde a tiempo las solicitudes de evidencia | 3 | 4 | 12 | Pedir las evidencias con 1 semana de anticipación; usar la evidencia ya publicada en sus repositorios |
| RA-02 | Una herramienta de medición no se puede ejecutar (JDK, Docker) | 3 | 3 | 9 | Versiones fijadas en `herramientas/medicion/pom.xml`; medir sin integración si falla Docker y declararlo |
| RA-03 | Sesgo del auditor: juzgar sin evidencia | 2 | 5 | 10 | Regla del acta: sin evidencia no se escribe; revisión cruzada de cada hallazgo |
| RA-04 | La refactorización rompe el sistema | 2 | 4 | 8 | Pruebas unitarias e integración en verde antes y después; un commit por refactorización |
| RA-05 | Falta de tiempo en las semanas de evaluación | 4 | 3 | 12 | Avance semanal en la rama; el informe se llena desde la semana 3 |
| RA-06 | Quien refactoriza valora su propia refactorización (v1.1) | 3 | 4 | 12 | La valoración de la semana 9 la hace Gabriel, no Iván |

## 7. Estrategia de control de versiones

- Una rama por semana (`semana-NN`), acumulativa; `main` recibe cada semana verificada.
- Commits pequeños en español, en imperativo («Agrega…», «Corrige…»).
- Los reportes de medición se guardan **con** el artefacto que los usa; nunca se edita una cifra a mano.
- Respaldo del repositorio: el remoto en GitHub más un clon en el equipo de Julia, actualizado cada viernes.

## 8. Instrucciones de entrega

El informe (E-05) se entrega en Word y PDF en `docs/plantillas/informe/` del repositorio y por correo a la patrocinadora; la sustentación es
el 30/06/2027 (semana 16). La aceptación se registra en un acta firmada por la patrocinadora.

## 9. Seguimiento

El avance se registra cada semana en el [registro de seguimiento](registro-seguimiento.csv) (PM.2 Ejecución del plan y PM.3 Evaluación y control).

**Criterio de control (PM.3):** si la desviación **acumulada** del esfuerzo supera el **10 %** de las horas planificadas a la fecha, o un entregable se atrasa más de una semana, la gerente del proyecto replanifica con el equipo y lo comunica a la patrocinadora. Por debajo de ese umbral se registra la causa y se mantiene el plan.
