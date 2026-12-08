# Modelo de calidad del Sistema de Ventas · ISO/IEC 25010:2023

| Campo | Valor |
|---|---|
| Modelo de referencia | ISO/IEC 25010:2023, modelo de calidad del producto: 9 características y 40 subcaracterísticas ([fuentes verificadas](https://github.com/upeu271/271-SW2-corp-sales/blob/main/docs/curso/fuentes.md)) |
| Contexto de uso | Tienda con 3 cajas, 4 vendedores, una gerente; ampliación prevista a una segunda tienda |
| Priorización | [Comparación por pares](comparacion-pares.csv) → [prioridad](prioridad-caracteristicas.csv), calculada con `python3 herramientas/calidad/priorizar.py` |
| Validado con | Rosa (patrocinadora), 21/04/2027 |
| Elaborado por | Iván · revisado por Helena |
| Fecha | 21/04/2027 (semana 6) · Versión 1.0 |

> La calidad en uso ya no está en la 25010:2023: pasó a la ISO/IEC 25019:2023 (PENDIENTE: verificar los nombres de sus características en la norma). Este modelo evalúa el **producto**.

## 1. Priorización por comparación por pares

Se compararon las 9 características de dos en dos (36 comparaciones), preguntando cada vez: *para Rosa y su segunda tienda, ¿cuál de las dos importa más?*
Cada comparación reparte un punto (o medio a cada una si empatan). Las razones de cada decisión están en [`comparacion-pares.csv`](comparacion-pares.csv).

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

**Regla de corte:** se evalúan las características que, en orden, suman al menos el **70 %** del peso. Quedan 4 características (72.2 %).
Eficiencia, capacidad de interacción y flexibilidad empatan en 8.3 %: se dejan fuera y se declaran como limitación del informe
(la capacidad de interacción ya se probó con usuarios en SW1, RNF-04).

```mermaid
pie title Peso de cada característica para el Sistema de Ventas
    "Adecuación funcional" : 20.8
    "Seguridad" : 19.4
    "Fiabilidad" : 18.1
    "Mantenibilidad" : 13.9
    "Eficiencia de desempeño" : 8.3
    "Capacidad de interacción" : 8.3
    "Flexibilidad" : 8.3
    "Compatibilidad" : 1.4
    "Protección" : 1.4
```

## 2. Modelo: características, subcaracterísticas y cómo se miden

| Característica (peso) | Subcaracterística | Pregunta para el Sistema de Ventas | Métrica o evidencia | Fila de la matriz con meta |
|---|---|---|---|:---:|
| Adecuación funcional (20.8 %) | Corrección funcional | ¿Calcula bien totales y stock, también con ventas simultáneas? | Defectos mayores abiertos en reglas de negocio | MC-10 |
| | Completitud funcional | ¿Cubre los 13 RF de la línea base? | % de RF con prueba que pasa (reporte de SW1) | — (evidencia manual) |
| Seguridad (19.4 %) | Confidencialidad | ¿Hay secretos en el repositorio o datos sensibles expuestos? | Secretos versionados | MC-11 |
| | Integridad | ¿El código permite modificar datos de forma indebida? | Advertencias SpotBugs de prioridad alta; exposición de representación interna | MC-12 |
| | Responsabilidad (rendición de cuentas) | ¿Queda registrado quién anuló cada venta? | Evidencia en el código y en los logs | — (evidencia manual) |
| Fiabilidad (18.1 %) | Ausencia de fallos | ¿Las pruebas automatizadas pasan? | Pruebas que fallan | MC-09 |
| | Tolerancia a fallos | ¿Un error deja la venta a medias? | Pruebas de rollback (`VentaRollbackIT`) y respuestas de error uniformes | — (evidencia manual) |
| Mantenibilidad (13.9 %) | Modificabilidad | ¿Es fácil cambiar un método? | Complejidad ciclomática y cognitiva, líneas por método | MC-05 |
| | Modularidad | ¿Un cambio en una clase obliga a cambiar muchas? | Acoplamiento (CBO), cohesión (LCOM) | MC-06 |
| | Reusabilidad | ¿Hay lógica repetida? | Densidad de duplicación (CPD) | MC-07 |
| | Capacidad de prueba | ¿Cuánto del código ejecutan las pruebas? | Cobertura de líneas y de ramas (JaCoCo) | MC-08 |
| | Analizabilidad | ¿Se entiende rápido qué hace una clase? | Advertencias de tamaño y números mágicos (Checkstyle); clases grandes | — (sin meta) |

> Cuatro subcaracterísticas no tienen fila propia en la matriz: se valoran con evidencia manual (semana 9) o sin meta. Las ocho filas
> MC-05 a MC-12 son las metas de producto que el Charter comprometió con Rosa.

```mermaid
flowchart TB
    Q["Calidad del Sistema de Ventas"]
    Q --> AF["Adecuación funcional 20.8 %"]
    Q --> SE["Seguridad 19.4 %"]
    Q --> FI["Fiabilidad 18.1 %"]
    Q --> MA["Mantenibilidad 13.9 %"]
    AF --> AF1["Corrección funcional"] & AF2["Completitud funcional"]
    SE --> SE1["Confidencialidad"] & SE2["Integridad"] & SE3["Responsabilidad"]
    FI --> FI1["Ausencia de fallos"] & FI2["Tolerancia a fallos"]
    MA --> MA1["Modificabilidad"] & MA2["Modularidad"] & MA3["Reusabilidad"] & MA4["Capacidad de prueba"] & MA5["Analizabilidad"]
```

## 3. Lo que este modelo no mide (limitaciones)

- Solo el **backend** tiene métricas de código; el frontend Angular se revisa con checklist en la semana 14.
- No hay pruebas de carga: la eficiencia de desempeño queda fuera aunque la segunda tienda la vuelva más importante (se recomienda evaluarla después).
- Las métricas de mantenibilidad son **indicadores**: un CBO alto no es un defecto por sí mismo, es una señal que hay que interpretar.
