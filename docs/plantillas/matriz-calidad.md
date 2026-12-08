# Plantilla · Matriz de calidad

**Para qué sirve y cuándo se llena (semana 4).** La matriz de calidad traduce cada criterio del proyecto en algo que se puede **medir o verificar**:
una métrica o evidencia, una meta, un instrumento, un responsable y una semana. Es el contrato de calidad que aprueba el patrocinador y la sección 6
del Project Charter. En la **ruta de auditoría** declara contra qué se compararán los procesos, el producto y la madurez del proyecto auditado; en la
**ruta de desarrollo** declara qué atributos de la ISO/IEC 25010:2023 vas a garantizar y cómo lo demostrarás. Se llena en la semana 4, se sustenta en
la semana 5 y se mide en las Unidades 2 y 3. El informe final responde fila por fila.

## Instrucciones

1. Descarga el [CSV vacío](csv/matriz-calidad.csv) (UTF-8, separado por comas; abre en Excel o LibreOffice) y guárdalo como
   `proyecto/03-charter/matriz-calidad.csv`. El CSV es la **fuente**; la tabla del §6 del Charter es la vista.
2. Escribe una fila por criterio, con un `id` correlativo (MC-01, MC-02...). `objeto` es uno de: Proceso, Producto, Madurez (o Auditoría para la
   calidad del propio informe).
3. Cubre los tres objetos: al menos 3 filas de proceso (12207, 29110 PM y SI), 4 de producto (25010) y 1 de madurez (CMMI).
4. Usa los nombres de características y subcaracterísticas del [glosario del curso](../curso/fuentes.md).
5. Pasa cada fila por las **cinco preguntas**: ¿la meta es medible? ¿el instrumento lo puede repetir otra persona? ¿la meta puede fallar?
   ¿el número tiene origen declarado? ¿tiene responsable y semana? Si alguna respuesta es no, reescribe la fila.
6. Evita comas dentro de las celdas (o encierra la celda entre comillas).
7. Bajo la tabla, escribe las filas que **ya** están en rojo. La matriz no se ajusta al resultado: el resultado se compara con la matriz.
   Cambiar una meta exige razón escrita, nueva versión y aprobación del patrocinador.

## Plantilla

```markdown
## 6. Matriz de calidad

La matriz traduce cada criterio en algo que se puede medir o verificar, con una meta y un instrumento. Aprobada por <patrocinador> el <dd/mm/aaaa>.
Versión en CSV: [`matriz-calidad.csv`](matriz-calidad.csv).

| ID | Objeto | Atributo | Norma o criterio | Métrica o evidencia | Meta | Instrumento | Responsable | Sem. |
|---|---|---|---|---|---|---|---|:---:|
| MC-01 | Proceso | <cualidad del proceso> | <norma y proceso o actividad> | <% de ... con evidencia> | <≥ n %> | <mapa, checklist> | <nombre> | <n> |
| MC-02 | Producto | <característica: subcaracterística> | ISO/IEC 25010:2023 <...> | <métrica con su unidad> | <valor que puede fallar> | <herramienta o comando> | <nombre> | <n> |
| MC-03 | Madurez | <prácticas de ...> | CMMI-DEV v1.3 <nivel o áreas> | <prácticas caracterizadas FI o LI> | <≥ n %> | <checklists + SCAMPI C> | <nombre> | <n> |

> Origen de las metas: <archivo o fuente de cada umbral; si es decisión del equipo, dilo>.
> Filas en rojo hoy: <ID, dato actual y evidencia; o «ninguna medida todavía»>.
```

**Lista de verificación**

- [ ] Hay filas de proceso, de producto y de madurez.
- [ ] Ninguna meta dice «alta», «buena» o «adecuada».
- [ ] Ninguna meta se cumple con cualquier dato (por ejemplo, «≥ 0 %» o «se ejecutan pruebas»).
- [ ] Cada fila tiene un instrumento que otra persona puede volver a ejecutar o revisar.
- [ ] El CSV y la tabla del Charter tienen las mismas filas.

## Ejemplo lleno: caso guía

Resumen de la [matriz de calidad del Equipo Faro](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-04/proyecto/03-charter/matriz-calidad.csv)
(rama `semana-04`, aprobada con el Charter v1.0): **14 filas**, 4 de proceso, 8 de producto, 1 de madurez y 1 de la auditoría.

| ID | Objeto | Atributo | Métrica o evidencia | Meta | Instrumento | Sem. |
|---|---|---|---|---|---|:---:|
| MC-01 | Proceso | Cobertura de procesos (12207) | % de procesos aplicables con evidencia completa | ≥ 70 % | Mapa de procesos | 1, 12 |
| MC-02 | Proceso | Validez de las métricas (12207 6.3.7) | Fichas con fórmula y umbral; datos reproducibles | 4 fichas | `historial.py` | 2 |
| MC-03 | Proceso | Gestión del proyecto (29110 PM) | % de tareas PM con evidencia | ≥ 80 % | Checklist de gestión | 12 |
| MC-04 | Proceso | Implementación (29110 SI) | % de tareas SI con evidencia | ≥ 80 % | Checklist de ingeniería | 13 |
| MC-05 | Producto | Mantenibilidad: modificabilidad | Métodos con complejidad ciclomática > 10 | 0 | `medir.sh` (PMD) | 7, 14 |
| MC-06 | Producto | Mantenibilidad: modularidad | Clases con CBO > 20 | ≤ 2 | `medir.sh` (CK) | 7, 14 |
| MC-07 | Producto | Mantenibilidad: reusabilidad | Densidad de código duplicado | < 3 % | `medir.sh` (CPD) | 7, 14 |
| MC-08 | Producto | Mantenibilidad: capacidad de prueba | Cobertura de líneas / ramas | ≥ 80 % / ≥ 70 % | `medir.sh` (JaCoCo) | 7, 14 |
| MC-09 | Producto | Fiabilidad: ausencia de fallos | Pruebas automatizadas que fallan | 0 | `medir.sh` (Maven) | 7, 14 |
| MC-10 | Producto | Adecuación funcional: corrección funcional | Defectos mayores abiertos en reglas de negocio | 0 | Inspección y pruebas | 2, 14 |
| MC-11 | Producto | Seguridad: confidencialidad | Secretos versionados en el repositorio | 0 | Revisión del repositorio | 14 |
| MC-12 | Producto | Seguridad: integridad | Advertencias SpotBugs de prioridad alta | 0 | `medir.sh` (SpotBugs) | 7, 14 |
| MC-13 | Madurez | Prácticas de gestión e ingeniería (CMMI) | Prácticas caracterizadas FI o LI | ≥ 70 % | Checklists + SCAMPI C | 11–14 |
| MC-14 | Auditoría | Calidad del informe | Hallazgos con criterio, evidencia, impacto y riesgo | 100 % | Revisión cruzada | 15, 16 |

Las metas de MC-05 a MC-08 salen de `herramientas/medicion/niveles.json`, donde cada umbral cita su origen. La nota bajo la matriz declara que
**dos metas no se cumplen hoy**: MC-01 (el mapa de la semana 1 da 53 % de procesos con evidencia completa; la meta es 70 %) y MC-10 (el defecto
mayor IN-01-D1, actualización perdida del stock con ventas simultáneas, sigue abierto).

> La organización, la patrocinadora y los integrantes son ficticios; el sistema auditado es real.
