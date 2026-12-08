# Plantilla · Acta de conformación del equipo

**Para qué sirve y cuándo se llena (semana 1).** El acta deja por escrito quiénes son, qué ruta eligieron (auditoría o desarrollo),
sobre qué proyecto trabajarán, qué rol tiene cada integrante y qué acuerdos van a cumplir. Sirve para las dos rutas: en la de auditoría
declara el objeto auditado y sus fuentes de evidencia; en la de desarrollo, el sistema que construirán y para quién. Se llena en la
semana 1 y se actualiza (con nueva versión) si cambia un integrante, un rol o un acuerdo.

## Instrucciones

1. Copia la plantilla a `proyecto/00-equipo/acta-equipo.md` en el repositorio de tu equipo y reemplaza cada `<...>`.
2. Elige **una** ruta y borra la sección 1 que no corresponde (1A auditoría o 1B desarrollo).
3. Asigna un rol a cada integrante según su fortaleza y lo que quiere aprender; que todos los roles de la tabla tengan dueño.
4. Escribe al menos **seis acuerdos verificables**: al final del semestre alguien debe poder decir «se cumplió» o «no se cumplió».
   Incluye obligatoriamente uno de **evidencia** y uno de **independencia**.
5. No pongas datos personales sensibles (teléfonos, DNI, direcciones). Cada integrante marca su conformidad en un commit propio o
   aprobando el pull request.

## Plantilla

```markdown
# Acta de conformación del equipo

| Campo | Valor |
|---|---|
| Proyecto integrador | <nombre del proyecto> |
| Ruta del proyecto | <Auditoría / Desarrollo> |
| Equipo | <nombre del equipo> |
| Curso | Ingeniería de Software II · UPeU · Semestre <semestre> |
| Fecha de conformación | <dd/mm/aaaa> (semana 1) |
| Repositorio del equipo | <organización/repositorio> |
| Versión | 1.0 |

## 1A. Qué vamos a auditar (solo ruta de auditoría)

| Elemento | Dónde está la evidencia |
|---|---|
| **Producto**: <sistema, tecnologías> | <carpeta o repositorio del código, rama y commit> |
| **Proceso de construcción** | <repositorio con el historial de commits> |
| **Gestión del proyecto** | <repositorio o carpeta con Charter, backlog, actas, cambios, pruebas> |

**Equipo auditado:** <nombres o nombre del equipo>.
**Patrocinador de la auditoría:** <nombre y cargo>, que quiere saber <qué decisión tomará con el informe>.

## 1B. Qué vamos a desarrollar (solo ruta de desarrollo)

| Elemento | Descripción |
|---|---|
| **Sistema** | <qué hará, en una oración> |
| **Organización y patrocinador** | <organización, nombre y cargo del patrocinador> |
| **Tecnologías previstas** | <backend, frontend, base de datos> |
| **Equipo que nos auditará** | <nombre del equipo par, se confirma en la Unidad 3> |

## 2. Integrantes, fortalezas y rol

| Integrante | Fortaleza declarada | Quiere aprender | Rol |
|---|---|---|---|
| <nombre> | <en qué es fuerte> | <qué quiere aprender> | <rol y responsabilidades> |

> Roles sugeridos, **auditoría**: auditor(a) líder · métricas y herramientas · procesos (12207 y 29110) · producto (25010) · documentación y evidencias.
> Roles sugeridos, **desarrollo**: gerente del proyecto · líder técnico · analista y diseño · programación · aseguramiento de la calidad (no revisa lo que programa).

## 3. Propósito del equipo

<Una o dos oraciones: qué van a evaluar o construir, con qué normas y qué entregarán al patrocinador.>

## 4. Acuerdos de trabajo

1. **Reunión semanal:** <día, hora, duración y modalidad>.
2. **Evidencia:** <por ejemplo: toda afirmación lleva un enlace a un archivo, commit o reporte>.
3. **Cifras:** <de dónde salen las métricas; por ejemplo: solo de reportes generados por script>.
4. **Entregas internas:** <plazo interno antes de la entrega al docente>.
5. **Revisión cruzada:** <regla de pull request y quién aprueba>.
6. **Independencia:** <quién no puede revisar o auditar qué>.
7. **Desacuerdos:** <cómo se decide y dónde se anota>.
8. <otro acuerdo verificable>

## 5. Herramientas

| Necesidad | Herramienta |
|---|---|
| Repositorio y revisión | <GitHub, ramas y pull requests> |
| Documentos y registros | <Markdown y CSV; Word para el informe APA 7> |
| Medición | <herramientas de código y de proceso> |
| Diagramas | <Mermaid u otra> |
| Comunicación | <canal oficial> |

## 6. Conformidad

| Integrante | Conforme | Fecha |
|---|:---:|---|
| <nombre> | <✔> | <dd/mm/aaaa> |
```

**Lista de verificación antes del pull request**

- [ ] La ruta está elegida y solo quedó la sección 1 que corresponde.
- [ ] Cada integrante tiene un rol y todos los roles tienen dueño.
- [ ] Hay seis o más acuerdos y cada uno se puede verificar con un sí o un no.
- [ ] Hay un acuerdo de evidencia y uno de independencia.
- [ ] Todos dieron su conformidad y no hay datos personales sensibles.

## Ejemplo lleno: caso guía

Resumen del [acta del Equipo Faro](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-01/proyecto/00-equipo/acta-equipo.md)
(rama `semana-01`, fecha 15/03/2027):

| Campo | Valor en el caso guía |
|---|---|
| Ruta | Auditoría |
| Objeto | Sistema de Ventas del Minimarket El Puente: producto en `sistema-auditado/` (LP2, rama `semana-16`, commit `c74c651`), construcción en el historial de LP2 y gestión en los artefactos de SW1 (rama `semana-16`) |
| Equipo auditado | Equipo Puente (Ana, Bruno, Carla, Diego y Elena) |
| Patrocinadora | Rosa, gerente, que quiere saber si puede confiar en el sistema y en el equipo antes de ampliarlo a una segunda tienda |
| Roles | Fernanda, auditora líder · Gabriel, métricas y herramientas · Helena, procesos · Iván, producto · Julia, documentación y registro de evidencias |
| Acuerdos (8) | Reunión semanal los miércoles a las 19:00 · **toda afirmación lleva su evidencia** · las cifras salen de un script · entregas internas el sábado a las 20:00 · revisión cruzada con pull request · **independencia**: quien construyó o refactorizó algo no lo audita · desacuerdos con datos y, sin consenso en 10 minutos, decide la auditora líder · los hallazgos describen hechos, nunca juicios sobre personas |
| Conformidad | Los cinco integrantes, 15/03/2027 |

> La organización, la patrocinadora y los integrantes son ficticios; el sistema auditado es real.
