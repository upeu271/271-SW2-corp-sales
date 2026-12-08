# Plantilla · Modelo de calidad del producto (ISO/IEC 25010:2023)

**Para qué sirve y cuándo se llena (semana 6).** El modelo de calidad dice **qué calidad** se va a evaluar en el producto y **cómo** se va a medir:
parte de las 9 características de la ISO/IEC 25010:2023, se queda con las que priorizó el patrocinador (comparación por pares y corte del 70 %),
baja a subcaracterísticas, a preguntas concretas sobre tu sistema y a métricas o evidencias, y termina en las filas de la matriz de calidad que las
medirán. En la **ruta de auditoría** es el criterio para evaluar el producto del equipo auditado; en la **ruta de desarrollo** es el compromiso de
calidad que tu propio producto debe demostrar. Se llena en la semana 6 y se mide en las semanas 7 a 9 (y se vuelve a medir en la 14).

## Instrucciones

1. Llena primero la [comparación por pares](comparacion-pares.md) y ejecuta `priorizar.py`: la sección 1 del modelo copia su resultado.
2. Describe el **contexto de uso** en una línea: quién usa el sistema, cuántos, dónde y qué cambio se avecina. Sin contexto, la priorización no se puede defender.
3. Usa los nombres de características y subcaracterísticas del [glosario del curso](../curso/fuentes.md) (traducción del curso; da el nombre en inglés
   la primera vez que cites la norma). Son 9 características y 40 subcaracterísticas.
4. Para cada característica que pasó el corte, elige **al menos dos subcaracterísticas** y, para cada una, escribe una **pregunta** sobre tu sistema
   (no sobre software en general) y la **métrica o evidencia** que la responde.
5. Enlaza cada métrica con su **fila de la matriz de calidad** (MC-nn) cuando tenga meta. Si no la tiene, escribe «— (evidencia manual)» o
   «— (sin meta)» y explica por qué en una nota, o agrega la fila a la matriz (nueva versión con aprobación del patrocinador).
6. Recuerda que la **calidad en uso** ya no es parte de la 25010:2023 (pasó a la ISO/IEC 25019:2023): este modelo evalúa el **producto**.
7. Escribe las **limitaciones**: qué características o partes del sistema no mide el modelo y por qué.

## Plantilla

```markdown
# Modelo de calidad de <sistema> · ISO/IEC 25010:2023

| Campo | Valor |
|---|---|
| Modelo de referencia | ISO/IEC 25010:2023, modelo de calidad del producto: 9 características y 40 subcaracterísticas |
| Contexto de uso | <usuarios, cantidad, lugar, cambio previsto> |
| Priorización | [Comparación por pares](comparacion-pares.csv) → [prioridad](prioridad-caracteristicas.csv), calculada con `priorizar.py` |
| Validado con | <patrocinador>, <dd/mm/aaaa> |
| Elaborado por | <nombre> · revisado por <nombre> |
| Fecha | <dd/mm/aaaa> (semana 6) · Versión 1.0 |

> La calidad en uso no está en la 25010:2023: pasó a la ISO/IEC 25019:2023. Este modelo evalúa el producto.

## 1. Priorización por comparación por pares

<tabla de la plantilla de comparación por pares, con la regla de corte del 70 %>

## 2. Modelo: características, subcaracterísticas y cómo se miden

| Característica (peso) | Subcaracterística | Pregunta para <sistema> | Métrica o evidencia | Fila de la matriz con meta |
|---|---|---|---|:---:|
| <característica> (<n.n %>) | <subcaracterística> | <¿...?> | <métrica con unidad o evidencia> | MC-<nn> |
| | <subcaracterística> | <¿...?> | <...> | MC-<nn> |

## 3. Lo que este modelo no mide (limitaciones)

- <característica fuera del corte o parte del sistema sin medición>: <por qué y cuándo convendría evaluarla>.
- <advertencia sobre cómo interpretar las métricas>.
```

**Lista de verificación**

- [ ] Las características y subcaracterísticas usan los nombres del glosario del curso (no «usabilidad» ni «portabilidad»: en 2023 son capacidad de interacción y flexibilidad).
- [ ] Toda característica que pasó el corte tiene al menos dos subcaracterísticas con pregunta y métrica.
- [ ] Cada pregunta habla de **tu** sistema (sus datos, sus usuarios, sus reglas), no de software en general.
- [ ] Cada métrica tiene su fila MC-nn con meta, o dice «— (evidencia manual)» / «— (sin meta)» con una nota que explique por qué.
- [ ] El modelo no mezcla calidad en uso (25019) con calidad del producto (25010).

## Ejemplo lleno: caso guía

Resumen del [modelo de calidad del Sistema de Ventas](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-06/proyecto/04-calidad-25010/modelo-calidad.md)
(rama `semana-06`, versión 1.0 del 21/04/2027, elaborado por Iván y revisado por Helena, validado con Rosa). Contexto: tienda con 3 cajas,
4 vendedores y una gerente, con una segunda tienda prevista. Pasan el corte del 70 % cuatro características (72.2 %):

| Característica (peso) | Subcaracterística | Pregunta para el Sistema de Ventas | Métrica o evidencia | Fila de la matriz con meta |
|---|---|---|---|:---:|
| Adecuación funcional (20.8 %) | Corrección funcional | ¿Calcula bien totales y stock, también con ventas simultáneas? | Defectos mayores abiertos en reglas de negocio | MC-10 |
| | Completitud funcional | ¿Cubre los 13 RF de la línea base? | % de RF con prueba que pasa (reporte de SW1) | — (evidencia manual) |
| Seguridad (19.4 %) | Confidencialidad | ¿Hay secretos en el repositorio o datos sensibles expuestos? | Secretos versionados | MC-11 |
| | Integridad | ¿El código permite modificar datos de forma indebida? | Advertencias SpotBugs de prioridad alta | MC-12 |
| | Responsabilidad (rendición de cuentas) | ¿Queda registrado quién anuló cada venta? | Evidencia en el código y en los logs | — (evidencia manual) |
| Fiabilidad (18.1 %) | Ausencia de fallos | ¿Las pruebas automatizadas pasan? | Pruebas que fallan | MC-09 |
| | Tolerancia a fallos | ¿Un error deja la venta a medias? | Pruebas de rollback (`VentaRollbackIT`) y respuestas de error uniformes | — (evidencia manual) |
| Mantenibilidad (13.9 %) | Modificabilidad | ¿Es fácil cambiar un método? | Complejidad ciclomática y cognitiva, líneas por método | MC-05 |
| | Modularidad | ¿Un cambio en una clase obliga a cambiar muchas? | Acoplamiento (CBO), cohesión (LCOM) | MC-06 |
| | Reusabilidad | ¿Hay lógica repetida? | Densidad de duplicación (CPD) | MC-07 |
| | Capacidad de prueba | ¿Cuánto del código ejecutan las pruebas? | Cobertura de líneas y de ramas (JaCoCo) | MC-08 |
| | Analizabilidad | ¿Se entiende rápido qué hace una clase? | Advertencias de tamaño y números mágicos (Checkstyle); clases grandes | — (sin meta) |

Cuatro subcaracterísticas no tienen fila propia en la matriz: se valoran con evidencia manual (semana 9) o quedan sin meta; las ocho filas
MC-05 a MC-12 son las metas de producto que el Charter comprometió con Rosa.

Limitaciones declaradas: solo el backend tiene métricas de código (el frontend se revisa con checklist en la semana 14); sin pruebas de carga, la
eficiencia de desempeño queda fuera aunque la segunda tienda la vuelva más importante; y las métricas de mantenibilidad son **indicadores**, no defectos.

> La organización, la patrocinadora y los integrantes son ficticios; el sistema auditado es real.
