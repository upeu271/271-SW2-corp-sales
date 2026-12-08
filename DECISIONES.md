# Decisiones tomadas en modo autónomo

Cada decisión indica **qué** se decidió, **por qué** y **cómo revertirla**.

| # | Decisión | Por qué | Cómo revertirla |
|:---:|---|---|---|
| D01 | El sitio usa **MkDocs Material**, con la infraestructura de SW1 | El encargo pide la misma base técnica; LP2 usa Jekyll | Reemplazar `mkdocs.yml`, `overrides/` y `deploy.yml` |
| D02 | Semestre **2027-1**, inicio el lunes **15/03/2027** (igual que `docs/curso/calendario.json` de LP2) | Decisión del encargo; las fechas del sílabo (2026-2) son solo referencia | Editar `fecha` en `curso/calendario.json` y ejecutar `node curso/generar.mjs` |
| D03 | Hora académica = 60 min (`minutosPorHora`), 240 min por sesión; 1 h autónoma por semana | Coherencia con LP2 y SW1; el encargo fija 1 h autónoma | Cambiar `minutosPorHora` o `horasAutonomas` y regenerar |
| D04 | Semanas 5, 10, 15 y 16 marcadas como evaluación | Sílabo | Campo `evaluacion` del calendario |
| D05 | Caso guía: el Sistema de Ventas del *Minimarket El Puente* (ficticio, el mismo de SW1); equipo auditor ficticio *Equipo Faro* (Fernanda, Gabriel, Helena, Iván, Julia) | Hace falta un equipo y una organización; no se usan datos de personas reales | Buscar y reemplazar los nombres en `proyecto/` y las guías |
| D06 | La evidencia de la auditoría sale de tres fuentes reales: el código (`sistema-auditado/`), el historial de git de LP2 y los artefactos de gestión de SW1 (se enlazan, no se copian) | Que cada hallazgo tenga una evidencia verificable | — |
| D07 | No se copiaron las claves `dev-private.pem` y `dev-public.pem` de LP2; `herramientas/medicion/preparar-claves.sh` las genera y `.gitignore` las excluye | Regla del encargo: nunca subir claves | Copiar las claves desde LP2 (no recomendado) |
| D08 | La contraseña `123456` de `application-dev.yml` (Oracle local de desarrollo) **se deja** en la instantánea | Es parte del objeto auditado y no es una credencial real; se reporta como hallazgo | Reemplazarla por `${DB_PASSWORD}` en una refactorización |
| D09 | Las herramientas de medición se ejecutan por su CLI con versiones fijas en `herramientas/medicion/pom.xml` (un perfil por herramienta), **sin modificar el `pom.xml` del sistema auditado** | El plugin de PMD no acepta reglas propias desde la línea de comandos, y medir no debe cambiar lo medido | Agregar los plugins al `pom.xml` del sistema |
| D10 | Herramientas: PMD 7.7.0 + CPD, Checkstyle 10.21.4 (solo reglas de tamaño y complejidad), SpotBugs 4.9.3, CK 0.7.0, JaCoCo 0.8.13. SonarQube **no** se usa | SonarQube requiere un servidor; las cinco herramientas cubren duplicación, complejidad, acoplamiento, cohesión, defectos probables y cobertura | Agregar un paso con `sonar-scanner` en `medir.sh` |
| D11 | CK se ejecuta con **JDK 25 o superior** (variable `JAVA_CK`); el resto con JDK 21 (variable `JAVA21`) | CK 0.7.0 declara dependencias de Eclipse JDT con rango abierto, que hoy resuelven a versiones compiladas para Java 25 | Fijar versiones de JDT compatibles con Java 21 en el perfil `ck` |
| D12 | CK reporta TCC = 0 o NaN en todas las clases: la cohesión se mide con **LCOM** (Chidamber y Kemerer) y **LCOM\*** (Henderson-Sellers) | TCC no es confiable con esta herramienta y este código | — |
| D13 | Las métricas de código se toman sobre `sales-backend` (Java); el frontend solo entra en el tamaño del producto | Las herramientas elegidas son de Java; se declara como limitación del caso | Agregar ESLint/complejidad para TypeScript |
| D14 | Las pruebas de integración se ejecutan con un **Oracle desechable en el puerto 1522** (`oracle-medicion.yml`, sin volumen) | El Oracle de desarrollo de LP2 (puerto 1521) está en uso y tiene datos del usuario | — |
| D15 | Métricas de proceso: el «defecto» es un commit de corrección según reglas explícitas (`clasificacion-commits.json`); cycle time = primer a último commit de la semana; lead time = entrega anterior a entrega actual | No hay gestor de incidencias en LP2; las reglas quedan a la vista para discutirlas | Cambiar las reglas y volver a ejecutar `historial.py` |
| D16 | Umbrales de las métricas de código en `herramientas/medicion/niveles.json`, cada uno con su origen; los que no vienen de una fuente publicada se declaran como decisión del equipo auditor | No hay umbrales «oficiales» en la ISO/IEC 25010 | Editar `niveles.json` y volver a medir |
| D17 | Los artefactos del caso de cada semana se producen en las ramas `semana-NN` (worktree `271-SW2-corp-sales-semanas`) **antes** que las guías; las guías, páginas y meditaciones se escriben en `main` con agentes que leen la rama con `git show` | Las guías deben citar cifras reales de la rama; así no se inventa nada | Escribir guía y artefactos a la vez, semana por semana |
| D18 | Defecto de concurrencia IN-01-D1 (actualización perdida del stock, sin `@Version` ni `@Lock`) se usa como hilo conductor del caso: inspección (S2), meta MC-10 en rojo (S4), hallazgo (S15) | Es un defecto real del sistema auditado, verificable leyendo el código | — |
| D19 | Priorización 25010 por comparación por pares (36 pares, 1 punto por par, empates 0.5) con `herramientas/calidad/priorizar.py`; corte al 70 % acumulado | Método simple, reproducible y explicable en clase (alternativa ligera a AHP) | Usar AHP con escala de Saaty |
| D20 | La matriz de calidad v1.1 separa la madurez en MC-13 (gestión nivel 2: REQM, PP, PMC, CM, PPQA, MA) y MC-15 (Ingeniería: RD, TS, PI, VER, VAL); SAM no se evalúa | El proyecto no tiene proveedores | Agregar SAM si el caso tuviera proveedores |
| D21 | Las metas y prácticas específicas de CMMI-DEV v1.3 y las reglas de SCAMPI A v1.3 se verificaron en los PDF oficiales del SEI archivados en la Wayback Machine (KiltHub solo conserva el registro de metadatos); se agregan a `fuentes.md` §4(d) y §4(e), solo títulos | Los checklists de las semanas 12 a 14 necesitan las prácticas exactas | — |
| D22 | El curso caracteriza **prácticas específicas** (no genéricas) y resume cada área con la regla de agregación de SCAMPI (`herramientas/calidad/caracterizar.py`); no se asigna nivel de madurez (clase C) | Alcance realista para un curso y fiel al método | Agregar GP 2.x al checklist |
| D23 | Las rutas absolutas y el nombre de usuario se quitan de los reportes que genera `medir.sh` | No publicar datos personales de la máquina que mide | — |
| D24 | La prueba que reproduce IN-01-D1 (`VentaConcurrenciaAuditoria`) vive en `sistema-auditado` pero su nombre no termina en `Test` ni en `IT`: no entra en la suite del Equipo Puente y `medir.sh` sigue midiendo lo mismo; se ejecuta con `herramientas/auditoria/concurrencia.sh` | Evidencia del auditor sin alterar la medición del producto auditado | Renombrarla a `*IT.java` |
| D25 | Del frontend se reúne evidencia de funcionamiento (pruebas, build, presupuesto, `npm audit` con fecha), no métricas de código | El enunciado de trabajo excluye las métricas del frontend | Agregar ESLint/jscpd a `frontend.sh` |
| D26 | Riesgo de hallazgos = probabilidad × impacto (1–5); crítico ≥ 15, alto 10–14, medio 5–9, bajo ≤ 4 | Misma escala que el registro de riesgos del plan | Cambiar los cortes en `hallazgos.csv` |
| D27 | Los scripts de `herramientas/calidad/` leen CSV con `utf-8-sig` | Excel guarda «CSV UTF-8» con BOM; los CSV de plantillas llevan BOM | — |

## Incidencias

- 08/12/2026: en la semana 13 se caracterizó «sin especificación de API»; en la semana 14 apareció el contrato OpenAPI (springdoc). Se corrigió en la rama `semana-13` (RD SP 2.3 → LI, PI SP 2.1 → PI, MC-15 80 % → 82 %) y se propagó; la guía de la semana 13 lo usa como lección.
- 08/12/2026: los agentes de las guías 6 a 10 reportaron inconsistencias en los artefactos (javadoc desplazado por RF-03, filas del modelo de calidad sin meta, nombres de la 25019 no verificados, guion sin bloque para Julia y Helena, conteo de smells). Se corrigieron en la rama de origen y se propagaron con merges.

- 08/12/2026: el workflow de `main` falló en `generar.mjs --check` porque los enlaces de las ramas dependen de qué ramas existen en `origin`; se resolvió publicando las ramas `semana-NN` antes que `main`. Regla: publicar primero las ramas.
- 08/12/2026: las revisiones de los agentes encontraron inconsistencias en los artefactos del caso (mapa 12207: 6.4.8 y 7.2.8; plan 29110; OU1-05; afirmación sobre riesgos). Se corrigieron en su rama de origen y se propagaron con merges (sin reescribir historia).

| Fecha | Incidencia | Qué se hizo |
|---|---|---|

## Pendientes (`PENDIENTE:`)

| Dónde | Qué falta |
|---|---|
