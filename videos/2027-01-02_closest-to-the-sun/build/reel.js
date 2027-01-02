// Small deterministic video engine: Canvas 2D for text and graphics + three.js (WebGL in headless Chromium) for 3D. No Blender.
// Every picture is a pure function of time t (seconds), so frames can be rendered in any order by several browser workers.
import * as THREE from 'three';
export { THREE };
export const W = 1080, H = 1920;
export const canvas = document.getElementById('stage'); canvas.width = W; canvas.height = H;
export const ctx = canvas.getContext('2d', { alpha: false });
export const TL = await (await fetch('timeline.json')).json();
export const LN = Object.fromEntries(TL.lines.map(l => [l.key, l]));
export const C = { white: '#ffffff', gold: '#ffcd5a', cyan: '#5ad7ff', grey: '#c4cce0', red: '#ff6464', green: '#6eeb8c', ink: '#03050e', dim: '#7882a0', H: '#eef4ff', O: '#ff6b63', N: '#6d95ff', C: '#ffbe46', X: '#74f0a2' };
// ---------- time helpers
export const clamp = (x, a = 0, b = 1) => Math.min(Math.max(x, a), b);
export const ramp = (t, a, b) => clamp((t - a) / (b - a || 1e-9));
export const ease = x => { x = clamp(x); return x * x * (3 - 2 * x); };
export const er = (t, a, b) => ease(ramp(t, a, b));
export const outBack = x => { x = clamp(x); const c = 1.35; return 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
export const outCubic = x => 1 - Math.pow(1 - clamp(x), 3);
export const lerp = (a, b, u) => a + (b - a) * u;
export const hold = (t, a, b, fi = 0.25, fo = 0.25) => Math.min(ease(ramp(t, a, a + fi)), 1 - ease(ramp(t, b - fo, b)));
export const st = k => LN[k].start, en = k => LN[k].end;
const nrm = w => w.toLowerCase().replace(/[^a-z0-9]/g, '');
export function at(key, phrase, lead = 0) {                                      // measured start time of a phrase inside a narration line
  const ws = LN[key].words, p = phrase.split(/[\s-]+/).map(nrm).filter(Boolean);
  for (let i = 0; i + p.length <= ws.length; i++) if (p.every((q, j) => nrm(ws[i + j][0]) === q)) return ws[i][1] - lead;
  throw new Error(`phrase not found: ${key} / ${phrase}`);
}
// ---------- text and shapes. Every text call is logged when window.AUDIT is on (overlap, bounds and on-screen time checks).
export const LOG = { on: false, items: [] };
export function font(size, wt = 900) { return `${wt} ${size}px Inter`; }
export function tw(s, size, wt = 900) { ctx.font = font(size, wt); return ctx.measureText(s).width; }
export function T(s, x, y, size, o = {}) {
  const { col = C.white, wt = 900, al = 'c', a = 1, stroke = Math.max(4, size / 9), sc = C.ink, maxw = 0, glow = 0, g = ctx, note = false, group = '' } = o;
  if (a <= 0.004 || !s) return 0;
  g.save(); g.font = font(size, wt); let w = g.measureText(s).width;
  if (maxw && w > maxw) { size = size * maxw / w; g.font = font(size, wt); w = g.measureText(s).width; }
  g.textAlign = al === 'l' ? 'left' : al === 'r' ? 'right' : 'center'; g.textBaseline = 'middle'; g.globalAlpha *= a; g.lineJoin = 'round';
  if (glow) { g.shadowColor = col; g.shadowBlur = glow; }
  if (stroke) { g.strokeStyle = sc; g.lineWidth = stroke * 2 * 0.62; g.strokeText(s, x, y); }
  g.shadowBlur = 0; g.fillStyle = col; g.fillText(s, x, y); g.restore();
  if (LOG.on && g === ctx) { const m = ctx.getTransform(), X = al === 'l' ? x : al === 'r' ? x - w : x - w / 2, e = [X * m.a + m.e, (y - size * 0.40) * m.d + m.f, (X + w) * m.a + m.e, (y + size * 0.40) * m.d + m.f]; LOG.items.push({ s, b: e, a: a * ctx.globalAlpha, size: size * m.d, group }); }
  return w;
}
export function rr(x, y, w, h, r, g = ctx) { g.beginPath(); g.roundRect(x, y, w, h, Math.min(r, w / 2, h / 2)); }
export function pill(s, x, y, size, bg, o = {}) {
  const { col = C.white, al = 'c', a = 1, pad = 1.2, wt = 900 } = o; if (a <= 0.004) return 0;
  const w = tw(s, size, wt) + size * pad, h = size * 1.7, X = al === 'l' ? x : al === 'r' ? x - w : x - w / 2;
  ctx.save(); ctx.globalAlpha *= a; ctx.fillStyle = bg; rr(X, y - h / 2, w, h, h / 2); ctx.fill(); ctx.restore();
  T(s, X + w / 2, y + size * 0.03, size, { col, wt, a, stroke: 0 }); return w;
}
export function panel(x, y, w, h, o = {}) {
  const { a = 1, r = 26, fill = 'rgba(8,12,30,0.80)', line = 'rgba(120,150,220,0.55)', lw = 2, glow = 0 } = o; if (a <= 0.004) return;
  ctx.save(); ctx.globalAlpha *= a; if (glow) { ctx.shadowColor = line; ctx.shadowBlur = glow; } ctx.fillStyle = fill; rr(x, y, w, h, r); ctx.fill(); ctx.shadowBlur = 0; if (line) { ctx.strokeStyle = line; ctx.lineWidth = lw; ctx.stroke(); } ctx.restore();
}
export function line(pts, col, lw = 4, a = 1, dash = null) { if (a <= 0.004 || pts.length < 2) return; ctx.save(); ctx.globalAlpha *= a; ctx.strokeStyle = col; ctx.lineWidth = lw; ctx.lineJoin = ctx.lineCap = 'round'; if (dash) ctx.setLineDash(dash); ctx.beginPath(); pts.forEach((p, i) => i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])); ctx.stroke(); ctx.restore(); }
export function disc(x, y, r, col, a = 1) { if (a <= 0.004 || r <= 0) return; ctx.save(); ctx.globalAlpha *= a; ctx.fillStyle = col; ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.fill(); ctx.restore(); }
export function glowDisc(x, y, r, col, a = 1) { if (a <= 0.004 || r <= 0) return; ctx.save(); ctx.globalAlpha *= a; ctx.globalCompositeOperation = 'lighter'; const g = ctx.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, col); g.addColorStop(1, 'rgba(0,0,0,0)'); ctx.fillStyle = g; ctx.fillRect(x - r, y - r, 2 * r, 2 * r); ctx.restore(); }
export function check(x, y, s, col, a = 1, p = 1) { if (p <= 0) return; const P = [[x - s * .5, y + s * .02], [x - s * .15, y + s * .38], [x + s * .55, y - s * .42]]; let q = P; if (p < .4) q = [P[0], [lerp(P[0][0], P[1][0], p / .4), lerp(P[0][1], P[1][1], p / .4)]]; else if (p < 1) { const u = (p - .4) / .6; q = [P[0], P[1], [lerp(P[1][0], P[2][0], u), lerp(P[1][1], P[2][1], u)]]; } line(q, C.ink, s * .2 + 8, a); line(q, col, s * .2, a); }
export function cross(x, y, s, col, a = 1) { for (const k of [1, -1]) { line([[x - s * .42, y - s * .42 * k], [x + s * .42, y + s * .42 * k]], C.ink, s * .2 + 8, a); line([[x - s * .42, y - s * .42 * k], [x + s * .42, y + s * .42 * k]], col, s * .2, a); } }
export function scrim(y0, y1, a0, a1, col = '2,4,14') { const g = ctx.createLinearGradient(0, y0, 0, y1); g.addColorStop(0, `rgba(${col},${a0})`); g.addColorStop(1, `rgba(${col},${a1})`); ctx.fillStyle = g; ctx.fillRect(0, Math.min(y0, y1), W, Math.abs(y1 - y0)); }
export function scrimX(x0, x1, a0, a1, col = '2,4,14') { const g = ctx.createLinearGradient(x0, 0, x1, 0); g.addColorStop(0, `rgba(${col},${a0})`); g.addColorStop(1, `rgba(${col},${a1})`); ctx.fillStyle = g; ctx.fillRect(Math.min(x0, x1), 0, Math.abs(x1 - x0), H); }
export function vignette(a = 0.5) { const g = ctx.createRadialGradient(W / 2, H / 2, H * .30, W / 2, H / 2, H * .72); g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, `rgba(0,0,4,${a})`); ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); }
export const fmt = n => Math.round(n).toLocaleString('en-US');
// ---------- random numbers (seeded)
export function rng(seed) { let s = seed >>> 0; return () => { s = (s + 0x6D2B79F5) | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
// ---------- WebGL
export const gl = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true, alpha: true, powerPreference: 'high-performance' });
gl.setPixelRatio(1); gl.setSize(W, H, false); gl.shadowMap.enabled = true; gl.shadowMap.type = THREE.PCFSoftShadowMap; gl.toneMapping = THREE.ACESFilmicToneMapping; gl.toneMappingExposure = 1.0;
const b1 = new OffscreenCanvas(270, 480), b1c = b1.getContext('2d'), b2 = new OffscreenCanvas(270, 480), b2c = b2.getContext('2d');
export function render3D(scene, cam, o = {}) {
  const { bloom = 0.35, exposure = 1, clear = null, a = 1, blur = 5, x = 0, y = 0, w = W, h = H, res = 1 } = o;
  if (window.NOGL) return;
  if (gl.userData_res !== res) { gl.setSize(Math.round(W * res), Math.round(H * res), false); gl.userData_res = res; } gl.toneMappingExposure = exposure; if (clear === null) { gl.setClearColor(0, 0); } else gl.setClearColor(clear, 1);
  gl.render(scene, cam); ctx.save(); ctx.globalAlpha *= a; ctx.drawImage(gl.domElement, x, y, w, h);
  if (bloom > 0) { b1c.globalCompositeOperation = 'copy'; b1c.filter = `blur(${blur}px)`; b1c.drawImage(gl.domElement, 0, 0, 270, 480); b1c.filter = 'none'; b2c.globalCompositeOperation = 'copy'; b2c.filter = 'blur(14px)'; b2c.drawImage(b1, 0, 0); b2c.filter = 'none'; ctx.globalCompositeOperation = 'screen'; ctx.globalAlpha = bloom * a; ctx.drawImage(b1, x, y, w, h); ctx.globalAlpha = bloom * 0.8 * a; ctx.drawImage(b2, x, y, w, h); }
  ctx.restore();
}
export function project(v, cam) { const p = v.clone().project(cam); return [(p.x + 1) / 2 * W, (1 - p.y) / 2 * H, p.z]; }
export function camAt(cam, px, py, pz, tx, ty, tz, fov) { cam.position.set(px, py, pz); cam.up.set(0, 1, 0); if (fov && cam.fov !== fov) { cam.fov = fov; } cam.aspect = W / H; cam.updateProjectionMatrix(); cam.lookAt(tx, ty, tz); cam.updateMatrixWorld(true); }
export function camPath(keys, t) {                                               // keys: [t, [px,py,pz], [tx,ty,tz]]; eased, distances interpolated in log space around the target
  let i = 0; while (i < keys.length - 1 && t >= keys[i + 1][0]) i++; if (i >= keys.length - 1) return keys[keys.length - 1].slice(1);
  const [t0, p0, q0] = keys[i], [t1, p1, q1] = keys[i + 1], u = ease(ramp(t, t0, t1)), q = q0.map((v, k) => lerp(v, q1[k], u)), d0 = p0.map((v, k) => v - q0[k]), d1 = p1.map((v, k) => v - q1[k]);
  const r0 = Math.hypot(...d0), r1 = Math.hypot(...d1), r = Math.exp(lerp(Math.log(r0), Math.log(r1), u)), d = d0.map((v, k) => lerp(v / r0, d1[k] / r1, u)), n = Math.hypot(...d); return [d.map((v, k) => q[k] + v / n * r), q];
}
// ---------- main loop hooks
export const reel = { frame: null };
window.draw = t => { ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over'; ctx.filter = 'none'; reel.frame(t); };
window.grab = (t, q = 0.94) => { window.draw(t); const u = canvas.toDataURL('image/jpeg', q); return u.slice(u.indexOf(',') + 1); };
window.audit = t => { LOG.on = true; LOG.items = []; window.NOGL = true; window.draw(t); LOG.on = false; window.NOGL = false; return LOG.items; };
window.TOTAL = TL.total; window.NFRAMES = TL.nframes; window.FPS = TL.fps;
