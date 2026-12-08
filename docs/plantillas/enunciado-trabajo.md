# Plantilla · Enunciado de trabajo

**Para qué sirve y cuándo se llena (semana 3).** El enunciado de trabajo (*Statement of Work*) recoge lo que el cliente necesita y espera
recibir: el producto, el objetivo, el alcance (lo que entra y lo que no), los entregables con su criterio de aceptación y las restricciones.
En la ISO/IEC 29110 es la **entrada de PM.1 Planificación del proyecto**: el plan se escribe para responder a este documento.
Se llena en la semana 3, como actividad autónoma («recolección de la información base»), y se versiona si el cliente cambia el alcance.

## Instrucciones

1. Copia la plantilla a `proyecto/02-gestion-29110/enunciado-trabajo.md` y reemplaza cada `<...>`.
2. Recolecta la información **con el cliente** (patrocinador): al menos una conversación registrada. El enunciado describe lo que él pide,
   no lo que al equipo le gustaría hacer.
3. En el alcance, escribe tantas filas de «No incluye» como de «Incluye»: las exclusiones evitan la mayoría de las discusiones.
4. Cada entregable lleva un **criterio de aceptación verificable** (se responde con sí o no), no un adjetivo.
5. Ruta de auditoría: el cliente es el patrocinador de la auditoría y el producto es el informe. Ruta de desarrollo: el cliente es la organización
   y el producto es el software con su documentación.

## Plantilla

```markdown
# Enunciado de trabajo · <nombre del proyecto>

| Campo | Valor |
|---|---|
| Producto de trabajo (ISO/IEC 29110-5-1-2) | Enunciado de trabajo: entrada del proceso de Gestión del Proyecto (PM.1) |
| Cliente | <nombre y cargo del patrocinador, organización> |
| Proveedor | <nombre del equipo> |
| Recolectado por | <integrantes>, con <fuente: entrevista del dd/mm/aaaa, problema de la semana 2...> |
| Fecha | <dd/mm/aaaa> (semana 3) · Versión <1.0> |

## 1. Descripción del producto a entregar

<Qué recibirá el cliente, en uno o dos párrafos: tipo de producto, formato y cómo se presentará.>

## 2. Objetivo

<Qué decisión o qué mejora logrará el cliente con el producto. Una o dos oraciones.>

## 3. Alcance

| Incluye | No incluye |
|---|---|
| <elemento incluido> | <exclusión confirmada por el cliente> |
| <...> | <...> |

## 4. Fuentes de información base (recolectadas)

| Fuente | Qué aporta | Acceso |
|---|---|---|
| <código, historial, documentos, entrevista...> | <qué se obtiene de ella> | <enlace, ruta o cuándo se programa> |

## 5. Entregables

| ID | Entregable | Semana | Criterio de aceptación |
|---|---|:---:|---|
| E-01 | <entregable> | <n> | <condición que se verifica con sí o no> |

## 6. Restricciones y supuestos

- **Tiempo:** <fechas de inicio y fin; horas disponibles por integrante y semana>.
- **<Otra restricción>:** <independencia, confidencialidad, tecnología obligatoria...>.
- **Supuesto:** <algo que se da por cierto y que, si falla, se vuelve un riesgo del plan>.
```

**Lista de verificación antes del pull request**

- [ ] El cliente es una persona con nombre y cargo, y la información base viene de una conversación con él.
- [ ] Hay al menos tres exclusiones confirmadas por el cliente.
- [ ] Cada entregable tiene semana y un criterio de aceptación verificable.
- [ ] Cada supuesto reaparece como riesgo en el plan del proyecto.

## Ejemplo lleno: caso guía

Resumen del [enunciado de trabajo del Equipo Faro](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-03/proyecto/02-gestion-29110/enunciado-trabajo.md)
(rama `semana-03`, 31/03/2027, versión 1.0):

| Campo | Valor en el caso guía |
|---|---|
| Cliente / proveedor | Rosa, gerente del Minimarket El Puente / Equipo Faro; recolectado por Fernanda y Julia |
| Producto | Informe de auditoría de calidad y madurez del Sistema de Ventas (APA 7, Word y PDF), con hallazgos, análisis de impacto y riesgo, plan de acción y sustentación oral |
| Objetivo | Que la patrocinadora decida, con información objetiva, si amplía el sistema a una segunda tienda y qué debe corregirse antes |
| Incluye | Procesos (NTP-ISO/IEC 12207:2016), gestión e implementación (ISO/IEC 29110-5-1-2:2025, perfil Básico), calidad del producto (ISO/IEC 25010:2023, backend), madurez estimada (CMMI-DEV v1.3), auditoría inspirada en SCAMPI clase C, refactorización de hasta 3 code smells |
| No incluye | Procesos fuera del proyecto, certificación formal 29110, métricas del frontend Angular, *appraisal* oficial, pruebas de carga y penetración, corrección de todos los defectos |
| Fuentes | Código en `sistema-auditado/`, historial de LP2 (57 commits), artefactos de SW1, entrevistas (Unidad 3) |
| Entregables | E-01 Charter (semana 4) · E-02 evaluación 25010 (9) · E-03 checklists (12–14) · E-04 registro de hallazgos (15) · E-05 informe y sustentación (16) |
| Restricciones y supuestos | 16 semanas (15/03 a 04/07/2027); independencia; confidencialidad; el Equipo Puente responde en 3 días hábiles |
