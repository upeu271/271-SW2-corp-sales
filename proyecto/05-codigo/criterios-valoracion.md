# Criterios de valoración de las métricas de código

| Campo | Valor |
|---|---|
| Para qué | Convertir cada métrica medida en una **puntuación de 0 a 10** comparable, para agregarlas por subcaracterística y característica (semana 9) |
| Base | [Niveles de medición](niveles-medicion.md) (semana 7) y [modelo de calidad](../04-calidad-25010/modelo-calidad.md) (semana 6) |
| Elaborado por | Iván (diseño) · Gabriel (aplicación, por la observación OU1-04 de independencia) |
| Fecha | 05/05/2027 (semana 8) · Versión 1.0 |

## 1. Función de valoración

Cada métrica se mide en el **sistema completo** como una proporción de elementos que cumplen, o como un valor que se compara con los umbrales:

| Tipo de métrica | Fórmula de la puntuación (0–10) | Ejemplo |
|---|---|---|
| Proporción de elementos que cumplen (métodos, clases) | `10 × elementos dentro del nivel aceptable / elementos medidos` | 44 de las 50 clases con CBO en `medicion-antes/clases.csv` tienen CBO ≤ 20 → 8.8 |
| Valor «menos es mejor» con umbrales bueno (B) y aceptable (A) | 10 si `v ≤ B`; 10 − 4 × (v − B)/(A − B) si `B < v ≤ A` (queda entre 10 y 6); 6 × A / v si `v > A` | Duplicación 0.32 % con B = 3 → 10 |
| Valor «más es mejor» (cobertura) | 10 si `v ≥ B`; 6 + 4 × (v − A)/(B − A) si `A ≤ v < B`; 6 × v / A si `v < A` | Ramas 60.3 % con B = 70, A = 55 → 7.4 |
| Conteo que debe ser 0 (pruebas que fallan, secretos, defectos mayores) | 10 si es 0; 0 si es 1 o más | 1 defecto mayor abierto (IN-01-D1) → 0 |

## 2. Escala de interpretación

| Puntuación | Nivel | Lectura |
|:---:|---|---|
| 9.0 – 10 | Excelente | Cumple la meta con margen |
| 7.0 – 8.9 | Satisfactorio | Cumple o casi; vigilar |
| 5.0 – 6.9 | Mínimamente aceptable | Requiere un plan de mejora |
| 0 – 4.9 | Inaceptable | Debe corregirse antes de crecer a la segunda tienda |

## 3. Agregación

- **Subcaracterística:** promedio de las puntuaciones de sus métricas.
- **Característica:** promedio de sus subcaracterísticas.
- **Calidad global:** suma ponderada de las 4 características con los pesos de la [priorización por pares](../04-calidad-25010/prioridad-caracteristicas.csv), normalizados a las 4 evaluadas
  (20.8 + 19.4 + 18.1 + 13.9 = 72.2 → 28.8 %, 26.9 %, 25.1 % y 19.3 %).
- **Regla de veto:** si una métrica de conteo que debe ser 0 sale mal en corrección funcional o confidencialidad, la característica no puede quedar por encima de «Mínimamente aceptable» aunque el promedio sea mayor.

> La regla de veto existe porque un promedio puede esconder un defecto grave: 9 métricas excelentes no compensan vender dos veces la última unidad.
