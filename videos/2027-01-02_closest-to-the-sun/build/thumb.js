// Thumbnail 1080x1920: Sun and snowy Earth.
import { W, H, ctx, T, scrim, reel, rng } from './reel.js';
import * as D from './worlds.js';
reel.frame = () => { D.drawA({ t: 3, sun: [-7.9, 2.0, -7], sr: 6.6, earth: [.55, -1.15, 0], er: 2.75, lon: -92, lat: 24, lz: 2.9, p: [0, 0, 17], q: [0, 0, 0], snow: 1, amb: .06, exp: 1.2, bloom: .6 }); scrim(0, 820, .55, 0); scrim(1420, H, 0, .78);
  const r = rng(8); for (let i = 0; i < 170; i++) { const x = r() * W, y = 500 + r() * 1400, q = 2 + 9 * r() * r(); ctx.globalAlpha = .75; const g = ctx.createRadialGradient(x, y, 0, x, y, q); g.addColorStop(0, '#fff'); g.addColorStop(1, 'rgba(225,238,255,0)'); ctx.fillStyle = g; ctx.fillRect(x - q, y - q, 2 * q, 2 * q); } ctx.globalAlpha = 1;
  T('CLOSEST', W / 2, 330, 190, { col: '#ffc24a', stroke: 26, maxw: 980, glow: 26 }); T('TO THE SUN', W / 2, 500, 160, { col: '#ffc24a', stroke: 26, maxw: 980, glow: 26 });
  T('SO WHY IS IT', W / 2, 1400, 120, { stroke: 24, maxw: 980 }); T('FREEZING?', W / 2, 1572, 196, { col: '#8fd6ff', stroke: 28, maxw: 1000, glow: 30 }); };
