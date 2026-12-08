# Plantilla · Registro de seguimiento (estado de avance)

**Para qué sirve y cuándo se llena (semana 3).** Es el **registro del estado de avance** de la ISO/IEC 29110: la salida de **PM.2 Ejecución
del plan del proyecto** y la entrada de **PM.3 Evaluación y control del proyecto**. Tiene dos partes: un CSV con una fila por tarea y semana
(horas planificadas y reales) y una página corta con el estado a la fecha y la evaluación PM.3. Se abre en la semana 3 y se actualiza **cada semana**
hasta el cierre.

## Instrucciones

1. Copia el [CSV vacío](csv/registro-seguimiento.csv) a `proyecto/02-gestion-29110/registro-seguimiento.csv` (UTF-8, separador coma; abre en Excel).
2. Cada semana, quien registra agrega una fila por tarea trabajada: `horas_plan` sale del plan; `horas_real`, de lo que anotó cada integrante.
   No uses comas dentro de los textos (rompen las columnas): usa punto y coma o dos puntos.
3. En `desviacion` escribe la diferencia en horas y su causa (por ejemplo, `+5 h: hubo que definir reglas de clasificación`).
4. Copia la plantilla de abajo a `proyecto/02-gestion-29110/seguimiento.md` y actualiza el estado: horas planificadas y reales **acumuladas**
   de las tareas con horas reales, desviación en horas y en %.
5. Escribe la evaluación PM.3: compara con el criterio de control del plan (§9), explica la causa principal y decide **mantener**, **corregir** o **replanificar**.

| Columna | Qué va | Ejemplo |
|---|---|---|
| `semana` | Número de semana | `3` |
| `fecha` | Fecha del registro (aaaa-mm-dd) | `2027-03-31` |
| `tarea` | ID y nombre de la tarea del plan | `T-03 Formular el enunciado de trabajo y el plan` |
| `estado` | Pendiente, En curso o Terminada | `Terminada` |
| `avance_pct` | Avance de la tarea, 0 a 100 | `100` |
| `horas_plan` / `horas_real` | Horas-persona planificadas y reales | `25` / `24` |
| `desviacion` | Diferencia y causa | `-1 h` |
| `acciones` | Acción tomada o `Ninguna` | `Ninguna` |
| `registrado_por` | Quién registró | `Julia` |

## Plantilla

```markdown
# Registro del estado de avance

| Campo | Valor |
|---|---|
| Producto de trabajo (ISO/IEC 29110-5-1-2) | Registro del estado de avance: salida de **PM.2** y entrada de **PM.3** |
| Datos | [`registro-seguimiento.csv`](registro-seguimiento.csv) (una fila por tarea y semana) |
| Responsable | <quién registra>; <quién evalúa> cada <día> |

## Estado al <dd/mm/aaaa> (semana <n>)

| Indicador | Valor |
|---|---|
| Tareas terminadas | <n> de <total> (<IDs>) |
| Horas planificadas a la fecha | <suma de horas_plan> |
| Horas reales a la fecha | <suma de horas_real> |
| Desviación del esfuerzo | <real − plan> h (<(real − plan) ÷ plan × 100> %) |

**Evaluación (PM.3):** <comparación con el umbral del plan, causa principal de la desviación>. **Acción:** <ninguna / corrección / replanificación, y quién la aprueba>.
```

Para sumar desde la terminal (columnas 6 y 7):

```bash
awk -F, 'NR>1 {p+=$6; r+=$7} END {printf "plan=%d real=%d desv=%+d h (%+.0f %%)\n", p, r, r-p, (r-p)*100/p}' proyecto/02-gestion-29110/registro-seguimiento.csv
```

## Ejemplo lleno: caso guía

Resumen del [registro de seguimiento](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-03/proyecto/02-gestion-29110/registro-seguimiento.csv)
y de la [evaluación](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-03/proyecto/02-gestion-29110/seguimiento.md) del Equipo Faro
(rama `semana-03`; registra Julia, evalúa Fernanda cada miércoles):

| Semana | Tarea | Plan (h) | Real (h) | Desviación |
|:---:|---|:---:|:---:|---|
| 1 | T-01 Conformar el equipo y mapear procesos 12207 | 25 | 27 | +2 h: buscar evidencias en dos repositorios tomó más de lo previsto |
| 2 | T-02 Medir el proceso e instrumentar el aseguramiento | 25 | 30 | +5 h: el historial de LP2 obligó a definir reglas de clasificación de commits |
| 3 | T-03 Formular el enunciado de trabajo y el plan (registrada el 02/04/2027) | 25 | 24 | −1 h |

**Estado al 02/04/2027 (tras la aprobación del plan):** 3 de 16 tareas terminadas; 75 h planificadas y 81 reales; desviación **+6 h (+8 %)**.
**Evaluación PM.3:** menor al 10 % que fija el criterio de control del plan (§9); la causa principal (+5 h en T-02) quedó resuelta con
`clasificacion-commits.json`. **Acción:** ninguna; se mantiene el plan.
