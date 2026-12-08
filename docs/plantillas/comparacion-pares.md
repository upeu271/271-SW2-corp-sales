# Plantilla · Comparación por pares de características de calidad

**Para qué sirve y cuándo se llena (semana 6).** Ordena las 9 características de la ISO/IEC 25010:2023 según lo que más le importa a tu
patrocinador, sin discutir las nueve a la vez: las comparas de dos en dos (36 comparaciones) y escribes la razón de cada elección. El script
`herramientas/calidad/priorizar.py` convierte esas decisiones en pesos y en un ranking, y la **regla de corte del 70 %** te dice qué características
entran al modelo de calidad. Se llena en la semana 6, con el patrocinador presente o con sus palabras documentadas (Charter, entrevista, actas).

## Instrucciones

1. Descarga el [CSV con los 36 pares sin decidir](csv/comparacion-pares.csv) y guárdalo como `proyecto/04-calidad-25010/comparacion-pares.csv`.
   No cambies las columnas `a` y `b` ni el orden de las filas: el script espera los 36 pares exactos, sin repetidos.
2. Antes de empezar, escribe en una línea la **pregunta de comparación** que usarás en todas las filas, con el contexto del patrocinador
   (ejemplo del caso: *«para Rosa y su segunda tienda, ¿cuál de las dos importa más?»*).
3. En cada fila, escribe en `ganador` el nombre **exacto** de la columna `a` o de la `b`, o la palabra `empate`. Usa empates solo cuando de verdad
   no puedas elegir: muchos empates aplanan el ranking.
4. En `razon` escribe por qué, citando algo verificable cuando puedas (un objetivo del Charter, un requisito, un hallazgo, una frase del patrocinador).
   Si la razón contiene comas, enciérrala entre comillas dobles.
5. Guarda el archivo como **CSV UTF-8** (Excel, LibreOffice, VS Code o el editor de GitHub sirven: el script acepta el archivo con o sin BOM).
6. Ejecuta el script desde la raíz de tu repositorio (cópialo de la rama `semana-06` del curso a `herramientas/calidad/priorizar.py`):
   `python3 herramientas/calidad/priorizar.py proyecto/04-calidad-25010/comparacion-pares.csv proyecto/04-calidad-25010/prioridad-caracteristicas.csv`
7. Aplica la **regla de corte**: recorre el ranking de arriba abajo y quédate con las características hasta que el acumulado llegue al **70 %** o más.
   Las que quedan fuera se declaran como limitación, no se borran.
8. Revisa la **sensibilidad**: ¿qué decisión, si cambiara, metería o sacaría una característica del corte? Esas son las razones que debes poder defender.

## Plantilla

```markdown
## 1. Priorización por comparación por pares

**Pregunta de comparación:** <para quién y en qué contexto, ¿cuál de las dos importa más?>
**Validado con:** <patrocinador>, <dd/mm/aaaa>

Se compararon las 9 características de dos en dos (36 comparaciones). Cada comparación reparte un punto (o medio a cada una si empatan).
Razones de cada decisión: [`comparacion-pares.csv`](comparacion-pares.csv). Resultado: [`prioridad-caracteristicas.csv`](prioridad-caracteristicas.csv),
calculado con `python3 herramientas/calidad/priorizar.py`.

| # | Característica | Puntos | Peso | Acumulado | ¿Se evalúa? |
|:---:|---|:---:|:---:|:---:|:---:|
| 1 | <característica> | <n> | <n.n %> | <n.n %> | ✅ |
| 2 | <característica> | <n> | <n.n %> | <n.n %> | ✅ |
| … | … | … | … | … | … |
| 9 | <característica> | <n> | <n.n %> | 100.0 % | — |

**Regla de corte:** se evalúan las características que, en orden, suman al menos el **70 %** del peso. Quedan <n> características (<n.n %>).
**Fuera del corte (limitaciones):** <característica>: <por qué no se evalúa y cuándo convendría evaluarla>.
**Sensibilidad:** <la decisión o las decisiones que cambiarían el corte y por qué se mantienen>.
```

Formato del CSV (las dos primeras filas, ya decididas, como ejemplo):

```text
a,b,ganador,razon
Adecuación funcional,Eficiencia de desempeño,<a, b o empate>,<razón en una línea>
Adecuación funcional,Compatibilidad,<a, b o empate>,<razón en una línea>
```

**Lista de verificación**

- [ ] Las 36 filas tienen `ganador` con un nombre exacto de `a` o `b`, o `empate`.
- [ ] Cada fila tiene una razón; al menos la mitad cita algo verificable (objetivo, requisito, hallazgo, frase del patrocinador).
- [ ] El script corre sin error y el CSV de prioridad está en el repositorio (no copiado a mano).
- [ ] La regla de corte del 70 % está aplicada y las características que quedan fuera están declaradas como limitación.
- [ ] El patrocinador validó la priorización (fecha y medio).

## Ejemplo lleno: caso guía

Resumen de la [comparación por pares del Equipo Faro](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-06/proyecto/04-calidad-25010/comparacion-pares.csv)
y de su [resultado](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-06/proyecto/04-calidad-25010/prioridad-caracteristicas.csv)
(rama `semana-06`, validado con Rosa el 21/04/2027). Pregunta: *«para Rosa y su segunda tienda, ¿cuál de las dos importa más?»*. Hubo **6 empates** en 36 comparaciones.

| # | Característica | Puntos | Peso | Acumulado | ¿Se evalúa? |
|:---:|---|:---:|:---:|:---:|:---:|
| 1 | Adecuación funcional | 7.5 | 20.8 % | 20.8 % | ✅ |
| 2 | Seguridad | 7 | 19.4 % | 40.3 % | ✅ |
| 3 | Fiabilidad | 6.5 | 18.1 % | 58.3 % | ✅ |
| 4 | Mantenibilidad | 5 | 13.9 % | 72.2 % | ✅ |
| 5 | Eficiencia de desempeño | 3 | 8.3 % | 80.6 % | — |
| 6 | Capacidad de interacción | 3 | 8.3 % | 88.9 % | — |
| 7 | Flexibilidad | 3 | 8.3 % | 97.2 % | — |
| 8 | Compatibilidad | 0.5 | 1.4 % | 98.6 % | — |
| 9 | Protección | 0.5 | 1.4 % | 100.0 % | — |

Tres razones típicas: *«Una venta mal calculada cuesta más que una venta lenta»* (adecuación funcional sobre eficiencia de desempeño);
*«Una caja caída detiene la venta; una caja lenta no»* (fiabilidad sobre eficiencia de desempeño); *«No hay riesgo físico»* (casi todas las
comparaciones contra protección). Quedan 4 características con el 72.2 %; las tres empatadas en 8.3 % se declaran como limitación del informe.

> La organización, la patrocinadora y los integrantes son ficticios; el sistema auditado es real.
