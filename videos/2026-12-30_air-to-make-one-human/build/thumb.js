// Thumbnail (drawn at 1920x1080 by the video engine, saved at 1280x720): the atom human dissolving into air.
import { THREE, W, H, ctx, C, clamp, ramp, ease, lerp, T, scrimX, scrim, glowDisc, vignette, render3D, camAt, tw, line, reel } from './reel.js';
import { G, NP, ELC, S1, S2, S3, S4, cloud, shape } from './world.js';
import { bg, world, cl } from './scenes.js';
reel.frame = v => {
  bg(); glowDisc(1390, 470, 900, 'rgba(60,130,255,.55)', 1); world({});
  const wind = i => { const y = G.P[i * 3 + 1], x = G.P[i * 3]; const hd = y > 1.44 ? 1 : 0; return clamp((x - (hd ? .035 : -.02)) * (hd ? 5.5 : 2.6) + (hd ? .25 : .22) + (S3[i] - .5) * .50); };
  shape(1.7, i => 1, { keep: 0, sz: .0062, color: i => { const c = ELC[G.el[i]], h = G.el[i] === 0, k = h ? .86 : 1.25; return [c[0] * k, c[1] * k, c[2] * k]; } });
  for (let i = 0; i < NP; i++) { const w = wind(i); if (w <= .30) continue; const k = i * 3, e = Math.pow((w - .30) / .70, 1.35) * (S1[i] < .80 ? 1 : .15), r = e * (.25 + 1.0 * S2[i]); cloud.pos[k] += r * 1.05 + .10 * e * Math.sin(i); cloud.pos[k + 1] += r * (.42 * (S4[i] - .30)) + .06 * e * Math.sin(3 * S1[i] * 6 + r * 6); cloud.pos[k + 2] += (S4[i] - .5) * r * .8; cloud.siz[i] *= lerp(1, 1.5, e) * ((G.el[i] === 0 && S4[i] > .45 && e > .12) || (S4[i] > .30 + .7 * (1 - e) && e > .4) ? 0 : 1); cloud.mix[i] = 1 - .85 * Math.min(1, e * 1.6); }
  cl([-.36, 1.50, 1.62], [-.36, 1.385, 0], 34, { bloom: .42, exposure: 1.12 });
  scrimX(0, 1100, .55, 0); vignette(.35);
  T('MADE OF', 545, 410, 218, { stroke: 29 }); T('THIN AIR?', 545, 680, 218, { col: C.gold, stroke: 29, glow: 36, maxw: 1000 });
};
