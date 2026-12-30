"""MakeHuman base mesh (CC0) -> standing adult, arms lowered, body group only. Writes human.obj-like npz: V (m, feet at y=0, 1.75 m tall), F (triangles), N."""
import json, numpy as np
V = []; F = []; g = None
for l in open('/tmp/mh/base.obj'):
    if l.startswith('v '): V.append([float(x) for x in l.split()[1:4]])
    elif l.startswith('g '): g = l.split()[1]
    elif l.startswith('f ') and g == 'body':
        q = [int(p.split('/')[0]) - 1 for p in l.split()[1:]]
        for i in range(1, len(q) - 1): F.append([q[0], q[i], q[i + 1]])
V = np.array(V); F = np.array(F)
def target(fn, w):
    for l in open(fn):
        if l[0] == '#' or not l.strip(): continue
        a = l.split(); V[int(a[0])] += w * np.array([float(x) for x in a[1:4]])
target('/tmp/mh/caucasian-male-young.target', 0.85)
try: target('/tmp/mh/universal-male-young-averagemuscle-averageweight.target', 1.0)
except Exception as e: print(e)
sk = json.load(open('/tmp/mh/default.mhskel')); W = json.load(open('/tmp/mh/default_weights.mhw'))['weights']
J = {k: V[v].mean(0) for k, v in sk['joints'].items()}
bones = sk['bones']; print(len(bones), [b for b in bones if 'arm' in b or 'shoulder' in b or 'clav' in b])
order = []
def add(b):
    if b in order: return
    p = bones[b]['parent']
    if p: add(p)
    order.append(b)
for b in bones: add(b)
def rot(ax, d):
    ax = np.array(ax, float) / np.linalg.norm(ax); d = np.radians(d); K = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]]); return np.eye(3) + np.sin(d) * K + (1 - np.cos(d)) * K @ K
pose = {}
for s, sg in (('L', 1), ('R', -1)):
    h, t = J[bones['upperarm01.' + s]['head']], J[bones['lowerarm02.' + s]['tail'] if 'lowerarm02.' + s in bones else bones['lowerarm01.' + s]['tail']]
    print(s, 'arm vector', t - h)
    pose['clavicle.' + s] = rot([0, 0, 1], -sg * 5); pose['upperarm01.' + s] = rot([0, 0, 1], -sg * 33) @ rot([1, 0, 0], 6); pose['lowerarm01.' + s] = rot([0, 0, 1], -sg * 4) @ rot([1, 0, 0], 24)
    pose['upperleg01.' + s] = rot([0, 0, 1], -sg * 2.0)
M = {}
for b in order:
    p = bones[b]['parent']; R = pose.get(b, np.eye(3)); h = J[bones[b]['head']]
    T = np.eye(4); T[:3, :3] = R; T[:3, 3] = h - R @ h; M[b] = (M[p] if p else np.eye(4)) @ T
Vh = np.c_[V, np.ones(len(V))]; out = np.zeros_like(V); ws = np.zeros(len(V))
for b, w in W.items():
    if b not in M or not w: continue
    i = np.array([x[0] for x in w]); a = np.array([x[1] for x in w]); out[i] += a[:, None] * (Vh[i] @ M[b].T)[:, :3]; ws[i] += a
ok = ws > 1e-6; out[ok] /= ws[ok, None]; out[~ok] = V[~ok]
use = np.unique(F); mp = -np.ones(len(V), int); mp[use] = np.arange(len(use)); Vb = out[use]; F = mp[F]
Vb[:, 1] -= Vb[:, 1].min(); s = 1.75 / Vb[:, 1].max(); Vb *= s; Vb[:, 0] -= Vb[:, 0].mean(); Vb[:, 2] -= np.median(Vb[:, 2])
fn = np.cross(Vb[F[:, 1]] - Vb[F[:, 0]], Vb[F[:, 2]] - Vb[F[:, 0]]); N = np.zeros_like(Vb)
for k in range(3): np.add.at(N, F[:, k], fn)
N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-12
np.savez('/tmp/em_work/human.npz', V=Vb.astype(np.float32), F=F.astype(np.uint32), N=N.astype(np.float32)); print('verts', len(Vb), 'tris', len(F), 'bbox', Vb.min(0), Vb.max(0))
vol = np.einsum('ij,ij->i', Vb[F[:, 0]], np.cross(Vb[F[:, 1]], Vb[F[:, 2]])).sum() / 6; print('volume m3', vol)
