# Plantilla · Mapa de procesos del ciclo de vida (NTP-ISO/IEC 12207:2016)

**Para qué sirve y cuándo se llena (semana 1).** El mapa ubica cada actividad de tu proyecto en uno de los 43 procesos de la
ISO/IEC 12207:2008, que adopta la NTP-ISO/IEC 12207:2016, y anota dónde está la evidencia. No evalúa todavía si el proceso es bueno:
solo dice si existe y deja rastro. En la **ruta de auditoría** buscas la evidencia de lo que el proyecto ya hizo; en la **ruta de desarrollo**
escribes el artefacto que dejará cada proceso y la semana en que lo tendrás (modo plan). Se llena en la semana 1 y se vuelve a revisar en
la Unidad 3, cuando llegan los checklists de auditoría.

## Instrucciones

1. Descarga el [CSV con los 43 procesos](csv/mapa-procesos-12207.csv) (UTF-8, separado por comas; abre en Excel o LibreOffice) y guárdalo
   como `proyecto/01-procesos/mapa-procesos-12207.csv`. El CSV es la **fuente**; el `.md` es la vista que se lee en GitHub.
2. Llena una fila por proceso: `actividad` (qué hizo o hará tu proyecto), `evidencia` (enlace o ruta del archivo, commit o reporte) y
   `estado` con una de las cuatro marcas: ✅ evidenciado · 🟡 parcial · ❌ sin evidencia · ➖ no aplica.
3. Todo ➖ lleva su justificación de alcance. «No lo hicimos» no es ➖: es ❌.
4. Debajo de cada grupo, explica en una línea **por qué** cada 🟡 y cada ❌.
5. Cierra con la tabla resumen, el porcentaje de ✅ sobre los procesos que **aplican** (43 menos los ➖) y los vacíos que guiarán el trabajo.
6. Los nombres en español son traducción del curso: mantén el nombre en inglés entre paréntesis la primera vez que cites un proceso.

## Plantilla

```markdown
# Mapa de procesos del ciclo de vida · <nombre del sistema>

| Campo | Valor |
|---|---|
| Norma de referencia | NTP-ISO/IEC 12207:2016 (adopta la ISO/IEC 12207:2008: 7 grupos y 43 procesos) |
| Ruta | <Auditoría: evidencia de lo hecho / Desarrollo: plan de evidencias> |
| Objeto | <proyecto y organización> |
| Elaborado por | <nombre (rol)>, revisado por <nombre (rol)> |
| Fecha | <dd/mm/aaaa> (semana 1) |
| Versión | 1.0 |

## 1. Escala

| Marca | Significado |
|---|---|
| ✅ Evidenciado | Hay un artefacto o registro que muestra que el proceso se ejecutó |
| 🟡 Parcial | Hay rastro, pero incompleto (falta un registro, una aprobación o una parte) |
| ❌ Sin evidencia | El proceso debió ejecutarse y no se encontró registro |
| ➖ No aplica | No corresponde al alcance (se justifica) |

**Fuentes de evidencia**

| Código | Fuente | Enlace |
|---|---|---|
| <COD> | <repositorio o carpeta> | <URL> |

## 2. Mapa por grupo de procesos

### 6.1 Procesos de acuerdo

| Proceso | Actividad del proyecto | Evidencia | Estado |
|---|---|---|:---:|
| 6.1.1 Adquisición (*Acquisition*) | <...> | <enlace> | <✅/🟡/❌/➖> |
| 6.1.2 Suministro (*Supply*) | <...> | <enlace> | <...> |

*Por qué parciales o sin evidencia:* <...>

### 6.2 Procesos de habilitación organizacional del proyecto

| Proceso | Actividad del proyecto | Evidencia | Estado |
|---|---|---|:---:|
| 6.2.1 Gestión del modelo de ciclo de vida | <...> | <...> | <...> |
| 6.2.2 Gestión de la infraestructura | <...> | <...> | <...> |
| 6.2.3 Gestión del portafolio de proyectos | <...> | <...> | <...> |
| 6.2.4 Gestión de recursos humanos | <...> | <...> | <...> |
| 6.2.5 Gestión de la calidad | <...> | <...> | <...> |

### 6.3 Procesos del proyecto

| Proceso | Actividad del proyecto | Evidencia | Estado |
|---|---|---|:---:|
| 6.3.1 Planificación del proyecto | <...> | <...> | <...> |
| 6.3.2 Evaluación y control del proyecto | <...> | <...> | <...> |
| 6.3.3 Gestión de decisiones | <...> | <...> | <...> |
| 6.3.4 Gestión de riesgos | <...> | <...> | <...> |
| 6.3.5 Gestión de la configuración | <...> | <...> | <...> |
| 6.3.6 Gestión de la información | <...> | <...> | <...> |
| 6.3.7 Medición | <...> | <...> | <...> |

### 6.4 Procesos técnicos

| Proceso | Actividad del proyecto | Evidencia | Estado |
|---|---|---|:---:|
| 6.4.1 Definición de requisitos de las partes interesadas | <...> | <...> | <...> |
| 6.4.2 Análisis de requisitos del sistema | <...> | <...> | <...> |
| 6.4.3 Diseño arquitectónico del sistema | <...> | <...> | <...> |
| 6.4.4 Implementación | <...> | <...> | <...> |
| 6.4.5 Integración del sistema | <...> | <...> | <...> |
| 6.4.6 Pruebas de calificación del sistema | <...> | <...> | <...> |
| 6.4.7 Instalación del software | <...> | <...> | <...> |
| 6.4.8 Soporte a la aceptación del software | <...> | <...> | <...> |
| 6.4.9 Operación del software | <...> | <...> | <...> |
| 6.4.10 Mantenimiento del software | <...> | <...> | <...> |
| 6.4.11 Retiro del software | <...> | <...> | <...> |

### 7.1 Procesos de implementación del software

| Proceso | Actividad del proyecto | Evidencia | Estado |
|---|---|---|:---:|
| 7.1.1 Implementación del software | <...> | <...> | <...> |
| 7.1.2 Análisis de requisitos del software | <...> | <...> | <...> |
| 7.1.3 Diseño arquitectónico del software | <...> | <...> | <...> |
| 7.1.4 Diseño detallado del software | <...> | <...> | <...> |
| 7.1.5 Construcción del software | <...> | <...> | <...> |
| 7.1.6 Integración del software | <...> | <...> | <...> |
| 7.1.7 Pruebas de calificación del software | <...> | <...> | <...> |

### 7.2 Procesos de soporte del software

| Proceso | Actividad del proyecto | Evidencia | Estado |
|---|---|---|:---:|
| 7.2.1 Gestión de la documentación del software | <...> | <...> | <...> |
| 7.2.2 Gestión de la configuración del software | <...> | <...> | <...> |
| 7.2.3 Aseguramiento de la calidad del software | <...> | <...> | <...> |
| 7.2.4 Verificación del software | <...> | <...> | <...> |
| 7.2.5 Validación del software | <...> | <...> | <...> |
| 7.2.6 Revisión del software | <...> | <...> | <...> |
| 7.2.7 Auditoría del software | <...> | <...> | <...> |
| 7.2.8 Resolución de problemas del software | <...> | <...> | <...> |

### 7.3 Procesos de reutilización del software

| Proceso | Actividad del proyecto | Evidencia | Estado |
|---|---|---|:---:|
| 7.3.1 Ingeniería del dominio | <...> | <...> | <...> |
| 7.3.2 Gestión de activos reutilizables | <...> | <...> | <...> |
| 7.3.3 Gestión del programa de reutilización | <...> | <...> | <...> |

## 3. Resumen

| Grupo | Procesos | ✅ | 🟡 | ❌ | ➖ |
|---|:---:|:---:|:---:|:---:|:---:|
| 6.1 Acuerdo | 2 | <n> | <n> | <n> | <n> |
| 6.2 Habilitación organizacional | 5 | <n> | <n> | <n> | <n> |
| 6.3 Proyecto | 7 | <n> | <n> | <n> | <n> |
| 6.4 Técnicos | 11 | <n> | <n> | <n> | <n> |
| 7.1 Implementación del software | 7 | <n> | <n> | <n> | <n> |
| 7.2 Soporte del software | 8 | <n> | <n> | <n> | <n> |
| 7.3 Reutilización | 3 | <n> | <n> | <n> | <n> |
| **Total** | **43** | <n> | <n> | <n> | <n> |

De los <43 − ➖> procesos que aplican, <n> tienen evidencia completa (<%>), <n> parcial y <n> ninguna.

**Lectura del equipo:** <dónde es fuerte el proyecto, dónde es débil y qué pregunta guiará la auditoría o el desarrollo>.
```

> [!TIP]
> Puedes contar las marcas desde la terminal: `grep -c "^| [67]\.[0-9]\.[0-9]*.*| ❌ |" proyecto/01-procesos/mapa-procesos-12207.md`.

## Ejemplo lleno: caso guía

Resumen del [mapa de procesos del Sistema de Ventas](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-01/proyecto/01-procesos/mapa-procesos-12207.md)
(rama `semana-01`, elaborado por Helena y revisado por Fernanda el 17/03/2027). Fuentes de evidencia: LP2 (construcción y 57 commits),
SW1 (gestión del Equipo Puente, rama `semana-16`) y SA (`sistema-auditado/`).

Algunas filas, tal como están en el mapa:

| Proceso | Actividad del Sistema de Ventas | Evidencia | Estado |
|---|---|---|:---:|
| 6.1.1 Adquisición | El minimarket no compra software a un tercero: el equipo es interno | — | ➖ |
| 6.3.1 Planificación del proyecto | Charter, EDT, Product Backlog, plan del proyecto OpenUP | SW1 `04-charter/`, `06-openup/plan-proyecto.md` | ✅ |
| 6.3.7 Medición | Velocidad y burndown en Scrum; cobertura en LP2 | SW1 `05-scrum/sprint-01/metricas.md`; LP2 umbral de JaCoCo | 🟡 |
| 7.1.4 Diseño detallado del software | Diagramas de clases, secuencia y estados; diccionario de datos | SW1 `diagramas/`, `07-arquitectura/diccionario-datos.md` | 🟡 |
| 7.2.3 Aseguramiento de la calidad del software | No hay plan de aseguramiento ni registros de revisión independiente | — | ❌ |
| 6.4.8 Soporte a la aceptación del software | Acta de aceptación firmada por la patrocinadora y capacitación de los usuarios | SW1 `10-integrador/acta-aceptacion.md`, `09-entrega/capacitacion.md` | ✅ |
| 7.2.8 Resolución de problemas del software | Registro de defectos con causa, corrección y cierre, pero solo de los 3 defectos de la ejecución final de pruebas; las correcciones de la construcción en LP2 no tienen registro | SW1 `08-pruebas/registro-defectos.csv` | 🟡 |

Resumen del caso guía:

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

De los 32 procesos que aplican, 17 tienen evidencia completa (53 %), 14 parcial y 1 ninguna (7.2.3 Aseguramiento de la calidad). La lectura del equipo: el proyecto es fuerte en
construir y probar, y débil en lo que **asegura** la calidad (aseguramiento independiente, resolución de problemas, medición con propósito).
