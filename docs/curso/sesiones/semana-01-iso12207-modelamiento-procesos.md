# Semana 1 · NTP ISO/IEC 12207: modelamiento de procesos del ciclo de vida del software

<!-- gen:encabezado -->
| Unidad | Semana | Fechas | Rama de inicio | Rama de llegada | Tiempo total |
|---|:---:|---|---|---|---|
| 1. Calidad en los procesos de desarrollo de software | 1 de 16 | 15/03–21/03/2027 | ninguna (empiezas desde cero) | [`semana-01`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-01) | 4 h académicas (2 h teoría + 2 h práctica) + 1 h autónoma |
<!-- /gen:encabezado -->

<!-- gen:meditacion -->
## 🙏 Meditación (3–5 min) · De corazón, aunque nadie revise

**Dimensión del carácter:** Firmeza de propósito

**Lectura:** Colosenses 3:23

**Idea central del pasaje:** Pablo invita a hacer todo trabajo con entrega completa, como un servicio a Dios y no solo para quedar bien ante las personas. El valor de lo que hacemos no depende de quién nos está mirando.

Hoy encontrarás, en el mapa de procesos del Sistema de Ventas, un vacío curioso: no hay evidencia de aseguramiento de la calidad. Nadie distinto de quienes programaron revisó el trabajo. Y, sin embargo, el sistema funciona y pasa sus pruebas. ¿Cómo es posible? Porque mucha de la calidad que existe en el software no la pone una norma ni un auditor: la pone una persona que decidió hacer las cosas bien aunque nadie fuera a revisarlas. Este curso te enseñará a auditar, a exigir evidencias y a no confiar en la palabra de nadie. Pero empieza por algo más profundo: la excelencia como propósito propio. Un equipo que trabaja «de corazón» escribe la prueba que nadie pidió, anota el defecto que nadie vio y documenta la decisión que nadie preguntó. Esa firmeza de propósito no reemplaza al proceso, pero le da alma: los registros dejan de ser trámite y se vuelven el rastro honesto de un trabajo bien hecho.

**Para dialogar:** ¿Qué harías distinto en tu proyecto si supieras que nadie lo va a revisar nunca? ¿Y si supieras que lo revisará alguien a quien respetas mucho?

**Aplicación práctica:** Al firmar el acta de tu equipo, escribe un acuerdo de calidad que cumplirías aunque el docente no lo evaluara, y cúmplelo desde esta semana.

<sub>Esta meditación forma parte de las [16 meditaciones del curso](../../meditaciones.md).</sub>
<!-- /gen:meditacion -->

## 🎯 Meta de hoy

Hoy empiezas un curso distinto a los anteriores. En LP2 **programaste** el Sistema de Ventas y en SW1 lo **gestionaste**. Ahora vas a
**evaluarlo con evidencia**: qué tan buenos son sus procesos, qué tan bueno es el producto y qué tan maduro es el equipo que lo hizo.

Al terminar la sesión, tu equipo tendrá **dos artefactos** en su repositorio:

1. El **acta de conformación del equipo**, con la ruta elegida (auditoría o desarrollo), los roles y unos acuerdos que se puedan verificar.
2. El **mapa de procesos del ciclo de vida** según la NTP-ISO/IEC 12207:2016: los 43 procesos de la norma, cada uno con la actividad
   de tu proyecto que le corresponde, la evidencia y un estado (✅ 🟡 ❌ ➖).

¿Para qué sirve? El producto de la Unidad 1 es un **Project Charter fundamentado en la 12207 y la 29110**. No puedes fundamentar nada
en una norma si no sabes qué procesos existen en tu proyecto y dónde está su rastro. El mapa de hoy es la base de ese Charter y la
primera página de tu informe final.

## 🔥 Reto de arranque

Lee este caso. Es **hipotético** (lo armamos para la clase), pero se parece mucho a lo que pasa en organizaciones pequeñas.

> Una ferretería de barrio usa desde hace dos años un sistema de facturación hecho por un practicante. **Funciona**: emite comprobantes,
> calcula el stock y nunca se ha caído. Un día cambia una tasa de impuesto y hay que modificar el cálculo. El practicante ya no está.
> El nuevo programador descubre que hay **tres copias** del código en distintas computadoras y nadie sabe cuál está instalada en la caja.
> No hay registro de los errores que se corrigieron, ni pruebas, ni un documento que diga qué debía hacer el sistema.
> El cambio, que era de una línea, toma **tres semanas**: dos para averiguar qué versión era la buena y una para probar «a mano» que no se rompió nada.

En grupos de tres, durante **7 minutos**:

1. El sistema funcionaba. ¿Entonces cuál era el problema de **calidad**?
2. Hagan una lista de **lo que faltaba** (no de lo que estaba mal en el código).
3. ¿Qué **evidencia** le pedirían al dueño para saber, *antes* del cambio, si el sistema era confiable?

> [!NOTE]
> Lo que faltaba no eran líneas de código sino **procesos**: controlar las versiones (gestión de la configuración), registrar y cerrar
> los problemas (resolución de problemas), documentar (gestión de la documentación) y que alguien distinto revisara la calidad
> (aseguramiento de la calidad). La NTP-ISO/IEC 12207 les pone nombre a todos ellos. Al final del taller verás que el Sistema de Ventas,
> que también **funciona**, no tiene ningún registro de uno de ellos (aseguramiento de la calidad) y solo registra a medias otro (resolución de problemas).

## 🗺️ Ruta de la sesión

<!-- gen:ruta -->
| Bloque | Duración | Reloj |
|---|:---:|:---:|
| Meditación y reto de arranque | 15 min | 0:00 – 0:15 |
| Teoría en corto + explicación interactiva | 60 min | 0:15 – 1:15 |
| Taller guiado sobre el caso | 60 min | 1:15 – 2:15 |
| Ahora tu proyecto | 50 min | 2:15 – 3:05 |
| Dinámica de equipo | 25 min | 3:05 – 3:30 |
| Retos por niveles | 15 min | 3:30 – 3:45 |
| Autoevaluación y cierre | 15 min | 3:45 – 4:00 |
<!-- /gen:ruta -->

## 📚 Teoría en corto

### El curso en una pantalla

Este curso responde una pregunta: **¿qué tan bueno es un software y qué tan maduro es el equipo que lo hace?** Se responde con normas,
cada una mirando una cosa distinta:

| Unidad | Mira… | Norma o modelo | Pregunta |
|---|---|---|---|
| 1 | Los **procesos** | NTP-ISO/IEC 12207:2016 e ISO/IEC 29110 | ¿El proyecto hizo lo que había que hacer, y quedó registrado? |
| 2 | El **producto** | ISO/IEC 25010:2023 | ¿El software es mantenible, seguro, fiable…? |
| 3 | La **madurez** | CMMI-DEV v1.3 y el método SCAMPI | ¿El equipo trabaja de forma gestionada y repetible? |

**Dos rutas.** Tu equipo elige hoy una ruta y la mantiene todo el semestre:

| | 🔎 Ruta de **auditoría** | 🛠️ Ruta de **desarrollo** |
|---|---|---|
| Qué haces | Auditas un proyecto que ya existe (de un curso anterior, de tu trabajo o de una organización cercana) | Desarrollas un sistema pequeño aplicando las normas desde el primer día |
| Mapa de procesos de hoy | Buscas la **evidencia** de cada proceso en lo que el proyecto ya hizo | Decides qué procesos **vas a ejecutar** y qué evidencia dejará cada uno |
| Informe final | Informe de auditoría de calidad y madurez | Informe de desarrollo de software con secciones de calidad |

El caso guía sigue la ruta de auditoría: el *Equipo Faro* (ficticio) audita el Sistema de Ventas del *Minimarket El Puente* (ficticio).
El sistema auditado es **real**: es el código de LP2 copiado en `sistema-auditado/`.

### ¿Qué es un proceso y por qué evaluarlo?

Un **proceso** es un conjunto de actividades relacionadas que se hacen con un **propósito** y dejan un **resultado** que se puede comprobar.
«Programar» es una actividad; «gestionar la configuración» es un proceso: tiene un propósito (saber siempre qué versión es la buena),
actividades (identificar elementos, controlar cambios, registrar su estado, auditarlos) y deja rastro (líneas base, solicitudes de cambio, etiquetas en git).

La idea de fondo de este curso: **la calidad del producto depende de la calidad del proceso que lo produce**. Un sistema puede pasar sus
pruebas hoy por suerte o por talento individual; un proceso controlado hace que el próximo cambio también salga bien.

<!-- PENDIENTE: contrastar con el texto de la NTP cómo describe la norma cada proceso (propósito, resultados, actividades y tareas). Aquí se usa una definición propia del curso. -->

### La NTP-ISO/IEC 12207:2016

| Dato | Valor | Confianza |
|---|---|---|
| Norma | **NTP-ISO/IEC 12207:2016**, «Ingeniería de software y sistemas. Procesos del ciclo de vida del software», 3.ª edición | Verificado (CTN-ISSI) |
| Adopta | La **ISO/IEC 12207:2008**: **7 grupos y 43 procesos** | Muy probable (ver [fuentes](../fuentes.md)) |
| En el Estado peruano | Su uso es obligatorio en las entidades del Sistema Nacional de Informática (R.M. N.° 041-2017-PCM) | Parcial: citada en directivas públicas |
| Edición internacional posterior | ISO/IEC/IEEE 12207:2017: **4 grupos y 30 procesos** | Verificado |

La 12207 **no es una metodología**: no te dice si usar Scrum u OpenUP. Es un **catálogo de procesos** que todo ciclo de vida debería cubrir,
y un lenguaje común para comparar proyectos. Además, su Anexo A trae un proceso de **adaptación** (*Tailoring*): ningún proyecto ejecuta
los 43 procesos; decides cuáles aplican y lo **justificas**.

Los 43 procesos se reparten en dos cláusulas y siete grupos. Los nombres en español son traducción del curso (la NTP es de pago); cuando cites
la norma, da también el nombre en inglés.

| Cláusula | Grupo | Procesos | Ejemplos |
|---|---|:---:|---|
| 6 · Contexto del sistema | 6.1 Acuerdo (*Agreement*) | 2 | Adquisición, Suministro |
| | 6.2 Habilitación organizacional del proyecto (*Organizational Project-Enabling*) | 5 | Modelo de ciclo de vida, Infraestructura, Calidad |
| | 6.3 Proyecto (*Project*) | 7 | Planificación, Riesgos, Configuración, Medición |
| | 6.4 Técnicos (*Technical*) | 11 | Requisitos de las partes interesadas, Integración, Operación, Mantenimiento |
| 7 · Específicos del software | 7.1 Implementación del software | 7 | Análisis de requisitos, Diseño, Construcción, Pruebas de calificación |
| | 7.2 Soporte del software | 8 | Documentación, Configuración, **Aseguramiento de la calidad**, Verificación, Validación, Revisión, Auditoría, Resolución de problemas |
| | 7.3 Reutilización del software | 3 | Ingeniería del dominio, Activos reutilizables |
| | **Total** | **43** | 25 de sistema + 18 de software |

```mermaid
flowchart LR
    A["6.1 Acuerdo<br/>¿quién pide y quién entrega?"] --> P["6.3 Proyecto<br/>planificar, controlar, medir"]
    O["6.2 Habilitación organizacional<br/>ciclo de vida, infraestructura, calidad"] -. habilita .-> P
    P --> T["6.4 Técnicos<br/>requisitos, arquitectura, integración, operación"]
    T --> I["7.1 Implementación del software<br/>analizar, diseñar, construir, probar"]
    S["7.2 Soporte del software<br/>documentar, verificar, asegurar, resolver"] -. apoya .-> I
    R["7.3 Reutilización<br/>activos para varios proyectos"] -. alimenta .-> I
```

> [!WARNING]
> En la edición 2008 el tercer grupo se llama **Proyecto** (*Project Processes*). «Gestión técnica» (*Technical Management*) es el nombre
> de la edición 2017. No los mezcles en tu mapa.

### Modelar el proceso: el mapa con cuatro marcas

**Modelar** los procesos de un proyecto, en esta semana, significa **ubicar** cada actividad real en un proceso de la norma y anotar
dónde está su rastro. Todavía no se juzga si el proceso es bueno (eso llega con los checklists de la Unidad 3); solo se pregunta *¿existe y deja evidencia?*

| Marca | Significado | Pregunta que lo decide |
|:---:|---|---|
| ✅ Evidenciado | Hay un artefacto o un registro que muestra que el proceso se ejecutó | ¿Puedo poner un enlace que lo pruebe? |
| 🟡 Parcial | Hay rastro, pero incompleto | ¿Falta un registro, una aprobación o una parte del proceso? |
| ❌ Sin evidencia | Debió ejecutarse y no hay registro que lo muestre | ¿El proyecto lo necesitaba y no lo hizo (o no lo dejó escrito)? |
| ➖ No aplica | No corresponde al alcance, **con justificación** | ¿Puedo explicar por qué no corresponde? |

Regla de oro: **un ➖ sin justificación es un ❌ escondido.**

### La 12207:2017, en una tabla

La edición internacional vigente reorganiza todo en 4 grupos y 30 procesos. Lo que más te importa para este curso:

| ISO/IEC 12207:2008 (la que adopta la NTP) | ISO/IEC/IEEE 12207:2017 |
|---|---|
| 7 grupos, 43 procesos | 4 grupos, 30 procesos |
| 6.3 Procesos del **proyecto** | 6.3 Procesos de **gestión técnica** (8), que incluyen 6.3.8 **Aseguramiento de la calidad** |
| 6.2 Habilitación organizacional (5) | 6.2 Habilitación organizacional (6): agrega **Gestión del conocimiento** |
| 7.1 Implementación y 7.2 Soporte del software | Ya no son grupos propios: su contenido se reparte entre los 14 procesos técnicos (6.4), como Verificación y Validación, y la gestión técnica |
| 7.3 Reutilización (3 procesos) | Ya no es un grupo propio |

El Anexo I de la 2017 trae la correspondencia completa entre ambas ediciones. El curso usa la 2008 porque es la que adopta la norma peruana vigente; la 2017 la usas para **comparar** y para leer artículos recientes.

<!-- gen:enlaces -->
> [!TIP]
> **Explicación interactiva de la semana 1:** [ábrela en GitHub Pages](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-01/)
> o, si clonaste el repositorio, con doble clic en [`docs/interactivo/semana-01/index.html`](../../interactivo/semana-01/index.html).
<!-- /gen:enlaces -->

## 🛠️ Taller guiado: el caso guía

Rosa, gerente del *Minimarket El Puente*, quiere abrir una **segunda tienda** con el mismo Sistema de Ventas. Antes de invertir, pide una
auditoría: ¿puede confiar en el sistema y en el equipo que lo hizo? El *Equipo Faro* acepta el encargo. Todo lo que hizo en su primera
semana está en la rama `semana-01`.

### Bloque A · Conoce el curso, el repositorio y las ramas

- [ ] Clona el repositorio del curso y entra en él:

  ```bash
  git clone git@github.com:upeu271/271-SW2-corp-sales.git
  cd 271-SW2-corp-sales
  ```

  Si no tienes una clave SSH configurada en GitHub, usa `https://github.com/upeu271/271-SW2-corp-sales.git`.

- [ ] Mira qué ramas hay. La rama `main` tiene el curso (guías, plantillas, herramientas); cada rama `semana-NN` tiene los artefactos
  del caso guía **tal como quedan al final de esa sesión**:

  ```bash
  git branch -r              # origin/main, origin/semana-01, ...
  git switch semana-01
  ls proyecto/               # 00-equipo  01-procesos  README.md
  ls sistema-auditado/       # ORIGEN.md  deploy  sales-backend  sales-frontend
  ```

- [ ] Abre [`proyecto/README.md`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-01/proyecto/README.md): tiene la tabla de
  qué artefacto se agrega cada semana. Esa tabla crecerá hasta la semana 16.
- [ ] Lee [`sistema-auditado/ORIGEN.md`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-01/sistema-auditado/ORIGEN.md) y ubica tres datos:

  | Dato | Valor |
  |---|---|
  | De dónde viene el código | Repositorio de LP2, rama `semana-16`, commit `c74c651` |
  | Qué se copió | `sales-backend/` (Spring Boot 4, Java 21, Oracle), `sales-frontend/` (Angular) y `deploy/` (Docker Compose) |
  | Qué se cambió al copiar | Se quitaron las claves RSA de desarrollo que el repositorio de origen versiona: eso ya es un **hallazgo** (semana 14) |

- [ ] Entiende las **tres fuentes de evidencia** que usará toda la auditoría:

  | Código | Fuente | Qué prueba |
  |---|---|---|
  | **SA** | `sistema-auditado/` (este repositorio) | Cómo es el producto |
  | **LP2** | [upeu271/271-LP2-corp-sales](https://github.com/upeu271/271-LP2-corp-sales) | Cómo se construyó (código, pruebas, CI, historial de commits) |
  | **SW1** | [upeu271/271-SW1-corp-sales](https://github.com/upeu271/271-SW1-corp-sales/tree/semana-16/proyecto) | Cómo se gestionó (Charter, backlog, cambios, pruebas) |

- [ ] Compara dos semanas sin cambiarte de rama (lo harás cada semana):

  ```bash
  git diff semana-01 semana-02 --stat -- proyecto/
  git show semana-01:proyecto/01-procesos/mapa-procesos-12207.md | head -20
  git switch main            # vuelve a la rama del curso
  ```

> [!IMPORTANT]
> **Punto de control A.** Sin abrir GitHub, responde: ¿en qué rama está el código que se audita, en qué repositorio está el historial
> de cómo se construyó y en cuál está la gestión del proyecto? (SA en este repositorio; LP2 para la construcción; SW1, rama `semana-16`, para la gestión.)

### Bloque B · El acta del Equipo Faro

Abre [`proyecto/00-equipo/acta-equipo.md`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-01/proyecto/00-equipo/acta-equipo.md).

- [ ] Ubica la **ruta** (auditoría) y el **objeto** de la auditoría en tres capas: el producto (`sistema-auditado/`), el proceso de
  construcción (historial de LP2) y la gestión (artefactos de SW1).
- [ ] Distingue a los dos equipos: el **Equipo Faro** audita; el **Equipo Puente** (Ana, Bruno, Carla, Diego y Elena) es el auditado.
  La **patrocinadora** es Rosa. Un auditor sin patrocinador no tiene a quién responder.
- [ ] Revisa los **roles de auditoría**. Fíjate en que cada rol corresponde a una parte de la norma o del curso:

  | Integrante | Rol | Normas y semanas donde lidera |
  |---|---|---|
  | Fernanda | Auditora líder: plan, entrevistas, informe | SCAMPI e informe (Unidad 3) |
  | Gabriel | Métricas y herramientas: `medir.sh`, reportes | Métricas de proceso y de código |
  | Helena | Procesos | 12207 y 29110 (Unidad 1); hizo el mapa de hoy |
  | Iván | Producto | 25010, code smells y refactorización (Unidad 2) |
  | Julia | Documentación y registro de evidencias | Informe APA 7 |

- [ ] Lee los **ocho acuerdos** y clasifícalos. Un acuerdo sirve si al final del semestre alguien puede decir **sí se cumplió** o **no se cumplió**:

  | Acuerdo | ¿Cómo se verifica? |
  |---|---|
  | 2. **Toda afirmación lleva su evidencia** (enlace a archivo, commit o reporte) | Se abre cualquier hallazgo y se sigue el enlace |
  | 3. **Las cifras salen de un script** (`medir.sh`, `historial.py`) | Se vuelve a correr el script y se compara |
  | 5. **Revisión cruzada**: pull request aprobado por otro integrante | Historial de pull requests en GitHub |
  | 6. **Independencia**: quien construyó o refactorizó algo no lo audita | Autor del commit frente a autor de la ficha de auditoría |
  | 8. Los hallazgos describen hechos, **nunca juicios sobre personas** | Revisión del informe |

- [ ] Detente en el acuerdo 6. La **independencia** es lo que distingue una auditoría de una autoevaluación. En la semana 8 el Equipo Faro
  refactorizará código; por este acuerdo, quien refactorice no podrá auditar ese mismo módulo después.

> [!IMPORTANT]
> **Punto de control B.** Reescribe como acuerdo verificable esta frase: *«Seremos objetivos en la auditoría»*.
> (Una opción: «Cada hallazgo cita al menos un archivo, commit o reporte, y lo revisa un integrante que no lo redactó».)

### Bloque C · El mapa de procesos 12207 del Sistema de Ventas

Abre [`proyecto/01-procesos/mapa-procesos-12207.md`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-01/proyecto/01-procesos/mapa-procesos-12207.md).
Lo hizo Helena (procesos) y lo revisó Fernanda (auditora líder).

- [ ] Fíjate en la nota del inicio: los nombres en español son **traducción del equipo** y quedó un `PENDIENTE` para contrastarlos con la NTP.
  Declarar lo que no pudiste verificar también es evidencia de rigor.
- [ ] Recorre la tabla de un grupo completo, por ejemplo **6.3 Proyecto**, y lee las cuatro columnas: proceso, actividad del Sistema de Ventas,
  evidencia (con enlace) y estado.

  | Proceso | Evidencia | Estado | Por qué |
  |---|---|:---:|---|
  | 6.3.1 Planificación del proyecto | Charter, EDT y plan del proyecto OpenUP (SW1) | ✅ | Hay artefactos completos |
  | 6.3.4 Gestión de riesgos | `riesgos.csv` del Charter (SW1) | 🟡 | Guarda solo el estado final de cada riesgo, sin historial de revisiones con fecha |
  | 6.3.5 Gestión de la configuración | Plan de GCS, líneas base, SC-001 a SC-003 (SW1) | ✅ | Hay plan, líneas base y cambios registrados |
  | 6.3.7 Medición | Velocidad, burndown y umbral de JaCoCo | 🟡 | Se midió, pero nadie definió **qué** medir ni **para qué** |

- [ ] Verifica el **resumen** con tus propios ojos. Cuenta las marcas de cada grupo y compáralas con la tabla del final del mapa:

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

  > [!TIP]
  > Puedes contar desde la terminal, solo en las filas que empiezan con un número de proceso:
  > `git show semana-01:proyecto/01-procesos/mapa-procesos-12207.md | grep -c "^| [67]\.[0-9]\.[0-9]*.*| ❌ |"` devuelve 1.
  > Cambia ❌ por ✅, 🟡 o ➖ y debes obtener 17, 14 y 11. (Sin el `^| [67]…` también contarías el encabezado de la tabla resumen.)

- [ ] Haz la cuenta que importa: de 43 procesos, **11 no aplican**, así que **32 aplican**. De esos 32, **17 tienen evidencia completa (53 %)**,
  14 parcial y 1 ninguna.
- [ ] Encuentra el **vacío** y la **cobertura parcial** que justifican la auditoría, los dos del grupo 7.2:

  | Proceso | Estado | Qué se encontró |
  |---|:---:|---|
  | 7.2.3 Aseguramiento de la calidad del software | ❌ | No hay plan de aseguramiento ni registros de revisión independiente: nadie distinto de los desarrolladores revisó la calidad. Es el **único** ❌ del mapa |
  | 7.2.8 Resolución de problemas del software | 🟡 | `registro-defectos.csv` tiene causa, corrección y cierre, pero solo de los 3 defectos de la ejecución final de pruebas (semana 15); las 5 correcciones hechas durante la construcción en LP2 no tienen registro |

  Fíjate en el matiz de 7.2.8: **sí** hay un registro con cierre, por eso no es ❌; pero cubre solo el final del proyecto, por eso no es ✅.

- [ ] Lee la **lectura del equipo**: el proyecto es fuerte en lo técnico (en 7.1, 6 de 7 procesos están ✅: construcción con 74 archivos Java,
  104 pruebas unitarias, 20 de integración y E2E con Playwright) y débil en lo que **asegura** la calidad. De ahí sale la pregunta de toda la auditoría:
  *¿un producto que pasa sus pruebas, construido con procesos de aseguramiento débiles, es confiable para crecer a una segunda tienda?*
- [ ] Revisa los ➖ con ojo crítico. El equipo marcó «no aplica» a 6.2.5 Gestión de la calidad (no hay política de calidad en una organización
  de una sola tienda) y dejó escrito que esa decisión es **discutible** y se revisará en la semana 11. Así se justifica un ➖.
- [ ] Cierra con la **equivalencia con la 2017** (sección 5 del mapa): el vacío de 7.2.3 sería, en la edición internacional, un vacío en
  6.3.8 Aseguramiento de la calidad, que allí es un proceso de **gestión técnica**.

> [!IMPORTANT]
> **Punto de control C.** Elige un proceso marcado 🟡 y di **qué evidencia** faltaría para convertirlo en ✅. Por ejemplo, 7.1.4 Diseño detallado
> es parcial porque los diagramas se dibujaron en SW1 **después** de programar en LP2: describen el sistema, pero no guiaron su construcción.
> ¿Qué registro haría falta para demostrar que el diseño vino antes que el código?

## 🚀 Ahora tu proyecto

Repite el taller con **tu proyecto**. Primero decidan la ruta: es la decisión más importante de hoy.

**🔎 Ruta de auditoría.** Necesitas un proyecto que ya exista y al que tengas acceso a su código **y** a su gestión (repositorios, actas,
backlog). Lo más sencillo: el proyecto de tu equipo en LP2 y SW1, como en el caso guía.

- [ ] **1.** Escriban el acta con la [plantilla de acta de conformación del equipo](../../plantillas/acta-equipo.md): proyecto auditado,
  sus tres fuentes de evidencia, patrocinador, roles de auditoría y al menos seis acuerdos verificables (incluido uno de **independencia**).
- [ ] **2.** Copien la [plantilla del mapa de procesos 12207](../../plantillas/mapa-procesos-12207.md) o su
  [CSV con los 43 procesos](../../plantillas/csv/mapa-procesos-12207.csv) y repartan los grupos (ver la dinámica).
- [ ] **3.** Para cada proceso, escriban la actividad real del proyecto, el **enlace** a la evidencia y el estado. Todo ➖ lleva justificación.
- [ ] **4.** Cierren con la tabla resumen, el porcentaje sobre los procesos que aplican y los **vacíos** (❌) que guiarán su auditoría.

**🛠️ Ruta de desarrollo.** Vas a construir un sistema pequeño y el mapa describe el proceso que **vas a seguir**.

- [ ] **1.** Escriban el acta con la misma [plantilla](../../plantillas/acta-equipo.md): sistema a desarrollar, organización, patrocinador,
  roles de desarrollo **y** un responsable de aseguramiento de la calidad que no programe lo que revisa.
- [ ] **2.** Llenen el [mapa de procesos 12207](../../plantillas/mapa-procesos-12207.md) en modo **plan**: en «Evidencia» escriban el artefacto
  que dejará cada proceso y la semana en que lo tendrán; hoy casi todo estará en ❌ y está bien.
- [ ] **3.** Justifiquen cada ➖ (en un proyecto de curso, 6.2.3 Portafolio o 7.3 Reutilización suelen no aplicar).
- [ ] **4.** Marquen con 🎯 los procesos que **no** pueden quedar en ❌ ni en 🟡 al final del semestre: como mínimo 6.3.5, 7.2.3 y 7.2.8.

**Evidencia que debe quedar en el repositorio de tu equipo:**

| Archivo | Contenido mínimo | Ruta |
|---|---|:---:|
| `proyecto/00-equipo/acta-equipo.md` | Ruta, objeto (auditoría) o sistema (desarrollo), integrantes con rol, propósito, 6 o más acuerdos verificables, herramientas y conformidad | Ambas |
| `proyecto/01-procesos/mapa-procesos-12207.md` | Los 43 procesos con actividad, evidencia y estado; justificación de cada ➖; tabla resumen | Ambas |
| `proyecto/01-procesos/mapa-procesos-12207.csv` | La fuente del mapa (columnas `grupo,proceso,actividad,evidencia,estado`) | Ambas |
| Pull request del mapa | Revisado y aprobado por un integrante que no lo escribió | Ambas |

## 🤝 Dinámica de equipo: «Cacería de evidencias» (25 min)

**Objetivo:** que todo el equipo entienda los 43 procesos y que el mapa no dependa de una sola persona. Se juega sobre los repositorios
de LP2 y SW1 de tu equipo (ruta de auditoría) o sobre los del caso guía (ruta de desarrollo, para practicar).

| Rol | Quién | Qué busca |
|---|---|---|
| Cazador 1 | 1 integrante | 6.1 Acuerdo y 6.2 Habilitación organizacional (7 procesos) |
| Cazador 2 | 1 integrante | 6.3 Proyecto (7 procesos) |
| Cazador 3 | 1 integrante | 6.4 Técnicos (11 procesos) |
| Cazador 4 | 1 integrante | 7.1 Implementación y 7.3 Reutilización (10 procesos) |
| Cazador 5 y juez | 1 integrante | 7.2 Soporte (8 procesos) y, al final, revisa las evidencias de los demás |

1. **(12 min)** Cada cazador busca evidencia de sus procesos con el navegador de GitHub o con la terminal
   (`git log --oneline`, `ls`, `grep -ril "riesgo" proyecto/`). Por cada proceso anota en el CSV: actividad, **enlace** y estado propuesto.
2. **(8 min)** Ronda de jueces: cada cazador presenta en 90 segundos su proceso más dudoso. El juez acepta un ✅ **solo** si puede abrir el enlace
   y ver el registro. Si no puede, baja a 🟡 o ❌.
3. **(5 min)** Cuenten las marcas del equipo y comparen con el caso guía (17 ✅, 14 🟡, 1 ❌, 11 ➖). ¿Dónde se parecen? ¿Dónde no?

> [!TIP]
> Gana el equipo que encuentra **más ❌ bien argumentados**, no el que tiene más ✅. Un auditor que solo encuentra cosas buenas no buscó bien.

## 🆘 ¿Te atascaste?

<details>
<summary><b>No sabemos qué ruta elegir</b></summary>

Pregúntense: ¿tenemos acceso a un proyecto existente con código **y** gestión? Si sí, la ruta de auditoría es más directa (el proyecto de
LP2 y SW1 de su equipo sirve). Si quieren construir algo nuevo y tienen un patrocinador real, elijan desarrollo. Lo que no funciona es
auditar un proyecto del que solo tienen el código: sin gestión, la mitad de los procesos quedan sin evidencia posible.
</details>

<details>
<summary><b>No encuentro en qué proceso va una actividad</b></summary>

Lee primero el nombre del **grupo** y después el del proceso. Por ejemplo, «escribimos las pruebas unitarias» es 7.1.5 Construcción (se hacen
al construir) y también alimenta 7.2.4 Verificación; «la patrocinadora vio la demo» es 7.2.5 Validación. Si dudas entre dos, ubícala donde
esté su propósito principal y menciónala en el otro como evidencia complementaria. Revisa también el mapa del caso guía.
</details>

<details>
<summary><b>¿Por qué hay dos «Gestión de la configuración» (6.3.5 y 7.2.2)?</b></summary>

Porque la 2008 tiene procesos de **sistema** (cláusula 6) y procesos **específicos del software** (cláusula 7). En el caso guía, 6.3.5 se
evidencia con el plan de GCS y las solicitudes de cambio de SW1 (gestión del proyecto), y 7.2.2 con las ramas y líneas base del código.
En un proyecto pequeño la evidencia puede ser la misma: anótala en ambos.
</details>

<details>
<summary><b>Todo nos sale ✅</b></summary>

Aplica la prueba del enlace: para cada ✅, ¿puedes abrir un archivo o un commit que lo muestre **completo**? «Hicimos reuniones» sin actas es 🟡
como mucho. Busca en especial 7.2.3 Aseguramiento de la calidad: ¿alguien que **no** programó revisó algo y lo dejó escrito?
</details>

<details>
<summary><b>Marcamos muchos ➖ para terminar rápido</b></summary>

Cada ➖ necesita una razón de alcance («el minimarket tiene un solo proyecto», «no hay producción todavía»). «No lo hicimos» no es una razón
para ➖: es un ❌. El caso guía tiene 12 ➖ y todos tienen su porqué escrito.
</details>

<details>
<summary><b>El comando <code>git switch semana-01</code> falla</b></summary>

Si tu git es anterior a la versión 2.23, usa `git checkout semana-01`. Si dice que la rama no existe, ejecuta antes `git fetch origin`.
Si dice que tienes cambios sin guardar, haz `git stash` o un commit en tu propia rama antes de cambiarte.
</details>

## 🏅 Retos por niveles

### 🥉 Básico · Los siete grupos de memoria

Sin mirar, escribe los 7 grupos de la 12207:2008 con su número de procesos y verifica que sumen 43. Luego escribe los 4 grupos de la 2017.

<details>
<summary>Pista</summary>

Cláusula 6: 2 + 5 + 7 + 11 = 25. Cláusula 7: 7 + 8 + 3 = 18. En la 2017: acuerdo (2), habilitación organizacional (6), gestión técnica (8) y técnicos (14) = 30.
</details>

### 🥈 Intermedio · Discute un ➖

El caso guía marca 6.4.7 Instalación del software como ➖: no se instaló en el minimarket dentro del proyecto, y las imágenes Docker de LP2
solo preparan una instalación futura. Escribe un párrafo que defienda **otra** marca (🟡 o ❌) y otro que defienda el ➖. ¿Cuál convence más a Rosa?

<details>
<summary>Pista</summary>

Pregúntate qué pasaría si Rosa decide usar el sistema en la segunda tienda: la instalación pasaría a ser obligatoria. Compáralo con 6.4.8 Soporte
a la aceptación, que el equipo marcó ✅ porque sí hay un acta de aceptación firmada y una capacitación. ¿Los Dockerfiles son evidencia de
instalación o solo de preparación?
</details>

### 🥇 Avanzado · Del mapa a la pregunta de auditoría

Toma el ❌ y tres 🟡 de tu mapa (o del caso guía) y conviértelos en **preguntas de auditoría** que se respondan con evidencia, por ejemplo:
«¿Qué porcentaje de los defectos registrados tiene fecha de cierre?». Para cada pregunta, indica de qué archivo saldría la respuesta.

<details>
<summary>Pista</summary>

Mira las «Preguntas abiertas para la semana 2» al final del mapa del caso guía: una pregunta buena se responde con un número que sale de un
archivo o de un script, no con una opinión. Esas preguntas serán tus métricas la próxima semana.
</details>

## ✅ Autoevaluación

<details>
<summary><b>1. ¿Qué edición de la ISO/IEC 12207 adopta la NTP-ISO/IEC 12207:2016 y cuántos grupos y procesos tiene?</b></summary>

La ISO/IEC 12207:2008: **7 grupos y 43 procesos** (25 de sistema y 18 específicos del software). La ISO/IEC/IEEE 12207:2017, posterior a la NTP,
tiene 4 grupos y 30 procesos.
</details>

<details>
<summary><b>2. ¿Qué diferencia hay entre ❌ Sin evidencia y ➖ No aplica?</b></summary>

❌ significa que el proceso **debía** ejecutarse y no hay registro; ➖ significa que **no corresponde** al alcance y se justifica por qué.
Un ➖ sin justificación se trata como ❌.
</details>

<details>
<summary><b>3. En el mapa del caso guía, ¿cuántos procesos aplican y qué porcentaje está evidenciado?</b></summary>

43 − 11 que no aplican = **32**. De ellos, 17 están ✅: **53 %**. Los otros 15 se reparten en 14 🟡 y 1 ❌.
</details>

<details>
<summary><b>4. ¿Cuál es el único proceso sin evidencia del Sistema de Ventas, por qué 7.2.8 quedó parcial y por qué ambos justifican la auditoría?</b></summary>

**7.2.3 Aseguramiento de la calidad del software** es el único ❌: nadie distinto de los desarrolladores revisó la calidad.
**7.2.8 Resolución de problemas** es 🟡: hay registro con causa y cierre, pero solo de los 3 defectos de la semana 15; las 5 correcciones
de la construcción en LP2 no se registraron. Son justamente los procesos que dan confianza en que el próximo cambio
saldrá bien, que es lo que Rosa necesita saber antes de abrir la segunda tienda.
</details>

<details>
<summary><b>5. ¿Por qué «Toda afirmación lleva su evidencia» es un buen acuerdo para un equipo auditor?</b></summary>

Porque es **verificable** (cualquiera puede abrir un hallazgo y seguir su enlace) y porque protege la objetividad: sin evidencia, un hallazgo es
una opinión y el equipo auditado puede rechazarlo con razón.
</details>

## 🏠 Actividad autónoma (1 h)

**Organización del grupo de trabajo.**

Entrega en el repositorio de tu equipo:

- [ ] `proyecto/00-equipo/acta-equipo.md` completa, con la **ruta** elegida, un rol por integrante y al menos **seis acuerdos verificables**
  (uno de independencia y uno de evidencia), firmada por todos.
- [ ] `proyecto/01-procesos/mapa-procesos-12207.md` y su CSV, con los 43 procesos clasificados, cada ➖ justificado y la tabla resumen.
- [ ] Un **pull request** con los dos archivos, revisado por un integrante distinto de quien los redactó, con al menos un comentario
  que cambie una marca (por ejemplo, de ✅ a 🟡) y explique por qué.
- [ ] Un calendario de reuniones semanales del equipo (día, hora y duración) escrito en el acta.

## 🏁 Cierre

**Ya sé hacer…**

- [ ] Explicar qué evalúa cada unidad del curso y elegir una ruta (auditoría o desarrollo) con argumentos.
- [ ] Moverme entre las ramas del caso guía y comparar semanas con `git diff`.
- [ ] Escribir acuerdos de equipo verificables y explicar por qué la independencia importa en una auditoría.
- [ ] Nombrar los 7 grupos de procesos de la NTP-ISO/IEC 12207:2016 y ubicar en ellos las actividades de un proyecto.
- [ ] Clasificar un proceso con ✅ 🟡 ❌ ➖ y defender la marca con evidencia.

**Guarda tu avance:**

```bash
git switch -c semana-01-equipo-procesos
git add proyecto/00-equipo proyecto/01-procesos
git commit -m "Agrega el acta del equipo y el mapa de procesos 12207"
git push -u origin semana-01-equipo-procesos   # luego abre el pull request en GitHub
```

**La próxima semana:** el mapa te dijo *qué* procesos hay; ahora vas a **medirlos**. Calcularás métricas de proceso (defectos, *lead time*,
*cycle time*) con `historial.py` sobre los 57 commits de LP2 y prepararás los primeros instrumentos de aseguramiento de la calidad
(revisiones, inspecciones y checklists): justo el vacío 7.2.3 que encontraste hoy.
