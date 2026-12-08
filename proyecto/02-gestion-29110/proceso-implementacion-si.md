# Proceso de Implementación de Software (SI) · ISO/IEC 29110 perfil Básico

| Campo | Valor |
|---|---|
| Proceso | ISO/IEC 29110-5-1-2:2025, Implementación de Software (SI), actividades SI.1 a SI.6 |
| Para qué | (1) Definir cómo el Equipo Faro **produce** sus entregables de auditoría y (2) obtener la **línea de referencia** contra la que se auditará la ingeniería del Equipo Puente en la semana 13 |
| Elaborado por | Helena (analista) · revisado por Gabriel (líder técnico) |
| Fecha | 07/04/2027 (semana 4) · Versión 1.0 |

> Las actividades se tomaron de fuentes secundarias basadas en el informe técnico de 2011 ([fuentes verificadas](https://github.com/upeu271/271-SW2-corp-sales/blob/main/docs/curso/fuentes.md)).
> PENDIENTE: contrastar las tareas con la cláusula 8 de la edición 2025 (tareas condicionales y anexos nuevos).

## 1. Flujo del proceso

```mermaid
flowchart LR
    PM1["PM.1 Plan del proyecto"] --> SI1
    SI1["SI.1 Inicio de la implementación"] --> SI2["SI.2 Análisis de requisitos del software"]
    SI2 --> SI3["SI.3 Diseño arquitectónico y detallado"]
    SI3 --> SI4["SI.4 Construcción del software"]
    SI4 --> SI5["SI.5 Integración y pruebas del software"]
    SI5 --> SI6["SI.6 Entrega del producto"]
    SI6 --> PM4["PM.4 Cierre del proyecto"]
    SI2 -. "verificación y validación" .-> SI2
    SI5 -. "defectos" .-> SI4
```

## 2. Cada actividad en los dos proyectos

| Actividad | Propósito (con nuestras palabras) | Cómo la aplica el **Equipo Faro** (auditoría) | Evidencia esperada del **Equipo Puente** (desarrollo) | ¿Existe? |
|---|---|---|---|:---:|
| SI.1 Inicio de la implementación | Revisar el plan con el equipo y preparar el ambiente de trabajo | Reunión de arranque del 07/04; ambiente de medición con JDK 21/25+, Docker y `medir.sh` | Plan del proyecto revisado con el equipo; ambiente descrito | ✅ [plan-proyecto](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/06-openup/plan-proyecto.md), [manual técnico](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/09-entrega/manual-tecnico.md) |
| SI.2 Análisis de requisitos del software | Obtener, analizar, verificar y validar los requisitos con el cliente | Criterios de auditoría y matriz de calidad validados con Rosa ([Charter](../03-charter/project-charter.md), §6) | Especificación de requisitos verificada y validada | ✅ [matriz de requerimientos](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/02-requerimientos/matriz-requerimientos.md), [entrevista](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/02-requerimientos/entrevista-01.md) |
| SI.3 Diseño arquitectónico y detallado | Diseñar la solución y trazarla a los requisitos | Diseño de los instrumentos: modelo de calidad (S6), niveles (S7), checklists (S12–S14) | Documento de arquitectura y diseño, trazado a requisitos | ✅ [documento de arquitectura](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/07-arquitectura/documento-arquitectura.md), [diagramas](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-16/proyecto/diagramas) |
| SI.4 Construcción del software | Construir los componentes y sus pruebas unitarias | Scripts de medición y refactorizaciones con pruebas (S7–S8) | Código con pruebas unitarias | ✅ código de LP2: 104 pruebas unitarias |
| SI.5 Integración y pruebas del software | Integrar, probar contra los requisitos y corregir defectos | Ejecución de las mediciones y revisión cruzada de cada reporte | Casos y reporte de pruebas, registro de defectos | ✅ [casos](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/08-pruebas/casos-prueba.md), [reporte](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/08-pruebas/reporte-ejecucion.md), [defectos](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/08-pruebas/registro-defectos.csv) |
| SI.6 Entrega del producto | Entregar el producto con su documentación y la capacitación | Informe APA 7 y sustentación (S16) | Configuración entregada, manuales, capacitación | ✅ [manual de usuario](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/09-entrega/manual-usuario.md), [capacitación](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/09-entrega/capacitacion.md), [acta de aceptación](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/10-integrador/acta-aceptacion.md) |

**Primera lectura:** a nivel de **existencia**, las seis actividades tienen evidencia. La auditoría de la semana 13 deberá ir más allá:
¿se **verificaron** los requisitos antes de diseñar? ¿Los defectos de SI.5 se **trazan** al código corregido? La inspección
[IN-01](../01-procesos/aseguramiento/acta-inspeccion-01.md) ya mostró que las 19 pruebas de SW1 y las 124 automatizadas no cubren la venta concurrente.

## 3. Productos de trabajo que maneja el Equipo Faro

| Producto de trabajo 29110 | Artefacto del Equipo Faro | Actividad |
|---|---|---|
| Enunciado de trabajo | [enunciado-trabajo.md](enunciado-trabajo.md) | PM.1 (entrada) |
| Plan del proyecto | [plan-proyecto.md](plan-proyecto.md) | PM.1 |
| Registro del estado de avance | [seguimiento.md](seguimiento.md) | PM.2–PM.3 |
| Especificación de requisitos | [Charter §6: matriz de calidad](../03-charter/project-charter.md) | SI.2 |
| Registro de verificación / validación | Actas de revisión e inspección ([aseguramiento](../01-procesos/aseguramiento/)) | SI.2, SI.5 |
| Configuración del software | Repositorio Git con ramas por semana | SI.1–SI.6 |
| Producto entregado | Informe de auditoría (E-05) | SI.6 |
