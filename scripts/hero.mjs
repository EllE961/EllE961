// Render the header scene picture by picture in headless Chrome.
// node scripts/hero.mjs three-folder font.woff2 out-folder width fps [from to | t:seconds,seconds]
import { spawn } from 'node:child_process'
// then: ffmpeg -framerate 24 -i out-folder/%04d.png -c:v libwebp_anim -quality 60 -loop 0 assets/hero.webp (with a rounded mask on the corners)
import { createServer } from 'node:http'
import { mkdirSync, mkdtempSync, readFileSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
const [three, font, out, width, fps, from, to] = process.argv.slice(2)
const W = +width, H = Math.round(W * 0.52)
mkdirSync(out, { recursive: true })
const server = createServer((q, r) => {
  const p = q.url === '/' ? join(import.meta.dirname, 'hero.html') : q.url === '/font.woff2' ? font : q.url.startsWith('/three/') && !q.url.includes('..') ? join(three, q.url.slice(7)) : null
  try { const b = readFileSync(p); r.setHeader('content-type', p.endsWith('.js') ? 'text/javascript' : p.endsWith('.html') ? 'text/html' : 'font/woff2').end(b) } catch { r.writeHead(404).end() }
})
await new Promise(ok => server.listen(0, '127.0.0.1', ok))
const chrome = spawn(process.env.CHROME ?? 'C:/Program Files/Google/Chrome/Application/chrome.exe', ['--headless=new', '--disable-gpu', '--enable-unsafe-swiftshader', '--remote-debugging-port=0', '--hide-scrollbars', `--user-data-dir=${mkdtempSync(join(tmpdir(), 'hero-'))}`, 'about:blank'], { stdio: ['ignore', 'ignore', 'pipe'] })
const port = await new Promise(ok => { let s = ''; chrome.stderr.on('data', d => { s += d; const m = /127\.0\.0\.1:(\d+)/.exec(s); if (m) ok(m[1]) }) })
const tab = (await (await fetch(`http://127.0.0.1:${port}/json`)).json()).find(t => t.type === 'page')
const ws = new WebSocket(tab.webSocketDebuggerUrl), wait = new Map()
let id = 0
await new Promise(ok => { ws.onopen = ok })
ws.onmessage = m => { const d = JSON.parse(m.data); if (d.id) wait.get(d.id)(d.result); else if (d.method === 'Runtime.exceptionThrown') console.log(d.params.exceptionDetails.exception?.description); else if (d.method === 'Runtime.consoleAPICalled') console.log(...d.params.args.map(a => a.value)) }
const send = (method, params = {}) => new Promise(ok => { wait.set(++id, ok); ws.send(JSON.stringify({ id, method, params })) })
const js = async e => (await send('Runtime.evaluate', { expression: e, returnByValue: true, awaitPromise: true })).result?.value
await send('Runtime.enable')
await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: false })
await send('Page.navigate', { url: `http://127.0.0.1:${server.address().port}/` })
for (let i = 0; i < 300 && !(await js('window.ready')); i++) await new Promise(ok => setTimeout(ok, 100))
const length = await js('LENGTH')
const times = from?.startsWith('t:') ? from.slice(2).split(',').map(Number) : Array.from({ length: Math.round(length * fps) }, (_, i) => i / fps)
const t0 = Date.now()
for (let i = from?.startsWith('t:') ? 0 : +(from ?? 0); i < Math.min(times.length, +(to ?? 1e9)); i++) {
  await js(`draw(${times[i]})`)
  const picture = (await send('Page.captureScreenshot'))?.data
  if (!picture) { console.log(`stopped at ${i}`); chrome.kill(); process.exit(1) }
  writeFileSync(join(out, `${String(i).padStart(4, '0')}.png`), Buffer.from(picture, 'base64'))
}
console.log(`${times.length} pictures in the film, ${((Date.now() - t0) / 1000).toFixed(1)} s`)
chrome.kill(); server.close(); process.exit()
