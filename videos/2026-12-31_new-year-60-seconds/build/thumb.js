// Thumbnail 1080x1920: the New Year ball over New York with the monster black hole in the sky (illustration).
import { W, H, ctx, C, T, scrim, vignette, pill, reel } from './reel.js';
import * as D from './worlds.js';
const copy = () => { const c = new OffscreenCanvas(W, H); c.getContext('2d').drawImage(ctx.canvas, 0, 0); return c; };
reel.frame = v => {
  const s = D.ny.s, dome = s.children[0], fog = s.fog; D.drawHole(38, .80); const im = copy(); ctx.fillStyle = '#04040c'; ctx.fillRect(0, 0, W, H); ctx.drawImage(im, -130, -215, W * 1.24, H * 1.24);
  dome.visible = false; s.fog = null; const h = 1, y = D.ballY(h); D.drawNY(1.3, h, [-2.0, y - 3.2, 18.6], [0, y + 4.75, 0], { fov: 40, power: 1.5, bloom: .55, clear: null }); dome.visible = true; s.fog = fog;
  scrim(0, 860, .80, 0); scrim(1500, H, 0, .75); vignette(.30);
  T('60 SECONDS', W / 2, 300, 176, { col: C.gold, stroke: 24, maxw: 1000, glow: 30 }); T('VS THE', W / 2, 462, 140, { stroke: 21 }); T('UNIVERSE', W / 2, 620, 196, { stroke: 26, maxw: 1000 }); pill('THE LAST NUMBER IS CRAZY', W / 2, 758, 46, 'rgba(24,92,156,.95)');
};
