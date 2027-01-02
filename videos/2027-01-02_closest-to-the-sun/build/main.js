// "Closest to the Sun": Sun and Earth -> 392 Earths in a row -> 100 steps -> two sunbeams -> two halves of the planet -> the orbit race -> the Sahara turns green -> back to frame 0 (loop).
import { THREE, W, H, ctx, TL, LN, C, clamp, ramp, ease, er, lerp, outBack, outCubic, st, en, at, T, tw, pill, panel, rr, line, disc, glowDisc, scrim, vignette, fmt, reel, LOG, hold, project, canvas, camPath, check, cross, rng } from './reel.js';
import * as D from './worlds.js';
const V = (...a) => new THREE.Vector3(...a), DUR = TL.total, cut = k => st(k) - .2, NG = () => window.NOGL;
const off = new OffscreenCanvas(W, H), oc = off.getContext('2d'), of2 = new OffscreenCanvas(W, H), o2 = of2.getContext('2d');
function zoom(t, t0, t1, A, B, dir, cx = W / 2, cy = 960) {                                  // dir +1 = diving in, -1 = pulling out; (cx, cy) = the point the zoom is centred on
  if (t <= t0) return A(t); if (t >= t1) return B(t); if (NG()) { (t < (t0 + t1) / 2 ? A : B)(t); return; }
  const u = ramp(t, t0, t1), e = ease(u); A(t); oc.globalCompositeOperation = 'copy'; oc.drawImage(canvas, 0, 0); oc.globalCompositeOperation = 'source-over'; B(t); o2.globalCompositeOperation = 'copy'; o2.drawImage(canvas, 0, 0);
  const sA = dir > 0 ? Math.pow(3.2, e) : Math.pow(.22, e), sB = dir > 0 ? Math.pow(.42, 1 - e) : Math.pow(2.6, 1 - e), put = (c, s, a) => { ctx.save(); ctx.globalAlpha = a; ctx.translate(cx, cy); ctx.scale(s, s); ctx.translate(-cx, -cy); ctx.drawImage(c, 0, 0); ctx.restore(); };
  ctx.fillStyle = '#03050e'; ctx.fillRect(0, 0, W, H);
  const oval = (src, k) => { const q = new OffscreenCanvas(W, H), g = q.getContext('2d'); g.drawImage(src, 0, 0); g.globalCompositeOperation = 'destination-in'; g.translate(cx, cy); g.scale(W / 2, H / 2); const r = g.createRadialGradient(0, 0, 0, 0, 0, k); r.addColorStop(0, '#000'); r.addColorStop(.55, '#000'); r.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = r; g.fillRect(-4, -4, 8, 8); return q; };      // soft-edged window, so no rectangle ever shows
  if (dir > 0) { const s2 = Math.pow(.42, 1 - ease(u / .72)); put(off, sA, 1); put(oval(of2, u < .72 ? .98 : lerp(.98, 3.4, ramp(u, .72, 1))), s2, clamp((u - .10) / .34)); }
  else { const s1 = Math.pow(.24, ease(ramp(u, .22, 1))), a = 1 - clamp((u - .50) / .42); put(of2, sB, 1); if (a > 0) put(oval(off, lerp(3.2, .96, ramp(u, 0, .22))), s1, a); }                          // the old world keeps its size until its edges are soft, then shrinks away
}

const tG = cut('gap'), tS = cut('steps'), tI = cut('tilt'), tW = cut('twist'), tL = cut('land'), tP = cut('speed'), tD = cut('drift'), tK = cut('lakes'), tO = cut('loop');
let CAM = null; const pj = (x, y, z) => !CAM ? [540, 960] : project(V(x, y, z), CAM);
// ---------- snow in front of the lens (illustration), on a clock that repeats when the video loops
const FL = (() => { const r = rng(8), o = []; for (let i = 0; i < 260; i++) o.push([r(), r(), r(), r()]); return o; })();
const snowfall = (t, a) => { if (NG() || a <= .01) return; ctx.save(); for (const [x, y, z, s] of FL) { const d = .35 + .65 * z * z, yy = ((y + t / DUR * Math.round(4 + 10 * d)) % 1) * (H + 80) - 40, xx = ((x + .03 * Math.sin(6.283 * (t / DUR * 9 + s)) - t / DUR * Math.round(1 + 3 * d) + 40) % 1) * (W + 80) - 40, R = 2 + 9 * d * d; ctx.globalAlpha = a * (.25 + .6 * d) * (R > 8 ? .55 : 1); const g = ctx.createRadialGradient(xx, yy, 0, xx, yy, R); g.addColorStop(0, '#fff'); g.addColorStop(.45, 'rgba(240,247,255,.9)'); g.addColorStop(1, 'rgba(220,235,255,0)'); ctx.fillStyle = g; ctx.fillRect(xx - R, yy - R, 2 * R, 2 * R); } ctx.restore(); };
// ---------- A: u runs 0 (frame 0) -> push in; the last second of the video comes back to u = 0
const base = (t, u, o = {}) => { CAM = D.drawA({ t, sun: [-7.9, 1.5, -7], sr: 6.3, earth: [1.05, -1.35, 0], er: 2.35, lon: -88 - 7 * u, lat: 22, lz: 2.6, p: [lerp(0, .35, u), lerp(0, -.25, u), lerp(17.5, 15.0, u)], q: [lerp(0, .35, u), lerp(0, -.25, u), 0], snow: 1, ...o }); };
function f1(t) { base(t, ease(ramp(t, 0, tG + .5))); scrim(0, 800, .62, 0); scrim(1330, H, 0, .72); snowfall(t, .95); }
function f9(t) { base(t - DUR, 0, { lon: -88, p: [0, 0, lerp(21, 17.5, ease(ramp(t, tO + 1.5, DUR)))], q: [0, 0, 0] }); scrim(0, 800, .62, 0); scrim(1330, H, 0, .72); snowfall(t, .95 * ramp(t, tO + 1.2, DUR - .4)); }
// ---------- B: one Earth, then the whole row
const BK = [[tG - .3, [2.6, 1.0, 5.2], [0, 0, 0]], [tG + 1.2, [4.6, 1.8, 7.6], [0, 0, -5]], [at('gap', 'You') + .1, [9, 4.5, 11], [0, -.5, -11]], [at('gap', 'three hundred') + .4, [60, 62, 60], [0, -8, -70]], [tS - 1.4, [770, 910, 405], [-68, -60, -395]], [tS + 2, [800, 940, 420], [-68, -60, -395]]];
function f2(t) { const [p, q] = camPath(BK, t); CAM = D.drawB(p, q, 42, { n: lerp(.03, 1, Math.pow(ramp(t, at('gap', 'You') - .9, at('gap', 'ninety') + .3), 1.6)), t }); scrim(0, 700, .5, 0); scrim(1360, H, 0, .7); }
// ---------- C: the walk
const zP = t => lerp(100, 96.72, ease(ramp(t, tS + .5, at('steps', 'ninety') + .2)));
const CK = [[tS - .3, [3.4, 3.1, 84], [0, .9, 66]], [at('steps', 'So') - .2, [2.6, 2.3, 81.6], [-.05, .85, 66]], [tI + .4, [1.1, 1.7, 78.6], [0, 1.0, 62]]];
function f3(t) { const [p, q] = camPath(CK, t); CAM = D.drawC(p, q, 46, { z: zP(t), w: ramp(t, tS + .5, at('steps', 'ninety') + .2) }); if (!NG()) { const s = pj(0, .75, 0), b = 1 + .07 * ramp(t, at('steps', 'seven') - .1, at('steps', 'seven') + .8); glowDisc(s[0], s[1], 420 * b, 'rgba(255,140,50,.5)', .6); glowDisc(s[0], s[1], 70 * b, 'rgba(255,200,120,.9)', .6); } scrim(0, 700, .55, 0); scrim(1360, H, 0, .74); }
// ---------- D: two beams
const jA = t => outCubic(ramp(t, tI + .35, tI + 1.1)), nA = t => outCubic(ramp(t, at('tilt', 'low') - .1, at('tilt', 'smears') + .4));
function f4(t) { const u = ramp(t, tI - .3, tW + .3); CAM = D.drawD([lerp(1.4, -.7, u), 9.2, 23.5], [-.15, -.28, 0], 38, { j: jA(t), n: nA(t) }); scrim(0, 640, .55, 0); scrim(1380, H, 0, .74); }
// ---------- E: two halves of the planet
function f5(t) { CAM = D.drawE({ lon: 75 - 5 * (t - 38), hot: ease(ramp(t, at('land', 'half') - .1, at('land', 'land') + .2)), wet: ease(ramp(t, at('land', 'ocean\u2019s'.replace('\u2019', "'")) - .3, at('land', 'turn') + .2)), js: lerp(.9, 1, ease(ramp(t, tW - .1, tW + .8))) * (1 + .07 * hold(t, at('land', 'July') - .1, at('land', 'January') - .2, .4, .4)), ns: lerp(.9, 1, ease(ramp(t, tW - .1, tW + .8))) * (1 + .07 * hold(t, at('land', 'January') - .1, tP + .5, .4, .4)) }); scrim(0, 560, .5, 0); scrim(1440, H, 0, .7); }
// ---------- F: the orbit race. Same clock for both: winter (December 21 to March 20) and summer (June 21 to September 23), moving by Kepler's law
const YR = 365.2596, kep = d => { const M = 2 * Math.PI * d / YR; let Ea = M; for (let i = 0; i < 8; i++) Ea -= (Ea - D.ECC * Math.sin(Ea) - M) / (1 - D.ECC * Math.cos(Ea)); return 2 * Math.atan2(Math.sqrt(1 + D.ECC) * Math.sin(Ea / 2), Math.sqrt(1 - D.ECC) * Math.cos(Ea / 2)); };
const DW = 88.98, DS = 93.66, W0 = -12.24, S0 = 168.48 + 1.0, nuW = d => kep(W0 + d), nuS = d => kep(W0 + 88.98 + 92.74 + d);
const day = t => 93.66 * ramp(t, tP + .55, at('speed', 'shorter') - .5);
function f6(t) { const u = ramp(t, tP - .3, tD + .3), d = day(t); CAM = D.drawF([lerp(-.5, .5, u), 13.2, 8.2], [0, 0, .25], 42, { t, nw: nuW(Math.min(d, DW)), ns: nuS(Math.min(d, DS)) }); scrim(0, 700, .55, 0); scrim(1380, H, 0, .74); }
// ---------- A again: the Sahara from space
const gr = t => ease(ramp(t, at('drift', 'pulled') - .1, at('drift', 'green') + .35));
function f7(t) { const u = ease(ramp(t, tD - .2, at('drift', 'deep') + .6)); CAM = D.drawA({ t, sun: [-60, 10, 60], sr: 1, earth: [0, 0, 0], er: 2.35, lon: lerp(-14, 10, u), lat: 20, roll: 0, L: [-.35, .35, .9], snow: 0, green: gr(t), amb: .05, exp: 1.15, bloom: .28, p: [0, 0, lerp(13.5, 7.3, u)], q: [0, 0, 0], fov: 36 }); scrim(0, 720, .6, 0); scrim(1340, H, 0, .74); }
function f8(t) { if (!NG()) { const s = lerp(1.0, 1.10, ramp(t, tK - .4, tO + 1)), w = W * 1.02 * s, h = w * D.green.height / D.green.width; ctx.drawImage(D.green, W / 2 - w / 2, 1000 - h * .55, w, h); const k = (t - tK) * 1.3; ctx.save(); ctx.globalCompositeOperation = 'lighter'; const r = rng(4); for (let i = 0; i < 60; i++) { const x = r() * W, y = 1070 + r() * 430, a = Math.max(0, Math.sin(k * (1.5 + 2 * r()) + r() * 6.28)); if (y > 1180 && y < 1330 && x > 330 && x < 640) continue; glowDisc(x, y, 9, 'rgba(255,255,255,.9)', .55 * a); } ctx.restore(); } scrim(0, 700, .62, 0); scrim(1340, H, 0, .7); }
// ---------- text
const big = (s, y, size, a, o = {}) => T(s, W / 2, y, size, { a, maxw: 980, stroke: Math.min(18, size / 8), ...o });
const sub = (s, y, size, a, o = {}) => big(s, y, size, a, { wt: 800, col: '#dfe6f7', ...o });
const ICE = '#8fd6ff', HOT = '#ffb03a';
const RG = [['DISTANCE', '+7% SUN', at('steps', 'seven') + .1], ['TILT', '2× SPREAD', at('tilt', 'twice') + .1], ['WHOLE EARTH', '7°F COLDER', at('twist', 'seven') + .1], ['THE SAHARA', 'GREEN', at('drift', 'green')]];
function board(t) { const a = hold(t, tG + .35, DUR - 1.1, .3, .4); if (a <= .004) return; RG.forEach(([n, v, t0], i) => { const x = 154 + i * 257.5, on = t >= t0, p = outBack(ramp(t, t0, t0 + .35)), y = 204, g = i === 3; panel(x - 121, y - 58, 242, 116, { a, r: 22, fill: on ? (g ? 'rgba(10,66,26,.9)' : 'rgba(64,30,4,.9)') : 'rgba(6,10,26,.84)', line: on ? (g ? 'rgba(120,255,150,.95)' : 'rgba(255,176,58,.95)') : 'rgba(150,165,205,.5)', lw: on ? 4 : 2 }); T(n, x, y - 28, 29, { a, wt: 800, stroke: 0, col: on ? '#ffe7ae' : '#aab4d0', maxw: 222 }); T(on ? v : '?', x, y + 22, (on ? 42 : 56) * (on ? .6 + .4 * p : 1), { a, stroke: 0, col: on ? '#fff' : '#8b96b6', maxw: 218 }); }); }
const CH = []; const NUM = [['three million','3 million'],['three hundred and ninety','390'],['a hundred steps','100 steps'],['ninety seven','97'],['seven percent','7%'],['seven degrees','7 degrees'],['five hours','5 hours'],['five days','5 days'],['ten thousand','10,000']], bare = s => s.toLowerCase().replace(/[^a-z0-9']/g, '');
const digits = w => { const o = []; for (let i = 0; i < w.length;) { let hit = null; for (const [k, v] of NUM) { const p = k.split(' '); if (p.every((q, j) => w[i + j] && bare(w[i + j][0]) === q)) { hit = [p.length, v]; break; } } if (!hit) { o.push([...w[i]]); i++; continue; } const last = w[i + hit[0] - 1], tail = (last[0].match(/[.,?!:]+$/) || [''])[0], parts = hit[1].split(' '); parts.forEach((q, j) => o.push([q + (j === parts.length - 1 ? tail : ''), w[i + Math.round(j * (hit[0] - 1) / Math.max(1, parts.length - 1))][1], last[2]])); i += hit[0]; } return o; };
for (const l of TL.lines) { const w = digits(l.words); if (l.key === 'loop') w[w.length - 1][0] += '…'; if (l.key === 'drift') w.find(q => q[0] === 'desert')[0] += '…'; const lim = 20; let c = []; const flush = e => { if (c.length) CH.push({ w: c, a: c[0][1], b: e }); c = []; }; w.forEach((q, i) => { c.push(q); const len = c.map(z => z[0]).join(' ').length, nx = w[i + 1], punct = /[.,?!:]$/.test(q[0]); if (!nx) flush(l.end + .25); else if (/…$/.test(q[0]) || (punct && (c.length > 1 || nx[1] - q[1] > .7)) || len + nx[0].length > lim || c.length >= 5) flush(nx[1]); }); }
function captions(t) { for (const c of CH) { if (t < c.a - .04 || t >= c.b - .04) continue; const size = 66, gap = 20, ws = c.w.map(q => tw(q[0].toUpperCase(), size)), tot = ws.reduce((a, b) => a + b, 0) + gap * (ws.length - 1), k = Math.min(1, 800 / tot); let x = W / 2 - tot * k / 2; const p = .92 + .08 * outBack(ramp(t, c.a - .04, c.a + .14)); c.w.forEach((q, i) => { const on = t >= q[1] - .03, z = ws[i] * k; T(q[0].toUpperCase(), x + z / 2, 1494, size * k * p, { col: on ? '#ffffff' : '#9aa6c6', stroke: 11, group: 'cap' }); x += z + gap * k; }); } }

const arrow = (x0, y0, x1, y1, col, a, lw = 8) => { const d = Math.atan2(y1 - y0, x1 - x0); for (const [c, w] of [[C.ink, lw + 9], [col, lw]]) { line([[x0, y0], [x1, y1]], c, w, a); line([[x1 - 30 * Math.cos(d - .55), y1 - 30 * Math.sin(d - .55)], [x1, y1], [x1 - 30 * Math.cos(d + .55), y1 - 30 * Math.sin(d + .55)]], c, w, a); } };
const hookT = a => { big('CLOSEST TO THE SUN', 268, 96, a, { col: '#ffc24a', glow: 20 }); big('ALL YEAR', 372, 96, a, { col: '#ffc24a', glow: 20 }); };
function over(t) {
  let a, p, q;
  // hook: both halves of the question are on screen in frame 0
  a = 1 - er(t, tG + .0, tG + .25); hookT(a); { const k = 1 + .10 * hold(t, at('hook', 'freezing') - .12, tG, .18, .3); big('SO WHY IS IT', 1268, 74, a, {}); big('FREEZING?', 1372, 150 * k, a, { col: ICE, glow: 26 }); }
  a = hold(t, .6, tG + .2, .3, .2); pill('JAN 2, 2027 · ABOUT 9:30 PM ET', W / 2, 478, 36, 'rgba(8,12,30,.82)', { a, wt: 800 });
  a = hold(t, 1.2, tG + .2, .3, .2); T('sizes and distance not to scale', 760, 1590, 30, { a: a * .9, wt: 700, col: '#c9d2ea', stroke: 5 });
  if (t > DUR - 1.05) { a = er(t, DUR - .7, DUR - .2); hookT(a); big('SO WHY IS IT', 1268, 74, a); big('FREEZING?', 1372, 150, a, { col: ICE, glow: 26 }); }
  // gap
  a = hold(t, tG + .3, at('gap', 'You') - .1, .25, .2); big('3 MILLION MILES', 340, 116, a, { col: HOT, glow: 16 }); sub('closer than in July', 440, 56, a);
  a = hold(t, at('gap', 'You'), tS + .1, .25, .2); { const n = D.NE * lerp(.03, 1, Math.pow(ramp(t, at('gap', 'You') - .9, at('gap', 'ninety') + .3), 1.6)); big(`${Math.min(390, Math.round(n))} EARTHS`, 340, 132, a, { col: ICE, glow: 16 }); sub('drawn to scale', 440, 54, a); }
  a = hold(t, tS - 1.35, tS - .3, .2, .15); p = pj(0, 1, -1); q = pj(0, 1, -2 * D.NE); for (const e of [p, q]) { disc(e[0], e[1], 15, C.ink, a); disc(e[0], e[1], 10, ICE, a); } T('JAN 2', clamp(p[0], 130, 900), p[1] - 62, 50, { a }); T('JULY 5', clamp(q[0], 130, 900), q[1] - 62, 50, { a });
  // steps
  a = hold(t, tS + .35, at('steps', 'So') - .1, .25, .2); { const n = Math.round(zP(t)); big(`STEP ${n}`, 342, 136, a, { col: n < 100 ? HOT : '#fff', glow: 14 }); sub('July = 100 steps from the Sun', 446, 52, a); }
  a = hold(t, tS + .8, tI - .1, .3, .2); p = pj(0, 2.02, 100 * D.ST); if (p[2] < 1 && p[1] > 540) T('JULY', clamp(p[0], 120, 880), p[1] - 20, 46, { a: a * (1 - er(t, at('steps', 'So') + .2, at('steps', 'So') + .6)), col: '#cfe0ff' }); 
  a = hold(t, at('steps', 'So') - .05, tI + .05, .25, .2); big('SUNLIGHT: +7%', 342, 118, a, { col: HOT, glow: 16 }); sub('steps to scale', 446, 46, a);
  // tilt
  a = hold(t, tI + .3, at('tilt', 'and') - .15, .25, .2); big('SAME SUNBEAM', 336, 104, a, { col: HOT, glow: 14 }); sub('New York, noon', 432, 52, a);
  a = hold(t, tI + .7, tW - .3, .3, .2); p = pj(1.9, D.Y0, -1.0); T('JULY', 800, p[1] + 64, 58, { a }); 
  a = hold(t, at('tilt', 'low') + .2, tW - .3, .3, .2); q = pj(1.9, -D.Y0, 5.4); T('JANUARY', 770, pj(0, -D.Y0, 1)[1] - 120, 58, { a, col: ICE });
  a = hold(t, at('tilt', 'twice') - .1, tW - .3, .25, .2); { const y = -D.Y0, z = 3.2 + D.BW / 2 + .35, h = D.BW / 2 / Math.sin(D.AN), k = er(t, at('tilt', 'twice') - .1, at('tilt', 'twice') + .45), P = pj(-h, y, z), Q = pj(h, y, z), M = [lerp(P[0], Q[0], k), lerp(P[1], Q[1], k)]; line([P, M], C.ink, 15, a); line([P, M], '#fff', 7, a); T('2× THE GROUND', P[0] + 215, P[1] + 54, 50, { a: a * k, col: HOT }); const h2 = D.BW / 2 / Math.sin(D.AJ), z2 = -3.2 + D.BW / 2 + .35, P2 = pj(-h2, D.Y0, z2), Q2 = pj(h2, D.Y0, z2); line([P2, Q2], C.ink, 15, a); line([P2, Q2], '#fff', 7, a); }
  a = hold(t, at('tilt', 'the day') - .1, tW + .05, .25, .2); big('5+ HOURS LESS', 336, 112, a, { col: ICE, glow: 14 }); sub('of daylight', 432, 54, a);
  // twist
  a = hold(t, tW + .1, at('twist', 'Right') - .05, .15, .2); big('CASE CLOSED?', 340, 124, a); a = hold(t, at('twist', 'Right'), at('twist', 'Yet') - .05, .2, .2); big('SUMMER DOWN SOUTH', 340, 90, a, { col: HOT, glow: 14 });
  a = hold(t, at('twist', 'Yet'), tL - .0, .25, .2); big('THE WHOLE PLANET', 330, 92, a, {}); sub('average temperature, land + sea', 424, 48, a);
  a = hold(t, tW + .8, tP - .3, .3, .2); p = pj(D.EJ[0], D.EJ[1], 0); q = pj(D.EN[0], D.EN[1], 0); T('JULY', 205, p[1] - 130, 74, { a, col: HOT }); sub2('what the Sun sees', 205, p[1] - 70, a); T('JANUARY', 850, q[1] - 190, 64, { a, col: ICE }); sub2('what the Sun sees', 850, q[1] - 136, a);
  a = hold(t, at('twist', 'average') + .3, tL + .2, .3, .2); T('60.4°F', 205, p[1] + 30, 92, { a }); T('15.8°C', 205, p[1] + 106, 44, { a, wt: 800, col: '#dfe6f7' }); T('53.6°F', 850, q[1] - 50, 92, { a }); T('12.0°C', 850, q[1] + 24, 44, { a, wt: 800, col: '#dfe6f7' });
  a = hold(t, at('land', 'July') - .1, at('land', 'January') - .15, .25, .2); big('MOSTLY LAND HALF'.replace('MOSTLY LAND HALF', 'MOST OF THE LAND'), 336, 100, a, { col: HOT, glow: 14 }); sub('is in the northern half', 432, 52, a); a = hold(t, at('land', 'heats') - .1, tP - .3, .25, .2); T('LAND', 205, p[1] + 24, 62, { a, col: '#ffb03a' }); T('HEATS FAST', 205, p[1] + 88, 50, { a });
  a = hold(t, at('land', 'January') - .05, tP + .05, .25, .2); big('THE OCEAN HALF', 336, 104, a, { col: ICE, glow: 14 }); sub('81% of the south is water', 432, 52, a); a = hold(t, at('land', 'water') - .1, tP - .3, .25, .2); T('WATER', 850, q[1] - 56, 62, { a, col: ICE }); T('WARMS SLOWLY', 850, q[1] + 6, 46, { a });
  // orbit race
  a = hold(t, tP + .15, at('speed', 'so') - .05, .2, .2); big('CLOSER = FASTER', 336, 104, a, { col: HOT, glow: 14 }); sub('+2,200 mph', 432, 54, a);
  a = hold(t, at('speed', 'so') + .0, tD + .05, .25, .2); big('WINTER IS SHORTER', 336, 92, a, { col: ICE, glow: 14 }); sub('send this to someone who hates it', 430, 50, a);
  a = hold(t, tP + .4, tD - .3, .3, .2); { const d = day(t), sg = (f, n, dd, col) => { const P = []; for (let i = 0; i <= 50; i++) P.push(pj(...D.orb(f(n * i / 50)))); line(P, col, 9, a * .35); const Q = []; for (let i = 0; i <= 50; i++) Q.push(pj(...D.orb(f(Math.min(d, n) * i / 50)))); line(Q, col, 13, a); }; const all = []; for (let i = 0; i <= 120; i++) all.push(pj(...D.orb(i / 120 * 6.2832))); line(all, '#7f8db4', 4, a * .6); sg(nuW, DW, d, '#8fd6ff'); sg(nuS, DS, d, '#ffb03a');
    const w = Math.min(d, DW), s = Math.min(d, DS); T('NORTHERN WINTER', 590, 660, 46, { a, col: ICE }); T(`${w >= DW ? '89.0' : w.toFixed(0)} DAYS`, 590, 728, 66, { a, group: 'clock' }); T('NORTHERN SUMMER', 490, 1150, 46, { a, col: HOT }); T(`${s >= DS ? '93.7' : s.toFixed(0)} DAYS`, 490, 1218, 66, { a, group: 'clock' }); if (w >= DW) check(835, 725, 60, '#74f0a2', a, ramp((d - DW) / 1.4, 0, 1)); }
  // Sahara
  a = hold(t, tD + .15, at('drift', 'Ten') - .1, .25, .15); big('THIS DATE DRIFTS', 336, 100, a, {});
  a = hold(t, at('drift', 'Ten') - .12, at('drift', 'That') + .02, .2, .12); big('10,000 YEARS AGO', 336, 106, a, { col: HOT, glow: 14 }); sub('closest in northern summer', 432, 54, a);
  a = hold(t, at('drift', 'That') + .02, at('drift', 'turned') - .1, .2, .15); big('STRONGER SUMMER SUN', 336, 80, a, { col: HOT, glow: 14 }); sub('about 7% more over North Africa', 424, 52, a); { const k = ramp(t, at('drift', 'pulled') - .1, at('drift', 'Sahara') + .5); for (const x of [-.55, .05, .62]) { const P = pj(x, -.62, 2.25), Q = pj(x, lerp(-.62, .12, ease(k)), 2.3); if (k > .02) arrow(P[0], P[1], Q[0], Q[1], '#7fd0ff', a * .95, 10); } if (k > .1) { const P = pj(.33, -.35, 2.3); T('RAIN', P[0], P[1], 56, { a, col: '#8fd6ff' }); } }
  a = hold(t, at('drift', 'turned') - .08, tO + .12, .12, .2); big('THE SAHARA WAS GREEN', 340, 82 * (.85 + .15 * outBack(ramp(t, at('drift', 'turned') - .08, at('drift', 'turned') + .3))), a, { col: '#7df0a0', glow: 18 });
  a = hold(t, tK + .15, tO + .12, .15, .2); big('LAKES · GRASS · HIPPOS', 440, 62, a);
  a = hold(t, tK + .1, tO + 1.05, .2, .2); T('AI ILLUSTRATION', W / 2, 1400, 34, { a: a * .95, wt: 700, col: '#eef3ff', stroke: 7 });
  a = hold(t, tO + .15, DUR - .75, .25, .25); big('YOUR JANUARY:', 332, 72, a); big('FREEZING OR HOT?', 430, 102, a, { col: HOT, glow: 14 }); sub('one word 👇', 524, 52, a);
}
function sub2(s, x, y, a) { T(s, x, y, 34, { a, wt: 700, col: '#dfe6f7' }); }
// ---------- running order: every change of world happens inside a zoom
const SEQ = [[f1, null], [f2, [tG - .25, tG + .45, 1, 640, 1110]], [f3, [tS - .25, tS + .45, 1, 540, 960]], [f4, [tI - .25, tI + .45, 1, 540, 800]], [f5, [tW - .25, tW + .45, -1, 540, 960]], [f6, [tP - .25, tP + .45, -1, 540, 960]], [f7, [tD - .25, tD + .45, 1, 540, 900]], [f8, [tK - .30, tK + .25, 1, 540, 900]], [f9, [tO + 1.0, tO + 1.75, -1, 540, 960]]];
reel.frame = t => { let i = SEQ.length - 1; while (i > 0 && t < SEQ[i][1][0]) i--; ctx.save(); if (i === 0) f1(t); else { const z = SEQ[i][1]; zoom(t, z[0], z[1], SEQ[i - 1][0], SEQ[i][0], z[2], z[3], z[4]); } ctx.restore(); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over'; over(t); board(t); captions(t); };
console.log('LOG', JSON.stringify({ tG, tS, tI, tW, tL, tP, tD, tK, tO, DUR }));
