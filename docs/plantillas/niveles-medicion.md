# Plantilla · Niveles de medición de las métricas de código

**Para qué sirve y cuándo se llena (semana 7).** Fija, **antes de medir**, qué valor de cada métrica de código es bueno, aceptable o inaceptable,
y de dónde sale cada umbral. Así el resultado no influye en el criterio y otro auditor puede ver (y discutir) tus valores. Por encima del nivel
aceptable, un elemento entra al inventario de *code smells*. En la **ruta de auditoría** declara los niveles con los que evaluarás el código
del equipo auditado; en la **ruta de desarrollo**, los niveles que tu equipo se compromete a respetar en su propio código (y que tu CI puede
comprobar). Se llena en la semana 7 y se reutiliza sin cambios en la medición «después» de la semana 14.

## Instrucciones

1. Copia la plantilla a `proyecto/05-codigo/niveles-medicion.md` y llena el encabezado. Hazlo **antes** de ejecutar la primera medición.
2. Deja una fila por métrica. Mínimo: complejidad ciclomática, líneas por método, acoplamiento (CBO o equivalente), duplicación y cobertura.
3. Escribe la **unidad de medida** (método, clase, sistema): un umbral de 10 por método no es lo mismo que 10 por clase.
4. En «Origen del umbral» cita la fuente (autor y año, regla de la herramienta, configuración del propio proyecto). Si no hay fuente,
   escribe «Decisión del equipo» y por qué: es válido si lo declaras.
5. Si las métricas salen de un script, guarda los mismos umbrales en un archivo que el script lea (como `niveles.json` del caso guía),
   para que el documento y la herramienta no se contradigan.
6. Relaciona cada nivel con la fila de tu matriz de calidad (semana 4) que verifica.
7. No cambies un umbral después de medir. Si debes hacerlo, sube la versión y escribe la razón.

## Plantilla

```markdown
# Niveles de medición de las métricas de código

| Campo | Valor |
|---|---|
| Para qué | Decidir antes de medir qué valor es bueno, aceptable o malo |
| Fuente de verdad | <archivo que lee la herramienta, p. ej. herramientas/medicion/niveles.json, o «este documento»> |
| Código medido | <repositorio, carpeta y commit o rama> |
| Elaborado por | <nombre (rol)> · revisado por <nombre (rol)> |
| Fecha | <dd/mm/aaaa> (semana 7) · Versión <1.0> |

## 1. Escala de niveles

| Nivel | Significado | Acción |
|:---:|---|---|
| 🟢 Bueno | Igual o mejor que el umbral «bueno» | Ninguna |
| 🟡 Aceptable | Entre «bueno» y «aceptable» | Vigilar en la siguiente medición |
| 🔴 Inaceptable | Peor que el umbral «aceptable» | Entra al inventario de code smells |

## 2. Umbrales por métrica

| Métrica | Herramienta | Unidad de medida | 🟢 Bueno | 🟡 Aceptable hasta | Origen del umbral |
|---|---|---|:---:|:---:|---|
| Complejidad ciclomática | <PMD, ESLint complexity, radon…> | método | <≤ n> | <≤ n> | <fuente o «Decisión del equipo»> |
| Complejidad cognitiva | <herramienta> | método | <≤ n> | <≤ n> | <fuente> |
| Líneas por método | <herramienta> | método | <≤ n> | <≤ n> | <fuente> |
| Acoplamiento (CBO o equivalente) | <herramienta> | clase o módulo | <≤ n> | <≤ n> | <fuente> |
| Tamaño de clase (WMC o equivalente) | <herramienta> | clase | <≤ n> | <≤ n> | <fuente> |
| Falta de cohesión (LCOM) | <herramienta> | clase | <≤ n> | <≤ n> | <fuente> |
| Densidad de duplicación | <CPD, jscpd…> | sistema | <≤ n %> | <≤ n %> | <fuente> |
| Cobertura de líneas | <JaCoCo, c8, coverage.py…> | sistema | <≥ n %> | <≥ n %> | <fuente> |
| Cobertura de ramas | <herramienta> | sistema | <≥ n %> | <≥ n %> | <fuente> |

> <Nota: qué umbrales son decisión del equipo y por qué los declaran.>

## 3. Relación con la matriz de calidad

| Fila | Meta de la matriz | Métrica y nivel que la verifica |
|:---:|---|---|
| <MC-nn> | <meta> | <métrica, nivel> |
```

## Ejemplo lleno: caso guía

Resumen fiel de los [niveles de medición del Equipo Faro](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-07/proyecto/05-codigo/niveles-medicion.md)
(rama `semana-07`, 26/04/2027, versión 1.0), elaborados por Gabriel y revisados por Iván. La fuente de verdad es
[`herramientas/medicion/niveles.json`](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-07/herramientas/medicion/niveles.json), que lee `resumir.py`.

| Métrica | Herramienta | Unidad | 🟢 Bueno | 🟡 Aceptable hasta | Origen |
|---|---|---|:---:|:---:|---|
| Complejidad ciclomática | PMD | método | ≤ 5 | ≤ 10 | McCabe (1976); Watson y McCabe (1996), NIST SP 500-235 |
| Complejidad cognitiva | PMD | método | ≤ 7 | ≤ 15 | Campbell (2018), SonarSource |
| Líneas por método (columna `loc`) | CK | método | ≤ 10 | ≤ 20 | Decisión del equipo auditor |
| CBO | CK | clase | ≤ 14 | ≤ 20 | Checkstyle `ClassFanOutComplexity` (máximo por defecto 20) |
| WMC | CK | clase | ≤ 10 | ≤ 20 | Decisión del equipo auditor |
| LCOM | CK | clase | ≤ 20 | ≤ 50 | Decisión del equipo auditor |
| Bloque duplicado | CPD | bloque | < 50 tokens | — | Mínimo de CPD para reportar |
| Densidad de duplicación | CPD | sistema | ≤ 3 % | ≤ 5 % | SonarQube, perfil Sonar way |
| Cobertura de líneas | JaCoCo | sistema | ≥ 80 % | ≥ 70 % | Sonar way y el `pom.xml` del sistema (0.80) |
| Cobertura de ramas | JaCoCo | sistema | ≥ 70 % | ≥ 55 % | `pom.xml` del sistema (0.55) |

Tres umbrales (líneas por método, WMC y LCOM) son **decisión del equipo auditor** y el documento lo declara: la ISO/IEC 25010 dice *qué*
característica medir, no *cuánto* es suficiente. Los niveles verifican las filas MC-05 (0 métodos con CC > 10), MC-06 (≤ 2 clases con CBO > 20),
MC-07 (duplicación < 3 %) y MC-08 (cobertura ≥ 80 % de líneas y ≥ 70 % de ramas) de la matriz de calidad.
