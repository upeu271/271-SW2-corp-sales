# Plantilla · Registro de deuda técnica

**Para qué sirve y cuándo se llena (semana 8).** No todo *smell* se corrige: algunos cuestan más de lo que cobran. El registro de deuda técnica
convierte cada decisión de «ahora no» en algo **visible**: qué es, dónde está, qué característica de la ISO/IEC 25010:2023 afecta, cuánto cuesta
pagarla (**principal**, en horas), cuánto cobra mientras no se paga (**interés**), su prioridad, su estado y la decisión tomada. Se abre en la
semana 8 con lo que quedó fuera de las refactorizaciones, se actualiza cada vez que se mide y alimenta el checklist de mantenibilidad de la
semana 14. Sirve en las **dos rutas**: en auditoría registras la deuda del sistema auditado; en desarrollo, la de tu propio sistema.

## Instrucciones

1. Copia la tabla a `proyecto/05-codigo/deuda-tecnica.md` y el [CSV vacío](csv/deuda-tecnica.csv) a `proyecto/05-codigo/deuda-tecnica.csv`.
2. Agrega una fila por cada *smell* del inventario que **no** refactorizaste, y por cada aviso de herramienta o falta de pruebas que decidas no atender ahora.
3. En `origen`, conserva el ID **original** del *smell* (los IDs cambian si tu herramienta los renumera en cada medición).
4. Escribe el **interés** con una razón («Alto: la venta es el proceso central»), no solo una palabra. La prioridad sale del interés.
5. Usa tres estados: **Abierta** (se pagará), **Aceptada** (no se pagará, con la razón) y **Pagada** (con la refactorización que la pagó).
6. Resume en el `.md` los ítems y el principal por estado, y nombra las deudas de prioridad alta.

## Plantilla

```markdown
# Registro de deuda técnica

| Campo | Valor |
|---|---|
| Datos | [`deuda-tecnica.csv`](deuda-tecnica.csv) |
| Fecha | <dd/mm/aaaa> (semana 8) · Versión <1.0> |

| Estado | Ítems | Principal |
|---|:---:|---:|
| Pagada en la semana 8 (<RF-01 a RF-NN>) | <n> | <h> |
| Abierta | <n> | <h> |
| Aceptada (no se pagará) | <n> | <h> |

**Prioridad alta:** <IDs y por qué>.

| id | origen | descripcion | ubicacion | caracteristica_25010 | interes | principal_horas | prioridad | estado | decision |
|---|---|---|---|---|---|---:|---|---|---|
| DT-<NN> | <CS-NN o herramienta> | <qué> | <clase o carpeta> | <característica – subcaracterística> | <Alto/Medio/Bajo: razón> | <h> | <Alta/Media/Baja> | <Abierta/Aceptada/Pagada> | <qué se hará o por qué no> |
```

## Ejemplo lleno: caso guía

Resumen fiel del [registro de deuda técnica del Equipo Faro](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-08/proyecto/05-codigo/deuda-tecnica.md)
y su [CSV](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-08/proyecto/05-codigo/deuda-tecnica.csv) (rama `semana-08`, 05/05/2027).

| Estado | Ítems | Principal |
|---|:---:|---:|
| Pagada en la semana 8 (RF-01 a RF-03) | 3 | 5.5 h |
| Abierta | 7 | 44 h |
| Aceptada (no se pagará) | 2 | 2 h |

| id | descripcion | ubicacion | interes | principal | prioridad | estado |
|---|---|---|---|---:|---|---|
| DT-03 | Acoplamiento alto (CBO 27) | `VentaServiceImpl` | Alto: la venta es el proceso central | 10 h | Alta | Abierta |
| DT-09 | No hay pruebas de ventas concurrentes | `src/test` | Alto: oculta IN-01-D1 | 4 h | Alta | Abierta |
| DT-08 | Cobertura de ramas 60.3 % (meta 70 %) | Sistema | Medio: ramas de error sin probar | 12 h | Media | Abierta |
| DT-04 | Acoplamiento alto por anotaciones (CBO 25 y 26) | `ProductoController` y `VentaController` | Bajo: parte del CBO son anotaciones de Spring | 0 h | Baja | Aceptada |
| DT-07 | 22 avisos EI_EXPOSE_REP/REP2 | Entidades y DTO | Bajo: patrón esperado en entidades JPA | 2 h | Baja | Aceptada |

Las prioridades altas son DT-03 (la clase central, con CBO 27) y DT-09, que es deuda de **Fiabilidad**: sin una prueba con dos hilos que vendan
la última unidad, el defecto IN-01-D1 sigue oculto.
