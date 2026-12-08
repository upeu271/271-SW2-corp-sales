# Semana 6 · ISO/IEC 25010: modelo de calidad, características internas y externas

<!-- gen:encabezado -->
| Unidad | Semana | Fechas | Rama de inicio | Rama de llegada | Tiempo total |
|---|:---:|---|---|---|---|
| 2. Calidad del software con ISO/IEC 25010 | 6 de 16 | 19/04–25/04/2027 | [`semana-05`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-05) | [`semana-06`](https://github.com/upeu271/271-SW2-corp-sales/tree/semana-06) | 4 h académicas (2 h teoría + 2 h práctica) + 1 h autónoma |
<!-- /gen:encabezado -->

<!-- gen:meditacion -->
## 🙏 Meditación (3–5 min) · Lo primero, primero

**Dimensión del carácter:** Firmeza de propósito

**Lectura:** Mateo 6:33

**Idea central del pasaje:** En medio de una enseñanza sobre la ansiedad por la comida, la ropa y el mañana, Jesús invita a buscar primero el reino de Dios y su justicia, con la promesa de que lo demás llegará por añadidura. No niega que las otras necesidades existan: les da su lugar.

Querer todo a la vez es una forma elegante de no decidir nada. Un modelo de calidad que promete las nueve características con el mismo esfuerzo termina sin medir bien ninguna. Por eso el Equipo Faro se sentó con Rosa a hacer 36 comparaciones, una por una, y escribió la razón de cada elección. Así quedó claro qué va primero: que el sistema cobre bien, que nadie anule ventas sin permiso, que funcione todos los días. Lo demás no se desprecia; se declara como limitación y espera su turno. Tener firmeza de propósito no es terquedad: es saber qué buscas primero y sostenerlo cuando aparece algo más vistoso. En tu aprendizaje pasa igual: si todo es urgente, nada avanza. Elegir es también renunciar, y hacerlo por escrito te protege de cambiar de rumbo con cada distracción.

**Para dialogar:** Si tuvieras que comparar de dos en dos lo que ocupa tu semana, ¿qué quedaría arriba del 70 %? ¿Coincide con lo que dices que es lo más importante?

**Aplicación práctica:** Escribe las tres prioridades de tu semana en orden y, junto a cada una, la razón en una línea; el viernes revisa si tu tiempo siguió ese orden.

<sub>Esta meditación forma parte de las [16 meditaciones del curso](../../meditaciones.md).</sub>
<!-- /gen:meditacion -->

## 🎯 Meta de hoy

Empieza la **Unidad 2**. En la Unidad 1 tu equipo dejó un Charter con una matriz de calidad: filas de proceso, de producto y de madurez.
Hoy te concentras en el **producto** y respondes una pregunta que la matriz daba por resuelta: de las **9 características** de la
ISO/IEC 25010:2023, ¿cuáles importan de verdad para **este** sistema y **este** patrocinador, y en qué orden?

Al terminar la sesión, tu equipo tendrá **tres artefactos** en `proyecto/04-calidad-25010/`:

1. La **comparación por pares** (`comparacion-pares.csv`): las 9 características comparadas de dos en dos, 36 decisiones, cada una con su razón.
2. La **prioridad** (`prioridad-caracteristicas.csv`): pesos y ranking calculados con un script, no a mano, y la **regla de corte del 70 %**.
3. El **modelo de calidad** (`modelo-calidad.md`): las características que pasaron el corte, bajadas a subcaracterísticas, preguntas sobre tu sistema,
   métricas y las filas de la matriz que las medirán.

¿Para qué sirve? El producto de la Unidad 2 es el **avance del proyecto con la evaluación de calidad según la ISO/IEC 25010** (control del 17/05/2027).
Sin modelo no hay evaluación: en la semana 7 fijarás niveles y medirás el código, en la 8 valorarás y refactorizarás, y en la 9 documentarás
los resultados. Todo eso mide **lo que hoy decidas que importa**.

## 🔥 Reto de arranque

Lee este caso. Es **hipotético** (lo armamos para la clase), pero el error es muy común.

> Un equipo construye el sistema de citas de una clínica pequeña. Se propone «hacerlo de calidad» y elige lo que sabe medir mejor: optimiza
> las consultas hasta que cada pantalla responde en **menos de 200 ms**, lo instala en tres sistemas operativos y pule la interfaz.
> El informe final muestra gráficos impecables de rendimiento. A la segunda semana de uso, la clínica descubre que el sistema **asigna dos pacientes
> al mismo médico a la misma hora** cuando dos recepcionistas reservan a la vez, y que cualquier recepcionista puede borrar el historial de una cita sin dejar rastro.
> La directora pregunta: «¿Quién decidió que lo importante era la velocidad?».

En grupos de tres, durante **7 minutos**:

1. ¿Qué características de calidad midió el equipo y cuáles **debió** medir? Usa los nombres de la tabla de la teoría.
2. ¿Qué pregunta le faltó hacer a la directora **antes** de medir?
3. Si tuvieran que convencer al equipo con un método, no con una opinión, ¿cómo decidirían qué característica va primero?

> [!NOTE]
> El equipo midió bien, pero midió **lo que no importaba**: optimizó eficiencia de desempeño y flexibilidad, y descuidó la corrección funcional
> (citas duplicadas) y la responsabilidad (borrados sin rastro). Un modelo de calidad empieza por **priorizar con el patrocinador** y dejar escritas
> las razones. Hoy verás cómo lo hizo el Equipo Faro con Rosa: 36 comparaciones, un script y una regla de corte.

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

### La familia SQuaRE: qué norma hace qué

| Dato | Valor | Confianza |
|---|---|---|
| Norma del curso | **ISO/IEC 25010:2023**, 2.ª edición (publicada el 15/11/2023), *Product quality model* | Verificado |
| Qué define | El modelo de calidad del **producto**: 9 características divididas en 40 subcaracterísticas | Verificado |
| Qué reemplaza | A la ISO/IEC 25010:2011; lo hace junto con la 1.ª edición de la ISO/IEC 25002 y la 1.ª de la ISO/IEC 25019 | Verificado |
| ISO/IEC 25002 (1.ª ed.) | Visión general de los modelos de calidad y de cómo usarlos | Verificado |
| ISO/IEC 25019:2023 | El modelo de **calidad en uso** (tres características), que en 2011 estaba dentro de la 25010 | Verificado (los nombres de sus tres características: `PENDIENTE: verificar`) |

> [!WARNING]
> La **calidad en uso** ya no es parte de la 25010: pasó a la ISO/IEC 25019:2023. Si un texto te habla de «la 25010 con sus dos modelos, producto y
> uso», describe la edición de 2011. En el curso evaluamos el **producto**. Los nombres de las tres características de la 25019 no están verificados
> en [fuentes](../fuentes.md); no los cites como dato de la norma.

### Las 9 características y sus 40 subcaracterísticas

Los nombres en español son la **traducción del curso** del [glosario](../fuentes.md); cuando cites la norma, da también el nombre en inglés.
La columna «qué pregunta» está escrita con nuestras palabras.

| Característica (curso) | En inglés | Qué pregunta, en una línea | Subcaracterísticas (curso) |
|---|---|---|---|
| Adecuación funcional | *Functional suitability* | ¿Hace lo que debe, completo y correcto? | completitud funcional · corrección funcional · pertinencia funcional |
| Eficiencia de desempeño | *Performance efficiency* | ¿Responde a tiempo con los recursos que tiene? | comportamiento temporal · utilización de recursos · capacidad |
| Compatibilidad | *Compatibility* | ¿Convive e intercambia información con otros sistemas? | coexistencia · interoperabilidad |
| Capacidad de interacción | *Interaction capability* | ¿Las personas pueden usarlo bien, aprenderlo y no equivocarse? | reconocibilidad de adecuación · aprendizaje · operabilidad · protección contra errores del usuario · involucramiento del usuario · inclusividad · asistencia al usuario · autodescriptividad |
| Fiabilidad | *Reliability* | ¿Funciona sin fallar, está disponible y se recupera? | ausencia de fallos · disponibilidad · tolerancia a fallos · recuperabilidad |
| Seguridad | *Security* | ¿Protege la información y deja rastro de quién hizo qué? | confidencialidad · integridad · no repudio · responsabilidad (rendición de cuentas) · autenticidad · resistencia |
| Mantenibilidad | *Maintainability* | ¿Se puede entender, cambiar y probar sin romperlo? | modularidad · reusabilidad · analizabilidad · modificabilidad · capacidad de prueba |
| Flexibilidad | *Flexibility* | ¿Se adapta, crece, se instala o se reemplaza en otro entorno? | adaptabilidad · escalabilidad · instalabilidad · reemplazabilidad |
| Protección | *Safety* | ¿Evita poner en peligro a personas, bienes o el entorno? | restricción operativa · identificación de riesgos · a prueba de fallos · advertencia de peligro · integración segura |

Cuenta: 3 + 3 + 2 + 8 + 4 + 6 + 5 + 4 + 5 = **40**. Ojo con dos palabras parecidas: **seguridad** (*security*, la información) y
**protección** (*safety*, las personas y el entorno).

### Qué cambió respecto a 2011

Resumen del prólogo oficial (ver [fuentes](../fuentes.md) §3.2). Lo demás, con nombres y definiciones «más precisos», está en el Anexo A de la norma.

| Cambio | 2011 | 2023 |
|---|---|---|
| Renombrada | Usabilidad (*usability*) | **Capacidad de interacción** |
| Renombrada | Portabilidad (*portability*) | **Flexibilidad** |
| Nueva característica | — | **Protección** (*safety*), con sus 5 subcaracterísticas |
| Subcaracterísticas nuevas | — | **inclusividad** y **autodescriptividad** (capacidad de interacción), **resistencia** (seguridad), **escalabilidad** (flexibilidad) |
| Reemplazadas | Estética de la interfaz de usuario · Madurez | **Involucramiento del usuario** · **Ausencia de fallos** |
| Dividida | Accesibilidad | **Inclusividad** + **asistencia al usuario** |
| Sacada de la norma | Modelo de calidad en uso | Pasa a la **ISO/IEC 25019:2023** |

### Características internas y externas: dos formas de mirar el mismo producto

El sílabo habla de características **internas** y **externas**. En la práctica del curso las usamos así:

| | Mirada interna | Mirada externa |
|---|---|---|
| Qué observa | El producto **por dentro**, sin ejecutarlo: código, configuración, repositorio | El producto **funcionando**: su comportamiento al ejecutarlo |
| Ejemplos del caso | Complejidad (PMD), acoplamiento (CK), duplicación (CPD), advertencias SpotBugs, secretos en el repositorio | Pruebas automatizadas que fallan, defectos en reglas de negocio con ventas simultáneas |
| Cuándo sirve | Desde el primer commit, barata y repetible | Cuando hay algo que ejecutar; se acerca más a lo que vive el usuario |
| Riesgo | Un buen número interno no garantiza buen comportamiento | Llega tarde y cuesta más corregir |

Una buena evaluación **combina** las dos: la mantenibilidad se mira casi siempre por dentro; la fiabilidad y la corrección funcional, sobre todo funcionando.
La cobertura (JaCoCo) queda en medio: ejecuta las pruebas, pero mide qué líneas del código se tocaron.

> [!NOTE]
> `PENDIENTE: verificar cómo nombra la familia SQuaRE vigente (ISO/IEC 25010:2023 y la norma de medición ISO/IEC 25023) las medidas internas y externas.`
> La distinción de la tabla es una lectura práctica del curso, no una cita de la norma.

### Priorizar: comparación por pares y regla de corte

Discutir nueve características a la vez termina en «todas son importantes». La **comparación por pares** obliga a elegir de a dos:

1. Escribe **una pregunta** con el contexto del patrocinador y úsala en las 36 comparaciones (9 × 8 / 2 = 36).
2. En cada par, gana una (1 punto) o empatan (0.5 cada una). Escribe la **razón**.
3. **Peso** = puntos ÷ 36. Ordena de mayor a menor peso (en empate, queda primero la que aparece antes en el archivo).
4. **Regla de corte del 70 %:** baja por el ranking sumando pesos y detente cuando el acumulado llegue al 70 % o más. Esas características
   entran al modelo; las demás se declaran como **limitación**.

| Ventaja | Cuidado |
|---|---|
| Cada decisión es pequeña y se puede defender con una razón | Muchos empates aplanan el ranking: úsalos solo si de verdad no puedes elegir |
| El resultado se recalcula con un script: cualquiera lo reproduce | El 70 % es una **regla del curso y del equipo**, no de la norma: decláralo así |
| Las razones quedan escritas y se pueden auditar | Un corte muy justo es **frágil**: revisa qué decisión lo cambiaría (sensibilidad) |

### Del modelo a la medición

Un modelo de calidad no termina en una lista de características: baja hasta algo que se pueda medir.

```mermaid
flowchart LR
    C["Contexto: Rosa, 3 cajas, segunda tienda"] --> P["36 comparaciones por pares"]
    P --> S["priorizar.py: pesos y ranking"]
    S --> K{"Acumulado mayor o igual a 70 %"}
    K -->|"entran"| CH["4 características"]
    K -->|"quedan fuera"| L["Limitaciones del informe"]
    CH --> SC["Subcaracterísticas"]
    SC --> Q["Preguntas sobre el Sistema de Ventas"]
    Q --> M["Métricas o evidencias"]
    M --> MC["Filas MC-05 a MC-12 de la matriz"]
```

La cadena completa es: **característica → subcaracterística → pregunta sobre tu sistema → métrica o evidencia → fila de la matriz (meta e instrumento)**.
Si una pregunta no llega a una fila con meta, decláralo: se valorará con evidencia manual o quedará sin meta.

<!-- gen:enlaces -->
> [!TIP]
> **Explicación interactiva de la semana 6:** [ábrela en GitHub Pages](https://upeu271.github.io/271-SW2-corp-sales/interactivo/semana-06/)
> o, si clonaste el repositorio, con doble clic en [`docs/interactivo/semana-06/index.html`](../../interactivo/semana-06/index.html).
<!-- /gen:enlaces -->

## 🛠️ Taller guiado: el caso guía

Con el Charter v1.1 aprobado, el *Equipo Faro* dedicó la semana 6 a la tarea **T-06 Modelo de calidad y priorización 25010**. Iván (producto 25010)
elaboró el modelo, Helena lo revisó y Rosa lo validó el **21/04/2027**. Todo está en la rama `semana-06`. Primero mira qué cambió:

```bash
git diff semana-05 semana-06 --stat
#  herramientas/calidad/priorizar.py                     (nuevo)
#  proyecto/04-calidad-25010/modelo-calidad.md           (nuevo)
#  proyecto/04-calidad-25010/comparacion-pares.csv       (nuevo, 36 pares)
#  proyecto/04-calidad-25010/prioridad-caracteristicas.csv (nuevo)
#  proyecto/02-gestion-29110/registro-seguimiento.csv    (+1 fila: T-06)
#  proyecto/README.md                                    (+1 fila)
```

### Bloque A · Recorrer las 9 características con el Sistema de Ventas

Abre [`modelo-calidad.md`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-06/proyecto/04-calidad-25010/modelo-calidad.md).
Su encabezado fija el **contexto de uso**: una tienda con **3 cajas**, **4 vendedores** y una gerente, con una **segunda tienda** prevista.

- [ ] Antes de mirar el ranking, recorre las 9 características y responde cada pregunta pensando en el minimarket. Las respuestas salen de las
  razones de [`comparacion-pares.csv`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-06/proyecto/04-calidad-25010/comparacion-pares.csv)
  y de artefactos anteriores:

  | Característica | Pregunta para el Sistema de Ventas | Lo que dice la evidencia del caso |
  |---|---|---|
  | Adecuación funcional | ¿Calcula bien totales y stock, también con ventas simultáneas? | IN-01-D1 (semana 2): dos cajas pueden vender la última unidad; MC-10 ya está en rojo |
  | Eficiencia de desempeño | ¿Las 3 cajas responden rápido en hora punta? | Importa, pero las pruebas de carga están **fuera del alcance** del Charter |
  | Compatibilidad | ¿Comparte datos o equipo con otros sistemas de la tienda? | «El sistema no convive con otros sistemas de la tienda»: no hay integraciones |
  | Capacidad de interacción | ¿Los vendedores lo usan sin errores? | La interfaz ya pasó pruebas de usabilidad en SW1 (RNF-04) |
  | Fiabilidad | ¿Funciona todos los días y un error no deja la venta a medias? | «Una caja caída detiene la venta; una caja lenta no» |
  | Seguridad | ¿Alguien puede anular ventas sin permiso? ¿Hay secretos expuestos? | Hay anulaciones y roles; «hay una clave privada versionada en LP2» |
  | Mantenibilidad | ¿Se podrá cambiar el código para la segunda tienda? | «La segunda tienda exigirá cambios» |
  | Flexibilidad | ¿Se podrá instalar en otro equipo? | «La segunda tienda se instalará en otro equipo» |
  | Protección | ¿Puede dañar a una persona o al entorno? | «No hay riesgo físico para personas» |

- [ ] Marca las preguntas que **cambiarían de respuesta** con la segunda tienda (eficiencia de desempeño y flexibilidad, por ejemplo). Ahí está la
  tensión de la priorización: lo que importa hoy frente a lo que importará mañana.
- [ ] Busca en el encabezado del modelo la nota sobre la **calidad en uso**: el Equipo Faro aclara que evalúa el **producto** y que la calidad en uso
  pasó a la ISO/IEC 25019:2023.
- [ ] Comprueba que el modelo usa los nombres de 2023: capacidad de interacción (no usabilidad), flexibilidad (no portabilidad), ausencia de fallos
  (no madurez) y que incluye **protección**, aunque salga última.

> [!IMPORTANT]
> **Punto de control A.** Elige una característica que el Equipo Faro **no** va a evaluar y escribe una situación realista del minimarket en la que
> sí importaría. ¿Qué tendría que cambiar en el contexto para que subiera en el ranking? (Ejemplo: si la segunda tienda compartiera la base de datos
> con la primera, la **compatibilidad** y la **escalabilidad** dejarían de ser «casi no se ejerce».)

### Bloque B · La comparación por pares con el script

Ahora reproduce la priorización. El script está en la rama `semana-06` (en `main` todavía no):

```bash
git switch semana-06
head -3 proyecto/04-calidad-25010/comparacion-pares.csv
# a,b,ganador,razon
# Adecuación funcional,Eficiencia de desempeño,Adecuación funcional,Una venta mal calculada cuesta más que una venta lenta
# Adecuación funcional,Compatibilidad,Adecuación funcional,El sistema no convive con otros sistemas de la tienda
```

- [ ] Lee la cabecera de [`priorizar.py`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-06/herramientas/calidad/priorizar.py) (53 líneas).
  Encuentra las tres reglas: el script **rechaza** el archivo si falta o se repite un par, reparte 1 punto por comparación (0.5 si hay empate) y
  calcula `peso = puntos / número de comparaciones`.
- [ ] Ejecuta el script hacia un archivo temporal y compáralo con el que está versionado:

  ```bash
  python3 herramientas/calidad/priorizar.py proyecto/04-calidad-25010/comparacion-pares.csv /tmp/prioridad-s06.csv
  # 1. Adecuación funcional          7.5 pts   20.8 %  acum  20.8 %
  # 2. Seguridad                       7 pts   19.4 %  acum  40.3 %
  # 3. Fiabilidad                    6.5 pts   18.1 %  acum  58.3 %
  # 4. Mantenibilidad                  5 pts   13.9 %  acum  72.2 %
  # 5. Eficiencia de desempeño         3 pts    8.3 %  acum  80.6 %
  # 6. Capacidad de interacción        3 pts    8.3 %  acum  88.9 %
  # 7. Flexibilidad                    3 pts    8.3 %  acum  97.2 %
  # 8. Compatibilidad                0.5 pts    1.4 %  acum  98.6 %
  # 9. Protección                    0.5 pts    1.4 %  acum 100.0 %
  diff /tmp/prioridad-s06.csv proyecto/04-calidad-25010/prioridad-caracteristicas.csv && echo "reproducible"
  ```

  Si `diff` no imprime diferencias, el ranking del modelo **sale del script**, no de una hoja de cálculo editada a mano.
- [ ] Cuenta los empates: `grep -c ",empate," proyecto/04-calidad-25010/comparacion-pares.csv` da **6** de 36. Uno de ellos es
  *Adecuación funcional – Seguridad*: «cobrar bien y que nadie anule ventas sin permiso pesan igual para Rosa (OE-2 y OE-4 del Charter de SW1)».
- [ ] Aplica la **regla de corte**: 20.8 → 40.3 → 58.3 → **72.2 %**. Al llegar a Mantenibilidad el acumulado pasa el 70 %, así que entran
  **4 características**. Eficiencia de desempeño, capacidad de interacción y flexibilidad empatan en 8.3 % y quedan fuera, declaradas como limitación.
- [ ] Lee las razones de la columna `razon` como un auditor: ¿cuáles citan algo **verificable** (OE-2, RNF-04, «5 correcciones del historial», una frase
  de Rosa) y cuáles son solo «Ídem» o «No hay riesgo físico»? Las segundas son razonables, pero más débiles ante una objeción.
- [ ] Haz el **análisis de sensibilidad** de una decisión. Supón que Rosa cambia de opinión en *Eficiencia de desempeño – Mantenibilidad*
  («la segunda tienda tendrá más cajas y la rapidez importará más que poder cambiar el código»):

  ```bash
  cp proyecto/04-calidad-25010/comparacion-pares.csv /tmp/pares-sens.csv
  sed -i.bak 's/^Eficiencia de desempeño,Mantenibilidad,Mantenibilidad,/Eficiencia de desempeño,Mantenibilidad,Eficiencia de desempeño,/' /tmp/pares-sens.csv
  python3 herramientas/calidad/priorizar.py /tmp/pares-sens.csv /tmp/prioridad-sens.csv
  # 4. Eficiencia de desempeño         4 pts   11.1 %  acum  69.4 %
  # 5. Mantenibilidad                  4 pts   11.1 %  acum  80.6 %
  ```

  Con **una sola** decisión distinta, el acumulado de cuatro características baja a 69.4 % y entra una **quinta**. Eficiencia de desempeño queda
  cuarta porque empata con Mantenibilidad y aparece antes en el archivo. El corte del caso es **frágil**: 72.2 % está a solo 2.2 puntos del umbral,
  menos de lo que vale un par (2.8 %). Por eso las razones de las decisiones sobre las cuatro primeras son las que el Equipo Faro debe poder defender.
- [ ] Vuelve a la rama del curso cuando termines: `git switch main`.

> [!IMPORTANT]
> **Punto de control B.** Explica con números por qué *Compatibilidad* y *Protección* tienen 0.5 puntos cada una. (Perdieron todas sus comparaciones
> salvo la que jugaron **entre ellas**, que fue empate: «ninguna de las dos se ejerce en este contexto».) Luego responde: ¿por qué la regla del 70 %
> se declara como decisión del equipo y no como requisito de la 25010?

### Bloque C · Del modelo a las filas de la matriz (MC-05 a MC-12)

Vuelve a [`modelo-calidad.md`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-06/proyecto/04-calidad-25010/modelo-calidad.md) §2 y
abre al lado la [matriz de calidad](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-06/proyecto/03-charter/matriz-calidad.csv).

- [ ] Recorre la cadena **característica → subcaracterística → pregunta → métrica → fila** para las ocho filas de producto:

  | Fila | Característica: subcaracterística | Métrica | Meta | Instrumento | Mirada |
  |---|---|---|---|---|---|
  | MC-05 | Mantenibilidad: modificabilidad | Métodos con complejidad ciclomática > 10 | 0 | `medir.sh` (PMD) | Interna |
  | MC-06 | Mantenibilidad: modularidad | Clases con CBO > 20 | ≤ 2 | `medir.sh` (CK) | Interna |
  | MC-07 | Mantenibilidad: reusabilidad | Densidad de código duplicado | < 3 % | `medir.sh` (CPD) | Interna |
  | MC-08 | Mantenibilidad: capacidad de prueba | Cobertura de líneas / ramas | ≥ 80 % / ≥ 70 % | `medir.sh` (JaCoCo) | En medio |
  | MC-09 | Fiabilidad: ausencia de fallos | Pruebas automatizadas que fallan | 0 | `medir.sh` (Maven) | Externa |
  | MC-10 | Adecuación funcional: corrección funcional | Defectos mayores abiertos en reglas de negocio | 0 | Inspección y pruebas | Externa (y revisión del código) |
  | MC-11 | Seguridad: confidencialidad | Secretos versionados en el repositorio | 0 | Revisión del repositorio | Interna |
  | MC-12 | Seguridad: integridad | Advertencias SpotBugs de prioridad alta | 0 | `medir.sh` (SpotBugs) | Interna |

- [ ] Comprueba que las **cuatro** características que pasaron el corte tienen al menos una fila, y que **ninguna** fila mide una característica que
  quedó fuera. El modelo y la matriz están alineados.
- [ ] Cuenta en el §2 del modelo las subcaracterísticas elegidas: **12** (2 de adecuación funcional, 3 de seguridad, 2 de fiabilidad y 5 de
  mantenibilidad). Mantenibilidad tiene más filas que su peso (13.9 %) porque es la que mejor se mide con herramientas: eso se explica, no se esconde.
- [ ] Mira la última columna del §2, «Fila de la matriz con meta». **Cuatro** subcaracterísticas no tienen fila propia: *completitud funcional*,
  *responsabilidad* y *tolerancia a fallos* dicen «— (evidencia manual)» y *analizabilidad* dice «— (sin meta)». La nota bajo la tabla lo explica:
  se valoran con evidencia manual en la semana 9 o quedan sin meta, y las ocho filas MC-05 a MC-12 son las metas de producto que el Charter
  comprometió con Rosa. Pregúntate **por qué** esas cuatro no tienen fila: ¿falta un instrumento repetible, una meta que pueda fallar, o las dos cosas?
- [ ] Lee el §3, **limitaciones**: solo el backend tiene métricas de código (el frontend se revisa con checklist en la semana 14), sin pruebas de carga
  la eficiencia de desempeño queda fuera aunque la segunda tienda la haga más importante, y un CBO alto **no es un defecto** por sí mismo: es una señal.
- [ ] Revisa el costo: `git show semana-06:proyecto/02-gestion-29110/registro-seguimiento.csv | tail -1` muestra T-06 con **25 h planificadas y 26 reales
  (+1 h)**. Acumulado de T-01 a T-06: **150 h planificadas y 157 reales (+7 h)**.

> [!IMPORTANT]
> **Punto de control C.** La matriz MC-05 a MC-12 se escribió en la **semana 4** y la priorización es de la **semana 6**, y las dos coinciden.
> ¿Es una confirmación o un riesgo de que la priorización se haya hecho para justificar la matriz? Escribe en tres líneas qué evidencia del caso lo
> aclara (pista: las razones con fuente verificable y la validación de Rosa) y qué harías tú para evitar ese sesgo en tu proyecto.

## 🚀 Ahora tu proyecto

Repite el taller con **tu proyecto**. Usa la [plantilla de comparación por pares](../../plantillas/comparacion-pares.md) con su
[CSV de 36 pares sin decidir](../../plantillas/csv/comparacion-pares.csv) y la [plantilla del modelo de calidad](../../plantillas/modelo-calidad-25010.md).
Copia `herramientas/calidad/priorizar.py` de la rama `semana-06` del curso a tu repositorio.

**🔎 Ruta de auditoría.** Priorizas para el patrocinador **del sistema auditado**, no para tu equipo.

- [ ] **1.** Escribe el contexto de uso del sistema auditado en una línea y la pregunta de comparación. Sácalos de su Charter, sus requisitos o una entrevista.
- [ ] **2.** Decide los 36 pares con una razón cada uno; cita al menos **10** razones verificables (objetivo, requisito, hallazgo, frase del patrocinador).
- [ ] **3.** Ejecuta `priorizar.py`, versiona el CSV de prioridad y aplica el corte del 70 %. Haz el análisis de sensibilidad de **una** decisión.
- [ ] **4.** Escribe el modelo: dos o más subcaracterísticas por característica priorizada, con pregunta, métrica y fila de la matriz. Si una
  pregunta no tiene fila, agrega la fila a la matriz (nueva versión del Charter) o decláralo como limitación.

**🛠️ Ruta de desarrollo.** Construyes **tu propio** modelo de calidad para **tu producto**: es el compromiso de calidad que tu sistema debe demostrar.

- [ ] **1.** Escribe el contexto de uso de tu producto (usuarios, cantidad, dónde se usa, qué cambio viene) y la pregunta de comparación con tu cliente.
- [ ] **2.** Decide los 36 pares **con tu cliente** o con sus palabras documentadas; no priorices lo que te resulta más fácil de construir.
- [ ] **3.** Ejecuta `priorizar.py` y aplica el corte. Para cada característica que entra, define qué **construirás** para cumplirla (por ejemplo,
  registro de auditoría para la responsabilidad, pruebas de rollback para la tolerancia a fallos).
- [ ] **4.** En el modelo, cada métrica debe poder correr en tu CI o en una revisión repetible, con su fila en la matriz de calidad.

**Evidencia que debe quedar en el repositorio de tu equipo:**

| Archivo | Contenido mínimo | Ruta |
|---|---|:---:|
| `proyecto/04-calidad-25010/comparacion-pares.csv` | 36 pares con `ganador` válido y razón en cada fila | Ambas |
| `proyecto/04-calidad-25010/prioridad-caracteristicas.csv` | Salida de `priorizar.py` (no editada a mano) | Ambas |
| `proyecto/04-calidad-25010/modelo-calidad.md` | Contexto, priorización con corte del 70 %, características → subcaracterísticas → preguntas → métricas → filas MC, limitaciones | Ambas |
| `herramientas/calidad/priorizar.py` | Copia del script del curso | Ambas |
| `proyecto/03-charter/matriz-calidad.csv` | Filas de producto alineadas con el modelo (nueva versión si cambió) | Ambas |
| `proyecto/02-gestion-29110/registro-seguimiento.csv` | Fila de la semana 6 con horas plan y reales | Ambas |

## 🤝 Dinámica de equipo: «El tribunal de los pares» (25 min)

**Objetivo:** que cada decisión de la comparación por pares resista una objeción **antes** de llevarla al patrocinador.

| Rol | Quién | Qué hace |
|---|---|---|
| Patrocinador(a) | 1 integrante | Habla con las palabras del patrocinador real (Charter, entrevista); decide los pares dudosos |
| Abogado(a) del diablo | 1 integrante | Defiende siempre la característica que perdió: «¿y si mañana pasa X?» |
| Escribano(a) | 1 integrante | Escribe en el CSV la decisión y la razón; rechaza razones como «porque sí» o «Ídem» sin antecedente |
| Operador(a) del script | 1 integrante | Corre `priorizar.py` después de cada bloque de 9 pares y anuncia cómo va el ranking |
| Juez(a) de sensibilidad | 1 integrante | Al final, busca la decisión que más cambia el corte y pide defenderla de nuevo |

1. **(15 min)** Decidan los 36 pares en cuatro bloques de 9. Máximo 25 segundos por par; si no hay acuerdo, el patrocinador decide y el escribano anota la duda.
2. **(5 min)** Corran el script, apliquen el corte del 70 % y comparen con el ranking del Equipo Faro: ¿cuántas características entraron?
3. **(5 min)** El juez de sensibilidad elige la decisión más frágil (la que mete o saca una característica del corte) y el equipo la reescribe con una
   razón verificable.

> [!TIP]
> Si el abogado del diablo gana más de 5 pares, su objeción merece quedar en las **limitaciones** del modelo.

## 🆘 ¿Te atascaste?

<details>
<summary><b>El script dice «Faltan o se repiten comparaciones»</b></summary>

Debe haber exactamente **36** filas de datos, una por cada par posible, sin repetir. Si borraste o duplicaste una fila, vuelve a partir del
[CSV de la plantilla](../../plantillas/csv/comparacion-pares.csv). También pasa si escribiste mal un nombre en `a` o `b` (por ejemplo, «Adecuacion»
sin tilde): el script lo toma como una característica nueva.
</details>

<details>
<summary><b>El script dice «Ganador inválido»</b></summary>

En `ganador` solo valen el texto **idéntico** de la columna `a`, el de la `b` o la palabra `empate` en minúsculas. Una celda vacía, un espacio de más
en medio del nombre o «Empate» con mayúscula fallan.
</details>

<details>
<summary><b>Nos salieron muchos empates y el ranking quedó plano</b></summary>

Cada empate reparte el punto y acerca los pesos. Si tienes más de 8 o 9 empates en 36 pares, vuelve a la **pregunta de comparación**: probablemente
es demasiado general. El Equipo Faro preguntó «para Rosa **y su segunda tienda**», y con ese contexto pudo decidir 30 de los 36 pares.
</details>

<details>
<summary><b>¿«Usabilidad» o «capacidad de interacción»? ¿«Portabilidad» o «flexibilidad»?</b></summary>

En la ISO/IEC 25010:2023 son **capacidad de interacción** y **flexibilidad**. Usabilidad y portabilidad son de 2011. Usa siempre los nombres del
glosario de [fuentes](../fuentes.md) y da el nombre en inglés la primera vez.
</details>

<details>
<summary><b>Nuestro sistema no tiene riesgo físico: ¿quitamos «protección»?</b></summary>

No la quites del modelo: compárala como las demás. Saldrá abajo, como en el caso guía (0.5 puntos), y quedará escrito **por qué** no se evalúa.
Un auditor puede preguntar por ella; la razón «no hay riesgo físico» ya responde.
</details>

## 🏅 Retos por niveles

### 🥉 Básico · Las nueve y sus cambios

Sin mirar, escribe las 9 características de la ISO/IEC 25010:2023 y marca las **tres** que no existían con ese nombre en 2011. Luego nombra las
cuatro subcaracterísticas **nuevas** fuera de protección.

<details>
<summary>Pista</summary>

Las tres: capacidad de interacción (era usabilidad), flexibilidad (era portabilidad) y protección (nueva). Las cuatro nuevas subcaracterísticas
están en una característica de interacción, una de seguridad y una de flexibilidad. Revisa la tabla «Qué cambió respecto a 2011».
</details>

### 🥈 Intermedio · ¿Qué decisión rompe el corte?

Con el CSV del Equipo Faro, encuentra una decisión que, al cambiarla, saque a **Mantenibilidad** del cuarto lugar sin que salga del corte, y otra que
no cambie nada del corte. Comprueba las dos con `priorizar.py` sobre una copia en `/tmp`.

<details>
<summary>Pista</summary>

Cualquier punto que pierda una de las cuatro primeras baja el acumulado de 72.2 % por debajo del 70 % y mete una quinta característica: prueba
*Eficiencia de desempeño – Mantenibilidad* (bloque B). Para no cambiar nada, cambia una decisión **entre** características que ya quedaron fuera,
por ejemplo *Compatibilidad – Protección*. La página interactiva de la semana marca qué decisiones son críticas.
</details>

### 🥇 Avanzado · Una fila para una subcaracterística sin meta

En el modelo, la pregunta «¿queda registrado quién anuló cada venta?» (seguridad: responsabilidad) no tiene fila en la matriz: se valora con
«— (evidencia manual)». Propón una fila nueva para ella con métrica, meta que pueda fallar, instrumento repetible, responsable y semana, explica si la
mirada es interna o externa, y argumenta si vale la pena agregarla o si la evidencia manual basta.

<details>
<summary>Pista</summary>

Piensa en algo que se pueda comprobar en el código sin pruebas de carga ni de penetración (están fuera del alcance): por ejemplo, el porcentaje de
operaciones de anulación que registran usuario y fecha, revisado en el código y con una prueba de integración que lo compruebe. Recuerda que
cambiar la matriz exige una nueva versión y la aprobación de Rosa.
</details>

## ✅ Autoevaluación

<details>
<summary><b>1. ¿Cuántas características y subcaracterísticas tiene la ISO/IEC 25010:2023, y dónde quedó la calidad en uso?</b></summary>

**9 características** y **40 subcaracterísticas** de calidad del producto. La calidad en uso salió de la 25010 y pasó a la **ISO/IEC 25019:2023**;
la ISO/IEC 25002 da la visión general de los modelos.
</details>

<details>
<summary><b>2. Nombra tres cambios de la 25010:2023 frente a la de 2011.</b></summary>

Usabilidad pasó a **capacidad de interacción** y portabilidad a **flexibilidad**; se agregó la característica **protección** (*safety*); se agregaron
inclusividad, autodescriptividad, resistencia y escalabilidad; estética de la interfaz y madurez fueron reemplazadas por involucramiento del usuario y
ausencia de fallos; accesibilidad se dividió en inclusividad y asistencia al usuario.
</details>

<details>
<summary><b>3. En la comparación por pares, ¿cómo se calcula el peso y qué dice la regla de corte?</b></summary>

Cada una de las 36 comparaciones reparte 1 punto (o 0.5 a cada una si empatan); **peso = puntos ÷ 36**. La regla de corte toma las características
en orden hasta que el acumulado llegue al **70 %** o más; las demás se declaran como limitación. El 70 % es una regla del curso, no de la norma.
</details>

<details>
<summary><b>4. ¿Qué características priorizó el Equipo Faro y con qué acumulado?</b></summary>

Adecuación funcional (20.8 %), seguridad (19.4 %), fiabilidad (18.1 %) y mantenibilidad (13.9 %): **72.2 %**. Eficiencia de desempeño, capacidad de
interacción y flexibilidad empataron en 8.3 % y quedaron fuera como limitación; compatibilidad y protección sacaron 1.4 % cada una.
</details>

<details>
<summary><b>5. ¿Qué diferencia hay entre mirar el producto por dentro (interna) y funcionando (externa)? Da un ejemplo de cada una del caso.</b></summary>

La mirada interna observa el producto sin ejecutarlo (código, configuración): por ejemplo, métodos con complejidad ciclomática > 10 (MC-05, PMD).
La externa observa su comportamiento al ejecutarlo: por ejemplo, pruebas automatizadas que fallan (MC-09, Maven). Una evaluación seria combina las dos.
</details>

## 🏠 Actividad autónoma (1 h)

**Desarrollo del proyecto del semestre: el modelo de calidad de tu proyecto.**

Entrega en el repositorio de tu equipo:

- [ ] `proyecto/04-calidad-25010/comparacion-pares.csv` con los 36 pares decididos y una razón en cada fila (al menos 10 verificables).
- [ ] `proyecto/04-calidad-25010/prioridad-caracteristicas.csv` generado con `priorizar.py` y el comando exacto que usaste en el modelo.
- [ ] `proyecto/04-calidad-25010/modelo-calidad.md` v1.0 con contexto de uso, corte del 70 %, al menos dos subcaracterísticas por característica
  priorizada (pregunta, métrica y fila MC) y limitaciones.
- [ ] Un párrafo de **sensibilidad**: qué decisión cambiaría el corte y por qué la mantienes.
- [ ] La validación del patrocinador (comentario en el pull request o acta) y la fila de la semana 6 en `registro-seguimiento.csv`.

## 🏁 Cierre

**Ya sé hacer…**

- [ ] Nombrar las 9 características de la ISO/IEC 25010:2023, sus subcaracterísticas y lo que cambió frente a 2011.
- [ ] Explicar por qué la calidad en uso ya no está en la 25010 y en qué norma quedó.
- [ ] Distinguir la mirada interna de la externa al elegir una métrica.
- [ ] Priorizar características con comparación por pares, reproducir el ranking con un script y aplicar la regla de corte del 70 %.
- [ ] Revisar la sensibilidad de una priorización y bajar el modelo a subcaracterísticas, métricas y filas de la matriz de calidad.

**Guarda tu avance:**

```bash
git switch -c semana-06-modelo-calidad
git add proyecto/04-calidad-25010 herramientas/calidad proyecto/03-charter proyecto/02-gestion-29110/registro-seguimiento.csv
git commit -m "Agrega la comparación por pares, la prioridad y el modelo de calidad 25010"
git push -u origin semana-06-modelo-calidad   # luego abre el pull request en GitHub
```

**La próxima semana:** semana 7, *ISO/IEC 25010: métricas de código fuente y code smells*. Fijarás los **niveles** de cada métrica y medirás el
código con `medir.sh` contra las filas MC-05 a MC-12; buscarás duplicación, alta complejidad, acoplamiento y falta de cohesión, los olores que más
dañan la **mantenibilidad**, la cuarta característica de tu corte en el caso guía. Llega con el modelo en el repositorio: cada medición
de la semana 7 debe poder señalar la subcaracterística que mide.
