# Plantilla · Guion de sustentación final

**Para qué sirve y cuándo se llena (semana 16).** Es la versión final del [guion de sustentación](guion-sustentacion.md) de las unidades.
Cambia en tres cosas: cuenta **todo el proyecto integrador** en una sola cadena (procesos → producto → madurez → hallazgos → plan), termina con
una **recomendación al cliente** escrita en una lámina, y cada bloque dice qué **sección del informe final** respalda lo que se dice.
Se llena en la actividad autónoma de la semana 15 y se ensaya antes de la sustentación de la semana 16.

## Instrucciones

1. Escribe la pregunta del cliente en una frase: es la primera y la última idea de la sustentación.
2. Reparte el tiempo en bloques de 2 a 3 minutos. Cada integrante tiene al menos un bloque y un **suplente** (quien hizo la revisión cruzada de esa parte).
3. Sigue el orden de la cadena: problema y método → procesos → producto → madurez → hallazgos → plan y recomendación.
4. En «Respaldo» pon la sección del informe y el archivo del repositorio de donde sale la cifra. Si la cifra tiene una limitación, escríbela **en la lámina**.
5. Redacta la lámina de recomendación: una decisión concreta, con su condición y su costo estimado.
6. Prepara al menos seis preguntas probables (una por bloque), con respuesta corta, evidencia y quién responde.
7. Nombra un relator que anote cada observación literal en `observaciones-final.md`. Ensaya dos veces con cronómetro.

## Plantilla

```markdown
# Guion de sustentación final

| Campo | Valor |
|---|---|
| Producto | <informe final (APA 7) y su versión> |
| Pregunta del cliente | <la decisión que el cliente debe tomar, en una frase> |
| Fecha | <dd/mm/aaaa> (semana 16) · <minutos de exposición> + <minutos de preguntas> |
| Público | <cliente, docente, equipo auditado o evaluador par> |
| Relator de observaciones | <nombre> |
| Plan B | <qué se hace si falla el proyector o falta un integrante> |

| Min | Quién (suplente) | Qué se dice | Qué se muestra | Respaldo (sección del informe · archivo) |
|:---:|---|---|---|---|
| 0–2 | <nombre> (<suplente>) | <la pregunta del cliente, alcance y método> | <lámina o archivo> | <Introducción · enunciado de trabajo> |
| 2–5 | <nombre> (<suplente>) | <procesos: cifra clave y su advertencia> | <...> | <Evaluación de Procesos · ...> |
| 5–8 | <nombre> (<suplente>) | <producto: modelo, medición, valoración> | <...> | <Evaluación del Producto · ...> |
| 8–11 | <nombre> (<suplente>) | <la demostración más fuerte: la evidencia que nadie discute> | <...> | <...> |
| 11–14 | <nombre> (<suplente>) | <madurez: porcentaje y lo que lo rompe> | <...> | <Evaluación de Madurez · ...> |
| 14–17 | <nombre> (<suplente>) | <hallazgos por riesgo y estado de la matriz> | <...> | <Hallazgos · Resultados> |
| 17–20 | <nombre> (<suplente>) | <plan de acción y recomendación> | <lámina de recomendación> | <Plan de Acción · Conclusiones> |
| 20–<fin> | Todos | Preguntas del jurado; responde quien expuso esa parte | — | — |

## Recomendación al cliente (lámina final)

> **<Decisión concreta>** hasta <condición verificable> (<esfuerzo o costo estimado>). <Qué pasa si no se hace, en una frase.>

## Preguntas que preparamos

| Pregunta probable | Respuesta corta (con evidencia) | Quién |
|---|---|---|
| <...> | <...> | <nombre> |
| <...> | <...> | <nombre> |
| <...> | <...> | <nombre> |
| <...> | <...> | <nombre> |
| <...> | <...> | <nombre> |
| <...> | <...> | <nombre> |

## Ensayos

| Fecha | Duración real | Bloque que se pasó | Ajuste |
|---|:---:|---|---|
| <dd/mm> | <mm:ss> | <...> | <...> |
```

## Ejemplo lleno: caso guía

Resumen de [`proyecto/12-cierre/guion-sustentacion-final.md`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-16/proyecto/12-cierre/guion-sustentacion-final.md)
(rama `semana-16`). Producto: E-05 Informe final de auditoría y sustentación. 30/06/2027 · 20 minutos + 10 de preguntas, ante Rosa
(patrocinadora), el docente y el Equipo Puente (invitado).

| Min | Quién | Qué se dice | Qué se muestra |
|:---:|---|---|---|
| 0–2 | Fernanda | El problema de Rosa: ¿puede confiar en el sistema para abrir la segunda tienda? Alcance y método (SCAMPI clase C) | Enunciado de trabajo, plan de auditoría |
| 2–5 | Helena | Procesos: mapa 12207 (53 %), métricas de proceso válidas e inválidas (OBS-01) | Mapa de procesos, reporte de métricas |
| 5–8 | Iván | Producto: modelo priorizado, medición, refactorización con pruebas en verde | Modelo de calidad, comparación antes/después |
| 8–11 | Gabriel | Valoración 6.05 y la demostración: 8 ventas con stock 5 en 5 de 5 rondas | Resultados de valoración, `concurrencia-in01d1.csv` |
| 11–14 | Helena | Madurez: 79 % y 82 % de prácticas FI o LI, pero PPQA y VER SG 2 sin evidencia | Checklists de gestión e ingeniería |
| 14–17 | Julia | Los 9 hallazgos en la matriz de riesgo y el estado de la matriz de calidad (7 de 15) | Registro de hallazgos |
| 17–20 | Fernanda | Plan de acción (28 h), qué hacer primero y la recomendación a Rosa | Plan de acción |

**Recomendación a Rosa:** no abrir la segunda tienda hasta cerrar AC-01, AC-02 y AC-03 (14 horas estimadas del Equipo Puente); las acciones de
proceso (AC-04 a AC-09) avanzan en paralelo y se verifican en una reauditoría con los mismos scripts.

| Pregunta probable | Respuesta corta | Quién |
|---|---|---|
| ¿Por qué no corrigieron ustedes el defecto de concurrencia? | El auditor demuestra y recomienda; corregirlo es del Equipo Puente (exclusión del enunciado de trabajo §3). Sí dejamos la prueba que lo comprueba | Gabriel |
| ¿El Equipo Puente es de nivel 2 de CMMI? | Clase C no asigna niveles; con PPQA sin prácticas implementadas, un *appraisal* de nivel 2 no se aprobaría | Helena |
| ¿Qué tan confiable es el 6.05? | Es reproducible con `valorar.py`; depende de los pesos que priorizó Rosa y lo dicen las limitaciones del modelo | Iván |
| ¿Por qué 4 hallazgos críticos si el sistema pasa todas sus pruebas? | Porque las pruebas solo prueban lo que alguien pensó probar: nadie probó dos cajas a la vez | Julia |
| ¿Cuánto les costó la auditoría? | 432 horas-persona frente a 400 planificadas (+8 %, dentro del criterio de control del 10 %) | Fernanda |

> El guion del caso no tiene suplentes, relator, columna de respaldo ni registro de ensayos: la plantilla los agrega. Tampoco tiene una sexta
> pregunta preparada; una buena candidata es «¿Qué cambiarían si repitieran la auditoría?», que se responde con las
> [lecciones aprendidas](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-16/proyecto/12-cierre/lecciones-aprendidas.md).
