# Fichas de refactorización

| Campo | Valor |
|---|---|
| Objeto | `sistema-auditado/sales-backend` (copia del Equipo Faro; el repositorio del Equipo Puente no se toca) |
| Origen | [Inventario priorizado de code smells](inventario-code-smells.md): CS-09, CS-02/07/08 y CS-11 |
| Regla | Refactorizar = **cambiar la estructura sin cambiar el comportamiento**: las 124 pruebas (104 unitarias + 20 de integración) deben pasar antes y después; un commit por refactorización |
| Ejecutó | Iván · valoró Gabriel (observación OU1-04) |
| Fecha | 05/05/2027 (semana 8) · Versión 1.0 |

## RF-01 · Extraer el formato único del cuerpo de error

| Campo | Detalle |
|---|---|
| Smell | CS-09 Código duplicado: `GlobalExceptionHandler` 231–237 y `RespuestaErrorJson` 25–31 (75 tokens) |
| Técnica | *Extract Class*: nueva clase `exception/CuerpoError` con `crear(status, mensaje, path)`; los dos lugares la llaman |
| Commit | `bdc1753` |
| Pruebas | 104 unitarias en verde tras el commit; 124 en la medición «después» |
| Efecto | Duplicación 0.32 % → 0 %; el formato `{timestamp, status, error, message, path}` vive en un solo lugar |

## RF-02 · Separar los errores del protocolo HTTP

| Campo | Detalle |
|---|---|
| Smells | CS-02 acoplamiento (CBO 26), CS-07 baja cohesión (LCOM 136), CS-08 clase grande (WMC 26) en `GlobalExceptionHandler` |
| Técnica | *Extract Class*: los 8 handlers de protocolo (400 de parámetros y JSON, 404 de ruta, 405, 415) pasan a `exception/ErroresHttpHandler`, con `@Order(Ordered.HIGHEST_PRECEDENCE)` para que el handler de `Exception` no les gane |
| Commits | `b407185` y `b14c5d2` |
| Pruebas | 104 unitarias + 20 de integración en verde (`ErroresHttpIT` comprueba 400, 404, 405 y 415 de punta a punta) |
| Lección | La primera medición «después» ([intento 1](medicion-despues-intento-1/smells.csv)) mostró un **smell nuevo**: el método privado `construir()` quedó repetido en los dos handlers (53 tokens). Se corrigió moviéndolo a `CuerpoError.respuesta()` (`b14c5d2`). **Sin medir después, no lo habríamos visto.** |

## RF-03 · Extraer la creación de una línea de venta

| Campo | Detalle |
|---|---|
| Smell | CS-11 Método largo: `VentaServiceImpl.crear` con 24 líneas |
| Técnica | *Extract Method*: `crearDetalle(linea)` valida el producto, descuenta el stock y fija el precio vigente; `crear` arma la cabecera y suma |
| Commit | `b242875` |
| Pruebas | 104 unitarias + 20 de integración en verde (`FlujoVentaIT`, `VentaRollbackIT`) |
| Efecto | `crear` 24 → 16 líneas; `crearDetalle` 11 líneas |
| Lo que **no** cambia | El defecto de concurrencia IN-01-D1 sigue ahí: corregirlo cambia el comportamiento y no es una refactorización |

## Cómo verificarlo tú

```bash
git log --oneline semana-07..semana-08 -- sistema-auditado/     # los commits de cada refactorización
git diff semana-07 semana-08 -- sistema-auditado/sales-backend/src/main
herramientas/medicion/medir.sh /tmp/mi-medicion --integracion   # debe dar las cifras de medicion-despues/
```
