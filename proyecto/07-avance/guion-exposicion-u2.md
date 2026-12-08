# Guion de exposición · Unidad II

| Campo | Valor |
|---|---|
| Producto | E-02 Evaluación de calidad del producto y [reporte integrado de avance](reporte-avance-u2.md) |
| Fecha | 17/05/2027 (semana 10) · 15 minutos + 10 de preguntas |

| Min | Quién | Qué se dice | Qué se muestra |
|:---:|---|---|---|
| 0–2 | Fernanda | Estado del proyecto: 9 de 16 tareas, +8.4 % de esfuerzo | Reporte §1 |
| 2–4 | Iván | Por qué estas 4 características: comparación por pares con Rosa | Modelo de calidad §1 |
| 4–7 | Gabriel | Medición «antes»: complejidad baja, acoplamiento alto; los umbrales y su origen | Reporte de medición, niveles |
| 7–10 | Iván | Refactorización: RF-01 a RF-03, pruebas en verde, y el smell nuevo que reveló la medición «después» | Fichas RF, comparación |
| 10–13 | Gabriel | Valoración: 6.05 global; seguridad 3.33; la refactorización solo movió 0.01 puntos | Resultados de valoración §1–§3 |
| 13–15 | Fernanda | Candidatos a hallazgo y lo que viene en la Unidad III | Reporte §3 y §5 |

## Preguntas que preparamos

| Pregunta probable | Respuesta corta | Quién |
|---|---|---|
| Si la mantenibilidad es excelente, ¿para qué refactorizar? | Para demostrar el proceso completo y porque `GlobalExceptionHandler` era la clase más corregida; el resultado muestra que el riesgo estaba en otra parte | Iván |
| ¿La regla de veto no es arbitraria? | Es explícita y está escrita antes de valorar; sin ella, un promedio esconde un defecto que hace vender sin stock | Gabriel |
| ¿Por qué los secretos cuentan si es una clave de desarrollo? | Está en un repositorio público; cualquiera puede firmar tokens válidos para un entorno que use esa clave | Gabriel |
| ¿Qué harían con +8.4 % de desviación? | Nada todavía: está bajo el 10 % acordado; sí adelantamos la preparación de entrevistas | Fernanda |
