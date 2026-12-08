# Lecciones aprendidas

| Campo | Valor |
|---|---|
| Técnica | Retrospectiva del proyecto: **qué funcionó**, **qué cambiaríamos**, **qué nos llevamos** |
| Fecha | 30/06/2027 (semana 16) |
| Fuente | Registro de seguimiento, registro de hallazgos y el historial de las ramas `semana-NN` (incluidas las correcciones) |

## Qué funcionó

| Lección | Evidencia |
|---|---|
| **Demostrar es mejor que afirmar.** El defecto de concurrencia pasó de «posible» (inspección, S2) a «8 ventas con stock 5» (prueba, S14). Nadie discutió el hallazgo | `concurrencia-in01d1.csv` |
| **Los scripts hacen la auditoría repetible.** Cada cifra del informe sale de un comando (`medir.sh`, `historial.py`, `priorizar.py`, `valorar.py`, `caracterizar.py`, `concurrencia.sh`, `frontend.sh`) | Carpeta `herramientas/` |
| **Un commit por refactorización** permitió ver que RF-02 creó un duplicado nuevo y corregirlo sin perder el rastro | `medicion-despues-intento-1/` |
| **La revisión cruzada encontró errores propios** antes que el cliente: clasificaciones del mapa 12207, el criterio de control del plan, la afirmación sobre los riesgos de SW1 | Commits «Corrige…» y «Precisa…» en las ramas |

## Qué cambiaríamos

| Lección | Qué pasó | Qué haríamos |
|---|---|---|
| **Buscar antes de escribir «no existe».** | En S13 afirmamos que no había especificación de la API; existía un contrato OpenAPI generado | Buscar en el código y en los README antes de caracterizar NI |
| **Los promedios esconden.** | 79 % y 82 % de prácticas FI o LI, pero 5 de 6 áreas de gestión sin satisfacer; 6.05 global con un defecto que vende sin stock | Reportar siempre el promedio **y** lo que lo rompe (veto, agregación por área) |
| **Medir la propia medición.** | El historial de LP2 no servía para tiempos (OBS-01): lo descubrimos al calcular, no al planificar | Validar la fuente de datos antes de escribir la ficha |
| **Repartir la valoración desde el plan.** | OU1-04: quien refactorizaba iba a valorar su propio trabajo | Revisar la independencia al asignar tareas (RA-06) |

## Qué nos llevamos

- Una auditoría es un proyecto: tuvo plan, seguimiento (+8 % de esfuerzo), riesgos y cierre, igual que el proyecto que auditamos.
- Las normas dicen **qué** revisar; la evidencia dice **qué pasó**; el criterio del auditor está en no confundir las dos.
- Las mismas debilidades que encontramos en el Equipo Puente (sin aseguramiento independiente, sin revisión por pares) las evitamos con
  la revisión cruzada: el hallazgo H-05 también es una lección para nosotros.
