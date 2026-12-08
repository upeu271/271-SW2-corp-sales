# Reporte de métricas de proceso · Construcción del Sistema de Ventas

| Campo | Valor |
|---|---|
| Fichas aplicadas | [MP-01 a MP-04](fichas-metricas.md) |
| Datos | [`datos/metricas-proceso.csv`](datos/metricas-proceso.csv) · [`datos/historial-commits.csv`](datos/historial-commits.csv) · [`datos/resumen-proceso.csv`](datos/resumen-proceso.csv) |
| Generado con | `python3 herramientas/medicion/historial.py proyecto/01-procesos/metricas-proceso/datos` (repositorio público de LP2) |
| Elaborado por | Gabriel · revisado por Helena |
| Fecha | 24/03/2027 (semana 2) · Versión 1.0 |

## 1. Resultados del proyecto

| Métrica | Valor | Umbral de la ficha | Lectura |
|---|---:|---|:---:|
| Commits analizados (sin merges) | 57 | — | — |
| Semanas con commits | 16 de 16 | — | 🟢 |
| **MP-01** Correcciones | **5** | ≤ 1 por entrega | 🟢 por entrega, salvo la semana 14 (2) 🟡 |
| **MP-02** Densidad de defectos | **0.85** correcciones/KLOC (5 / 5.88 KLOC) | < 1 | 🟢 |
| **MP-03** Cycle time promedio | **19.1 min** (máximo 244.9 min) | días de trabajo distribuido | 🔴 |
| **MP-04** Lead time promedio | **18.1 min** (máximo 80.5 min) | 8 064 a 12 096 min (7 días ±20 %) | 🔴 |
| Duración total del historial | **8.6 horas** (07/12/2026, de 11:03 a 19:39) | 16 semanas | 🔴 |

**Commits por tipo** (reglas de `clasificacion-commits.json`): funcionalidad 31 · documentación 10 · gestión 6 · pruebas 5 · corrección 5.

## 2. Resultados por semana

| Sem | Commits | Correcciones | Pruebas | Cycle time (min) | Lead time (min) |
|:---:|:---:|:---:|:---:|---:|---:|
| 1 | 9 | 0 | 1 | 244.9 | — |
| 2 | 6 | 0 | 0 | 0.0 | 80.5 |
| 3 | 3 | 0 | 0 | 0.0 | 7.3 |
| 4 | 3 | 0 | 1 | 0.0 | 7.3 |
| 5 | 5 | 1 | 0 | 0.0 | 12.9 |
| 6 | 1 | 0 | 0 | 0.0 | 5.0 |
| 7 | 3 | 0 | 0 | 0.0 | 6.7 |
| 8 | 3 | 1 | 0 | 0.0 | 16.0 |
| 9 | 2 | 0 | 0 | 12.2 | 19.6 |
| 10 | 2 | 0 | 0 | 0.1 | 21.7 |
| 11 | 2 | 0 | 0 | 9.7 | 20.5 |
| 12 | 1 | 0 | 0 | 0.0 | 3.0 |
| 13 | 7 | 1 | 0 | 10.8 | 28.5 |
| 14 | 8 | 2 | 3 | 28.0 | 40.3 |
| 15 | 1 | 0 | 0 | 0.0 | 1.7 |
| 16 | 1 | 0 | 0 | 0.0 | 0.0 |

```mermaid
xychart-beta
    title "Lead time por semana (minutos) frente al plan de 10 080 min"
    x-axis [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]
    y-axis "minutos" 0 --> 100
    bar [80.5, 7.3, 7.3, 12.9, 5.0, 6.7, 16.0, 19.6, 21.7, 20.5, 3.0, 28.5, 40.3, 1.7, 0.0]
```

## 3. Las 5 correcciones

| Sem | Commit | Qué se corrigió | Tipo de defecto |
|:---:|---|---|---|
| 5 | `5f6d3f5` | Responde 400 claro ante parámetros de consulta inválidos | Manejo de errores (antes respondía un error genérico) |
| 8 | `1331e86` | Traduce a 409 claro la eliminación de productos con ventas y rechaza stock decimal | Regla de negocio + validación de datos |
| 13 | `963fd41` | Corrige el perfil prod: logs JSON sin archivo y tiempos de Hikari en milisegundos | Configuración del despliegue |
| 14 | `c919a66` | Uniformiza los errores 415 y 500 en el GlobalExceptionHandler | Manejo de errores |
| 14 | `ee73a78` | Muestra «Página no encontrada» para URL inexistentes y ids no numéricos | Manejo de errores (frontend) |

Tres de las cinco correcciones son del **manejo de errores**: es el punto débil recurrente del producto y la clase
`GlobalExceptionHandler` será un candidato natural para la medición de código de la semana 7.

## 4. Interpretación: ¿podemos confiar en estas métricas?

**Las métricas de defectos (MP-01 y MP-02) son útiles con cautela.** Los mensajes de commit son descriptivos y la regla de clasificación
es explícita. La densidad (0.85 correcciones/KLOC) es baja, pero recuerda la limitación de la ficha: solo cuenta lo que se corrigió.

**Las métricas de tiempo (MP-03 y MP-04) no son válidas para este historial.** El plan de LP2 es de 16 semanas (15/03/2027 al 04/07/2027),
pero los 57 commits ocurren en **8.6 horas** de un mismo día (07/12/2026). En 6 semanas con dos o más commits (2, 3, 4, 5, 7 y 8) todos los commits
tienen la misma marca de tiempo o difieren en 1 segundo (semanas 3 y 4): se hicieron **en lote**. Un lead time de 18 minutos no describe cómo trabajó el equipo; describe
cómo se registró el historial.

> **Observación para la auditoría (OBS-01):** las marcas de tiempo del repositorio no corresponden al cronograma declarado del proyecto,
> por lo que el historial no sirve como evidencia del **ritmo** del proceso (sí del **contenido** de cada entrega). Criterio: 6.3.7 Medición
> exige que los datos sean válidos para la necesidad de información. Se confirmará o descartará en la auditoría (Unidad 3).

## 5. Qué recomendaría el equipo auditor para medir mejor

1. Registrar cada cambio como un elemento de trabajo (historia o incidencia) con fecha de creación, inicio y cierre: así el lead time
   empieza cuando **se pide** el cambio.
2. Hacer commits pequeños y frecuentes, y fusionar por pull request: la fecha de fusión es la fecha de entrega.
3. Etiquetar los commits de corrección con un prefijo acordado (por ejemplo, `Corrige:`) y enlazar la incidencia que los originó.
