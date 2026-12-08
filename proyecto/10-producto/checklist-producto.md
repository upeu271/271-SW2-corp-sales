# Checklist de auditoría del producto · ISO/IEC 25010:2023

| Campo | Valor |
|---|---|
| Plan | [Plan de auditoría](../09-auditoria/plan-auditoria.md) (SCAMPI clase C; aquí la evidencia es del **producto**, no del proceso) |
| Criterios | Metas de producto de la [matriz de calidad](../03-charter/matriz-calidad.csv) (MC-05 a MC-12) y candidatos CH-04 a CH-07 del [reporte de avance](../07-avance/reporte-avance-u2.md) |
| Evidencia nueva | [`concurrencia-in01d1.csv`](concurrencia-in01d1.csv) (`herramientas/auditoria/concurrencia.sh`) · [`frontend/resumen-frontend.csv`](frontend/resumen-frontend.csv) (`herramientas/auditoria/frontend.sh`) |
| Evidencia previa | [Medición «después»](../05-codigo/medicion-despues/resumen.csv) (semana 8) · [valoración](../06-valoracion/resultados-valoracion.md) (semana 9) |
| Datos | [`checklist-producto.csv`](checklist-producto.csv) |
| Auditores | Iván y Gabriel · revisó Helena |
| Fecha | 18/06/2027 (semana 14) · Versión 1.0 |

## 1. Resultado

> Para el frontend se reúne evidencia de **funcionamiento** (pruebas, compilación, presupuesto, dependencias, guardas), no métricas de
> código: estas siguen excluidas por el [enunciado de trabajo](../02-gestion-29110/enunciado-trabajo.md) §3.

**14 de 20 criterios se cumplen (70 %).** El frontend cumple sus 7 criterios; los incumplimientos están
en el backend y en el proceso de pruebas, y coinciden con los vetos de la valoración de la semana 9 (corrección funcional y seguridad).

| Característica | Criterios que se cumplen |
|---|:---:|
| Adecuación funcional | 1 de 2 |
| Fiabilidad | 3 de 4 |
| Seguridad | 5 de 7 |
| Mantenibilidad | 4 de 6 |
| Eficiencia de desempeño | 1 de 1 |

## 2. Detalle

| ID | Componente | Subcaracterística | Criterio | Cumple | Evidencia | Matriz o candidato |
|---|---|---|---|:---:|---|---|
| PR-01 | Backend | Adecuación funcional: corrección funcional | Las ventas simultáneas del mismo producto respetan el stock | ❌ | herramientas/auditoria/concurrencia.sh → concurrencia-in01d1.csv: 5 de 5 rondas con 8 ventas de 1 unidad sobre stock 5; 7 unidades sin descontar por ronda | MC-10, CH-04 |
| PR-02 | Proceso de pruebas | Adecuación funcional: completitud funcional | Cada requerimiento Must tiene un caso de prueba que pasa | ✅ | SW1 reporte-ejecucion.md §2: 12 de 12 | — |
| PR-03 | Backend | Fiabilidad: ausencia de fallos | Las pruebas automatizadas del backend pasan | ✅ | medicion-despues/resumen.csv: 124 pruebas, 0 fallidas | MC-09 |
| PR-04 | Proceso de pruebas | Fiabilidad: ausencia de fallos | Los escenarios críticos tienen prueba automatizada en la suite del equipo | ❌ | No hay prueba de ventas concurrentes en la suite de LP2 (IN-01-D2); la del Equipo Faro es de auditoría y no se integra | CH-04 |
| PR-05 | Backend | Fiabilidad: tolerancia a fallos | Una venta que falla a mitad no deja cambios | ✅ | VentaRollbackIT pasa | — |
| PR-06 | Backend | Seguridad: confidencialidad | No hay secretos versionados en el repositorio | ❌ | LP2 semana-16: keys/dev-private.pem (repositorio público) y contraseña 123456 en application-dev.yml | MC-11, CH-05 |
| PR-07 | Backend | Seguridad: responsabilidad | Las operaciones sensibles registran quién y por qué | ❌ | PATCH /api/v1/ventas/{id}/anular recibe solo el id; la interfaz tampoco pide motivo (venta-detalle.ts). Contradicción: el acta de aceptación de SW1 marca OE-4 ✅ («2 de 2 anulaciones» con usuario y motivo) | CH-06 |
| PR-08 | Backend | Seguridad: integridad | Sin advertencias SpotBugs de prioridad alta | ✅ | medicion-despues: 0 de prioridad alta | MC-12 |
| PR-09 | Backend | Seguridad: autenticidad | El control de acceso por rol se aplica en la API, no solo en la interfaz | ✅ | SecurityConfig: requestMatchers con hasRole (anular solo SUPERVISOR o ADMIN) | DA-04 de SW1 |
| PR-10 | Backend | Mantenibilidad: modificabilidad | Ningún método con complejidad ciclomática > 10 | ✅ | medicion-despues: 0 métodos | MC-05 |
| PR-11 | Backend | Mantenibilidad: modularidad | A lo más 2 clases con CBO > 20 | ❌ | medicion-despues: 5 clases (controladores y servicios con Spring) | MC-06 |
| PR-12 | Backend | Mantenibilidad: reusabilidad | Duplicación < 3 % | ✅ | medicion-despues: 0 % | MC-07 |
| PR-13 | Backend | Mantenibilidad: capacidad de prueba | Cobertura de líneas ≥ 80 % y de ramas ≥ 70 % | 🟡 | 85.7 % de líneas; 60.3 % de ramas | MC-08, CH-07 |
| PR-14 | Frontend | Fiabilidad: ausencia de fallos | Las pruebas unitarias del frontend pasan | ✅ | frontend/resumen-frontend.csv: 24 archivos, 126 pruebas, 0 fallidas | — |
| PR-15 | Frontend | Eficiencia de desempeño: utilización de recursos | El bundle inicial está dentro del presupuesto de angular.json | ✅ | 353.65 kB (aviso a 400 kB); 95.28 kB transferidos | — |
| PR-16 | Frontend | Seguridad: resistencia | Dependencias sin vulnerabilidades altas o críticas | ✅ | npm audit del 08/12/2026: 0 avisos (cambia con la fecha) | — |
| PR-17 | Frontend | Seguridad: autenticidad | Las rutas protegidas exigen sesión y rol | ✅ | auth-guard.ts, rol-guard.ts con pruebas (guards.spec.ts) | — |
| PR-18 | Frontend | Seguridad: confidencialidad | El token no persiste en disco | ✅ | auth-service.ts: sessionStorage con la decisión documentada (XSS sigue siendo el riesgo) | — |
| PR-19 | Frontend | Mantenibilidad: analizabilidad | Los errores HTTP se manejan en un solo lugar | ✅ | core/interceptors/error-interceptor.ts | — |
| PR-20 | Frontend | Mantenibilidad: analizabilidad | El código sigue un formato uniforme | ✅ | prettier --check sin diferencias | — |

## 3. Reproducción de IN-01-D1 (CH-04)

En la semana 2, la inspección IN-01 encontró el defecto **leyendo** el código: `ProductoServiceImpl.descontarStock` lee el stock, lo compara
y lo escribe sin bloqueo ni control de versión. En esta semana el Equipo Faro lo **demostró** con una prueba de auditoría contra Oracle:

```bash
herramientas/auditoria/concurrencia.sh proyecto/10-producto/concurrencia-in01d1.csv
```

La prueba (`sistema-auditado/sales-backend/src/test/java/pe/edu/upeu/sales/auditoria/VentaConcurrenciaAuditoria.java`) pone el stock de un
producto en 5 y lanza 8 ventas de 1 unidad al mismo tiempo, 5 rondas. Si la regla de negocio se cumpliera, 5 ventas pasarían, 3 se
rechazarían y el stock quedaría en 0.

| Ronda | Stock inicial | Ventas lanzadas | Ventas registradas | Rechazadas | Stock final | Unidades sin descontar |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 1 | 5 | 8 | 8 | 0 | 4 | **7** |
| 2 | 5 | 8 | 8 | 0 | 4 | **7** |
| 3 | 5 | 8 | 8 | 0 | 4 | **7** |
| 4 | 5 | 8 | 8 | 0 | 4 | **7** |
| 5 | 5 | 8 | 8 | 0 | 4 | **7** |

**Lectura:** en las 5 rondas se registraron 8 ventas con 5 unidades en stock, y el stock bajó solo una unidad: las 8 transacciones leyeron
el mismo valor (5) y cada una escribió 4 (*actualización perdida*). En el minimarket esto significa vender productos que no existen y un
inventario que ya no coincide con la caja. El defecto es **sistemático** bajo concurrencia, no ocasional.

> La prueba no forma parte de la suite del Equipo Puente: su nombre no termina en `Test` ni en `IT`, así que `medir.sh` mide lo mismo que
> en las semanas 7 y 8. Es evidencia del auditor; corregir el defecto (bloqueo pesimista o `@Version`) le corresponde al Equipo Puente.

## 4. Candidatos a hallazgo: estado al cierre de la semana 14

| Candidato | Resultado de la auditoría del producto | Pasa a la semana 15 |
|---|---|:---:|
| CH-04 Venta concurrente (IN-01-D1, IN-01-D2) | Reproducido en 5 de 5 rondas; sin prueba en la suite del equipo | ✅ Hallazgo |
| CH-05 Secretos versionados | Confirmado en la rama `semana-16` de LP2 (repositorio público) | ✅ Hallazgo |
| CH-06 Anulación sin usuario ni motivo | Confirmado en el backend (solo el id) y en la interfaz (sin campo de motivo); el acta de aceptación de SW1 declara OE-4 cumplido sin que el sistema pueda registrarlo | ✅ Hallazgo |
| CH-07 Cobertura de ramas 60.3 % | Confirmado; el riesgo real es el escenario que ninguna prueba cubre (CH-04) | 🟡 Observación |

