// The running order: each scene covers its own time slot; 0.3 s cross-fades (picture over picture), chapter label and progress bar on top.
import { W, H, ctx, canvas, TL, LN, C, clamp, ramp, ease, st, en, T, pill, rr, reel, LOG } from './reel.js';
import * as A from './scenes.js'; import * as B from './scenes2.js';
const cut = k => st(k) - .28, ORD = [[0, A.hook], [cut('tease'), A.tease], [cut('sorter'), A.sorter], [cut('nit'), A.streetScene], [cut('carb'), A.carb], [cut('cube'), A.cubeScene], [cut('breath'), A.breath], [cut('stop'), A.stop], [cut('miss'), A.miss], [cut('alch'), A.alch], [cut('secret'), A.secret], [cut('bed'), A.bed], [cut('real'), A.real], [cut('cosmic'), A.cosmic], [cut('bill'), A.bill], [cut('bill2'), A.bill2], [cut('asm'), B.asm], [cut('ibm'), B.ibm], [cut('ibm2'), B.ibm2], [cut('law'), B.law], [cut('clone'), B.clone], [cut('cell'), B.cellScene], [cut('plant'), B.plant], [cut('plant2'), B.plant2], [cut('back'), B.back], [cut('decay'), B.decay], [cut('share'), B.share], [cut('ask'), B.ask], [cut('outro'), B.outro], [1e9, null]];
const FADE = .30, old = new OffscreenCanvas(W, H), ox = old.getContext('2d'), CH = TL.lines.filter(l => l.ch).map(l => [l.key === 'hook' ? 0 : l.start - .28, l.ch]);
window.CHAPTERS = CH; window.ORDER = ORD.slice(0, -1).map(([t, f]) => [t, f.name]);
const run = (f, t) => { ctx.save(); f(t); ctx.restore(); ctx.globalAlpha = 1; ctx.globalCompositeOperation = 'source-over'; };
reel.frame = t => {
  let i = 0; while (t >= ORD[i + 1][0]) i++; const u = (t - ORD[i][0]) / FADE, keep = LOG.on;
  if (i > 0 && u < 1) { LOG.on = keep && u < .5; run(ORD[i - 1][1], t); ox.globalCompositeOperation = 'copy'; ox.drawImage(canvas, 0, 0); LOG.on = keep && u >= .5; run(ORD[i][1], t); LOG.on = keep; ctx.globalAlpha = 1 - ease(u); ctx.drawImage(old, 0, 0); ctx.globalAlpha = 1; }
  else run(ORD[i][1], t);
  let c = 0; while (c + 1 < CH.length && t >= CH[c + 1][0]) c++; const k = ease(ramp(t, CH[c][0], CH[c][0] + .3)); if (c > 0) { pill(`${c}  ${CH[c][1]}`, 36, 1036, 25, 'rgba(6,10,28,.78)', { al: 'l', a: .95 * k, wt: 800, col: '#dfe9ff' }); }
  const y = H - 12; ctx.fillStyle = 'rgba(255,255,255,.16)'; ctx.fillRect(0, y, W, 12); ctx.fillStyle = C.gold; ctx.fillRect(0, y, W * clamp(t / TL.total), 12); ctx.fillStyle = '#050814'; for (const [ct] of CH) if (ct > 0) ctx.fillRect(W * ct / TL.total - 2, y, 4, 12);
};
