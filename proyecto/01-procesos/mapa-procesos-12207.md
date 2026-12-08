# Mapa de procesos del ciclo de vida · Sistema de Ventas

| Campo | Valor |
|---|---|
| Norma de referencia | **NTP-ISO/IEC 12207:2016** (3.ª ed.), que adopta la **ISO/IEC 12207:2008**: 7 grupos y 43 procesos |
| Objeto | Proyecto Sistema de Ventas del Minimarket El Puente (construido en LP2, gestionado en SW1) |
| Elaborado por | Helena (procesos), revisado por Fernanda (auditora líder) |
| Fecha | 17/03/2027 (semana 1) |
| Versión | 1.0 |

> Los nombres de los procesos son una **traducción del equipo** de los nombres oficiales en inglés de la ISO/IEC 12207:2008.
> PENDIENTE: contrastarlos con los nombres en español del texto de la NTP-ISO/IEC 12207:2016 (norma de pago, no disponible para el equipo).

## 1. Para qué sirve este mapa

Antes de evaluar la calidad de un proceso hay que saber **qué procesos existen** en el proyecto. Este mapa ubica cada actividad
del ciclo de vida del Sistema de Ventas en un proceso de la norma y anota **dónde está la evidencia**. No es todavía una
evaluación: solo dice si hay o no hay rastro del proceso. La valoración con criterios llega en la Unidad 3 (checklists de auditoría).

**Escala usada en esta semana**

| Marca | Significado |
|---|---|
| ✅ **Evidenciado** | Hay un artefacto o un registro que muestra que el proceso se ejecutó |
| 🟡 **Parcial** | Hay rastro, pero incompleto (falta un registro, una aprobación o una parte del proceso) |
| ❌ **Sin evidencia** | El proceso debió ejecutarse y no se encontró ningún registro de que se ejecutara |
| ➖ **No aplica** | El proceso no corresponde al alcance del proyecto (se justifica) |

**Fuentes de evidencia**

| Código | Fuente | Enlace |
|---|---|---|
| **LP2** | Repositorio de construcción (código, pruebas, CI, historial de 57 commits en ramas `semana-01` a `semana-16`) | [upeu271/271-LP2-corp-sales](https://github.com/upeu271/271-LP2-corp-sales/tree/semana-16) |
| **SW1** | Artefactos de gestión del Equipo Puente (rama `semana-16`) | [upeu271/271-SW1-corp-sales · proyecto/](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-16/proyecto) |
| **SA** | Instantánea del código auditado en este repositorio | [`sistema-auditado/`](../../sistema-auditado/ORIGEN.md) |

## 2. Vista general

```mermaid
flowchart TB
    subgraph SIS["Procesos del contexto del sistema (cláusula 6)"]
        A["6.1 Acuerdo<br/>2 procesos<br/>🟡 1 · ➖ 1"]
        O["6.2 Habilitación organizacional<br/>5 procesos<br/>🟡 2 · ➖ 3"]
        P["6.3 Proyecto<br/>7 procesos<br/>✅ 3 · 🟡 4"]
        T["6.4 Técnicos<br/>11 procesos<br/>✅ 5 · 🟡 2 · ➖ 4"]
    end
    subgraph SW["Procesos específicos del software (cláusula 7)"]
        I["7.1 Implementación de software<br/>7 procesos<br/>✅ 6 · 🟡 1"]
        S["7.2 Soporte del software<br/>8 procesos<br/>✅ 3 · 🟡 4 · ❌ 1"]
        R["7.3 Reutilización<br/>3 procesos<br/>➖ 3"]
    end
    A --> P --> T --> I
    S -. apoya .-> I
    O -. habilita .-> P
```

## 3. Mapa por grupo de procesos

### 6.1 Procesos de acuerdo

| Proceso (ISO/IEC 12207:2008) | Actividad del Sistema de Ventas | Evidencia | Estado |
|---|---|---|:---:|
| 6.1.1 Adquisición (*Acquisition*) | El minimarket no compra software a un tercero: el equipo es interno | — | ➖ |
| 6.1.2 Suministro (*Supply*) | El Equipo Puente «suministra» el sistema a la patrocinadora: enunciado de trabajo, Charter y acta de aceptación | SW1 [`02-requerimientos/enunciado-trabajo.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/02-requerimientos/enunciado-trabajo.md), [`10-integrador/acta-aceptacion.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/10-integrador/acta-aceptacion.md) | 🟡 |

*Por qué parcial:* no hay un acuerdo firmado de alcance, plazos y condiciones de aceptación antes de empezar; el Charter cumple parte de ese papel.

### 6.2 Procesos de habilitación organizacional del proyecto

| Proceso | Actividad del Sistema de Ventas | Evidencia | Estado |
|---|---|---|:---:|
| 6.2.1 Gestión del modelo de ciclo de vida | Se eligió Scrum y luego se adaptó a OpenUP | SW1 [`05-scrum/proceso-scrum.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/05-scrum/proceso-scrum.md), [`06-openup/proceso-openup.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/06-openup/proceso-openup.md) | 🟡 |
| 6.2.2 Gestión de la infraestructura | Repositorio, contenedores de Oracle y Redis, CI en GitHub Actions | LP2 `sales-backend/compose-dev.yml`, `deploy/compose.yml`, `.github/workflows/ci.yml` | 🟡 |
| 6.2.3 Gestión del portafolio de proyectos | El minimarket tiene un solo proyecto | — | ➖ |
| 6.2.4 Gestión de recursos humanos | Organización de equipo propia de un curso; no hay gestión de personal de la organización | — | ➖ |
| 6.2.5 Gestión de la calidad | No existe una política de calidad de la organización: la calidad se gestiona solo dentro del proyecto | — | ➖ |

*Por qué parciales:* el modelo de ciclo de vida y la infraestructura existen, pero están definidos para **este** proyecto, no como estándar de la organización.
*Nota para la auditoría:* que 6.2.5 «no aplique» en una organización de una sola tienda es una decisión discutible; se revisará en la semana 11 (madurez).

### 6.3 Procesos del proyecto

| Proceso | Actividad del Sistema de Ventas | Evidencia | Estado |
|---|---|---|:---:|
| 6.3.1 Planificación del proyecto | Charter, EDT, Product Backlog, plan del proyecto OpenUP | SW1 [`04-charter/project-charter.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/04-charter/project-charter.md), [`04-charter/edt.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/04-charter/edt.md), [`06-openup/plan-proyecto.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/06-openup/plan-proyecto.md) | ✅ |
| 6.3.2 Evaluación y control del proyecto | Dailies, burndown, Sprint Review, evaluaciones de iteración | SW1 `05-scrum/sprint-01/`, `05-scrum/sprint-02/`, [`06-openup/evaluacion-iteracion-c2.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/06-openup/evaluacion-iteracion-c2.md) | ✅ |
| 6.3.3 Gestión de decisiones | Decisiones de arquitectura (DA-01…) en el documento de arquitectura | SW1 [`07-arquitectura/documento-arquitectura.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/07-arquitectura/documento-arquitectura.md) | 🟡 |
| 6.3.4 Gestión de riesgos | Registro de riesgos del Charter | SW1 [`04-charter/riesgos.csv`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/04-charter/riesgos.csv) | 🟡 |
| 6.3.5 Gestión de la configuración | Plan de GCS, líneas base, solicitudes de cambio SC-001 a SC-003 | SW1 [`03-configuracion/`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-16/proyecto/03-configuracion) | ✅ |
| 6.3.6 Gestión de la información | Repositorio como fuente única; manuales | SW1 `09-entrega/`; LP2 `README.md` | 🟡 |
| 6.3.7 Medición | Velocidad y burndown en Scrum; cobertura en LP2 | SW1 `05-scrum/sprint-01/metricas.md`; LP2 umbral de JaCoCo en `pom.xml` | 🟡 |

*Por qué parciales:* las decisiones solo cubren la arquitectura; el registro de riesgos guarda solo el estado final de cada riesgo (los 8 cerrados), sin historial de revisiones con fecha;
la medición existe, pero nadie definió **qué** medir ni **para qué** (no hay fichas de métrica). Este último punto es el tema de la semana 2.

### 6.4 Procesos técnicos (de sistema)

| Proceso | Actividad del Sistema de Ventas | Evidencia | Estado |
|---|---|---|:---:|
| 6.4.1 Definición de requisitos de las partes interesadas | Entrevista con la patrocinadora y problema de negocio | SW1 [`02-requerimientos/entrevista-01.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/02-requerimientos/entrevista-01.md), [`problema.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/02-requerimientos/problema.md) | ✅ |
| 6.4.2 Análisis de requisitos del sistema | Matriz de requerimientos (RF y RNF) | SW1 [`02-requerimientos/matriz-requerimientos.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/02-requerimientos/matriz-requerimientos.md) | ✅ |
| 6.4.3 Diseño arquitectónico del sistema | Arquitectura de despliegue (backend, frontend, Oracle, Redis, nginx) | SW1 [`07-arquitectura/documento-arquitectura.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/07-arquitectura/documento-arquitectura.md); LP2 `deploy/compose.yml` | ✅ |
| 6.4.4 Implementación | El sistema completo se construye (ver 7.1) | LP2 | ✅ |
| 6.4.5 Integración del sistema | Pila completa con Docker Compose y prueba de humo | LP2 `deploy/compose.yml`, `deploy/smoke.sh` | 🟡 |
| 6.4.6 Pruebas de calificación del sistema | Casos de prueba ejecutados contra los requerimientos | SW1 [`08-pruebas/reporte-ejecucion.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/08-pruebas/reporte-ejecucion.md) | 🟡 |
| 6.4.7 Instalación del software | No se instaló en el minimarket dentro del proyecto; las imágenes Docker de LP2 (`sales-backend/Dockerfile`, `sales-frontend/Dockerfile`) solo preparan una instalación futura | — | ➖ |
| 6.4.8 Soporte a la aceptación del software | Acta de aceptación firmada por la patrocinadora y capacitación de los usuarios | SW1 [`10-integrador/acta-aceptacion.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/10-integrador/acta-aceptacion.md), [`09-entrega/capacitacion.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/09-entrega/capacitacion.md) | ✅ |
| 6.4.9 Operación del software | El sistema no está en producción | — | ➖ |
| 6.4.10 Mantenimiento del software | Aún no hay mantenimiento: el proyecto termina en la entrega | — | ➖ |
| 6.4.11 Retiro del software | No corresponde | — | ➖ |

*Nota:* 6.4.7 se marca «No aplica» porque la entrega del curso es una **demostración**, no una instalación en la tienda;
si la patrocinadora decide usarlo en la segunda tienda, pasa a ser obligatorio. 6.4.8 sí está evidenciado: la patrocinadora
firmó un acta de aceptación y los usuarios recibieron capacitación. *Por qué parciales:* la prueba de humo y la calificación
cubren el flujo principal de venta, pero no todos los requerimientos no funcionales.

### 7.1 Procesos de implementación del software

| Proceso | Actividad del Sistema de Ventas | Evidencia | Estado |
|---|---|---|:---:|
| 7.1.1 Implementación del software | Construcción semana a semana en ramas | LP2 ramas `semana-01` a `semana-16` | ✅ |
| 7.1.2 Análisis de requisitos del software | Contrato OpenAPI y criterios de aceptación de las historias | LP2 `OpenApiConfig.java`; SW1 [`05-scrum/historias-usuario.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/05-scrum/historias-usuario.md) | ✅ |
| 7.1.3 Diseño arquitectónico del software | Módulos verificados con Spring Modulith (catálogo, ventas, seguridad) | SA `ModularityTests.java` | ✅ |
| 7.1.4 Diseño detallado del software | Diagramas de clases, secuencia y estados; diccionario de datos | SW1 [`diagramas/`](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-16/proyecto/diagramas), [`07-arquitectura/diccionario-datos.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/07-arquitectura/diccionario-datos.md) | 🟡 |
| 7.1.5 Construcción del software | 74 archivos Java (backend) y la SPA Angular, con pruebas unitarias | SA `sales-backend/src/`, `sales-frontend/src/` | ✅ |
| 7.1.6 Integración del software | Pruebas de integración contra Oracle (`*IT`) | SA `FlujoVentaIT.java`, `ErroresHttpIT.java` | ✅ |
| 7.1.7 Pruebas de calificación del software | 104 pruebas unitarias + 20 de integración + E2E con Playwright | SA `src/test/`, `sales-frontend/e2e/` | ✅ |

*Por qué parcial:* los diagramas de diseño se dibujaron en SW1 **después** de programar en LP2; describen el sistema, pero no guiaron su construcción.

### 7.2 Procesos de soporte del software

| Proceso | Actividad del Sistema de Ventas | Evidencia | Estado |
|---|---|---|:---:|
| 7.2.1 Gestión de la documentación del software | README por componente, manual técnico y de usuario | LP2 `README.md`, `CHANGELOG.md`; SW1 `09-entrega/` | ✅ |
| 7.2.2 Gestión de la configuración del software | Git, ramas por semana, líneas base | LP2 ramas; SW1 [`03-configuracion/lineas-base.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/03-configuracion/lineas-base.md) | ✅ |
| 7.2.3 Aseguramiento de la calidad del software | No hay plan de aseguramiento ni registros de revisión independiente | — | ❌ |
| 7.2.4 Verificación del software | Pruebas automatizadas y umbral de cobertura (80 % líneas, 55 % ramas) | SA `pom.xml` (JaCoCo); LP2 `.github/workflows/ci.yml` | ✅ |
| 7.2.5 Validación del software | Sprint Review con la patrocinadora | SW1 [`05-scrum/sprint-01/sprint-review.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/05-scrum/sprint-01/sprint-review.md) | 🟡 |
| 7.2.6 Revisión del software | Pull requests con plantilla de revisión en SW1; no hay registros de revisión del código en LP2 | SW1 `.github/pull_request_template.md` | 🟡 |
| 7.2.7 Auditoría del software | Auditoría de la configuración (AC-01 a AC-16) en SW1; **nunca** una auditoría del producto | SW1 [`06-openup/auditoria-configuracion.md`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/06-openup/auditoria-configuracion.md) | 🟡 |
| 7.2.8 Resolución de problemas del software | Registro de defectos con causa, corrección y cierre, pero solo para los 3 defectos de la ejecución final de pruebas (SW1, semana 15); las correcciones hechas durante la construcción en LP2 no tienen registro | SW1 [`08-pruebas/registro-defectos.csv`](https://github.com/upeu271/271-SW1-corp-sales/blob/semana-16/proyecto/08-pruebas/registro-defectos.csv) | 🟡 |

*Por qué sin evidencia:* 7.2.3 no tiene ningún registro (nadie distinto de los desarrolladores revisó la calidad).
*Por qué parciales:* 7.2.5 valida con la patrocinadora solo en las Sprint Review, sin criterios de validación del producto final;
7.2.6 tiene una plantilla de revisión en SW1, pero ningún registro de revisión del código de LP2; 7.2.7 auditó la configuración, nunca el producto;
7.2.8 registra problemas solo al final (3 defectos de la semana 15), no durante la construcción, donde hubo 5 correcciones sin registro.
**El vacío de 7.2.3 y la cobertura parcial de 7.2.8 justifican esta auditoría.**

### 7.3 Procesos de reutilización del software

| Proceso | Estado | Por qué |
|---|:---:|---|
| 7.3.1 Ingeniería del dominio | ➖ | No hay una línea de productos ni componentes pensados para reutilizar |
| 7.3.2 Gestión de activos reutilizables | ➖ | Ídem |
| 7.3.3 Gestión del programa de reutilización | ➖ | Ídem |

## 4. Resumen

| Grupo | Procesos | ✅ | 🟡 | ❌ | ➖ |
|---|:---:|:---:|:---:|:---:|:---:|
| 6.1 Acuerdo | 2 | 0 | 1 | 0 | 1 |
| 6.2 Habilitación organizacional | 5 | 0 | 2 | 0 | 3 |
| 6.3 Proyecto | 7 | 3 | 4 | 0 | 0 |
| 6.4 Técnicos | 11 | 5 | 2 | 0 | 4 |
| 7.1 Implementación del software | 7 | 6 | 1 | 0 | 0 |
| 7.2 Soporte del software | 8 | 3 | 4 | 1 | 0 |
| 7.3 Reutilización | 3 | 0 | 0 | 0 | 3 |
| **Total** | **43** | **17** | **14** | **1** | **11** |

De los 32 procesos que aplican, 17 tienen evidencia completa (53 %), 14 parcial y 1 ninguna.

**Lectura del equipo:** el proyecto es fuerte en lo **técnico** (construir y probar) y débil en lo que **asegura** la calidad
(aseguramiento independiente, resolución de problemas, medición con propósito). Esa es la pregunta de la auditoría:
*¿un producto que pasa sus pruebas, construido con procesos de aseguramiento débiles, es confiable para crecer a una segunda tienda?*

## 5. Equivalencia con la ISO/IEC/IEEE 12207:2017

La edición internacional vigente reorganiza los procesos en **4 grupos y 30 procesos**. Lo más visible para este proyecto:

| En la 2008 (NTP 2016) | En la 2017 |
|---|---|
| 6.3 Procesos del proyecto | 6.3 Procesos de gestión técnica, que agregan **Aseguramiento de la calidad** (6.3.8) |
| 7.1 Implementación del software (7 procesos) | Integrados en los 14 procesos técnicos (definición de requisitos, arquitectura, diseño, implementación, integración, **verificación**, transición, **validación**…) |
| 7.2.3 Aseguramiento de la calidad del software | 6.3.8 Aseguramiento de la calidad |
| 7.2.6 Revisión y 7.2.7 Auditoría del software | Ya no son procesos separados; la correspondencia exacta está en el anexo de equivalencias de la 2017 (PENDIENTE: confirmar en el anexo a qué procesos pasan) |
| 7.3 Reutilización | Desaparece como grupo |

## 6. Preguntas abiertas para la semana 2

1. ¿Qué medir para saber si el proceso de construcción fue bueno? Hay 57 commits: ¿cuántos corrigen defectos y cuánto tardó cada entrega?
2. ¿Qué instrumento usaría un aseguramiento de calidad independiente (7.2.3) para revisar un artefacto sin depender de quien lo hizo?
3. El historial de LP2 muestra 16 semanas de trabajo: ¿coinciden las fechas de los commits con ese calendario?
