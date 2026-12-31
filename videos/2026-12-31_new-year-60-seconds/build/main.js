// "What the universe does in the 60 seconds of the New Year ball drop": running order, HUD (real 60-second clock, falling ball, live counters), captions.
import { THREE, W, H, ctx, TL, LN, C, clamp, ramp, ease, er, lerp, outBack, outCubic, st, en, at, T, tw, pill, panel, rr, line, disc, glowDisc, scrim, vignette, fmt, reel, LOG, hold, project, canvas } from './reel.js';
import * as D from './worlds.js';
const T0 = TL.T0, clk = t => t - T0, U = t => clamp(clk(t), 0, 60);                       // U = real seconds since the ball started to move
const DUR = TL.total, cut = k => st(k) - .22;
// ---------------------------------------------------------------- HUD
function clock(t, o = {}) {
  const left = 60 - U(t), s = Math.ceil(left - 1e-6), beat = 1 - ((left % 1) + 1) % 1, hot = left <= 10 && left > 0, big = o.big || 0, pu = left > 0 && left < 60 ? Math.exp(-beat * 6) * (hot ? .10 : .035) : 0, y = lerp(196, 760, big), sz = lerp(170, 388, big) * (1 + pu), a = o.a ?? 1; if (a <= 0) return;
  const lab = `0:${String(s).padStart(2, '0')}`; if (big < .02) panel(W / 2 - 235, 106, 470, 178, { a: .86 * a, r: 40, fill: 'rgba(4,7,20,.78)', line: hot ? 'rgba(255,90,80,.95)' : 'rgba(255,205,90,.85)', lw: 5 });
  T(s === 60 ? '1:00' : lab, W / 2, y, sz, { col: hot ? '#ff6a5e' : C.gold, a, stroke: big > .02 ? 18 : 0, glow: hot ? 34 : 14, group: 'clock' });
}
function rail(t, a = 1) {                                                                 // the pole with the falling ball: a progress bar that is the story itself
  if (a <= 0) return; const x = 50, y0 = 660, y1 = 1390, u = U(t) / 60; line([[x, y0], [x, y1]], 'rgba(255,255,255,.28)', 8, a); line([[x, lerp(y0, y1, u)], [x, y1]], 'rgba(255,205,90,.95)', 8, a); for (let i = 0; i <= 6; i++) line([[x - 15, lerp(y0, y1, i / 6)], [x + 15, lerp(y0, y1, i / 6)]], 'rgba(255,255,255,.55)', 4, a);
  const y = lerp(y0, y1, u); ctx.save(); ctx.globalAlpha *= a; const g = ctx.createRadialGradient(x - 9, y - 10, 2, x, y, 32); g.addColorStop(0, '#fff'); g.addColorStop(.45, '#ffdc8a'); g.addColorStop(1, '#ff7ab0'); ctx.shadowColor = '#ffd27a'; ctx.shadowBlur = 26; ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, 29, 0, 7); ctx.fill(); ctx.shadowBlur = 0; ctx.strokeStyle = 'rgba(20,14,40,.5)'; ctx.lineWidth = 2; for (const k of [-.5, 0, .5]) { ctx.beginPath(); ctx.ellipse(x, y + 29 * k, 29 * Math.sqrt(1 - k * k), 7, 0, 0, 7); ctx.stroke(); } ctx.restore();
}
function fact(t, t0, t1, head, num, sub, o = {}) {                                        // headline + live number + rate line
  const a = hold(t, t0, t1, .16, .16), p = outBack(ramp(t, t0, t0 + .32)); if (a <= .004) return; ctx.save(); ctx.translate(W / 2, 480); ctx.scale(.9 + .1 * p, .9 + .1 * p); ctx.translate(-W / 2, -480);
  T(head, W / 2, 356, 54, { a, maxw: 960 }); T(num, W / 2, 468, o.size || 138, { a, col: o.col || C.gold, stroke: 15, maxw: 960, glow: 18 }); if (sub) T(sub, W / 2, 568, 37, { a, col: '#d5dcf0', wt: 800, maxw: 940 }); ctx.restore();
}
const small = (s, y, a, o = {}) => T(s, W / 2, y, o.size || 31, { a, col: o.col || '#c9d2ea', wt: 700, stroke: 6, maxw: 900 });
// captions: the spoken words, three to five at a time, the current word lit
const CH = []; const TENS = /^(twenty|thirty|forty)$/i, UNIT = /^(one|two|three|four|five|six|seven|eight|nine)\b/i, HY = ws => ws.reduce((o, q) => { const p = o[o.length - 1]; if (p && TENS.test(p[0]) && UNIT.test(q[0])) o[o.length - 1] = [`${p[0]}-${q[0]}`, p[1], q[2]]; else o.push([...q]); return o; }, []);
for (const l of TL.lines) { if (['c3', 'c2', 'c1', 'zero'].includes(l.key)) continue; const w = HY(l.words); let c = []; const flush = e => { if (c.length) CH.push({ k: l.key, w: c, a: c[0][1], b: e }); c = []; }; w.forEach((q, i) => { c.push(q); const len = c.map(z => z[0]).join(' ').length, nx = w[i + 1], punct = /[.,?!:]$/.test(q[0]); if (!nx) flush(l.end + .25); else if ((punct && c.length > 1) || len + nx[0].length > 21 || c.length >= 5) flush(nx[1]); }); }
function captions(t) { for (const c of CH) { if (t < c.a - .04 || t >= c.b - .04) continue; const size = 66, wt = 900, gap = 20, ws = c.w.map(q => tw(q[0].toUpperCase(), size, wt)), tot = ws.reduce((a, b) => a + b, 0) + gap * (ws.length - 1), k = Math.min(1, 940 / tot); let x = W / 2 + 14 - tot * k / 2; const p = .92 + .08 * outBack(ramp(t, c.a - .04, c.a + .14)); c.w.forEach((q, i) => { const on = t >= q[1] - .03, z = ws[i] * k; T(q[0].toUpperCase(), x + z / 2, 1494, size * k * p, { col: on ? '#ffffff' : '#9aa6c6', stroke: 11, group: 'cap' }); x += z + gap * k; }); } }
// ---------------------------------------------------------------- scenes
const h = t => 1 - U(t) / 60;
function hook(t) {
  const w = at('hook', 'Watch'), u = ramp(t, 0, w), y = D.ballY(h(t)), z = lerp(8.6, 13.5, ease(u)); D.drawNY(t + 2, h(t), [-3.4 + 1.1 * u, y - 2.6 + .4 * u, z], [0, y - 1.05, 0], { fov: 36, bloom: .6, power: 1.25 });
  scrim(0, 760, .62, 0); scrim(1300, H, 0, .7);
}
function hookText(t) {
  const w = at('hook', 'Watch'), a = 1 - er(t, w + .14, w + .26), k = 1; T('60 SECONDS.', W / 2, 410, 148, { a: a * k, col: C.gold, stroke: 20, maxw: 1000, glow: 24 }); T('WHAT CAN THE UNIVERSE DO', W / 2, 548, 74, { a, maxw: 990, stroke: 12 }); T('BEFORE THE BALL LANDS?', W / 2, 636, 74, { a, maxw: 990, stroke: 12 });
}
function teaser(t) {                                                                      // four hard cuts while the narrator says "Watch what the universe does before it lands"
  const w = at('hook', 'Watch'), q0 = w + .2, dq = (cut('light') - q0) / 4, q = [q0, q0 + dq, q0 + 2 * dq, q0 + 3 * dq]; if (t < q[1]) { D.drawSun(t * 2 + 4, .50, -.02); } else if (t < q[2]) { D.drawNova(t, 30 + t, 60, (t - q[1]) + .15); } else if (t < q[3]) { D.drawHole(t * 1.5, .62); } else { const y = D.ballY(h(t)); D.drawNY(t + 2, h(t), [4.5, y + 5, 24], [0, y - 3.6, 0], { fov: 40, power: 1.2 }); }
  scrim(0, 520, .5, 0); scrim(1300, H, 0, .6);
}
function light(t) {                                                                       // true sizes, true distance (thousands of km); the pulse needs 1.28 s, shown at real speed
  const go = at('light', 'one'), arr = go + (new THREE.Vector3(384.4, 0, 0).distanceTo(D.NYC) - 1.74) / 299.792458, u = ramp(t, cut('light'), go), v = ease(ramp(t, go, arr)), f = ramp(t, arr, cut('light2') + .3);
  const px = t >= go && t < arr ? 299.792458 * (t - go) : null, rot = .80 + .012 * t; let p, q;
  if (t < go) { p = [2 + 2 * u, 6.2, 24 - 3 * u]; q = [3.2, 1.3, 0]; } else { const f1 = er(v, .0, .12); if (ramp(t, go, arr) < .72) { p = [lerp(4, px - 9, f1), lerp(6.2, 6, f1), lerp(21, 15, f1)]; q = [lerp(3.2, px + 3, f1), lerp(1.3, 2, f1), 0]; } else { const g = ramp(t, go + .92, cut('light2')); p = [370.5 + 1.6 * g, 1.0, 3.4]; q = [384.4, .30, 0]; } }
  const cam = D.drawEM(p, q, 34, px, { rot, r: .34, tail: 26, flash: t >= arr ? 13 * Math.exp(-(t - arr) * 1.15) : 0, exp: 1.2 }); if (!window.NOGL && px !== null) { const s = project(D.em.p.position, cam); D.spark(s[0], s[1], 300, 1); }
  if (!window.NOGL && t >= arr) { const s = project(new THREE.Vector3(384.4 - 1.66, .35, .30), cam); D.spark(s[0], s[1], 520, Math.exp(-(t - arr) * 2.6)); } if (!window.NOGL && t < go) { const s = project(D.NYC, cam), k = er(t, cut('light') + .1, go); D.spark(s[0], s[1], 120 + 150 * k, .5 + .5 * k); T('NEW YORK', s[0] - 40, s[1] + 74, 34, { wt: 800, a: k, stroke: 7 }); }
  scrim(0, 700, .72, 0); scrim(1120, H, 0, .82);
  // to-scale strip
  const a = er(t, cut('light'), cut('light') + .3), x0 = 150, x1 = 950, y = 1290, k = (x1 - x0) / 384.4; line([[x0, y], [x1, y]], 'rgba(255,255,255,.35)', 3, a, [6, 10]); const e = clamp((t - go) / 1.2822); if (t > go) line([[x0, y], [lerp(x0, x1, e), y]], C.gold, 7, a); disc(x0, y, 6.371 * k, '#4aa2ff', a); disc(x1, y, 1.737 * k, '#ffffff', a); if (t > go) { glowDisc(lerp(x0, x1, e), y, 46, 'rgba(255,220,130,.95)', a); disc(lerp(x0, x1, e), y, 9, '#fff', a); }
  T('EARTH', x0, y - 52, 34, { a, wt: 800 }); T('MOON', x1, y - 52, 34, { a, wt: 800 }); T(`${(1.2822 * e).toFixed(2)} s`, W / 2, y - 58, 58, { a, col: C.gold }); T('REAL SPEED · SIZES AND DISTANCE TO SCALE', W / 2, y + 62, 32, { a, wt: 700, col: '#c9d2ea', stroke: 6 });
}
function light2(t) {
  D.drawEM([-4, 5, 40], [0, -.6, 0], 34, null, { rot: -.05 + .03 * (t - cut('light2')), exp: 1.35 }); scrim(0, 800, .72, 0); scrim(1050, H, 0, .8);
  const s0 = cut('light2'), a = er(t, s0, s0 + .25), g = ease(ramp(t, at('light2', 'Forty'), at('light2', 'farther') + .35)), n = 47, y = 1230, X0 = 110, dx = 860 / n; for (let i = 0; i < n; i++) { const on = g * 46.8 > i, w = Math.min(1, g * 46.8 - i); rr(X0 + i * dx + 2, y - 60, dx - 5, 120, 4); ctx.save(); ctx.globalAlpha *= a; ctx.fillStyle = 'rgba(255,255,255,.13)'; ctx.fill(); if (on) { ctx.fillStyle = i ? C.gold : '#ffffff'; rr(X0 + i * dx + 2, y - 60, (dx - 5) * w, 120, 4); ctx.fill(); } ctx.restore(); }
  T(`${Math.round(46.8 * g)}× FARTHER`, W / 2 + 10, y - 136, 84, { a, col: '#fff', maxw: 860 }); rr(W / 2 - 168, y + 84, 13, 48, 4); ctx.save(); ctx.globalAlpha *= a; ctx.fillStyle = C.gold; ctx.fill(); ctx.restore(); T('= EARTH→MOON', W / 2 + 26, y + 109, 40, { a, wt: 800, col: '#dfe6f7', stroke: 7 });
}
function bloodS(t) { D.drawBlood(t); vignette(.55); scrim(0, 720, .66, 0); scrim(1280, H, 0, .7); }
function ghostS(t) {                                                                       // at New York's midnight the Sun is 72 degrees below the horizon, so its neutrinos come up through the planet
  const s = cut('ghost'); D.drawGhost(t, -.35 + .10 * (t - s)); const y0 = window.NOGL ? 1610 : project(new THREE.Vector3(0, 0, 0), D.ghost.cam)[1] - 6;
  if (!window.NOGL) { glowDisc(330, 2060, 980, 'rgba(255,170,70,.60)', 1); const g = ctx.createLinearGradient(0, y0, 0, H); g.addColorStop(0, 'rgba(70,150,255,.62)'); g.addColorStop(.10, 'rgba(30,80,170,.48)'); g.addColorStop(1, 'rgba(10,24,60,.35)'); ctx.save(); ctx.beginPath(); ctx.arc(W / 2, y0 + 2300, 2300, 0, 7); ctx.fillStyle = g; ctx.fill(); ctx.strokeStyle = 'rgba(150,210,255,.85)'; ctx.lineWidth = 4; ctx.stroke(); ctx.restore(); }
  scrim(0, 640, .55, 0); scrim(1270, 1440, 0, .5); scrim(1440, 1610, .5, 0); small('AT MIDNIGHT: FROM THE SUN, UP THROUGH THE EARTH', 1400, hold(t, s + .1, cut('baby')), { col: '#ffdf9e', size: 32 });
}
function babyS(t) { const s = cut('baby'), u = U(t); D.drawBirth(t, 0, i => u - (i + .35) / (252 / 60), -2.75 + .16 * (t - s), 5.6 - .06 * (t - s)); scrim(0, 700, .6, 0); scrim(1280, H, 0, .7); small('EACH LIGHT = ONE BABY SINCE THE BALL STARTED MOVING', 1400, hold(t, s + .1, cut('tease')), { size: 31 }); }
function teaseS(t) {
  const s = cut('tease'), y = D.ballY(h(t)); D.drawNY(t + 2, h(t), [7 - .5 * (t - s), y + 1.4, 19], [0, y - 1.6, 0], { fov: 38, power: 1.15 }); scrim(0, 700, .5, 0); scrim(980, H, 0, .85); const a = hold(t, at('tease', 'The') - .1, cut('spin'), .15, .1), k = outBack(ramp(t, at('tease', 'The') - .1, at('tease', 'The') + .3));
  if (a > 0) { ctx.save(); ctx.translate(W / 2, 1230); ctx.scale(k, k); ctx.translate(-W / 2, -1230); panel(W / 2 - 430, 1122, 860, 216, { a, r: 36, line: C.gold, lw: 5, fill: 'rgba(10,10,28,.90)' }); T('AT ZERO:', W / 2, 1172, 40, { a, wt: 800, col: '#d5dcf0', stroke: 0 }); T('??,???,??? YEARS', W / 2, 1262, 78, { a, col: C.gold, stroke: 0, maxw: 800 }); ctx.restore(); }
}
function spinS(t) {
  const s = cut('spin'), u = U(t), z = lerp(10.41, 9.70, ease(ramp(t, s, cut('hole')))); D.drawPulsar(u, z); scrim(0, 700, .6, 0); scrim(1240, H, 0, .75); const a = hold(t, s + .3, cut('hole') - .02), y = 1292;
  const d = Math.hypot(z, 1.4), w = Math.tan(Math.asin(1 / d)) / Math.tan(17 * Math.PI / 180) * H / 2;      // the bracket is exactly as wide as the star on screen and follows the zoom
  line([[W / 2 - w, y], [W / 2 + w, y]], '#fff', 5, a); for (const q of [-w, w]) line([[W / 2 + q, y - 16], [W / 2 + q, y + 16]], '#fff', 5, a); T('NO MORE THAN 20 MILES WIDE', W / 2, y + 50, 40, { a, wt: 800, maxw: 800 }); small('716 SPINS A SECOND · SHOWN 716× SLOWER', y + 108, a);
}
const EA = (() => { const c = new OffscreenCanvas(160, 160), g = c.getContext('2d'); return { c, g, ok: 0 }; })();
function earthIcon(x, y, r, a) { if (a <= 0 || r < .6) return; const g = ctx.createRadialGradient(x - r * .4, y - r * .4, r * .1, x, y, r); g.addColorStop(0, '#bfe6ff'); g.addColorStop(.45, '#3d8be8'); g.addColorStop(1, '#0a2a66'); ctx.save(); ctx.globalAlpha *= a; ctx.shadowColor = '#5ab4ff'; ctx.shadowBlur = r * .8; ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.fill(); ctx.shadowBlur = 0; ctx.clip(); ctx.fillStyle = 'rgba(80,190,110,.95)'; for (const [dx, dy, a1, b1, q] of [[-.35, -.25, .42, .26, .5], [.1, .35, .24, .38, -.3], [.52, -.18, .3, .34, .2]]) { ctx.beginPath(); ctx.ellipse(x + dx * r, y + dy * r, a1 * r, b1 * r, q, 0, 7); ctx.fill(); } ctx.restore(); }
function holeS(t) {
  const s = cut('hole'), u = U(t), rate = 212 / 60; D.drawHole(t, lerp(.92, .78, ease(ramp(t, s, cut('nova'))))); const cx = W / 2, cy = 1056;
  if (!window.NOGL) for (let k = Math.floor((u - 2.4) * rate); k <= Math.floor(u * rate) + 0; k++) { if (k < 0) continue; const age = u - k / rate, q = age / 2.4; if (q < 0 || q >= 1) continue; const an = k * 2.4 + 5.2 * Math.pow(q, 1.6), R = 660 * Math.pow(1 - q, .75) + 60, x = cx + R * Math.cos(an) * .92, y = cy + R * Math.sin(an) * .55 - R * Math.cos(an) * .22; earthIcon(x, y, 30 * Math.pow(1 - q, .6) + 1.5, Math.min(1, q * 6) * (q > .9 ? (1 - q) * 10 : 1)); }
  scrim(0, 720, .62, 0); scrim(1300, H, 0, .75); const z = at('hole', 'And'); small('ILLUSTRATION: IT SWALLOWS GAS, NOT PLANETS', 1412, hold(t, s + .1, cut('nova'))); T('12,000,000,000 YEARS AGO', W / 2 + 10, 1336, 60, { a: hold(t, z + .15, cut('nova'), .2, .1), col: C.cyan, maxw: 880 });
}
function novaS(t) { const s = cut('nova'); D.drawNova(t, U(t), 35, t - (at('nova', 'explode') - .05)); scrim(0, 700, .6, 0); scrim(1290, H, 0, .7); small('EACH FLASH = ONE EXPLODING STAR (ILLUSTRATION)', 1400, hold(t, s + .1, cut('sun'))); }
function sunS(t) {
  const s = cut('sun'), v = ease(ramp(t, s, s + 2.6)), y1 = -.055; D.drawSun(t, lerp(.62, .36, v), lerp(-.10, y1, v)); scrim(0, 760, .62, 0); scrim(1330, H, 0, .8); const a = hold(t, s + 2.4, T0 + 56.9, .3, .1), R = .36 * H / 2, cy = H / 2 - y1 * H / 2; const ex = 926, ey = 1330, r = R / 109.2; disc(ex, ey, r, '#8fd0ff', a); ctx.save(); ctx.globalAlpha *= a; ctx.strokeStyle = '#fff'; ctx.lineWidth = 3; ctx.beginPath(); ctx.arc(ex, ey, 20, 0, 7); ctx.stroke(); ctx.restore(); T('EARTH, SAME SCALE', ex - 34, ey, 33, { a, al: 'r', wt: 800, stroke: 7 });
}
function drop(t) {                                                                        // 3, 2, 1: the ball reaches the bottom of the pole
  const u = U(t), y = D.ballY(h(t)); D.drawNY(t + 2, h(t), [-4.2 + .5 * (u - 57), y + .2, 13.2 - .9 * (u - 57)], [0, y - .6, 0], { fov: 40, power: 1.35 }); scrim(0, 700, .55, 0); vignette(.5); const n = Math.ceil(60 - u - 1e-6), f = 1 - ((60 - u) % 1 + 1) % 1, k = 1 + .55 * Math.exp(-f * 9); if (n > 0 && n <= 3) T(String(n), W / 2, 960, 620 * k, { col: '#fff', stroke: 46, glow: 60, a: Math.min(1, 1.25 - .5 * f), group: 'big' });
}
const FW = [...Array(16)].map((_, i) => ({ t: i < 4 ? .02 + i * .07 : .35 + (i - 4) * .36, x: [260, 820, 540, 170, 910, 400, 700, 230, 860, 560, 140, 760, 330, 930, 500, 250][i], y: [640, 560, 430, 900, 880, 700, 480, 520, 700, 820, 660, 900, 440, 520, 640, 820][i], c: ['#ffd36a', '#ff6fae', '#6fd3ff', '#8affc4', '#ffffff'][i % 5] }));
function fireworks(a0) { if (window.NOGL) return; ctx.save(); ctx.globalCompositeOperation = 'lighter'; ctx.lineCap = 'round'; for (const f of FW) { const a = a0 - f.t; if (a <= 0 || a > 2) continue; const e = 1 - Math.exp(-a * 3.2), fade = Math.exp(-a * 1.7); glowDisc(f.x, f.y, 340 * Math.exp(-a * 5) + 60, f.c, Math.exp(-a * 5) * .9); for (let i = 0; i < 64; i++) { const g = i * 2.39996, r = 250 * Math.sqrt((i + .5) / 64) * e + 4, r2 = r * (.82 - .1 * a), dy = 60 * a * a; ctx.strokeStyle = f.c; ctx.globalAlpha = fade * (.5 + .5 * Math.sin(i * 7 + a * 24) ** 2); ctx.lineWidth = 5 * fade + 1; ctx.beginPath(); ctx.moveTo(f.x + r2 * Math.cos(g), f.y + r2 * Math.sin(g) + dy * .8); ctx.lineTo(f.x + r * Math.cos(g), f.y + r * Math.sin(g) + dy); ctx.stroke(); } } ctx.restore(); }
function party(t) {
  const Z = T0 + 60, a0 = t - Z, y = D.ballY(0), up = ease(ramp(t, DUR - 1.75, DUR - .12)), hh = lerp(0, 1, up), yb = lerp(D.ballY(0), D.ballY(1), up);      // the last 1.6 s: the camera rides up the pole to the next ball (loops into frame 0)
  D.drawNY(t + 2, hh, [lerp(-2.4, -3.4, up) + .1 * a0 * (1 - up), yb - lerp(-.4, 2.6, up), lerp(12.6, 8.6, up)], [0, yb - lerp(-1.2, 1.05, up), 0], { fov: lerp(42, 36, up), confetti: up < .55 ? Math.max(a0, .001) : 0, power: 1.4, bloom: .65 }); fireworks(a0 * 1); scrim(0, 760, .5, 0); scrim(1200, H, 0, .7);
  if (a0 < .5) { ctx.fillStyle = `rgba(255,250,235,${.9 * Math.exp(-a0 * 9)})`; ctx.fillRect(0, 0, W, H); }
}
function partyText(t) {
  const Z = T0 + 60, a = hold(t, Z, st('ask') - .06, .05, .15), k = outBack(ramp(t, Z, Z + .35)); if (a > .004) { T('HAPPY', W / 2, 700, 200 * k, { a, stroke: 26 }); T('NEW YEAR', W / 2, 900, 200 * k, { a, col: C.gold, stroke: 26, maxw: 1000, glow: 30 }); }
  const s = st('ask') - .06, b = hold(t, s, DUR - 1.1, .2, .3); if (b > .004) { T('WHICH ONE BLEW', W / 2, 372, 96, { a: b, maxw: 980, stroke: 14 }); T('YOUR MIND?', W / 2, 478, 96, { a: b, col: C.gold, stroke: 14 }); const L = [['LIGHT', '11 million miles'], ['BLOOD', '≈120 million red cells'], ['GHOSTS', '1,000s of trillions'], ['BABIES', '≈250 born'], ['SPIN', '≈43,000 turns'], ['BLACK HOLE', '≈200 Earths'], ['STARS', '≈2,000 explode'], ['SUN', '35+ million years']]; L.forEach(([n, v], i) => { const e = outBack(ramp(t, s + .1 + i * .05, s + .4 + i * .05)) , x = i % 2 ? 772 : 316, y = 640 + Math.floor(i / 2) * 176; if (e <= .01) return; ctx.save(); ctx.translate(x, y); ctx.scale(e, e); ctx.translate(-x, -y); panel(x - 214, y - 74, 428, 148, { a: b, r: 26, fill: 'rgba(6,9,26,.86)', line: 'rgba(255,205,90,.7)', lw: 3 }); T(n, x, y - 24, 54, { a: b, stroke: 0, maxw: 380 }); T(v, x, y + 34, 38, { a: b, stroke: 0, col: C.gold, wt: 800, maxw: 390 }); ctx.restore(); }); T('ONE WORD IN THE COMMENTS', W / 2, 1364, 44, { a: b, wt: 800, col: '#fff', stroke: 9 }); }
}
// ---------------------------------------------------------------- running order
const ORD = [[0, hook], [at('hook', 'Watch') + .2, teaser], [cut('light'), light], [cut('light2'), light2], [cut('blood'), bloodS], [cut('ghost'), ghostS], [cut('baby'), babyS], [cut('tease'), teaseS], [cut('spin'), spinS], [cut('hole'), holeS], [cut('nova'), novaS], [cut('sun'), sunS], [T0 + 57, drop], [T0 + 60, party], [1e9, null]];
window.ORDER = ORD.slice(0, -1).map(([t, f]) => [t, f.name]);
const big = n => { const e = Math.floor(n); return e.toLocaleString('en-US'); };
reel.frame = t => {
  let i = 0; while (t >= ORD[i + 1][0]) i++; ctx.save(); ORD[i][1](t); ctx.restore(); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over';
  const u = U(t), f = (k, k2) => [cut(k) + .02, cut(k2)];
  if (t < at('hook', 'Watch') + .3) hookText(t);
  fact(t, cut('light') + .02, cut('blood'), 'LIGHT HAS ALREADY GONE', `${(Math.floor(u * 186282.397 / 1e5) / 10).toFixed(1)} MILLION MILES`, 'SINCE THE BALL STARTED MOVING', { size: 118 });
  fact(t, ...f('blood', 'ghost'), 'NEW RED BLOOD CELLS IN YOUR BODY', big(u * 2e6), 'ABOUT 2 MILLION EVERY SECOND · 120 MILLION BY ZERO');
  fact(t, ...f('ghost', 'baby'), 'NEUTRINOS THROUGH YOUR BODY', `${big(u * 100)} TRILLION`, 'ABOUT 100 TRILLION EVERY SECOND', { col: C.cyan });
  fact(t, ...f('baby', 'tease'), 'BABIES BORN SO FAR', big(u * 252 / 60), 'ABOUT 4 EVERY SECOND · 250 BY ZERO');
  fact(t, ...f('spin', 'hole'), 'THE FASTEST-SPINNING STAR KNOWN', `${big(u * 716.35)} SPINS`, 'ALMOST 43,000 BY ZERO', { col: C.cyan });
  fact(t, ...f('hole', 'nova'), "EARTHS' WORTH OF GAS SWALLOWED", big(u * 212 / 60), 'BLACK HOLE J0529-4351 · ABOUT 200 BY ZERO');
  fact(t, ...f('nova', 'sun'), 'STARS THAT JUST EXPLODED', `≈ ${big(Math.floor(u * 35 / 10) * 10)}`, 'ROUGH ESTIMATE FOR THE WHOLE VISIBLE UNIVERSE');
  const sy = at('sun', 'energy'); fact(t, cut('sun') + .02, sy - .1, 'AND THE WINNER IS...', 'OUR SUN', '', { size: 170 });
  fact(t, sy - .1, T0 + 57, "THE SUN'S ENERGY COULD POWER HUMANITY FOR", `≈${big(u * 382.8e24 / 600e18 / 1000)},${String(Math.floor(u * 382.8e24 / 600e18) % 1000).padStart(3, '0')}`, "YEARS, AT TODAY'S RATE OF USE", { size: 160 });
  if (t >= T0 + 60) partyText(t);
  const tz = cut('tease'), cb = t >= tz && t < cut('spin') ? ease(ramp(t, tz, tz + .3)) * (1 - ease(ramp(t, at('tease', 'The') + 1.4, cut('spin')))) : 0;
  const end = t >= T0 + 60; if (!end) { if (t < T0 + 57) clock(t, { big: cb }); rail(t, t < T0 + 57 ? er(t, at('hook', 'Watch'), at('hook', 'Watch') + .2) : 0); } else if (t > DUR - 1.5) { const a = er(t, DUR - 1.5, DUR - 1.1); panel(W / 2 - 235, 106, 470, 178, { a: .86 * a, r: 40, fill: 'rgba(4,7,20,.78)', line: 'rgba(255,205,90,.85)', lw: 5 }); T('1:00', W / 2, 196, 170, { a, col: C.gold, stroke: 0, glow: 14 }); }
  captions(t);
};
