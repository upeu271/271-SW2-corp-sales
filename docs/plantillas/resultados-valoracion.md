# Plantilla · Resultados de la valoración de calidad (ISO/IEC 25010)

**Para qué sirve y cuándo se llena (semana 9).** Es el documento que responde «¿qué tan bueno es el producto y dónde está el riesgo?» con la
ISO/IEC 25010:2023. Junta el modelo de calidad con sus pesos (semana 6), la medición (semana 7) y los criterios de valoración (semana 8), más las
**evidencias manuales** que ninguna herramienta calcula, y deja por escrito el puntaje de cada subcaracterística, característica y el global, la
comparación antes/después de la refactorización, la respuesta a la matriz de calidad fila por fila y las limitaciones. En la **ruta de auditoría**
valoras el producto del equipo auditado; en la **ruta de desarrollo**, tu propio producto. Es el producto de la Unidad 2 y la base de los hallazgos
de producto de la Unidad 3.

## Instrucciones

1. Descarga el [CSV vacío de evidencias manuales](csv/evidencias-manuales.csv) y guárdalo como `proyecto/06-valoracion/evidencias-manuales.csv`.
   Completa `valor` y `fuente` en cada fila (agrega o quita filas según tus métricas). La fuente es lo que otra persona necesita para verificar
   el dato sin hablar contigo: archivo y línea, acta e ID del defecto, o enlace al commit. El CSV es UTF-8
   (con o sin BOM: `valorar.py` acepta ambos); si lo editas en Excel, guárdalo como «CSV UTF-8» y revisa que la primera columna se llame `id`.
2. Calcula la valoración con un script o una hoja de cálculo versionada. Deja el **comando** (o la hoja) en el encabezado. Ejecútalo con la
   medición **antes** y **después** de la refactorización y guarda cada salida en `antes/` y `despues/`.
3. Usa los nombres de características y subcaracterísticas del [glosario del curso](../curso/fuentes.md).
4. Comprueba si tu regla de veto **actúa**: calcula el máximo posible de cada característica vetada con la métrica vetada en 0. Si nunca supera
   el tope, dilo en las limitaciones.
5. Escribe la sección 2 con la **evidencia** de cada puntaje, no solo el número. Empieza la lectura por lo que vale 0.
6. Responde la matriz de calidad fila por fila con ✅, ❌ o 🟡. No cambies ninguna meta: el resultado se compara con la matriz.
7. La valoración la hace o la revisa un integrante que **no** escribió ni refactorizó el código evaluado. Escríbelo en el encabezado.

## Plantilla

```markdown
# Resultados de la evaluación de calidad del producto · ISO/IEC 25010:2023

| Campo | Valor |
|---|---|
| Producto | <sistema, módulo y versión o commit evaluado> |
| Modelo | [Modelo de calidad](<ruta>): <n> características priorizadas (<n> % del peso) |
| Criterios | [Criterios de valoración](<ruta>) (escala 0–10, agregación, regla de veto) |
| Datos | Medición de [`<carpeta>`](<ruta>) y [evidencias manuales](evidencias-manuales.csv) con su fuente |
| Cálculo | `<comando exacto o nombre de la hoja de cálculo>` |
| Resultados | [`despues/valoracion-metricas.csv`](despues/valoracion-metricas.csv) · [`despues/valoracion-caracteristicas.csv`](despues/valoracion-caracteristicas.csv) · y lo mismo para `antes/` |
| Valoró | <nombre> (<por qué es independiente del autor>) · revisó <nombre> |
| Fecha | <dd/mm/aaaa> (semana 9) · Versión <1.0> |

## 1. Resultado por característica

| Característica | Peso | Puntaje | Nivel | ¿Veto? |
|---|:---:|:---:|---|:---:|
| <característica> | <n %> | **<0.00>** | <Excelente / Satisfactorio / Mínimamente aceptable / Inaceptable> | <sí / no> |
| <característica> | <n %> | **<0.00>** | <nivel> | <sí / no> |
| **Calidad global (ponderada)** | 100 % | **<0.00>** | **<nivel>** | |

## 2. Resultado por subcaracterística y su evidencia

| Característica | Subcaracterística | Puntaje | Evidencia que lo explica |
|---|---|:---:|---|
| <característica> | <subcaracterística> | <0.0> | <dato, ID del defecto o archivo y por qué da ese puntaje> |
| | <subcaracterística> | <0.0> | <...> |

## 3. ¿Cuánto mejoró la refactorización?

| | Antes (semana <n>) | Después (semana <n>) |
|---|:---:|:---:|
| <característica que cambió> | <0.00> | **<0.00>** |
| Calidad global | <0.00> | **<0.00>** |

<Qué mejoró, cuánto, y qué no podía mejorar con una refactorización. ¿Dónde está el riesgo que queda?>

## 4. Respuesta a la matriz de calidad

| Fila | Meta | Resultado | ¿Cumple? |
|:---:|---|---|:---:|
| MC-<nn> | <meta tal como está en la matriz> | <resultado medido> | <✅ / ❌ / 🟡> |

**<n> de <n> metas de producto se cumplen.** <Qué pasa con las que fallan: candidatas a hallazgo, plan de mejora.>

## 5. Limitaciones

- <Qué parte del producto no se evaluó.>
- <Qué evidencias son de segunda mano o conteos sin prueba técnica.>
- <Qué umbrales o reglas son decisión del equipo y cómo influyen; si la regla de veto actúa o no con estos datos.>
```

**Lista de verificación**

- [ ] Cada evidencia manual tiene una fuente que otra persona puede verificar.
- [ ] El comando de cálculo está escrito y, al volver a ejecutarlo, da los mismos archivos.
- [ ] Hay resultados **antes** y **después** generados con el mismo comando.
- [ ] La sección 2 explica **cada** puntaje con su evidencia; lo que vale 0 se ve primero.
- [ ] La matriz de calidad se responde fila por fila sin cambiar ninguna meta.
- [ ] Quien valoró no es quien escribió o refactorizó el código.
- [ ] El primer párrafo que lea el patrocinador lleva a la misma decisión que el documento completo.

## Ejemplo lleno: caso guía

Resumen de los [resultados de la valoración del Equipo Faro](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-09/proyecto/06-valoracion/resultados-valoracion.md)
(rama `semana-09`, versión 1.0, 12/05/2027). Valoró Gabriel, no Iván, que refactorizó (observación OU1-04); revisó Helena. Cálculo:

```bash
python3 herramientas/calidad/valorar.py proyecto/05-codigo/medicion-despues proyecto/06-valoracion/evidencias-manuales.csv \
  proyecto/04-calidad-25010/prioridad-caracteristicas.csv proyecto/06-valoracion/despues
```

| Característica | Peso | Puntaje | Nivel | ¿Veto? |
|---|:---:|:---:|---|:---:|
| Adecuación funcional | 28.8 % | **5.00** | Mínimamente aceptable | sí |
| Seguridad | 26.9 % | **3.33** | Inaceptable | sí |
| Fiabilidad | 25.1 % | **7.50** | Satisfactorio | no |
| Mantenibilidad | 19.3 % | **9.54** (antes 9.45) | Excelente | no |
| **Calidad global** | 100 % | **6.05** (antes 6.04) | **Mínimamente aceptable** | |

Bajo la tabla, una nota explica que el veto se activa en las dos características pero no cambia el número: 5.00 y 3.33 ya están bajo el tope de 6.9.

Las tres subcaracterísticas en **0** y su evidencia:

| Subcaracterística | Evidencia |
|---|---|
| Corrección funcional | **IN-01-D1**: dos cajas pueden vender la última unidad a la vez (sin `@Version` ni `@Lock`) |
| Confidencialidad | `dev-private.pem` versionada en el repositorio público de LP2 y la contraseña `123456` en `application-dev.yml` (2 secretos) |
| Responsabilidad | `PATCH /ventas/{id}/anular` recibe solo el id: no queda quién anuló ni por qué (contradice OE-4 del Charter de SW1) |

Respuesta a la matriz: **4 de 8** metas de producto se cumplen (MC-05, MC-07, MC-09, MC-12); MC-06 (5 clases con CBO > 20), MC-10 (IN-01-D1) y
MC-11 (2 secretos) fallan y MC-08 es parcial (ramas 60.3 % frente a 70 %). Conclusión: la refactorización mejoró la mantenibilidad, pero los
riesgos para la segunda tienda están en corrección y seguridad, que requieren cambios de comportamiento con sus pruebas. Limitaciones declaradas:
solo backend, seguridad valorada con conteos de evidencias (sin pruebas de penetración) y umbrales del equipo auditor en `niveles.json`.
Las [evidencias manuales](https://github.com/upeu271/271-SW2-corp-sales/blob/semana-09/proyecto/06-valoracion/evidencias-manuales.csv) son 7, cada una con su fuente.

> La organización, la patrocinadora y los integrantes son ficticios; el sistema auditado es real.
