// Thumbnail 1080x1920: the cube of all mined gold (to scale) in the stadium, people at its foot.
import { W, H, ctx, C, T, scrim, vignette, pill, line, disc, reel, project, THREE, glowDisc } from './reel.js';
import * as D from './worlds.js';
reel.frame = v => {
  D.field.ppl[0].position.set(27.2, 0, 41.6); D.field.ppl[1].position.set(3, 0, 41); D.field.ppl[2].position.set(15, 0, 43.5); D.field.ppl[3].position.set(33, 0, 36); D.field.ppl[0].rotation.y = -2.2;
  const cm = D.field.cu.material; cm.emissive.set('#8a5600'); cm.emissiveIntensity = .34; cm.envMapIntensity = 1.3; cm.envMapRotation.set(0, 2.14, 0);
  const cam = D.drawField([54.5, 2.6, 86], [11.6, 13.2, 24.4], 48, { bloom: .5, exp: 1.12 }), p = project(new THREE.Vector3(27.2, 1.75, 41.6), cam);
  scrim(0, 760, .72, 0); scrim(1500, H, 0, .78); vignette(.25);
  T('ALL THE GOLD', W / 2, 322, 140, { col: C.gold, stroke: 24, maxw: 1010, glow: 30 }); T('EVER MINED', W / 2, 472, 150, { stroke: 24, maxw: 1000 });
  line([[p[0] + 78, p[1] + 112], [p[0] + 14, p[1] + 60]], C.ink, 22); line([[p[0] + 78, p[1] + 112], [p[0] + 14, p[1] + 60]], '#fff', 11); T('YOU', p[0] + 168, p[1] + 122, 84, { stroke: 15 });
  T('YOUR SHARE?', W / 2, 1596, 132, { col: '#7df0a0', stroke: 24, glow: 24, maxw: 1000 });
};
