// Group D polish (LEAD-ANSWERS 133): lab/s10-sing/probe.mjs with a named checks file in lab/<sid>/polish/ (node lab/s11-your-turn/polish/geom.mjs <sid> <checks.js>).
// Group D: a copy of group A's measuring pass (after the kit's lab/kit-src/probe.mjs): a scene, or the two scenes either side of a
// cut, loaded in Chromium with the film's fonts and the kit, seeked to the times its checks name, and every value
// read from the DOM in screen px compared with its HANDOFFS number (within 2 px unless the check says otherwise).
//
//   $S/bin/heavy node lab/s10-sing/probe.mjs <scene-id>
//
// Reads lab/<scene-id>/probe-checks.js: its first line names the scenes it needs ("// scenes: s02-title s03-promise")
// and it sets window.__probe = { run: async (seek) => rows }, seek(sid, t) seeking that scene's timeline, rows
// [{ at, name, got, want, tol, pass }]. Writes lab/<scene-id>/PROBE.md and probe.json and the harness probe.html.
// One Chromium; run it inside the scratchpad's heavy helper. Playwright and Chromium are the container's.
import { createServer } from 'node:http'
import { existsSync, readFileSync, writeFileSync } from 'node:fs'
import { dirname, extname, join, normalize } from 'node:path'
import { fileURLToPath } from 'node:url'
import { createRequire } from 'node:module'

const HERE = dirname(fileURLToPath(import.meta.url))
const ROOT = join(HERE, '../../..')
const require = createRequire(import.meta.url)
const { chromium } = require(process.env.PW_MODULE || '/opt/node-tools/node_modules/playwright')

const sid = process.argv[2]
if (!sid) { console.error('usage: node lab/s10-sing/probe.mjs <scene-id>'); process.exit(2) }
const out = join(ROOT, 'lab', sid, 'polish')
const checksName = process.argv[3] || 'geom-checks.js'; const checksPath = join(out, checksName)
if (!existsSync(checksPath)) { console.error(`no ${checksPath}`); process.exit(2) }
const checks = readFileSync(checksPath, 'utf8')
const m = checks.match(/^\/\/ scenes:\s*(.+)$/m)
const scenes = m ? m[1].trim().split(/\s+/) : [sid]

const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css', '.ttf': 'font/ttf', '.webm': 'video/webm', '.svg': 'image/svg+xml', '.png': 'image/png', '.json': 'application/json', '.wav': 'audio/wav' }
const server = createServer((req, res) => {
  const p = normalize(decodeURIComponent(req.url.split('?')[0])).replace(/^(\.\.[/\\])+/, '')
  const f = join(ROOT, p)
  if (!f.startsWith(ROOT) || !existsSync(f)) { res.writeHead(404); res.end(); return }
  res.writeHead(200, { 'content-type': TYPES[extname(f)] || 'application/octet-stream' })
  res.end(readFileSync(f))
})
await new Promise((r) => server.listen(0, '127.0.0.1', r))
const port = server.address().port
const scripts = readFileSync(join(ROOT, 'assets/lib/scripts.txt'), 'utf8').split('\n').map((l) => l.trim())
  .filter((l) => l && !l.startsWith('#')).map((p) => `<script src="/${p}"></script>`).join('\n')
const fonts = readFileSync(join(ROOT, 'assets/lib/fonts.css.txt'), 'utf8').replace(/url\('assets\//g, "url('/assets/")
const bodies = scenes.map((s) => {
  const html = readFileSync(join(ROOT, 'compositions', `${s}.html`), 'utf8')
  return html.slice(html.indexOf('<body>') + 6, html.lastIndexOf('</body>')).replace(/src="assets\//g, 'src="/assets/')
}).join('\n')
writeFileSync(join(out, 'geom.html'), `<!doctype html>
<!-- lab/s10-sing/probe.mjs's harness for ${scenes.join(', ')}: the kit, the fonts, the scenes, the checks. -->
<html lang="en"><head><meta charset="UTF-8" />
${scripts}
<link rel="stylesheet" href="/assets/lib/lesson.css" />
<style>
${fonts}
</style></head><body><div id="root">${bodies}</div>
<script src="/lab/s10-sing/probe-lib.js"></script>
<script src="/lab/${sid}/polish/${checksName}"></script></body></html>
`)

const browser = await chromium.launch({ executablePath: process.env.PW_CHROMIUM || '/opt/pw-browsers/chromium-1243/chrome-linux64/chrome', args: ['--autoplay-policy=no-user-gesture-required'] })
const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 })
const errors = []
page.on('pageerror', (e) => errors.push(e.message))
page.on('console', (msg) => { if ((msg.type() === 'error' || msg.type() === 'warning') && !/Failed to load resource/.test(msg.text())) errors.push(`[${msg.type()}] ${msg.text()}`) })
await page.goto(`http://127.0.0.1:${port}/lab/${sid}/polish/geom.html`, { waitUntil: 'load' })
await page.evaluate(async () => {
  await document.fonts.ready
  for (const f of ["600 30px 'Outfit'", "500 30px 'Outfit'", "700 30px 'Outfit'", "500 30px 'JetBrains Mono'", "italic 400 60px 'Instrument Serif'", "400 30px 'Inter'", "600 30px 'Inter'", "400 30px 'Noto Music'"]) await document.fonts.load(f)
  await new Promise((r) => setTimeout(r, 50))
})
const res = await page.evaluate(async () => {
  if (!window.__probe) return { error: 'no window.__probe' }
  const seek = async (sid, t) => {
    const tl = (window.__timelines || {})[sid]
    if (!tl) throw new Error('no timeline ' + sid)
    tl.seek(t, false)
    await new Promise((r) => requestAnimationFrame(() => r()))
  }
  try { return { rows: await window.__probe.run(seek) } } catch (e) { return { error: String(e && e.stack || e) } }
})
await browser.close()
server.close()
if (res.error) { console.error(res.error); for (const e of errors) console.error('console', e); process.exit(2) }
const fmt = (v) => (typeof v === 'number' ? (Math.round(v * 100) / 100).toString() : String(v))
const rows = res.rows.map((r) => {
  const tol = r.tol ?? 2
  const pass = r.pass != null ? !!r.pass : typeof r.want === 'number' ? Math.abs(r.got - r.want) <= tol : String(r.got) === String(r.want)
  return { ...r, tol, pass }
})
const fails = rows.filter((r) => !r.pass)
let md = `# Probe: ${sid}\n\nWritten by \`lab/s10-sing/probe.mjs\` from \`lab/${sid}/probe-checks.js\` (Chromium with the film's fonts; scenes loaded: ${scenes.join(', ')}). `
md += `Each row is a scene seeked to a scene time, a value read from the DOM in screen px after every layer's transform, and the HANDOFFS or board value it must match within the tolerance (2 px unless given).\n\n`
md += `**${rows.length - fails.length} of ${rows.length} pass.**${fails.length ? ' Failures first.' : ''}\n\n`
md += `| At | Check | Measured | Wanted | Tol | Pass |\n| - | - | - | - | - | - |\n`
for (const r of [...fails, ...rows.filter((r) => r.pass)]) md += `| ${fmt(r.at ?? '-')} | ${r.name} | ${fmt(r.got)} | ${fmt(r.want)} | ${r.tol} | ${r.pass ? 'yes' : '**no**'} |\n`
if (errors.length) md += `\n## Console\n\n${errors.map((e) => '- ' + e.replace(/\|/g, '/')).join('\n')}\n`
writeFileSync(join(out, checksName.replace('.js', '.md')), md)
writeFileSync(join(out, checksName.replace('.js', '.json')), JSON.stringify({ rows, errors }, null, 1))
console.log(`${sid}: ${rows.length - fails.length}/${rows.length} pass; ${errors.length} console messages; lab/${sid}/PROBE.md`)
for (const r of fails) console.log('FAIL', fmt(r.at ?? '-'), r.name, '| got', fmt(r.got), '| want', fmt(r.want))
for (const e of errors.slice(0, 20)) console.log('console', e)
process.exit(fails.length ? 1 : 0)
