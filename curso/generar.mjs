#!/usr/bin/env node
// Regenera todo lo que depende de curso/calendario.json (fuente única de fechas, duración y URL):
//   - docs/curso/README.md                    (índice del curso con las 16 semanas)
//   - docs/meditaciones.md                    (índice de las 16 meditaciones)
//   - README.md (raíz), bloque <!-- gen:semanas -->
//   - docs/index.md, bloque <!-- gen:semanas -->
//   - mkdocs.yml, bloque # gen:nav ... # /gen:nav (menú de guías y meditaciones)
//   - docs/interactivo/assets/calendario.js   (datos para las páginas HTML)
//   - los bloques <!-- gen:... --> de cada guía en docs/curso/sesiones/
//
// Uso (desde la raíz del repositorio):
//   node curso/generar.mjs           -> escribe los archivos
//   node curso/generar.mjs --check   -> falla si algo está desactualizado (lo usa el workflow)
import { readFileSync, writeFileSync, existsSync, mkdirSync, readdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const raiz = join(dirname(fileURLToPath(import.meta.url)), '..');
const cal = JSON.parse(readFileSync(join(raiz, 'curso', 'calendario.json'), 'utf8'));
const soloRevisar = process.argv.includes('--check');
const desactualizados = [];

const nn = (n) => String(n).padStart(2, '0');
const dma = (d) => `${nn(d.getUTCDate())}/${nn(d.getUTCMonth() + 1)}/${d.getUTCFullYear()}`;
const dm = (d) => `${nn(d.getUTCDate())}/${nn(d.getUTCMonth() + 1)}`;
const inicio = (s) => new Date(`${s.fecha}T00:00:00Z`);
const fin = (s) => new Date(inicio(s).getTime() + 6 * 86400000);
const rango = (s) => `${dm(inicio(s))}–${dma(fin(s))}`;
const minutosTotales = cal.duracionSesionHoras * (cal.minutosPorHora || 60);
const urlRepo = `https://github.com/${cal.repositorio}`;
const rama = (n) => `semana-${nn(n)}`;
const urlRama = (n) => `${urlRepo}/tree/${rama(n)}`;
const guia = (s) => `semana-${nn(s.numero)}-${s.slug}.md`;
const interactiva = (n) => `${cal.urlPages}interactivo/semana-${nn(n)}/`;
const unidad = (n) => cal.unidades.find((u) => u.numero === n);
const existe = (ruta) => existsSync(join(raiz, ruta));
const hayGuia = (s) => existe(`docs/curso/sesiones/${guia(s)}`);
const hayInteractiva = (s) => existe(`docs/interactivo/semana-${nn(s.numero)}/index.html`);
const meditacionRuta = (s) => `docs/curso/meditaciones/semana-${nn(s.numero)}.md`;
// Una rama se enlaza solo cuando existe (localmente o en origin); así no hay enlaces rotos.
const ramasExistentes = (() => {
  // Primero se pregunta a git (funciona también en worktrees y con referencias empaquetadas).
  try {
    const salida = execFileSync('git', ['-C', raiz, 'for-each-ref', '--format=%(refname)', 'refs/heads', 'refs/remotes/origin'],
      { encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'] });
    const refs = salida.split('\n').map((l) => l.replace(/^refs\/(heads|remotes\/origin)\//, '')).filter(Boolean);
    if (refs.length) return new Set(refs);
  } catch { /* sin git: se leen los archivos de .git */ }
  try {
    const refs = [];
    const recorrer = (dir, prefijo) => {
      if (!existsSync(dir)) return;
      for (const f of readdirSync(dir, { withFileTypes: true })) {
        if (f.isDirectory()) recorrer(join(dir, f.name), `${prefijo}${f.name}/`);
        else refs.push(`${prefijo}${f.name}`);
      }
    };
    recorrer(join(raiz, '.git', 'refs', 'heads'), '');
    recorrer(join(raiz, '.git', 'refs', 'remotes', 'origin'), '');
    const packed = join(raiz, '.git', 'packed-refs');
    if (existsSync(packed)) {
      for (const l of readFileSync(packed, 'utf8').split('\n')) {
        const m = l.match(/refs\/(?:heads|remotes\/origin)\/(\S+)$/);
        if (m) refs.push(m[1]);
      }
    }
    return new Set(refs);
  } catch { return new Set(); }
})();
// El workflow hace checkout con fetch-depth: 0 para ver las ramas de origin.
const hayRama = (s) => ramasExistentes.has(rama(s.numero));
const enlaceRama = (s) => hayRama(s) ? `[\`${rama(s.numero)}\`](${urlRama(s.numero)})` : `\`${rama(s.numero)}\``;

// Lee una meditación: { titulo, cuerpo, referencia }
function meditacion(s) {
  if (!existe(meditacionRuta(s))) return null;
  const texto = readFileSync(join(raiz, meditacionRuta(s)), 'utf8').trim();
  const [primera, ...resto] = texto.split('\n');
  const titulo = primera.replace(/^#\s*/, '').replace(/^Semana \d+ · /, '');
  const ref = (texto.match(/\*\*Lectura:\*\*\s*([^\n]+?)\s*$/m) || [])[1] || '';
  const dim = (texto.match(/\*\*Dimensión del carácter:\*\*\s*([^\n]+?)\s*$/m) || [])[1] || '';
  return { titulo, cuerpo: resto.join('\n').trim(), referencia: ref.replace(/\.$/, ''), dimension: dim.replace(/\.$/, '') };
}

// Reparte los minutos de la sesión según los pesos, en múltiplos de 5.
function repartir(bloques) {
  const suma = bloques.reduce((a, b) => a + b.peso, 0);
  const res = bloques.map((b) => ({ ...b, min: Math.round((b.peso / suma) * minutosTotales / 5) * 5 }));
  res[res.length - 1].min += minutosTotales - res.reduce((a, b) => a + b.min, 0);
  return res;
}

function escribir(ruta, contenido) {
  const abs = join(raiz, ruta);
  const actual = existsSync(abs) ? readFileSync(abs, 'utf8') : null;
  if (actual === contenido) return;
  if (soloRevisar) { desactualizados.push(ruta); return; }
  mkdirSync(dirname(abs), { recursive: true });
  writeFileSync(abs, contenido);
  console.log(`escrito: ${ruta}`);
}

function reemplazarBloque(texto, nombre, contenido) {
  const re = new RegExp(`(<!-- gen:${nombre} -->)[\\s\\S]*?(<!-- /gen:${nombre} -->)`);
  return re.test(texto) ? texto.replace(re, () => `<!-- gen:${nombre} -->\n${contenido}\n<!-- /gen:${nombre} -->`) : texto;
}

const autonomas = `${cal.horasAutonomas} h ${cal.horasAutonomas === 1 ? 'autónoma' : 'autónomas'}`;
const horas = `${cal.duracionSesionHoras} h académicas (${cal.horasTeoria} h teoría + ${cal.horasPractica} h práctica) + ${autonomas}`;

// ---------- Bloques de cada guía ----------
for (const s of cal.semanas) {
  if (!hayGuia(s)) continue;
  const ruta = `docs/curso/sesiones/${guia(s)}`;
  const u = unidad(s.unidad);
  const prev = cal.semanas.find((x) => x.numero === s.numero - 1);
  const desde = s.numero === 1 ? 'ninguna (empiezas desde cero)' : enlaceRama(prev);
  const encabezado = [
    '| Unidad | Semana | Fechas | Rama de inicio | Rama de llegada | Tiempo total |',
    '|---|:---:|---|---|---|---|',
    `| ${u.numero}. ${u.nombre} | ${s.numero} de 16 | ${rango(s)} | ${desde} | ${enlaceRama(s)} | ${horas} |`,
  ].join('\n');

  let acumulado = 0;
  const hh = (m) => `${Math.floor(m / 60)}:${nn(m % 60)}`;
  const filas = repartir(s.evaluacion ? cal.rutaEvaluacion : cal.ruta).map((b) => {
    const d = acumulado; acumulado += b.min;
    return `| ${b.bloque} | ${b.min} min | ${hh(d)} – ${hh(acumulado)} |`;
  });
  const tabla = ['| Bloque | Duración | Reloj |', '|---|:---:|:---:|', ...filas].join('\n');

  const enlaces = hayInteractiva(s) ? [
    '> [!TIP]',
    `> **Explicación interactiva de la semana ${s.numero}:** [ábrela en GitHub Pages](${interactiva(s.numero)})`,
    `> o, si clonaste el repositorio, con doble clic en [\`docs/interactivo/semana-${nn(s.numero)}/index.html\`](../../interactivo/semana-${nn(s.numero)}/index.html).`,
  ].join('\n') : '> [!NOTE]\n> La explicación interactiva de esta semana se publicará pronto.';

  const m = meditacion(s);
  const bloqueMeditacion = m
    ? `## 🙏 Meditación (${cal.minutosMeditacion} min) · ${m.titulo}\n\n${m.cuerpo}\n\n<sub>Esta meditación forma parte de las [16 meditaciones del curso](../../meditaciones.md).</sub>`
    : '';

  let md = readFileSync(join(raiz, ruta), 'utf8');
  md = reemplazarBloque(md, 'encabezado', encabezado);
  md = reemplazarBloque(md, 'meditacion', bloqueMeditacion);
  md = reemplazarBloque(md, 'ruta', tabla);
  md = reemplazarBloque(md, 'enlaces', enlaces);
  escribir(ruta, md);
}

// ---------- Índice del curso ----------
const filasIndice = cal.semanas.map((s) => {
  const g = hayGuia(s);
  const tema = s.evaluacion ? `**${s.tema}**` : s.tema;
  const m = meditacion(s);
  return `| ${s.numero} | U${s.unidad} | ${rango(s)} | ${tema} | ${enlaceRama(s)} | ${g ? `[Guía](sesiones/${guia(s)})` : 'pendiente'} | ${hayInteractiva(s) ? `[Interactiva](${interactiva(s.numero)})` : 'pendiente'} | ${m ? `[${m.titulo}](meditaciones/semana-${nn(s.numero)}.md)` : '—'} |`;
});
const filasSilabo = cal.semanas.map((s) => `| ${s.numero} | ${s.evaluacion ? `**${s.tema}**` : s.tema} | ${s.practica} | ${s.autonoma} |`);

escribir('docs/curso/README.md', `# ${cal.curso} · ${cal.proyecto}

<!-- Archivo generado por curso/generar.mjs a partir de curso/calendario.json. No lo edites a mano. -->

Curso de 16 semanas en el que **evalúas la calidad y la madurez** de un proyecto de software real:
sus procesos con la NTP ISO/IEC 12207 y la ISO/IEC 29110, su producto con la ISO/IEC 25010 y su madurez con CMMI,
hasta auditar su ciclo de vida con el método SCAMPI. El caso guía es el **${cal.proyecto}** que se programó en
Lenguaje de Programación II y se gestionó en Ingeniería de Software I; sus artefactos de auditoría crecen semana a semana.

| Dato | Valor |
|---|---|
| Semestre | ${cal.semestre} (${cal.escuela}, ciclo ${cal.ciclo}) |
| Duración de cada sesión | **${cal.duracionSesionHoras} horas académicas** (${cal.horasTeoria} h teoría + ${cal.horasPractica} h práctica) |
| Trabajo autónomo por semana | ${autonomas} |
| Competencia general | ${cal.competencia} |
| Explicaciones interactivas | [Portada interactiva](${cal.urlPages}interactivo/) |
| Plantillas de artefactos | [Plantillas](../plantillas/README.md) |
| Meditaciones | [Las 16 meditaciones del curso](../meditaciones.md) |

> [!NOTE]
> Las fechas, la duración y la URL de Pages se cambian **solo** en \`curso/calendario.json\`.
> Después ejecuta \`node curso/generar.mjs\` desde la raíz para actualizar este índice, el README, la portada y las guías.

## Cómo se usa

1. Cada semana tiene una **rama** con los artefactos del caso guía tal como quedan al final de esa sesión. Las ramas son acumulativas.
2. Sigue la **guía** de la semana: primero trabajas sobre el caso guía y después aplicas lo mismo a **tu proyecto**.
3. Abre la **explicación interactiva** para recorrer la teoría con diagramas, simuladores y un mini-quiz.

\`\`\`bash
git fetch origin
git switch semana-02            # artefactos del caso guía al final de la semana 2
git diff semana-02 semana-03    # qué artefactos se agregaron o cambiaron en la semana 3
\`\`\`

## Calendario

| Sem | Unidad | Fechas | Tema | Rama | Guía | Explicación | Meditación |
|:---:|:---:|---|---|---|---|---|---|
${filasIndice.join('\n')}

Unidades: ${cal.unidades.map((u) => `U${u.numero} ${u.nombre}`).join(' · ')}.

## Práctica y trabajo autónomo (sílabo)

| Sem | Contenido | Práctica | Actividad autónoma |
|:---:|---|---|---|
${filasSilabo.join('\n')}
`);

// ---------- Índice de meditaciones ----------
const filasMed = cal.semanas.map((s) => {
  const m = meditacion(s);
  return m ? `| ${s.numero} | ${rango(s)} | ${s.tema} | [${m.titulo}](curso/meditaciones/semana-${nn(s.numero)}.md) | ${m.dimension} | ${m.referencia} |` : null;
}).filter(Boolean);

escribir('docs/meditaciones.md', `# Meditaciones del curso

<!-- Archivo generado por curso/generar.mjs. Edita cada meditación en docs/curso/meditaciones/semana-NN.md. -->

Cada sesión empieza con una meditación de ${cal.minutosMeditacion} minutos que conecta el tema de la semana con un principio bíblico,
desde la perspectiva adventista que inspira a la ${cal.universidad}. Es una invitación a pensar el trabajo
profesional como servicio: todos son bienvenidos a participar, preguntar y compartir su propia mirada.

La competencia general del curso es **${cal.competencia}**: firmeza de propósito, ejecución y constancia en el esfuerzo.
Cada meditación trabaja una de esas dimensiones y la conecta con la calidad, la medición, la auditoría o la madurez.

Cada meditación tiene la misma estructura: título, **dimensión del carácter**, **lectura** (solo la referencia: el pasaje se lee en clase
desde la Biblia), idea central del pasaje, reflexión breve, una pregunta para dialogar y una aplicación práctica para la semana.

| Sem | Fechas | Tema | Meditación | Dimensión del carácter | Lectura |
|:---:|---|---|---|---|---|
${filasMed.join('\n')}

> [!TIP]
> Cada meditación aparece también al inicio de su guía de sesión. El texto se edita en un solo lugar,
> \`docs/curso/meditaciones/semana-NN.md\`, y \`node curso/generar.mjs\` lo copia a la guía.
`);

// ---------- Tablas del README raíz y de la portada del sitio ----------
function tablaSemanas(prefijoDocs, interactivaUrl) {
  const filas = cal.semanas.map((s) => {
    const g = hayGuia(s);
    const m = meditacion(s);
    const tema = s.evaluacion ? `**${s.tema}**` : s.tema;
    return `| ${s.numero} | ${rango(s)} | ${tema} | ${enlaceRama(s)} | ${g ? `[Guía](${prefijoDocs}curso/sesiones/${guia(s)})` : 'pendiente'} | ${hayInteractiva(s) ? `[▶ Abrir](${interactivaUrl(s)})` : 'pendiente'} | ${m ? `[${m.titulo}](${prefijoDocs}curso/meditaciones/semana-${nn(s.numero)}.md)` : '—'} |`;
  });
  return ['| Sem | Fechas | Tema | Rama | Guía | Interactiva | Meditación |',
    '|:---:|---|---|---|---|---|---|', ...filas].join('\n');
}
if (existe('README.md')) {
  escribir('README.md', reemplazarBloque(readFileSync(join(raiz, 'README.md'), 'utf8'), 'semanas',
    tablaSemanas('docs/', (s) => interactiva(s.numero))));
}
if (existe('docs/index.md')) {
  escribir('docs/index.md', reemplazarBloque(readFileSync(join(raiz, 'docs/index.md'), 'utf8'), 'semanas',
    tablaSemanas('', (s) => `interactivo/semana-${nn(s.numero)}/index.html`)));
}

// ---------- Menú del sitio (mkdocs.yml) ----------
if (existe('mkdocs.yml')) {
  const lineas = [];
  for (const u of cal.unidades) {
    const items = cal.semanas.filter((s) => s.unidad === u.numero && hayGuia(s));
    if (!items.length) continue;
    lineas.push(`  - "U${u.numero}. ${u.nombre}":`);
    for (const s of items) lineas.push(`      - "S${s.numero} · ${s.tema.replace(/"/g, "'")}": curso/sesiones/${guia(s)}`);
  }
  // Plantillas: todas las páginas .md de docs/plantillas (y subcarpetas), con el título de su primer encabezado.
  const plantillas = [];
  const buscar = (dir) => {
    if (!existe(dir)) return;
    for (const f of readdirSync(join(raiz, dir), { withFileTypes: true }).sort((a, b) => a.name.localeCompare(b.name))) {
      if (f.isDirectory()) buscar(`${dir}/${f.name}`);
      else if (f.name.endsWith('.md') && !(dir === 'docs/plantillas' && f.name === 'README.md')) {
        const t = readFileSync(join(raiz, dir, f.name), 'utf8').match(/^#\s+(.+)$/m);
        plantillas.push({ ruta: `${dir}/${f.name}`.replace(/^docs\//, ''), titulo: (t ? t[1] : f.name).replace(/^Plantilla · /, '') });
      }
    }
  };
  buscar('docs/plantillas');
  lineas.unshift(...['  - Plantillas:', '      - Todas las plantillas: plantillas/README.md',
    ...plantillas.map((x) => `      - "${x.titulo.replace(/"/g, "'")}": ${x.ruta}`)]);
  const meds = cal.semanas.filter((s) => meditacion(s));
  if (meds.length) {
    lineas.push('  - Meditaciones:');
    lineas.push('      - Índice: meditaciones.md');
    for (const s of meds) lineas.push(`      - "S${s.numero} · ${meditacion(s).titulo.replace(/"/g, "'")}": curso/meditaciones/semana-${nn(s.numero)}.md`);
  }
  const yml = readFileSync(join(raiz, 'mkdocs.yml'), 'utf8');
  const re = /(  # gen:nav\n)[\s\S]*?(  # \/gen:nav)/;
  if (re.test(yml)) escribir('mkdocs.yml', yml.replace(re, (_, a, b) => `${a}${lineas.join('\n')}${lineas.length ? '\n' : ''}${b}`));
}

// ---------- Datos para las páginas HTML ----------
const datos = {
  curso: cal.curso, sigla: cal.sigla, proyecto: cal.proyecto, semestre: cal.semestre,
  urlRepo, urlPages: cal.urlPages, unidades: cal.unidades,
  semanas: cal.semanas.map((s) => ({
    numero: s.numero, unidad: s.unidad, fechas: rango(s), tema: s.tema,
    evaluacion: s.evaluacion,
    publicada: hayInteractiva(s),
    tieneGuia: hayGuia(s),
    rama: rama(s.numero),
    guia: `${cal.urlPages}curso/sesiones/${guia(s).replace(/\.md$/, '.html')}`,
    guiaGitHub: `${urlRepo}/blob/main/docs/curso/sesiones/${guia(s)}`,
    meditacion: `${cal.urlPages}curso/meditaciones/semana-${nn(s.numero)}.html`,
  })),
};
escribir('docs/interactivo/assets/calendario.js',
  `// Generado por curso/generar.mjs a partir de curso/calendario.json. No lo edites a mano.\nwindow.CURSO = ${JSON.stringify(datos, null, 2)};\n`);

if (soloRevisar && desactualizados.length) {
  console.error(`Desactualizados (ejecuta node curso/generar.mjs):\n  ${desactualizados.join('\n  ')}`);
  process.exit(1);
}
