# Checklist de auditoría de ingeniería · CMMI (RD, TS, PI, VER, VAL) e ISO/IEC 29110 SI

| Campo | Valor |
|---|---|
| Plan | [Plan de auditoría](plan-auditoria.md) (SCAMPI clase C) |
| Criterios | CMMI-DEV v1.3: RD, TS, PI, VER, VAL (40 prácticas específicas) · ISO/IEC 29110-5-1-2 SI.1–SI.6 |
| Evidencia | Artefactos de SW1 (rama `semana-16`, carpeta `proyecto/`), código de LP2 (`sistema-auditado/`, mediciones de las semanas 7 a 9) y entrevista del 09/06/2027 ([acta](entrevista-ingenieria.md)) |
| Datos | [`checklist-ingenieria-cmmi.csv`](checklist-ingenieria-cmmi.csv) · [`checklist-ingenieria-29110.csv`](checklist-ingenieria-29110.csv) · resumen con `python3 herramientas/calidad/caracterizar.py proyecto/09-auditoria/checklist-ingenieria-cmmi.csv proyecto/09-auditoria/resumen-ingenieria-cmmi.csv` |
| Auditores | Helena y Gabriel · revisó Fernanda |
| Fecha | 11/06/2027 (semana 13) · Versión 1.0 |

> Los títulos de las prácticas son una traducción del curso de los títulos oficiales en inglés ([fuentes §4(d)](https://github.com/upeu271/271-SW2-corp-sales/blob/main/docs/curso/fuentes.md)).

## 1. Resumen por área (CMMI)

| Área | FI | LI | PI | NI | % FI+LI | Estado |
|---|:---:|:---:|:---:|:---:|:---:|---|
| RD | 6 | 4 | 0 | 0 | 100 % | satisfecha con debilidades |
| TS | 4 | 3 | 1 | 0 | 88 % | no satisfecha |
| PI | 3 | 3 | 3 | 0 | 67 % | no satisfecha |
| VER | 5 | 0 | 0 | 3 | 62 % | no satisfecha |
| VAL | 4 | 1 | 0 | 0 | 100 % | satisfecha con debilidades |
| **Total** | **22** | **11** | **4** | **3** | **82 %** | |

**Meta MC-15 (≥ 70 % de prácticas FI o LI): 82 % → ✅ se cumple.** Como en la gestión, el promedio esconde el patrón:
el Equipo Puente **prueba** bien (VER SG 3 y VAL completas: plan, 19 casos, dos ejecuciones, defectos con causa), pero **no revisa**
(VER SG 2: tres prácticas NI), y documenta sus interfaces **solo desde el código** (contrato OpenAPI generado) sin criterios de diseño
ni revisión (TS SP 2.3, PI SG 2). RD y VAL quedan satisfechas con debilidades.

```mermaid
xychart-beta
    title "Prácticas FI o LI por área de ingeniería (%)"
    x-axis [RD, TS, PI, VER, VAL]
    y-axis "%" 0 --> 100
    bar [100, 88, 67, 62, 100]
```

## 2. Detalle por práctica


### RD

| Práctica | Título (curso) | Caract. | Evidencia | Debilidad |
|---|---|:---:|---|---|
| SP 1.1 | Obtener las necesidades | 🟢 FI | 02-requerimientos/entrevista-01.md y problema.md (necesidades N-01 a N-05 con la patrocinadora) | — |
| SP 1.2 | Transformar las necesidades en requerimientos del cliente | 🟢 FI | matriz-requerimientos.md: cada RF y RNF se enlaza a una necesidad | — |
| SP 2.1 | Establecer los requerimientos del producto y sus componentes | 🟡 LI | matriz-requerimientos.md (13 RF, 7 RNF) y documento-arquitectura.md §4 | Los RNF no se descomponen en requerimientos para el frontend y el backend por separado |
| SP 2.2 | Asignar los requerimientos a los componentes | 🟡 LI | DA-02 (módulos de negocio); diagramas/componentes.mmd | No hay una tabla que asigne cada requerimiento a su módulo |
| SP 2.3 | Identificar los requerimientos de interfaz | 🟡 LI | DA-01 (API REST separada); contrato OpenAPI generado del código con springdoc (README del backend de LP2: /v3/api-docs y Swagger UI) | Los requerimientos de interfaz no se escribieron antes de construir: el contrato se deriva del código y SW1 no lo cita en sus requerimientos |
| SP 3.1 | Establecer conceptos operacionales y escenarios | 🟢 FI | Casos de uso, diagramas/actividades-venta.mmd, secuencia-venta.mmd, documento-arquitectura.md §3.1 | — |
| SP 3.2 | Definir la funcionalidad y los atributos de calidad requeridos | 🟢 FI | Matriz de requerimientos con prioridad MoSCoW; documento-arquitectura.md §4 | — |
| SP 3.3 | Analizar los requerimientos | 🟡 LI | Criterios de aceptación por historia; planning poker | El escenario de dos cajas vendiendo el mismo producto a la vez no se analizó (origen de IN-01-D1) |
| SP 3.4 | Analizar los requerimientos para lograr el equilibrio | 🟢 FI | DA-05 y DA-06: alternativas y razones frente a costo y riesgo R-05 | — |
| SP 3.5 | Validar los requerimientos | 🟢 FI | Sprint Reviews con la patrocinadora; LB-01 aprobada | — |

### TS

| Práctica | Título (curso) | Caract. | Evidencia | Debilidad |
|---|---|:---:|---|---|
| SP 1.1 | Desarrollar soluciones alternativas y criterios de selección | 🟢 FI | documento-arquitectura.md §2: DA-01 a DA-06 con alternativas descartadas | — |
| SP 1.2 | Seleccionar las soluciones de los componentes | 🟢 FI | DA-01 a DA-06 con razón | — |
| SP 2.1 | Diseñar el producto o sus componentes | 🟢 FI | diagramas/clases.mmd, er.mmd, componentes.mmd, despliegue.mmd | — |
| SP 2.2 | Establecer un paquete de datos técnicos | 🟡 LI | Documento de arquitectura, diccionario de datos, manual técnico | Los diagramas no se actualizaron con el código final (Spring Modulith y módulos de LP2 no aparecen) |
| SP 2.3 | Diseñar las interfaces con criterios | 🟠 PI | DA-01 y DA-04 (token, control por rol en la API); anotaciones @Operation y @ApiResponse en 5 clases | Sin criterios de diseño para la API: el formato de los errores se corrigió tres veces (MP-01: semanas 5, 14 y 14) |
| SP 2.4 | Analizar si hacer, comprar o reutilizar | 🟡 LI | DA-01 elige frameworks (Angular, Spring Boot); DA-06 caché | No se registra el análisis de reutilizar un sistema de ventas existente |
| SP 3.1 | Implementar el diseño | 🟡 LI | Código de LP2: 74 clases, 124 pruebas en verde (medición S7) | DA-03 exige una sola transacción con el descuento de stock, pero la venta no bloquea el producto: dos ventas simultáneas pueden dejar stock negativo (IN-01-D1) |
| SP 3.2 | Desarrollar la documentación de soporte | 🟢 FI | 09-entrega/manual-usuario.md, manual-tecnico.md, capacitacion.md | — |

### PI

| Práctica | Título (curso) | Caract. | Evidencia | Debilidad |
|---|---|:---:|---|---|
| SP 1.1 | Establecer una estrategia de integración | 🟡 LI | DA-05 (contenedores); plan-pruebas.md §3 nivel Integración | La estrategia es implícita: no hay un orden de integración de los módulos escrito |
| SP 1.2 | Establecer el ambiente de integración | 🟢 FI | plan-pruebas.md §4: mini PC con la configuración del servidor; compose de LP2 | — |
| SP 1.3 | Establecer procedimientos y criterios de integración | 🟠 PI | Definición de Terminado (pull request aprobado) | El criterio no se aplicó: LP2 no tiene ningún pull request (API pública de GitHub, consulta del 07/06/2027) |
| SP 2.1 | Revisar la completitud de las descripciones de interfaz | 🟠 PI | Contrato OpenAPI generado (Swagger UI) | La descripción existe, pero nadie la revisó contra el frontend: las correcciones 415 y 500 de la semana 14 muestran respuestas no descritas |
| SP 2.2 | Gestionar las interfaces | 🟠 PI | Commits de LP2 que cambian frontend y backend a la vez | Los cambios de interfaz no se registran; la corrección de la semana 14 cambió los errores 415 y 500 en ambos lados |
| SP 3.1 | Confirmar que los componentes están listos para integrarse | 🟡 LI | Pruebas unitarias en verde en cada rama | No hay lista de verificación antes de integrar |
| SP 3.2 | Ensamblar los componentes | 🟢 FI | Ramas semana-NN de LP2 con frontend y backend; compose | — |
| SP 3.3 | Evaluar los componentes ensamblados | 🟢 FI | CP-06 (venta + stock + base de datos) pasó; 20 pruebas de integración | — |
| SP 3.4 | Empaquetar y entregar el producto | 🟡 LI | manual-tecnico.md §2 instalación; acta-aceptacion.md | La clave privada de desarrollo viaja dentro del repositorio entregado (`keys/dev-private.pem`) |

### VER

| Práctica | Título (curso) | Caract. | Evidencia | Debilidad |
|---|---|:---:|---|---|
| SP 1.1 | Seleccionar los productos de trabajo a verificar | 🟢 FI | plan-pruebas.md §2 alcance | — |
| SP 1.2 | Establecer el ambiente de verificación | 🟢 FI | plan-pruebas.md §4 | — |
| SP 1.3 | Establecer procedimientos y criterios de verificación | 🟢 FI | plan-pruebas.md §5 criterios de entrada, suspensión y salida | — |
| SP 2.1 | Preparar las revisiones por pares | 🔴 NI | — | La Definición de Terminado pide revisar cada pull request, pero no existe ninguno |
| SP 2.2 | Conducir las revisiones por pares | 🔴 NI | — | Ídem: no hay registro de ninguna revisión por pares del código |
| SP 2.3 | Analizar los datos de las revisiones | 🔴 NI | — | Sin revisiones no hay datos |
| SP 3.1 | Realizar la verificación | 🟢 FI | reporte-ejecucion.md: 19 casos en dos ejecuciones; 124 pruebas automatizadas | — |
| SP 3.2 | Analizar los resultados de la verificación | 🟢 FI | reporte-ejecucion.md §3 y registro-defectos.csv DF-01 a DF-03 con causa | — |

### VAL

| Práctica | Título (curso) | Caract. | Evidencia | Debilidad |
|---|---|:---:|---|---|
| SP 1.1 | Seleccionar los productos a validar | 🟢 FI | plan-pruebas.md §3: nivel Aceptación con Rosa y un vendedor (CP-15, CP-19) | — |
| SP 1.2 | Establecer el ambiente de validación | 🟢 FI | Mini PC de pruebas igual al servidor del minimarket; validación en la tableta (RNF-06) | — |
| SP 1.3 | Establecer procedimientos y criterios de validación | 🟢 FI | Criterios de aceptación de las historias; criterios de salida | — |
| SP 2.1 | Realizar la validación | 🟢 FI | Sprint Reviews; CP-15 y CP-19 con Rosa; acta de aceptación | — |
| SP 2.2 | Analizar los resultados de la validación | 🟡 LI | reporte-ejecucion.md §3; DF-03 aceptado por Rosa | El indicador OE-1 (venta en ≤ 1 minuto) no se midió en la validación |

## 3. ISO/IEC 29110 · Implementación del Software (SI)

| ID | Actividad | Criterio | Cumple | Evidencia |
|---|:---:|---|:---:|---|
| SI-01 | SI.1 | El equipo revisó el plan del proyecto y se comprometió con las tareas | Sí | acta-equipo.md; Sprint Planning |
| SI-02 | SI.2 | Hay una especificación de requerimientos verificada por el equipo y validada por el cliente | Sí | matriz-requerimientos.md; LB-01 aprobada |
| SI-03 | SI.2 | La especificación incluye las interfaces | Parcial | Contrato OpenAPI generado del código; no forma parte de la especificación de requerimientos (RD SP 2.3) |
| SI-04 | SI.3 | Hay un diseño arquitectónico y detallado verificado | Parcial | Documento de arquitectura y diagramas; no actualizados con el código final (TS SP 2.2) |
| SI-05 | SI.3 | Los casos de prueba se diseñan a partir de los requerimientos | Sí | casos-prueba.csv: cada CP con requerimiento e historia |
| SI-06 | SI.4 | Los componentes se construyen y prueban de forma unitaria | Sí | 104 pruebas unitarias en verde (medición S7) |
| SI-07 | SI.4 | El código se verifica contra el diseño | Parcial | DA-03 no se cumple en concurrencia (IN-01-D1); sin revisiones por pares |
| SI-08 | SI.5 | Se integra el software y se ejecutan las pruebas de integración | Sí | CP-06 y 20 pruebas de integración |
| SI-09 | SI.5 | Los defectos se registran y se corrigen hasta su cierre | Sí | registro-defectos.csv DF-01 a DF-03 con causa y fecha de cierre |
| SI-10 | SI.5 | La documentación de usuario y de operación se verifica | Sí | manual-usuario.md, manual-tecnico.md, capacitacion.md |
| SI-11 | SI.6 | La configuración del software se entrega con su documentación | Parcial | Entrega en la rama semana-16; incluye una clave privada versionada |
| SI-12 | SI.6 | El cliente recibe el producto y lo acepta | Sí | acta-aceptacion.md |

**Meta MC-04 (≥ 80 % de criterios SI con evidencia): 8 de 12 = 67 % → ❌ no se cumple** (4 parciales).

## 4. Cómo se obtuvo la evidencia de las revisiones por pares

La Definición de Terminado de SW1 (`05-scrum/proceso-scrum.md` §7) exige que cada cambio entre a `main` por un *pull request* aprobado
por otro integrante. El Equipo Faro lo verificó en la API pública de GitHub:

```bash
curl -s "https://api.github.com/repos/upeu271/271-LP2-corp-sales/pulls?state=all" | python3 -c "import sys,json; print(len(json.load(sys.stdin)))"
# 0
```

Cero *pull requests*: la práctica declarada no dejó evidencia. Junto con el historial en lote de la semana 2 (OBS-01), la conclusión es
que la regla existe en el papel, pero no en el proceso.

## 5. Hallazgos preliminares de ingeniería (para validar)

| ID | Hallazgo preliminar | Criterio | Evidencia | Validado en entrevista |
|---|---|---|---|:---:|
| HP-I1 | No se realizan revisiones por pares del código, aunque la Definición de Terminado las exige | CMMI VER SG 2; 29110 SI.4 | 0 *pull requests* en LP2; proceso-scrum.md §7 | ✅ |
| HP-I2 | La venta no garantiza el stock bajo concurrencia, contra la decisión DA-03 | CMMI TS SP 3.1, RD SP 3.3; 25010 corrección funcional | IN-01-D1 (semana 2); `VentaServiceImpl` sin bloqueo | ✅ Carla: «nunca probamos dos cajas a la vez» |
| HP-I3 | Las interfaces entre frontend y backend solo se describen desde el código y nadie las revisa contra el frontend | CMMI TS SP 2.3, PI SG 2; 29110 SI.2 | Contrato OpenAPI generado; 3 correcciones de manejo de errores (MP-01) | ✅ |
| HP-I4 | El diseño no se actualizó con el código final | CMMI TS SP 2.2; 29110 SI.3 | Diagramas sin Spring Modulith | 🟡 Diego: «los diagramas eran para la sustentación» |

