# Reporte de la medición «antes» del código

| Campo | Valor |
|---|---|
| Objeto | `sistema-auditado/sales-backend` (copia de LP2 `semana-16`, commit `c74c651`) |
| Comando | `herramientas/medicion/medir.sh proyecto/05-codigo/medicion-antes --integracion` |
| Datos | [`medicion-antes/`](medicion-antes/): `resumen.csv`, `metodos.csv`, `clases.csv`, `smells.csv`, `pruebas.csv`, `checkstyle.csv`, `spotbugs.csv` y los reportes crudos de cada herramienta |
| Niveles | [niveles-medicion.md](niveles-medicion.md) |
| Medido por | Gabriel · reproducido por Iván en su equipo con el mismo resultado |
| Fecha | 28/04/2027 (semana 7) · Versión 1.0 |

## 1. Resultado frente a la matriz de calidad

| Fila | Métrica | Valor medido | Meta | Nivel | ¿Cumple? |
|:---:|---|---:|---|:---:|:---:|
| MC-05 | Métodos con complejidad ciclomática > 10 | **0** (máximo 7, promedio 1.3) | 0 | 🟢 | ✅ |
| MC-06 | Clases con CBO > 20 | **6** (máximo 26) | ≤ 2 | 🔴 | ❌ |
| MC-07 | Densidad de duplicación | **0.32 %** (1 bloque de 7 líneas) | < 3 % | 🟢 | ✅ |
| MC-08 | Cobertura de líneas / ramas | **85.8 % / 60.3 %** | ≥ 80 % / ≥ 70 % | 🟢 / 🟡 | 🟡 Parcial: las ramas no llegan |
| MC-09 | Pruebas que fallan | **0** de 124 (104 unitarias + 20 de integración) | 0 | 🟢 | ✅ |
| MC-12 | Advertencias SpotBugs de prioridad alta | **0** (26 de prioridad media) | 0 | 🟢 | ✅ |

## 2. Tamaño

| Métrica | Valor |
|---|---:|
| Clases Java (`src/main`) | 74 |
| Líneas de código (sin blancos ni comentarios) | 2 198 |
| Líneas de código de pruebas | 2 154 |
| Métodos medidos | 163 |

Hay casi una línea de prueba por cada línea de código: el equipo de LP2 probó con disciplina.

## 3. Otros hallazgos de las herramientas

| Herramienta | Avisos | Detalle |
|---|:---:|---|
| Checkstyle | 32 | 26 números mágicos (p. ej. `3600`, `2048`, `120`) y 6 de *fan-out* (las mismas 6 clases con CBO > 20) |
| SpotBugs | 26 | 22 de exposición de la representación interna (`EI_EXPOSE_REP` / `EI_EXPOSE_REP2`: getters y setters que devuelven o guardan objetos mutables), 3 métodos que declaran `throws Exception`, 1 constructor que lanza excepciones |
| Cobertura sin integración | — | Solo con pruebas unitarias: 64.6 % de líneas y 48.7 % de ramas. Las pruebas de integración aportan 21 puntos de cobertura |

## 4. Lectura

- **La complejidad no es el problema.** Ningún método pasa de CC 7. El código de LP2 es simple método por método.
- **El acoplamiento sí.** Seis clases dependen de más de 20 clases. En los *controllers* parte de esa cifra son anotaciones de Spring
  (CK las cuenta como dependencias); en `GlobalExceptionHandler` y en los *services* las dependencias son reales.
- **`GlobalExceptionHandler` concentra 4 de los 11 smells** (acoplamiento, cohesión, tamaño y duplicación). Coincide con el
  [reporte de métricas de proceso](../01-procesos/metricas-proceso/reporte-metricas-proceso.md): 3 de las 5 correcciones del historial fueron del manejo de errores.
- **Las métricas no ven el defecto más grave.** El defecto de concurrencia IN-01-D1 (semana 2) no aparece en ninguna herramienta:
  CC 1, sin duplicación, cubierto por las pruebas. Medir no reemplaza inspeccionar.
