# Comparación «antes» y «después» de la refactorización

| Campo | Valor |
|---|---|
| Antes | [`medicion-antes/`](medicion-antes/resumen.csv): LP2 `semana-16` sin cambios (semana 7) |
| Después | [`medicion-despues/`](medicion-despues/resumen.csv): tras RF-01, RF-02 y RF-03 (semana 8) |
| Mismo comando | `herramientas/medicion/medir.sh <salida> --integracion` |
| Fecha | 05/05/2027 (semana 8) |

## 1. Sistema

| Métrica | Antes | Después | Cambio |
|---|---:|---:|:---:|
| Code smells | 11 | **6** | ✅ −5 |
| Clases con CBO > 20 | 6 | **5** | ✅ −1 |
| WMC máximo | 26 | **18** | ✅ |
| CBO máximo | 26 | 27 | 🔺 +1 (`VentaServiceImpl`) |
| Bloques duplicados / densidad | 1 / 0.32 % | **0 / 0 %** | ✅ |
| Métodos con más de 20 líneas | 2 | **1** | ✅ |
| Complejidad ciclomática máxima / promedio | 7 / 1.3 | 7 / 1.3 | = |
| Avisos de Checkstyle | 32 | 31 | ✅ −1 (fan-out de `GlobalExceptionHandler`) |
| Avisos de SpotBugs (alta prioridad) | 26 (0) | 26 (0) | = |
| Pruebas que pasan | 124 de 124 | **124 de 124** | = comportamiento intacto |
| Cobertura de líneas / ramas | 85.8 % / 60.3 % | 85.7 % / 60.3 % | = |
| Clases / LOC | 74 / 2 198 | 76 / 2 220 | +2 clases, +22 líneas |

## 2. Clases tocadas

| Clase | LOC | Métodos | WMC | CBO | LCOM |
|---|---:|---:|---:|---:|---:|
| `GlobalExceptionHandler` antes | 168 | 17 | 26 | 26 | 136 |
| `GlobalExceptionHandler` después | 76 | 8 | 12 | 16 | 28 |
| `ErroresHttpHandler` (nueva) | 93 | 8 | 13 | 16 | 28 |
| `CuerpoError` (nueva) | 24 | 3 | 3 | 4 | 3 |
| `VentaServiceImpl` antes | 129 | 9 | 17 | 26 | 6 |
| `VentaServiceImpl` después | 132 | 10 | 18 | 27 | 13 |

## 3. Lectura

- `GlobalExceptionHandler` salió del inventario en sus **cuatro** smells: hoy son dos clases de menos de 100 líneas, cada una con CBO 16.
- RF-03 bajó el método largo, pero **subió** el CBO y la LCOM de `VentaServiceImpl` (+1 dependencia: el getter de `DetalleVenta`;
  un método más que no comparte atributos). Refactorizar es elegir: el método se lee mejor y la clase sigue por encima de 20.
- El tamaño total **creció** (+22 líneas, +2 clases). Menos líneas no es la meta; responsabilidades claras sí.
- La cobertura de ramas (60.3 %) no cambió: la refactorización no agrega pruebas, y MC-08 sigue sin cumplirse.
