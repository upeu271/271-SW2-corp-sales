# Guion de sustentación final

| Campo | Valor |
|---|---|
| Producto | E-05 Informe final de auditoría y sustentación |
| Fecha | 30/06/2027 (semana 16) · 20 minutos + 10 de preguntas |
| Público | Rosa (patrocinadora), el docente y el Equipo Puente (invitado) |
| Regla | Los cinco integrantes exponen; si alguien falta, toma su bloque quien expone el siguiente. Toda cifra va con su fuente y, si tiene una limitación, con su advertencia escrita en la lámina |

| Min | Quién | Qué se dice | Qué se muestra |
|:---:|---|---|---|
| 0–2 | Fernanda | El problema de Rosa: ¿puede confiar en el sistema para abrir la segunda tienda? Alcance y método (SCAMPI clase C) | Enunciado de trabajo, plan de auditoría |
| 2–5 | Helena | Procesos: mapa 12207 (53 %), métricas de proceso válidas e inválidas (OBS-01) | Mapa de procesos, reporte de métricas |
| 5–8 | Iván | Producto: modelo priorizado, medición, refactorización con pruebas en verde | Modelo de calidad, comparación antes/después |
| 8–11 | Gabriel | Valoración 6.05 y **la demostración**: 8 ventas con stock 5 en 5 de 5 rondas | Resultados de valoración, `concurrencia-in01d1.csv` |
| 11–14 | Helena | Madurez: 79 % y 82 % de prácticas FI o LI, pero PPQA y VER SG 2 sin evidencia; por qué un promedio no basta | Checklists de gestión e ingeniería |
| 14–17 | Julia | Los 9 hallazgos en la matriz de riesgo y el estado de la matriz de calidad (7 de 15) | Registro de hallazgos |
| 17–20 | Fernanda | Plan de acción (28 h), qué hacer primero y la recomendación a Rosa | Plan de acción |

## Recomendación a Rosa (lámina final)

> **No abrir la segunda tienda hasta cerrar AC-01, AC-02 y AC-03** (14 horas estimadas del Equipo Puente). Con dos tiendas y más cajas,
> H-01 deja de ser un riesgo para convertirse en una diferencia diaria de inventario. Las acciones de proceso (AC-04 a AC-09) pueden
> avanzar en paralelo y se verifican en una reauditoría con los mismos scripts.

## Preguntas que preparamos

| Pregunta probable | Respuesta corta | Quién |
|---|---|---|
| ¿Por qué no corrigieron ustedes el defecto de concurrencia? | El auditor demuestra y recomienda; corregirlo es del Equipo Puente (exclusión del enunciado de trabajo §3). Sí dejamos la prueba que lo comprueba | Gabriel |
| ¿El Equipo Puente es de nivel 2 de CMMI? | Clase C no asigna niveles; con PPQA sin prácticas implementadas, un *appraisal* de nivel 2 no se aprobaría | Helena |
| ¿Qué tan confiable es el 6.05? | Es reproducible con `valorar.py`; depende de los pesos que priorizó Rosa y lo dicen las limitaciones del modelo | Iván |
| ¿Por qué 4 hallazgos críticos si el sistema pasa todas sus pruebas? | Porque las pruebas solo prueban lo que alguien pensó probar: nadie probó dos cajas a la vez | Julia |
| ¿Cuánto les costó la auditoría? | 432 horas-persona frente a 400 planificadas (+8 %, dentro del criterio de control del 10 %) | Fernanda |
