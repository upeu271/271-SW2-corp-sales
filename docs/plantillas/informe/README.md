# Informe de auditoría de calidad y madurez (APA 7)

| Archivo | Para qué sirve |
|---|---|
| `plantilla-informe-auditoria-apa7.docx` | Plantilla oficial de la **ruta de auditoría**: 14 apartados (resumen, 11 secciones, referencias y apéndices) con instrucciones en recuadros azules, que debes borrar al llenarla |
| `plantilla-informe-desarrollo-apa7.docx` | Variante **Informe de desarrollo de software** (ruta de desarrollo): el informe de Ingeniería de Software I más tres secciones de calidad (proceso, producto y madurez) |
| `informe-caso-guia.docx` | Informe del Equipo Faro completamente lleno: úsalo como ejemplo de redacción, tablas y figuras |

Los tres archivos se generan con un script, así que no los edites en el repositorio: copia la plantilla y trabaja en tu copia.

```bash
pip install -r herramientas/informe/requirements.txt
python3 herramientas/informe/generar_informe.py         # figuras + plantillas + caso guía
python3 herramientas/informe/generar_informe.py --pdf   # además exporta el PDF con Microsoft Word (macOS)
```

Las figuras (radar de calidad, antes y después, madurez por área, cumplimiento por checklist, matriz de riesgo y concurrencia) se dibujan con
`herramientas/informe/figuras.py` a partir de los CSV de la rama `semana-16`. Si cambian los datos, vuelve a ejecutar el script y las
figuras del informe se actualizan solas.

## Cómo usar la plantilla

1. Abre la plantilla en Word y guárdala con otro nombre.
2. Llena la portada: título, integrantes, afiliación, curso, docente y fecha.
3. Escribe cada sección siguiendo su recuadro de instrucciones y luego **borra el recuadro**.
4. Usa siempre los estilos de la plantilla: *Título 1* a *Título 5* para los encabezados y *Normal* para el texto. No cambies la fuente ni
   el interlineado a mano.
5. Para una tabla o figura nueva, copia el bloque de ejemplo completo (número, título, objeto y nota): así la numeración se mantiene sola.
6. Al terminar, haz clic derecho en el índice y elige **Actualizar campo → Actualizar toda la tabla**. Haz lo mismo con los números de
   tablas y figuras (Ctrl+A y luego F9 en Windows).
7. Exporta a PDF desde Word (**Archivo → Guardar como → PDF**) y revisa que el PDF tenga las mismas páginas que el `.docx`.

## Formato APA 7 que ya trae la plantilla

- Papel carta, márgenes de 2.54 cm, Times New Roman 12 e interlineado doble.
- Sangría de 1.27 cm en la primera línea de cada párrafo.
- Número de página arriba a la derecha y sin titulillo (formato de estudiante).
- Portada de estudiante: título, autores, afiliación, curso, docente y fecha.
- Cinco niveles de encabezado como estilos de Word, para que el índice se genere solo.
- Tablas: número en negrita, título en cursiva, sin líneas verticales y nota debajo.
- Figuras: número en negrita, título en cursiva y nota debajo.
- Referencias con sangría francesa de 1.27 cm.
- Apéndices rotulados con letra (Apéndice A, B, …).

## Errores frecuentes de APA 7 (y cómo evitarlos)

| Error | Correcto |
|---|---|
| Poner «Introducción» como título de la introducción | En APA 7 la introducción va bajo el título del informe repetido, sin el rótulo «Introducción» |
| Encabezados con formato manual (negrita y tamaño a mano) | Usa los estilos *Título 1* a *Título 5*: si no, el índice no los encuentra |
| Numerar a mano «Tabla 3» | Copia un bloque de la plantilla: el número es un campo que se actualiza |
| Título de tabla en negrita o debajo de la tabla | Número en negrita, título en cursiva en la línea siguiente y ambos **encima** de la tabla |
| Tabla con todas las líneas | Solo tres líneas horizontales: arriba, bajo el encabezado y abajo |
| Figura sin nota ni fuente de datos | Agrega una nota que diga de qué CSV y con qué script se obtuvo |
| Citar una norma como «(ISO 25010)» | Cita al autor corporativo y el año: (International Organization for Standardization e International Electrotechnical Commission [ISO e IEC], 2023), y después (ISO e IEC, 2023) |
| Copiar párrafos de una norma | Las normas tienen derechos de autor: resúmelas con tus palabras y cita el número de la cláusula |
| Referencia sin el número de la norma | El número va entre paréntesis después del título en cursiva: *Product quality model* (ISO/IEC 25010:2023) |
| Usar «&» y «et al.» de la versión en inglés | En un informe en español: «y» (o «e» antes de «i») y «et al.»; edición como «7.ª ed.» |
| Mezclar la fecha real de ejecución con la fecha ficticia del caso | Indica en la nota la fecha en que se obtuvo la evidencia |
| Dejar los recuadros de instrucciones | Bórralos todos antes de exportar el PDF |
| Entregar el PDF con un índice viejo | Actualiza el índice y los campos justo antes de exportar |
