# Semana 10 · Evaluación de la Unidad II

<!-- gen:encabezado -->
| Unidad | Semana | Fechas | Rama de inicio | Rama de llegada | Tiempo total |
|---|:---:|---|---|---|---|
| 2. Calidad del software con ISO/IEC 25010 | 10 de 16 | 17/05–23/05/2027 | [`semana-09`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-09) | [`semana-10`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-10) | 4 h académicas (2 h teoría + 2 h práctica) + 1 h autónoma |
<!-- /gen:encabezado -->

<!-- gen:meditacion -->
## 🙏 Meditación (3–5 min) · A mitad del camino

**Dimensión del carácter:** Constancia en el esfuerzo

**Lectura:** Gálatas 6:9

**Idea central del pasaje:** Pablo anima a no cansarse de hacer el bien, porque la cosecha llega a su debido tiempo para quien no se rinde. El fruto no depende de la prisa, sino de seguir sembrando cuando todavía no se ve nada.

Estás en la semana 10 de 16: lejos del entusiasmo del inicio y todavía lejos del informe final. Es el tramo donde más cuesta seguir. El Equipo Faro lo vivió en esta unidad: midió el código, refactorizó con las 124 pruebas en verde, corrigió un duplicado que solo apareció al medir otra vez, y la calidad global pasó de 6.04 a 6.05. Visto así, parece mucho esfuerzo para casi nada. Pero ese trabajo es el que hoy le permite decir, con evidencia, dónde **no** está el riesgo y dónde sí: en la concurrencia, en los secretos y en las anulaciones sin registro. La constancia no es trabajar más horas (el equipo ya va 8.4 % por encima del plan): es sostener el ritmo y la honestidad del registro cuando el resultado todavía no se nota. El aprendizaje autónomo se prueba aquí, a mitad del camino, cuando nadie aplaude todavía.

**Para dialogar:** ¿Qué parte de tu proyecto sientes que «no rinde» todavía, y qué evidencia te mostraría que sí está avanzando?

**Aplicación práctica:** Durante esta semana anota cada día, en dos líneas, qué hiciste del proyecto y cuánto tiempo te tomó; el viernes compáralo con las horas planificadas de tu registro de seguimiento.

<sub>Esta meditación forma parte de las [16 meditaciones del curso](../../meditaciones.md).</sub>
<!-- /gen:meditacion -->

## 🎯 Meta de hoy

Hoy cierras la Unidad II, *Calidad del software con ISO/IEC 25010*. Al terminar la sesión, tu equipo habrá:

1. Rendido el **examen teórico** de la unidad: modelo de calidad de la ISO/IEC 25010:2023, métricas de código y code smells, criterios de
   valoración y refactorización, y evaluación y documentación de resultados.
2. Presentado su **control de avance**: 15 minutos para mostrar cómo va el plan y qué dejó la evaluación de calidad del producto, y 10 minutos
   de preguntas del docente y de un equipo evaluador par.
3. Registrado **todas las observaciones** recibidas, con severidad, responsable y forma de levantarlas.

El producto de la Unidad II es el **avance del proyecto integrador con la evaluación de calidad según la ISO/IEC 25010** y vale el **20 %** de la
nota final. No se evalúa un puntaje suelto: se evalúa que el 6.05 del Equipo Faro (o el tuyo) se pueda reconstruir desde el modelo de calidad,
los umbrales, las mediciones, las refactorizaciones y los criterios de valoración, y que el plan del proyecto diga honestamente cómo vas.

> [!NOTE]
> Un control de avance **no es un informe final**. Lo que el jurado quiere ver es que sabes dónde estás (9 de 16 tareas en el caso guía),
> qué encontraste (7 candidatos a hallazgo) y qué vas a confirmar en la Unidad III. Un «todavía no lo sabemos» con fecha vale más que una conclusión sin evidencia.

## 🗺️ Ruta de la sesión

<!-- gen:ruta -->
| Bloque | Duración | Reloj |
|---|:---:|:---:|
| Meditación | 5 min | 0:00 – 0:05 |
| Repaso integrador | 25 min | 0:05 – 0:30 |
| Verificación del producto | 20 min | 0:30 – 0:50 |
| Evaluación escrita o caso práctico | 70 min | 0:50 – 2:00 |
| Exposiciones y sustentación | 100 min | 2:00 – 3:40 |
| Retroalimentación y cierre | 20 min | 3:40 – 4:00 |
<!-- /gen:ruta -->

## 🔁 Repaso integrador

En cuatro semanas fuiste de **qué calidad importa** a **un puntaje que se puede defender**. Cada semana dejó un artefacto que la siguiente usó
como materia prima. Todos los enlaces apuntan a la rama `semana-10` del caso guía.

| Semana | Tema | Idea que debes dominar | Artefacto del caso guía |
|:---:|---|---|---|
| 6 | Modelo de calidad y priorización | 9 características comparadas de dos en dos (36 comparaciones); se evalúan las que suman al menos el 70 % del peso: **4 características, 72.2 %** | [Modelo de calidad](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-10/proyecto/04-calidad-25010/modelo-calidad.md) · [Prioridad](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-10/proyecto/04-calidad-25010/prioridad-caracteristicas.csv) |
| 7 | Métricas de código y code smells | Los umbrales se fijan **antes** de medir; el inventario solo recoge lo que pasa el nivel aceptable: **11 smells**, CC máxima 7, **6 clases con CBO > 20** | [Niveles](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-10/proyecto/05-codigo/niveles-medicion.md) · [Medición «antes»](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-10/proyecto/05-codigo/reporte-medicion-antes.md) · [Inventario](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-10/proyecto/05-codigo/inventario-code-smells.md) |
| 8 | Valoración y refactorización | Una función convierte cada métrica en 0–10; refactorizar cambia la estructura sin cambiar el comportamiento: **11 → 6 smells**, 124 pruebas en verde antes y después | [Criterios](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-10/proyecto/05-codigo/criterios-valoracion.md) · [Fichas RF](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-10/proyecto/05-codigo/refactorizaciones.md) · [Antes/después](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-10/proyecto/05-codigo/comparacion-antes-despues.md) · [Deuda técnica](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-10/proyecto/05-codigo/deuda-tecnica.md) |
| 9 | Evaluación y resultados | Se agrega por subcaracterística, característica y global, con regla de veto: **6.05, mínimamente aceptable**; seguridad **3.33** | [Resultados de la valoración](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-10/proyecto/06-valoracion/resultados-valoracion.md) |
| 10 | Control de avance | El plan va **+8.4 %** (225 h planificadas, 244 reales) y bajo el 10 % del criterio de control; 7 candidatos a hallazgo pasan a la Unidad III | [Reporte de avance](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-10/proyecto/07-avance/reporte-avance-u2.md) · [Guion](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-10/proyecto/07-avance/guion-exposicion-u2.md) · [Seguimiento](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-10/proyecto/02-gestion-29110/seguimiento.md) |

### El hilo conductor: el defecto que ninguna métrica ve

Sigue **un solo hilo** de punta a punta: el defecto **IN-01-D1** de la semana 2 (dos cajas pueden vender a la vez la última unidad).
Es la mejor respuesta a la pregunta favorita del jurado: *«si la mantenibilidad es excelente, ¿por qué el producto no aprueba con holgura?»*

1. **Semana 6.** El modelo pone primero a la **adecuación funcional** (20.8 % del peso) y su subcaracterística *corrección funcional* se mide con la fila MC-10
   de la matriz: «defectos mayores abiertos en reglas de negocio», meta 0.
2. **Semana 7.** Las herramientas no lo ven: el método tiene CC 1, no está duplicado y las pruebas lo cubren. El reporte lo dice sin rodeos:
   *medir no reemplaza inspeccionar*. Tampoco entra al inventario: no es un smell, es un **defecto**.
3. **Semana 8.** RF-03 toca justo `VentaServiceImpl.crear`, pero su ficha aclara que IN-01-D1 **sigue ahí**: corregirlo cambia el comportamiento y eso
   no es una refactorización. La deuda DT-09 (no hay pruebas de ventas concurrentes) queda con prioridad **alta**.
4. **Semana 9.** La corrección funcional vale **0.0**, la **regla de veto** impide que la adecuación funcional suba de «mínimamente aceptable» (5.00) y la
   calidad global queda en **6.05**. La refactorización solo la movió de 6.04 a 6.05.
5. **Semana 10.** El defecto pasa al reporte de avance como **CH-04** y se confirmará en las auditorías de ingeniería y de producto (semanas 13 y 14).

Un criterio priorizado → una métrica que no lo detecta → una refactorización que no lo toca → un puntaje vetado → un candidato a hallazgo.
Esa es la trazabilidad que vas a defender.

```mermaid
flowchart LR
    MO["S6 · Modelo 25010<br/>4 características · 72.2 %"] --> NI["S7 · Niveles<br/>umbrales antes de medir"]
    NI --> ME["S7 · Medición antes<br/>11 smells · 6 clases CBO mayor a 20"]
    ME --> RF["S8 · Refactorización<br/>RF-01 a RF-03 · 11 a 6 smells"]
    CR["S8 · Criterios<br/>0 a 10 · veto"] --> VA
    RF --> VA["S9 · Valoración<br/>global 6.05 · seguridad 3.33"]
    IN["S2 · IN-01-D1<br/>venta concurrente"] -.-> VA
    VA --> AV["S10 · Reporte de avance<br/>9 de 16 tareas · +8.4 %"]
    AV --> CH["CH-01 a CH-07<br/>candidatos a hallazgo"]
    CH --> U3["Unidad III<br/>auditorías S12 a S14"]
```

### Conceptos que entran en el examen teórico

Repásalos con la terminología de las [fuentes del curso](../fuentes.md). Los nombres en español de las características son traducción del curso:
cuando cites la norma, da también el nombre en inglés.

| Concepto | En una línea | Dónde lo viste |
|---|---|---|
| ISO/IEC 25010:2023 | Modelo de calidad del **producto**: **9 características y 40 subcaracterísticas**. Respecto de 2011: usabilidad → capacidad de interacción, portabilidad → flexibilidad y se agrega **protección** (*safety*) | [Semana 6](semana-06-iso25010-modelo-calidad.md) |
| Calidad en uso | Ya no está en la 25010: pasó a la **ISO/IEC 25019:2023**. El caso guía evalúa solo el producto | Semana 6 |
| Priorización por pares | Cada par de características reparte un punto (o medio a cada una); el peso es la proporción de puntos. Regla de corte del caso: lo que suma ≥ 70 % | Semana 6 |
| Niveles de medición | Bueno, aceptable e inaceptable, con el **origen** de cada umbral (norma, herramienta o decisión del equipo), fijados antes de medir | [Semana 7](semana-07-iso25010-metricas-code-smells.md) |
| Métricas de código | Complejidad ciclomática (McCabe), complejidad cognitiva, líneas por método, CBO, WMC y LCOM (Chidamber y Kemerer), duplicación (CPD), cobertura de líneas y de ramas (JaCoCo) | Semana 7 |
| Code smell frente a defecto | Un smell es una señal de estructura que dificulta el cambio; un defecto hace que el sistema se comporte mal. IN-01-D1 es un defecto | Semana 7 |
| Prioridad de refactorización | En el caso: impacto × (4 − esfuerzo), con ambos de 1 a 3. CS-09 da 9 y es la primera (RF-01) | Semanas 7 y 8 |
| Refactorización | Cambiar la estructura sin cambiar el comportamiento: pruebas en verde antes y después, un commit por cambio y **medir otra vez** | [Semana 8](semana-08-iso25010-valoracion-refactorizacion.md) |
| Deuda técnica | Costo futuro de una decisión cómoda: tiene **principal** (horas para pagarla) e **interés** (cuánto encarece cada cambio) | Semana 8 |
| Función de valoración | Convierte cada métrica en un puntaje 0–10 (proporción que cumple, «menos es mejor», «más es mejor» o conteo que debe ser 0) | Semana 8 |
| Agregación y veto | Promedio por subcaracterística y característica; global ponderada con los pesos normalizados (28.8 %, 26.9 %, 25.1 %, 19.3 %); un conteo crítico mal **topa** la característica | Semanas 8 y [9](semana-09-iso25010-evaluacion-resultados.md) |
| Control de avance (ISO/IEC 29110) | PM.2 registra el avance y PM.3 lo evalúa contra el criterio de control del plan: replanificar si la desviación acumulada supera el 10 % | Semanas 3 y 10 |

<!-- gen:enlaces -->
> [!TIP]
> **Explicación interactiva de la semana 10:** [ábrela en GitHub Pages](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-10/)
> o, si clonaste el repositorio, con doble clic en [`docs/interactivo/semana-10/index.html`](../../interactivo/semana-10/index.html).
<!-- /gen:enlaces -->

## 📈 El control de avance del caso guía

El 17/05/2027 Fernanda presentó el [reporte integrado de avance](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-10/proyecto/07-avance/reporte-avance-u2.md).
Es la evaluación **PM.3 Evaluación y control del proyecto** de la ISO/IEC 29110 aplicada a la mitad del semestre.

### 1. ¿Cómo va el plan?

| Tarea | Plan | Real | Desviación y causa (del `registro-seguimiento.csv`) |
|---|:---:|:---:|---|
| T-01 a T-05 (Unidad I) | 125 | 131 | +6 h acumuladas al cierre de la semana 5 (+4.8 %) |
| T-06 Modelo de calidad y priorización | 25 | 26 | +1 h |
| T-07 Medir el código e inventariar smells | 25 | 29 | +4 h: la herramienta CK exigió un JDK más reciente |
| T-08 Criterios de valoración y refactorización | 25 | **31** | **+6 h**: la medición «después» reveló un duplicado nuevo que se corrigió |
| T-09 Valorar y documentar resultados | 25 | 27 | +2 h: verificar en el repositorio público de LP2 las claves versionadas |
| **Acumulado al 17/05 (T-01 a T-09)** | **225** | **244** | **+19 h (+8.4 %)**: bajo el 10 % del criterio de control, no se replanifica |

Compruébalo en la terminal desde el repositorio del curso:

```bash
git diff --stat semana-09 semana-10 -- proyecto/        # 5 archivos: el reporte, el guion, el seguimiento, el CSV y el README
git show semana-10:proyecto/02-gestion-29110/registro-seguimiento.csv \
  | awk -F, 'NR>1 && $1<=9 {p+=$6; r+=$7} END {printf "%d %d %+.1f %%\n", p, r, (r-p)/p*100}'
# 225 244 +8.4 %      (sin el filtro $1<=9, con T-10 incluida: 250 267 +6.8 %)
```

> [!IMPORTANT]
> El reporte dice **9 de 16 tareas y +8.4 %**; el [seguimiento](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-10/proyecto/02-gestion-29110/seguimiento.md),
> cerrado el 19/05/2027, dice **10 de 16 y +6.8 %** (250 / 267 h), porque ya incluye T-10 con 23 horas reales (−2 h). No se contradicen: miden en fechas distintas.
> Si el jurado te pregunta, la respuesta empieza por la **fecha**.

La evaluación PM.3 del reporte tiene las tres partes que pide la plantilla: **lectura** (se trabaja de forma sostenida un poco por encima del plan),
**riesgo** (la desviación crece en las semanas técnicas, T-07 y T-08) y **acción** (preparar las entrevistas de la Unidad III con una semana de anticipación,
la respuesta prevista para RA-01).

### 2. ¿Qué pasó con los riesgos?

| Riesgo del plan | Exposición (P × I) | Estado al 17/05 | Evidencia |
|---|:---:|---|---|
| RA-01 El Equipo Puente no responde a tiempo | 3 × 4 = 12 | Abierto | Todavía no se pidió evidencia: la Unidad III depende de ello |
| RA-02 Una herramienta no se puede ejecutar | 3 × 3 = 9 | **Ocurrió y se resolvió** | CK exigía JDK 25 o superior (semana 7); documentado en `medir.sh` |
| RA-03 Sesgo del auditor | 2 × 5 = 10 | Controlado | Cada candidato a hallazgo tiene evidencia enlazada |
| RA-04 La refactorización rompe el sistema | 2 × 4 = 8 | No ocurrió | 124 pruebas en verde antes y después |
| RA-05 Falta de tiempo | 4 × 3 = 12 | Vigilado | Desviación +8.4 % |
| RA-06 Autoevaluar la refactorización | 3 × 4 = 12 | Controlado | Valoró Gabriel, no Iván (observación OU1-04 de la Unidad I) |

Un riesgo que **ocurrió** no es un fracaso del plan: es la prueba de que el registro de riesgos sirve. Lo que el jurado revisa es que digas cómo se resolvió.

### 3. ¿Hallazgo, observación o mejora? Los siete candidatos

El reporte no llama «hallazgos» a nada todavía: los llama **candidatos** (CH-01 a CH-07), porque se confirmarán con el Equipo Puente en la Unidad III.
Pero ya puedes preguntarte qué naturaleza tiene cada uno. En el curso usamos esta convención de trabajo (no es texto de una norma):

| Tipo | Cuándo | Qué se necesita |
|---|---|---|
| **Hallazgo** | Hay un **criterio** identificable (una norma, un objetivo del Charter de SW1, una meta de la matriz aprobada por Rosa) y **evidencia** verificable de que no se cumple | Criterio + evidencia + impacto + riesgo + acción (OA-4 y MC-14 del Charter) |
| **Observación** | Hay una señal con evidencia, pero todavía **no alcanza** para afirmar un incumplimiento: falta confirmar o el criterio no es concluyente | Se registra y se confirma o descarta con más evidencia (como OBS-01) |
| **Oportunidad de mejora** | **No** se incumple ningún criterio; el producto o el proceso podrían hacerse mejor | Recomendación con su beneficio; suele ir al registro de deuda técnica |

| ID | Candidato (del reporte §3) | Origen |
|---|---|---|
| CH-01 | Sin aseguramiento de la calidad independiente (12207 7.2.3) | Mapa de procesos, semana 1 |
| CH-02 | El historial de git no sirve para medir el ritmo del proceso (OBS-01) | Métricas de proceso, semana 2 |
| CH-03 | El Charter de SW1 no refleja la decisión del servidor local ni los 13 RF | Revisión RV-01, semana 2 |
| CH-04 | Venta concurrente de la última unidad (IN-01-D1) sin prueba que lo detecte (IN-01-D2) | Inspección IN-01, semana 2 |
| CH-05 | Clave privada y contraseña versionadas | Valoración, semana 9 |
| CH-06 | Las anulaciones no registran usuario ni motivo (OE-4 de SW1) | Valoración, semana 9 |
| CH-07 | Cobertura de ramas 60.3 % frente a la meta de 70 % | Medición, semana 7 |

Decide tú antes de abrir la respuesta modelo (también puedes practicarlo en la explicación interactiva, con dos casos de contraste).

<details>
<summary><b>Respuesta modelo: cómo lo razona la guía</b></summary>

| ID | Tipo | Por qué |
|---|---|---|
| CH-01 | Hallazgo | Criterio: proceso 7.2.3 de la 12207. Evidencia: el mapa no encuentra plan ni registros de revisión independiente. Se confirmará con entrevistas en la semana 12 |
| CH-02 | Observación | El propio reporte de métricas la llama **OBS-01** y dice que «se confirmará o descartará» en la Unidad III. Las marcas de tiempo prueban que el historial no sirve para medir el ritmo, pero no prueban todavía que el proceso no se siguió. Si en la semana 12 no aparece otra evidencia del ritmo, pasa a hallazgo contra 6.3.7 Medición |
| CH-03 | Hallazgo | Criterio: el Charter de SW1 debe ser coherente con las decisiones vigentes (ítem CA-05 del checklist). Evidencia: dice 12 RF cuando la línea base tiene 13 y presupuesta un servidor en la nube cuando DA-05 eligió uno local. En la revisión RV-01 se llamaron «observaciones» porque así se llaman en una revisión; en la auditoría, con criterio y evidencia, son un hallazgo |
| CH-04 | Hallazgo (mayor) | Criterios: OE-2 del Charter de SW1 («0 ventas con stock insuficiente») y MC-10. Evidencia: el razonamiento de IN-01-D1 línea por línea y la ausencia de `@Version` y `@Lock`; IN-01-D2 muestra que ninguna prueba lo cubre |
| CH-05 | Hallazgo (mayor) | Criterio: MC-11, 0 secretos versionados (confidencialidad). Evidencia: `dev-private.pem` en el repositorio **público** de LP2 y la contraseña `123456` en `application-dev.yml` |
| CH-06 | Hallazgo | Criterio: OE-4 del Charter de SW1, «100 % de anulaciones con usuario y motivo» (responsabilidad, 0.0). Evidencia: `PATCH /ventas/{id}/anular` recibe solo el id |
| CH-07 | Hallazgo (menor) | La meta MC-08 de la matriz, aprobada por Rosa, no se cumple, y la regla de la Unidad I es informarlo, no mover la meta. Es menor: el umbral del propio `pom.xml` del sistema (55 %) sí se cumple y el puntaje es 7.41. Decir «mejora» es defendible si citas el `pom.xml`; ocultarlo no lo es |

Casos de contraste que **sí** son oportunidades de mejora: los 26 números mágicos de Checkstyle (DT-06) y el método largo de `AuthServiceImpl.registrar`
(DT-05). Ninguno incumple una meta de la matriz ni un objetivo del Equipo Puente; están en el registro de deuda técnica con prioridad baja.
</details>

> [!WARNING]
> La tentación en un control de avance es **suavizar**: convertir un hallazgo en «mejora» para que el producto se vea mejor, o inflar una observación
> a hallazgo para que la auditoría parezca más dura. Las dos cosas son sesgo del auditor (RA-03). La clasificación la decide el **criterio**, no el efecto que produce.

## ✅ Lista de verificación del producto

Revisa tu repositorio **antes** de exponer. Cada casilla dice qué archivo la evidencia; los criterios son los mismos de la rúbrica.

**Criterio 1 · Modelo de calidad y priorización (ISO/IEC 25010:2023)**

- [ ] El modelo usa la edición **2023** (9 características, 40 subcaracterísticas) y declara que la calidad en uso pasó a la 25019.
- [ ] La priorización es reproducible: comparación por pares con la **razón** de cada decisión y el peso calculado por un script o una hoja (en el caso, `priorizar.py`).
- [ ] Hay una regla de corte escrita y las características que quedan fuera se declaran como **limitación**.
- [ ] Cada subcaracterística evaluada tiene una pregunta para tu sistema, una métrica o evidencia y su fila en la matriz de calidad. El modelo fue validado con el cliente (fecha).

**Criterio 2 · Niveles, mediciones y code smells**

- [ ] Cada umbral tiene nivel bueno y aceptable y su **origen**; los que son decisión del equipo lo dicen.
- [ ] La medición «antes» se puede repetir con un comando y sus datos crudos están en el repositorio (en el caso, `medir.sh … --integracion`, reproducido por Iván).
- [ ] El reporte compara contra las metas de la matriz y dice qué **no** ven las herramientas.
- [ ] El inventario de smells tiene ubicación, métrica, valor, umbral y subcaracterística afectada, y está priorizado con una fórmula escrita.

**Criterio 3 · Criterios de valoración, refactorización y deuda técnica**

- [ ] La función de valoración (0–10), la escala de interpretación, la agregación y la regla de veto están escritas **antes** de valorar.
- [ ] Cada refactorización tiene ficha: smell, técnica, commit, pruebas antes y después, y efecto medido.
- [ ] Hay una medición «después» con el mismo comando y una comparación que también muestra lo que **empeoró** (en el caso, el CBO de `VentaServiceImpl` subió de 26 a 27).
- [ ] La deuda técnica no pagada está registrada con principal, interés, prioridad y decisión.

**Criterio 4 · Evaluación y documentación de resultados**

- [ ] Puntaje por subcaracterística con la **evidencia** que lo explica; por característica, con su nivel y si aplicó el veto; y la calidad global ponderada.
- [ ] Se responde fila por fila a la matriz de calidad (en el caso, 4 de 8 metas de producto se cumplen; MC-06, MC-10 y MC-11 fallan y MC-08 es parcial).
- [ ] Quien valoró no es quien refactorizó (en el caso, Gabriel y no Iván) y otro integrante revisó.
- [ ] Hay una sección de limitaciones (qué no se midió y cómo influyen los umbrales propios).

**Criterio 5 · Control de avance (ISO/IEC 29110, PM.2 y PM.3)**

- [ ] El registro de seguimiento tiene una fila por tarea y semana hasta hoy; las horas del reporte coinciden con el CSV.
- [ ] La desviación acumulada está en horas y en %, comparada con el criterio de control del plan, y con una **acción** decidida.
- [ ] Cada riesgo del plan tiene su estado actualizado.
- [ ] Los candidatos a hallazgo tienen ID, origen y dónde se confirmarán; cada meta incumplida de la matriz tiene su candidato o una razón escrita para no tenerlo.

**Criterio 6 · Exposición**

- [ ] El guion reparte los 15 minutos entre **todos**, con suplente, y cada bloque muestra un archivo del repositorio.
- [ ] Prepararon al menos cuatro preguntas probables con respuesta corta y quién responde.
- [ ] Ninguna cifra aparece sin su advertencia si la tiene (la lección OU1-05 de la Unidad I sigue vigente).

## 🎤 Guion de exposición

Tienes **15 minutos** de exposición y **10 minutos** de preguntas. El guion del caso guía está en
[`guion-exposicion-u2.md`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-10/proyecto/07-avance/guion-exposicion-u2.md).

| Minuto | Quién (Equipo Faro) | Qué se dice | Qué se muestra |
|:---:|---|---|---|
| 0 – 2 | Fernanda | Estado del proyecto: 9 de 16 tareas, +8.4 % de esfuerzo | Reporte de avance §1 |
| 2 – 4 | Iván | Por qué estas 4 características: comparación por pares con Rosa | Modelo de calidad §1 |
| 4 – 6 | Gabriel | Medición «antes»: complejidad baja, acoplamiento alto; los umbrales y su origen | Reporte de medición, niveles |
| 6 – 8 | Iván | Refactorización: RF-01 a RF-03, pruebas en verde, y el smell nuevo que reveló la medición «después» | Fichas RF, comparación |
| 8 – 10 | Gabriel | Valoración: 6.05 global; seguridad 3.33; la refactorización solo movió 0.01 puntos | Resultados de valoración §1–§3 |
| 10 – 12 | Helena | Del producto a los procesos: qué revisará la Unidad III (CMMI, checklists, entrevistas) | Reporte de avance §5 |
| 12 – 14 | Julia | Candidatos a hallazgo CH-01 a CH-07: de qué evidencia sale cada uno | Reporte de avance §3 |
| 14 – 15 | Fernanda | Cierre: qué le decimos a Rosa hoy | Reporte de avance §1 |
| 15 – 25 | Todos | Preguntas del jurado; un relator anota cada observación **literal** | Borrador de `observaciones-u2.md` |

Fíjate en dos detalles del guion. **Los cinco exponen** (regla acordada tras la Unidad I) y la suplencia está escrita: si alguien falta, toma su bloque quien expone el siguiente.
Y **Iván expone la refactorización, pero Gabriel la valoración**: el reparto del guion respeta la independencia que pidió OU1-04.

**Reglas de tiempo y de conducta** (las mismas de la Unidad I):

- A los 13 minutos el docente muestra una tarjeta; a los 15 se corta la exposición, aunque falte contenido.
- Cada bloque tiene un titular y un suplente: quien hizo la revisión cruzada de ese artefacto.
- Responde quien expuso esa parte; el coordinador solo complementa.
- Nadie discute una observación durante la exposición. «No lo consideramos; lo vamos a revisar» es una respuesta profesional.
- Toda cifra se dice con su fuente y su fecha; si tiene una limitación, con su advertencia escrita en la lámina.

> [!TIP]
> Ensaya con el **simulador de exposición** de la explicación interactiva (enlace al final del repaso integrador): cronómetro por los bloques
> del guion real, banco de preguntas del jurado con respuestas modelo, autoevaluación con la rúbrica y el ejercicio «¿hallazgo, observación o mejora?».

## ❓ Preguntas de práctica

Así pregunta un jurado. Responde en voz alta antes de abrir la respuesta modelo.

<details>
<summary><b>1. La 25010 tiene 9 características. ¿Por qué solo evalúan 4?</b></summary>

Porque la priorización por pares con Rosa (36 comparaciones) da pesos muy desiguales y la regla de corte escrita en el modelo es evaluar, en orden,
las que suman al menos el 70 %: adecuación funcional, seguridad, fiabilidad y mantenibilidad suman **72.2 %**. Eficiencia de desempeño, capacidad de
interacción y flexibilidad empatan en 8.3 % y quedan fuera como **limitación declarada** (la capacidad de interacción ya se probó con usuarios en SW1).
</details>

<details>
<summary><b>2. ¿Dónde quedó la calidad en uso?</b></summary>

En la ISO/IEC 25019:2023. La 25010:2023 se limita al modelo de calidad del **producto**; por eso el modelo del caso guía no mide efectividad ni
satisfacción del usuario, y lo dice en su encabezado.
</details>

<details>
<summary><b>3. ¿De dónde salen sus umbrales? ¿No los eligieron para que el sistema salga bien?</b></summary>

Se fijaron **antes** de medir, en `niveles-medicion.md` (26/04/2027), y la medición «antes» es del 28/04/2027. Cada umbral declara su origen:
McCabe y NIST SP 500-235 para la complejidad ciclomática, el máximo por defecto de Checkstyle para el CBO, el `pom.xml` del sistema para la cobertura de ramas.
Los que dicen «decisión del equipo auditor» (líneas por método, WMC, LCOM) se declaran así para que otro auditor pueda discutirlos.
</details>

<details>
<summary><b>4. Si ningún método pasa de complejidad 7, ¿por qué la mantenibilidad no es 10?</b></summary>

Porque la mantenibilidad tiene cinco subcaracterísticas y la complejidad solo alimenta la modificabilidad (9.98). La **modularidad** baja a 9.04
(5 clases siguen con CBO > 20) y la **capacidad de prueba** a 8.71 (cobertura de ramas 60.3 %, que vale 7.41). El promedio es 9.54: excelente, pero no perfecto.
</details>

<details>
<summary><b>5. ¿Por qué IN-01-D1 no está en el inventario de code smells?</b></summary>

Porque no es un smell sino un **defecto** de corrección funcional: el sistema puede registrar dos ventas con una sola unidad. Un smell se corrige
refactorizando (sin cambiar el comportamiento); un defecto se corrige **cambiando** el comportamiento (con `@Version` o un bloqueo) y con su propia prueba.
Por eso se reporta como candidato a hallazgo (CH-04) y no como deuda de estructura.
</details>

<details>
<summary><b>6. ¿Cómo demuestran que la refactorización no cambió el comportamiento?</b></summary>

Las 124 pruebas (104 unitarias y 20 de integración) pasan antes y después, cada refactorización tiene sus propios commits (RF-01 `bdc1753`,
RF-02 `b407185` y `b14c5d2`, RF-03 `b242875`) y la medición «después» se hizo con el mismo comando. Para RF-02, que mueve los handlers de errores HTTP,
la prueba de integración `ErroresHttpIT` comprueba los errores 400, 404, 405 y 415 de punta a punta.
</details>

<details>
<summary><b>7. ¿Qué es el «smell nuevo» del que habla el guion?</b></summary>

La primera medición «después» de RF-02 (carpeta `medicion-despues-intento-1/`) mostró que el método privado `construir()` había quedado repetido en los dos
handlers (53 tokens). Se corrigió moviéndolo a `CuerpoError.respuesta()` en el commit `b14c5d2`. Costó horas (T-08 tuvo +6 h), pero sin medir después
no se habría visto: es la razón por la que la lección del registro dice «medir siempre después de refactorizar».
</details>

<details>
<summary><b>8. La calidad global pasó de 6.04 a 6.05. ¿Para qué refactorizaron?</b></summary>

Para demostrar el proceso completo y porque `GlobalExceptionHandler` era la clase más corregida del historial (3 de las 5 correcciones fueron del manejo de errores).
La refactorización cumplió lo suyo: 11 → 6 smells, duplicación 0 % y la mantenibilidad de 9.45 a 9.54. El resultado enseña algo más importante:
**el riesgo para la segunda tienda no está en la estructura del código**, sino en la concurrencia, los secretos y las anulaciones sin registro.
</details>

<details>
<summary><b>9. ¿Por qué la seguridad sale 3.33 si SpotBugs no encontró avisos de prioridad alta?</b></summary>

Porque la seguridad se evalúa con tres subcaracterísticas y SpotBugs solo alimenta la **integridad** (10.0). La **confidencialidad** es 0.0 (clave privada y
contraseña versionadas) y la **responsabilidad** es 0.0 (las anulaciones no guardan quién ni por qué): (10 + 0 + 0) / 3 = 3.33. Una herramienta sin avisos
no significa un producto seguro; además, son conteos de evidencias, no una prueba de penetración (limitación declarada).
</details>

<details>
<summary><b>10. ¿La regla de veto no es arbitraria?</b></summary>

Es explícita y se escribió en los criterios de valoración (semana 8) **antes** de valorar (semana 9). Sin ella, un promedio esconde un defecto que hace vender
sin stock: la adecuación funcional promedia (0 + 10) / 2 = 5.00, y la regla impide que, con otras métricas, suba por encima de «mínimamente aceptable».
</details>

<details>
<summary><b>11. ¿Cómo se calcula el 6.05?</b></summary>

Con los pesos de la priorización normalizados a las 4 características evaluadas (20.8 + 19.4 + 18.1 + 13.9 = 72.2): 28.8 %, 26.9 %, 25.1 % y 19.3 %.
5.00 × 0.288 + 3.33 × 0.269 + 7.50 × 0.251 + 9.54 × 0.193 ≈ 6.05. Lo calcula `valorar.py` sin redondear los pesos; por eso, si sumas los aportes ya
redondeados del CSV, puedes obtener una centésima de diferencia.
</details>

<details>
<summary><b>12. Van 8.4 % por encima del plan. ¿Qué van a hacer?</b></summary>

Nada drástico: está bajo el 10 % del criterio de control del plan §9, así que no se replanifica. Sí hay una acción preventiva: preparar las entrevistas de la
Unidad III con una semana de anticipación, que es la respuesta prevista para RA-01. Y una lectura: la desviación se concentra en las tareas técnicas (T-07 +4 h, T-08 +6 h).
</details>

<details>
<summary><b>13. ¿Por qué el reporte dice 9 de 16 tareas y el seguimiento 10 de 16?</b></summary>

Porque son de fechas distintas. El reporte es del 17/05/2027 y T-10 es el propio reporte, todavía en curso. El seguimiento se cerró el 19/05/2027 con T-10
terminada (25 h planificadas, 23 reales): 250 / 267 h, +6.8 %. Toda cifra de avance se dice con su fecha.
</details>

<details>
<summary><b>14. El historial de git no sirve para medir el ritmo. ¿Eso ya es un hallazgo?</b></summary>

Todavía es una **observación** (OBS-01, CH-02): las marcas de tiempo prueban que el historial no describe el ritmo (57 commits en 8.6 horas de un mismo día),
pero no prueban que el Equipo Puente no siguiera su proceso. Se confirmará o descartará en la auditoría de gestión de la semana 12, pidiendo otra evidencia del ritmo.
</details>

## 📊 Rúbrica

Producto de la Unidad II: **avance del proyecto integrador con la evaluación de calidad según la ISO/IEC 25010** (20 % de la nota final, según el sílabo).
Esta rúbrica se califica sobre **20 puntos**.

| Criterio | Excelente | Bueno | En proceso | Inicial |
|---|---|---|---|---|
| **1. Modelo de calidad y priorización** · 3 pts | **3** · Edición 2023; priorización reproducible con razones; regla de corte; limitaciones; validado con el cliente | **2** · Modelo completo, pero sin razones de la priorización o sin validación | **1** · Características elegidas sin priorizar o con nombres de la 25010:2011 | **0** · Sin modelo |
| **2. Niveles, mediciones y code smells** · 4 pts | **4** · Umbrales con origen fijados antes de medir; medición reproducible; reporte contra la matriz; inventario priorizado con fórmula | **3** · Falta el origen de algún umbral o la priorización no tiene fórmula | **2** · Mediciones sin datos crudos o sin niveles | **0–1** · Números de una herramienta sin interpretar |
| **3. Valoración, refactorización y deuda técnica** · 4 pts | **4** · Función, escala, agregación y veto escritos antes; fichas RF con commit y pruebas; medición «después» que muestra también lo que empeoró; deuda registrada | **3** · Falta la medición «después» de alguna refactorización o la deuda no tiene principal | **2** · Refactorización sin pruebas antes y después | **0–1** · Sin criterios de valoración |
| **4. Evaluación y resultados** · 4 pts | **4** · Puntajes por subcaracterística con evidencia, por característica y global; respuesta a la matriz; valoró alguien independiente; limitaciones | **3** · Falta la respuesta a la matriz o las limitaciones | **2** · Puntaje global sin el detalle que lo explica | **0–1** · Sin valoración |
| **5. Control de avance** · 2 pts | **2** · Seguimiento al día que coincide con el reporte; desviación con acción; riesgos actualizados; candidatos a hallazgo trazados | **1** · Falta el estado de los riesgos o los candidatos no tienen origen | — | **0** · Sin reporte de avance |
| **6. Exposición y respuestas** · 3 pts | **3** · En tiempo; todos exponen mostrando el repositorio; responden con evidencia y fecha | **2** · Se pasan del tiempo o un integrante no expone | **1** · Leen diapositivas o una cifra se presenta sin su advertencia | **0** · No exponen |
| **Total** | **20** | | | |

> [!NOTE]
> **Decisión del curso (propuesta).** El sílabo fija el peso del producto de la unidad (20 % de la nota final) y la nota mínima aprobatoria (13),
> pero no reparte los puntos por criterio: la distribución 3 + 4 + 4 + 4 + 2 + 3 es una propuesta del curso alineada con las semanas 6 a 10.
> PENDIENTE: confirmar con el sílabo oficial cómo se combina el **examen teórico** con esta rúbrica dentro de la nota de la unidad.

## 🚀 Ahora tu proyecto

**🔎 Ruta de auditoría.** Tu producto es la **evaluación del sistema auditado**: el modelo, las mediciones y la valoración se hacen sobre un sistema que no construiste.

- [ ] Llena el reporte de avance con la [plantilla del reporte integrado de avance](../../plantillas/reporte-avance.md): estado del plan desde tu
  [registro de seguimiento](../../plantillas/registro-seguimiento.md), resultados de las semanas 6 a 9, candidatos a hallazgo y estado de los riesgos.
- [ ] Prepara el guion con la [plantilla del guion de sustentación](../../plantillas/guion-sustentacion.md) de la Unidad I (sirve igual: cambia los bloques
  por los de esta unidad y agrega suplentes).
- [ ] Clasifica tus candidatos con la tabla «¿hallazgo, observación o mejora?» y comprueba que cada meta incumplida de tu matriz tenga su candidato.

**🛠️ Ruta de desarrollo.** Tu producto es la **evaluación de tu propio sistema**: la refactorización la hiciste tú, así que la independencia importa todavía más.

- [ ] Usa las mismas plantillas. En el reporte, la sección de candidatos se llama mejor «defectos y deuda abierta»: lo que tu sistema no cumple de su propia matriz.
- [ ] La valoración la hace un integrante que no refactorizó ese componente; dilo en el guion y en los resultados.
- [ ] Muestra una medición «después» real de tu código, con el mismo comando que la «antes».

**Evidencia que debe quedar en el repositorio de tu equipo:**

| Archivo | Contenido mínimo | Ruta |
|---|---|:---:|
| `proyecto/07-avance/reporte-avance-u2.md` | Estado del plan con fecha, resultados de las semanas 6 a 9, candidatos a hallazgo (o defectos abiertos), riesgos | Ambas |
| `proyecto/07-avance/guion-exposicion-u2.md` | Bloques con minuto, quién (y suplente), qué se dice y qué se muestra; preguntas preparadas | Ambas |
| `proyecto/07-avance/observaciones-u2.md` | Cada observación literal con origen, severidad, corrección, responsable y estado | Ambas |
| `proyecto/02-gestion-29110/registro-seguimiento.csv` y `seguimiento.md` | Filas de las semanas 6 a 10 y el estado al cierre de la Unidad II | Ambas |
| Artefactos de las semanas 6 a 9 | Modelo, niveles, mediciones «antes» y «después», inventario, fichas RF, deuda técnica, valoración y resultados | Ambas |

## 🆘 ¿Te atascaste?

<details>
<summary><b>Nuestro puntaje global salió bajo y tenemos miedo de mostrarlo</b></summary>

Muéstralo. El 6.05 del Equipo Faro es «mínimamente aceptable» y es un buen resultado de **auditoría**, porque explica dónde está el riesgo.
Lo que baja la nota es un puntaje sin evidencia o un criterio cambiado después de medir, no un puntaje bajo bien sustentado.
</details>

<details>
<summary><b>Las horas del reporte no coinciden con el registro de seguimiento</b></summary>

Revisa primero la **fecha**: ¿incluiste la tarea en curso? Suma desde el CSV con un comando (como el `awk` de esta guía), no a mano, y escribe en el reporte
hasta qué tarea sumaste. Si la diferencia persiste, corrige el CSV o el reporte y deja la corrección en el historial de git.
</details>

<details>
<summary><b>Una meta de la matriz no se cumple y no sabemos si ponerla como candidato</b></summary>

Ponla. La regla de la Unidad I sigue vigente: si una meta no se cumple, se informa; la matriz no se ajusta al resultado. Si crees que es menor
(como CH-07), dilo con su razón. Si decides que no es candidata, escribe por qué en el reporte: el jurado va a comparar la matriz con tu lista.
</details>

<details>
<summary><b>No sabemos si algo es hallazgo u observación</b></summary>

Pregúntate dos cosas: ¿puedo nombrar el **criterio** que no se cumple? ¿Tengo **evidencia** que otra persona pueda verificar? Si las dos son «sí», es hallazgo.
Si tienes evidencia, pero el criterio no es concluyente o falta confirmar, es observación. Si no se incumple nada, es mejora.
</details>

<details>
<summary><b>Un integrante refactorizó y también quiere valorar</b></summary>

No lo hagas: es exactamente la observación mayor OU1-04 de la Unidad I. Que aporte los datos y explique sus cambios; la valoración la hace otro y lo dice el encabezado de los resultados.
</details>

## 🏠 Actividad autónoma (1 h)

**Levantamiento de observaciones.**

Entrega en el repositorio de tu equipo:

- [ ] `proyecto/07-avance/observaciones-u2.md` con **todas** las observaciones del control de avance, usando la
  [plantilla de observaciones y levantamiento](../../plantillas/observaciones-levantamiento.md) (o su [CSV](../../plantillas/csv/observaciones.csv)):
  ID, texto literal, origen, severidad, cómo se levantó, responsable y estado.
- [ ] Una decisión explícita: ¿alguna observación cambia el alcance, un entregable o la matriz de calidad? Si cambia la matriz, la nueva aprobación del cliente.
- [ ] El reporte de avance en **versión 1.1** si las observaciones lo tocan, con la fecha y un enlace a las observaciones.
- [ ] La fila de la semana 10 en el registro de seguimiento y el estado al cierre de la Unidad II en `seguimiento.md`.
- [ ] Un **pull request** con las correcciones, revisado por un integrante distinto de quien las hizo.

## 🏁 Cierre

**Ya sé hacer…**

- [ ] Reconstruir un puntaje de calidad desde el modelo, los umbrales, las mediciones y los criterios de valoración.
- [ ] Explicar por qué una refactorización bien hecha puede mover poco la calidad global, y qué dice eso del producto.
- [ ] Presentar el estado del plan con desviación, fecha, acción y riesgos, según PM.3 de la ISO/IEC 29110.
- [ ] Distinguir un hallazgo de una observación y de una oportunidad de mejora, con su criterio y su evidencia.

**Guarda tu avance:**

```bash
git switch -c semana-10-avance
git add proyecto/07-avance/ proyecto/02-gestion-29110/ proyecto/README.md
git commit -m "Agrega el reporte de avance y el guion de la Unidad II"
git push -u origin semana-10-avance   # luego abre el pull request en GitHub
```

Compara con el caso guía: `git diff semana-09 semana-10 -- proyecto/` desde el repositorio del curso.

**La próxima semana** empieza la Unidad III: pasas del producto a la **madurez**. Con CMMI-DEV v1.3 verás los niveles de madurez y las áreas de proceso
de Ingeniería, y empezarás a identificar Solución Técnica (TS), Integración de Producto (PI) y Verificación (VER) en el caso. Los candidatos CH-01 a CH-07
son tu punto de partida.
