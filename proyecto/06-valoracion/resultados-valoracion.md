# Resultados de la evaluación de calidad del producto · ISO/IEC 25010:2023

| Campo | Valor |
|---|---|
| Producto | Sistema de Ventas, backend (`sistema-auditado/sales-backend`) después de RF-01 a RF-03 |
| Modelo | [Modelo de calidad](../04-calidad-25010/modelo-calidad.md): 4 características priorizadas (72.2 % del peso) |
| Criterios | [Criterios de valoración](../05-codigo/criterios-valoracion.md) (escala 0–10, agregación, regla de veto) |
| Datos | Mediciones de [`medicion-despues/`](../05-codigo/medicion-despues/resumen.csv) y [evidencias manuales](evidencias-manuales.csv) con su fuente |
| Cálculo | `python3 herramientas/calidad/valorar.py proyecto/05-codigo/medicion-despues proyecto/06-valoracion/evidencias-manuales.csv proyecto/04-calidad-25010/prioridad-caracteristicas.csv proyecto/06-valoracion/despues` |
| Resultados | [`despues/valoracion-metricas.csv`](despues/valoracion-metricas.csv) · [`despues/valoracion-caracteristicas.csv`](despues/valoracion-caracteristicas.csv) · y lo mismo para [`antes/`](antes/valoracion-caracteristicas.csv) |
| Valoró | Gabriel (por la observación OU1-04, no Iván, que refactorizó) · revisó Helena |
| Fecha | 12/05/2027 (semana 9) · Versión 1.0 |

## 1. Resultado por característica

| Característica | Peso | Puntaje | Nivel | ¿Veto? |
|---|:---:|:---:|---|:---:|
| Adecuación funcional | 28.8 % | **5.00** | Mínimamente aceptable | sí |
| Seguridad | 26.9 % | **3.33** | 🔴 Inaceptable | sí |
| Fiabilidad | 25.1 % | **7.50** | Satisfactorio | no |
| Mantenibilidad | 19.3 % | **9.54** | Excelente | no |
| **Calidad global (ponderada)** | 100 % | **6.05** | **Mínimamente aceptable** | |

> **¿El veto cambió algún número?** No. En las dos características vetadas el promedio ya quedó por debajo del tope de 6.9
> (5.00 y 3.33), así que el resultado es igual con veto y sin veto. El veto se activa (columna «sí») porque la condición se cumple,
> pero solo **recorta** cuando el resto de subcaracterísticas sube el promedio por encima de 6.9: por ejemplo, si Seguridad tuviera
> más subcaracterísticas medidas y todas excelentes. Es una protección para el futuro del modelo, no un ajuste de este resultado.

```mermaid
xychart-beta
    title "Puntaje por característica (0 a 10)"
    x-axis ["Adecuación funcional", "Seguridad", "Fiabilidad", "Mantenibilidad"]
    y-axis "puntaje" 0 --> 10
    bar [5.00, 3.33, 7.50, 9.54]
```

## 2. Resultado por subcaracterística y su evidencia

| Característica | Subcaracterística | Puntaje | Evidencia que lo explica |
|---|---|:---:|---|
| Adecuación funcional | Corrección funcional | 0.0 | **IN-01-D1**: dos cajas pueden vender la última unidad a la vez (sin `@Version` ni `@Lock`) |
| | Completitud funcional | 10.0 | 12 de 12 requerimientos Must con un caso de prueba que pasa (reporte de pruebas de SW1) |
| Seguridad | Confidencialidad | 0.0 | La clave privada `dev-private.pem` está versionada en el repositorio **público** de LP2 y la contraseña `123456` en `application-dev.yml` |
| | Integridad | 10.0 | 0 avisos de SpotBugs de prioridad alta |
| | Responsabilidad | 0.0 | `PATCH /ventas/{id}/anular` recibe solo el id: no queda **quién** anuló ni **por qué**; incumple OE-4 del Charter de SW1 («100 % de anulaciones con usuario y motivo») |
| Fiabilidad | Ausencia de fallos | 5.0 | 124 de 124 pruebas pasan (10), pero el escenario crítico de venta concurrente no tiene prueba (0) |
| | Tolerancia a fallos | 10.0 | `VentaRollbackIT` prueba que un error a mitad de la venta deshace todo |
| Mantenibilidad | Modificabilidad | 9.98 | 165 de 165 métodos con CC ≤ 10; 151 de 152 con ≤ 20 líneas |
| | Modularidad | 9.04 | 47 de 52 clases medidas por CK con CBO ≤ 20 |
| | Reusabilidad | 10.0 | 0 % de duplicación tras RF-01 |
| | Capacidad de prueba | 8.71 | Líneas 85.7 % (10), ramas 60.3 % (7.41) |
| | Analizabilidad | 10.0 | Ninguna clase con WMC > 20 ni LCOM > 50 tras RF-02 |

## 3. ¿Cuánto mejoró la refactorización?

| | Antes (semana 7) | Después (semana 8) |
|---|:---:|:---:|
| Mantenibilidad | 9.45 | **9.54** |
| Calidad global | 6.04 | **6.05** |

La refactorización mejoró lo que podía mejorar (cinco smells menos, de 11 a 6, y cero duplicación) y casi no movió la calidad global.
**Los problemas que importan para la segunda tienda no están en la estructura del código**, sino en una regla de negocio
(concurrencia), en el manejo de secretos y en la trazabilidad de las anulaciones. Eso no lo arregla una refactorización:
requiere cambios de comportamiento con sus propias pruebas.

## 4. Respuesta a la matriz de calidad

| Fila | Meta | Resultado | ¿Cumple? |
|:---:|---|---|:---:|
| MC-05 | 0 métodos con CC > 10 | 0 | ✅ |
| MC-06 | ≤ 2 clases con CBO > 20 | 5 | ❌ |
| MC-07 | Duplicación < 3 % | 0 % | ✅ |
| MC-08 | Cobertura ≥ 80 % líneas y ≥ 70 % ramas | 85.7 % y 60.3 % | 🟡 |
| MC-09 | 0 pruebas que fallan | 0 de 124 | ✅ |
| MC-10 | 0 defectos mayores abiertos en reglas de negocio | 1 (IN-01-D1) | ❌ |
| MC-11 | 0 secretos versionados | 2 | ❌ |
| MC-12 | 0 avisos SpotBugs de prioridad alta | 0 | ✅ |

**Cuatro de ocho metas de producto se cumplen.** Las tres que fallan (MC-06, MC-10, MC-11) y la parcial (MC-08) pasan a la auditoría
de producto de la semana 14 como candidatas a hallazgo.

## 5. Limitaciones

- Solo se valora el backend; el frontend entra en la auditoría con checklist (semana 14).
- Las métricas de seguridad son conteos de evidencias, no un análisis de vulnerabilidades: no se hicieron pruebas de penetración.
- Los umbrales marcados como «decisión del equipo auditor» en [`niveles.json`](../../herramientas/medicion/niveles.json) influyen en la
  mantenibilidad; con umbrales más estrictos el puntaje bajaría, pero no cambiaría la conclusión: el riesgo está en seguridad y corrección.
