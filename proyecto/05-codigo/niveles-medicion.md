# Niveles de medición de las métricas de código

| Campo | Valor |
|---|---|
| Para qué | Decidir **antes** de medir qué valor es bueno, aceptable o malo, para que el resultado no influya en el criterio |
| Fuente de verdad | [`herramientas/medicion/niveles.json`](../../herramientas/medicion/niveles.json) (lo lee `resumir.py`) |
| Elaborado por | Gabriel · revisado por Iván |
| Fecha | 26/04/2027 (semana 7) · Versión 1.0 |

## 1. Escala de niveles

| Nivel | Significado | Acción |
|:---:|---|---|
| 🟢 Bueno | Igual o mejor que el umbral «bueno» | Ninguna |
| 🟡 Aceptable | Entre «bueno» y «aceptable» | Vigilar en la siguiente medición |
| 🔴 Inaceptable | Peor que el umbral «aceptable» | Entra al [inventario de code smells](inventario-code-smells.md) |

## 2. Umbrales por métrica

| Métrica | Herramienta | Unidad de medida | 🟢 Bueno | 🟡 Aceptable hasta | Origen del umbral |
|---|---|---|:---:|:---:|---|
| Complejidad ciclomática (CC) | PMD | método | ≤ 5 | ≤ 10 | McCabe (1976); Watson y McCabe (1996), NIST SP 500-235 |
| Complejidad cognitiva | PMD | método | ≤ 7 | ≤ 15 | Campbell (2018), SonarSource |
| Líneas por método (líneas de código, columna `loc`) | CK | método | ≤ 10 | ≤ 20 | Decisión del equipo auditor |
| Acoplamiento entre objetos (CBO) | CK | clase | ≤ 14 | ≤ 20 | Checkstyle `ClassFanOutComplexity` (máximo por defecto 20) |
| Métodos ponderados por clase (WMC) | CK | clase | ≤ 10 | ≤ 20 | Decisión del equipo auditor |
| Falta de cohesión (LCOM) | CK | clase | ≤ 20 | ≤ 50 | Decisión del equipo auditor |
| Bloque duplicado | CPD | bloque | < 50 tokens | — | Mínimo de CPD para reportar un bloque |
| Densidad de duplicación | CPD | sistema | ≤ 3 % | ≤ 5 % | SonarQube, perfil Sonar way |
| Cobertura de líneas | JaCoCo | sistema | ≥ 80 % | ≥ 70 % | Sonar way y el `pom.xml` del sistema (0.80) |
| Cobertura de ramas | JaCoCo | sistema | ≥ 70 % | ≥ 55 % | `pom.xml` del sistema (0.55) |

> **Los umbrales que dicen «decisión del equipo auditor» no salen de una norma.** La ISO/IEC 25010 define *qué* característica medir, no *cuánto*
> es suficiente. Declararlo es parte de la honestidad del informe: otro auditor podría elegir otros valores y debe poder ver los nuestros.

## 3. Relación con la matriz de calidad

| Fila | Meta de la matriz | Métrica y nivel que la verifica |
|:---:|---|---|
| MC-05 | 0 métodos con CC > 10 | CC por método, nivel 🔴 |
| MC-06 | ≤ 2 clases con CBO > 20 | CBO por clase, nivel 🔴 |
| MC-07 | Duplicación < 3 % | Densidad de duplicación, nivel 🟢 |
| MC-08 | Cobertura ≥ 80 % líneas y ≥ 70 % ramas | Cobertura, nivel 🟢 |
