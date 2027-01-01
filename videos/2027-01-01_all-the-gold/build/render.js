// node render.js shots 1.0 2.5 ...          -> /tmp/em_work/shots/<t>.jpg (looks at single frames)
// node render.js segs <nworkers> [i j ...]   -> renders segments in parallel -> /tmp/em_work/segs/seg_XX.mp4
// node render.js audit                       -> ../text_audit.json (every text draw at 10 fps, without the 3D pictures)
const { chromium } = require('/opt/node-tools/node_modules/playwright'), http = require('http'), fs = require('fs'), path = require('path'), { spawn } = require('child_process');
const WORK = '/tmp/em_work', ARGS = ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--disable-dev-shm-usage'], NSEG = 24;
const serve = () => new Promise(r => { const s = http.createServer((q, a) => { let u = decodeURIComponent(q.url.split('?')[0]); if (u === '/') u = '/index.html'; const f = u.startsWith('/three/') ? '/tmp/three/node_modules' + u : path.join(__dirname, u); if (!fs.existsSync(f)) { a.writeHead(404); return a.end(); } a.writeHead(200, { 'content-type': { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.png': 'image/png', '.jpg': 'image/jpeg', '.hdr': 'application/octet-stream' }[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(a); }).listen(0, '127.0.0.1', () => r(s)); });
async function open(port) { const b = await chromium.launch({ args: ARGS }); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } }); p.on('pageerror', e => console.log('PAGE ERROR', e.message)); p.on('console', m => { if (m.type() === 'error' || m.text().startsWith('LOG')) console.log('CONSOLE', m.text().slice(0, 400)); }); await p.goto(`http://127.0.0.1:${port}/`); await p.waitForFunction('window.READY', null, { timeout: 90000 }); return [b, p]; }
(async () => {
  const mode = process.argv[2], srv = await serve(), port = srv.address().port; fs.mkdirSync(WORK + '/shots', { recursive: true }); fs.mkdirSync(WORK + '/segs', { recursive: true });
  if (mode === 'shots') {
    const ts = process.argv.slice(3).map(Number), n = Math.min(3, ts.length); await Promise.all([...Array(n).keys()].map(async w => { const [b, p] = await open(port); for (let i = w; i < ts.length; i += n) { const t0 = Date.now(), d = await p.evaluate(t => window.grab(t), ts[i]); fs.writeFileSync(`${WORK}/shots/${ts[i].toFixed(2).padStart(6, '0')}.jpg`, Buffer.from(d, 'base64')); console.log(ts[i], Date.now() - t0, 'ms'); } await b.close(); }));
  } else if (mode === 'audit') {
    const [b, p] = await open(port), tot = await p.evaluate('TOTAL'), out = []; for (let t = 0; t < tot; t += 0.1) { const it = await p.evaluate(x => window.audit(x), t); out.push({ t: +t.toFixed(2), items: it }); } fs.writeFileSync(path.join(__dirname, '../text_audit.json'), JSON.stringify(out)); console.log('audited', out.length); await b.close();
  } else if (mode === 'segs') {
    const nw = +process.argv[3], todo = process.argv.length > 4 ? process.argv.slice(4).map(Number) : [...Array(NSEG).keys()]; let done = 0; const T0 = Date.now();
    await Promise.all([...Array(nw).keys()].map(async () => {
      let [b, p] = await open(port); const nf = await p.evaluate('NFRAMES'), fps = await p.evaluate('FPS');
      while (todo.length) {
        const i = todo.shift(), a = Math.floor(i * nf / NSEG), z = Math.floor((i + 1) * nf / NSEG), out = `${WORK}/segs/seg_${String(i).padStart(2, '0')}.mp4`, tmp = out.replace('.mp4', '.part.mp4');
        const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-c:v', 'mjpeg', '-r', String(fps), '-i', '-', '-vf', 'scale=in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '11', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv', tmp], { stdio: ['pipe', 'inherit', 'inherit'] });
        for (let f = a; f < z; f++) { const d = Buffer.from(await p.evaluate(t => window.grab(t), f / fps), 'base64'); if (!ff.stdin.write(d)) await new Promise(r => ff.stdin.once('drain', r)); }
        ff.stdin.end(); await new Promise((r, j) => ff.on('close', c => c ? j(new Error('ffmpeg ' + c)) : r())); fs.renameSync(tmp, out); done++; console.log(`seg ${i} (${a}-${z - 1}) done, ${done} finished, ${((Date.now() - T0) / 1000).toFixed(0)} s`);
        if (done % 8 === 0) { await b.close();[b, p] = await open(port); }
      }
      await b.close();
    }));
  }
  srv.close();
})().catch(e => { console.error(e); process.exit(1); });
