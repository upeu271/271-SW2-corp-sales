# Plantilla · Criterios de valoración de métricas

**Para qué sirve y cuándo se llena (semana 8).** Las métricas de la medición tienen unidades distintas (clases, %, tokens, defectos) y no se
pueden sumar. Los criterios de valoración convierten cada una en una **puntuación de 0 a 10** con una regla escrita **antes** de valorar, la
interpretan en una escala común y dicen cómo se agregan por subcaracterística y característica de la ISO/IEC 25010:2023. Se llenan en la
semana 8 y se aplican en la semana 9 a toda la matriz de calidad. Sirven igual en la **ruta de auditoría** (valoras el sistema auditado) y en la
**ruta de desarrollo** (valoras tu propio sistema contra las metas que prometiste).

## Instrucciones

1. Copia la plantilla a `proyecto/05-codigo/criterios-valoracion.md`.
2. Para cada métrica de producto de tu matriz de calidad, elige **una** de las cuatro funciones: proporción, menos es mejor, más es mejor o cero o nada.
3. Toma los umbrales **B** (bueno) y **A** (aceptable) de tus niveles de medición de la semana 7; no inventes umbrales nuevos aquí.
4. Calcula un **ejemplo** por función con tu medición «antes», con el cálculo a la vista.
5. Copia los pesos de tu priorización de la semana 6 y **normalízalos** a las características que de verdad vas a evaluar.
6. Escribe la **regla de veto** y en qué subcaracterísticas se aplica. Decláralo como decisión del equipo si no sale de una fuente.

## Plantilla

```markdown
# Criterios de valoración de las métricas de código

| Campo | Valor |
|---|---|
| Para qué | Convertir cada métrica medida en una puntuación de 0 a 10 comparable |
| Base | <niveles de medición (semana 7)> y <modelo de calidad (semana 6)> |
| Elaborado por | <nombre (rol)> · aplica <nombre distinto del que mide o refactoriza> |
| Fecha | <dd/mm/aaaa> (semana 8) · Versión <1.0> |

## 1. Función de valoración

B = umbral bueno, A = umbral aceptable, v = valor medido.

| Tipo de métrica | Fórmula (0–10) | Métricas de mi matriz | Ejemplo con mi medición «antes» |
|---|---|---|---|
| Proporción de elementos que cumplen | 10 × cumplen / medidos | <p. ej. clases con CBO ≤ A> | <n de N → puntuación> |
| Menos es mejor | 10 si v ≤ B; 10 − 4 × (v − B)/(A − B) si B < v ≤ A; 6 × A / v si v > A | <p. ej. densidad de duplicación> | <v, B, A → puntuación> |
| Más es mejor | 10 si v ≥ B; 6 + 4 × (v − A)/(B − A) si A ≤ v < B; 6 × v / A si v < A | <p. ej. cobertura> | <v, B, A → puntuación> |
| Cero o nada | 10 si es 0; 0 si es 1 o más | <p. ej. pruebas que fallan, defectos mayores> | <conteo → puntuación> |

## 2. Escala de interpretación

| Puntuación | Nivel | Lectura |
|:---:|---|---|
| 9.0 – 10 | Excelente | <qué significa para tu patrocinador> |
| 7.0 – 8.9 | Satisfactorio | <…> |
| 5.0 – 6.9 | Mínimamente aceptable | <…> |
| 0 – 4.9 | Inaceptable | <…> |

## 3. Agregación

- **Subcaracterística:** <promedio de sus métricas u otra regla>.
- **Característica:** <promedio de sus subcaracterísticas>.
- **Calidad global:** suma ponderada de las <n> características evaluadas: <pesos originales> = <suma> → <pesos normalizados en %>.
- **Regla de veto:** si una métrica de «cero o nada» falla en <subcaracterísticas críticas>, la característica no puede quedar por encima de <nivel>.

> <Por qué existe la regla de veto en tu proyecto, en una o dos líneas.>
```

## Ejemplo lleno: caso guía

Resumen fiel de los [criterios de valoración del Equipo Faro](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-08/proyecto/05-codigo/criterios-valoracion.md)
(rama `semana-08`, versión 1.0 del 05/05/2027), diseñados por Iván y aplicados por Gabriel por la observación OU1-04 de independencia.

| Función | Ejemplo del caso |
|---|---|
| Proporción | 44 de las 50 clases con CBO en `medicion-antes/clases.csv` tienen CBO ≤ 20 → **8.8** |
| Menos es mejor | Duplicación 0.32 % con B = 3 → **10** |
| Más es mejor | Ramas 60.3 % con B = 70 y A = 55 → **7.4** |
| Cero o nada | 1 defecto mayor abierto (IN-01-D1) → **0** |

La escala tiene cuatro niveles (Excelente 9.0–10, Satisfactorio 7.0–8.9, Mínimamente aceptable 5.0–6.9 e Inaceptable 0–4.9). La calidad global
pondera las 4 características evaluadas con la priorización por pares de la semana 6, normalizada: 20.8 + 19.4 + 18.1 + 13.9 = 72.2 →
28.8 % Adecuación funcional, 26.9 % Seguridad, 25.1 % Fiabilidad y 19.3 % Mantenibilidad. La **regla de veto** se aplica a corrección
funcional y confidencialidad: «9 métricas excelentes no compensan vender dos veces la última unidad».
