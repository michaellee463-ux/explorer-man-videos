# Build files — The Three-Body Problem (Short, 2026-12-19)

Everything that moves in the video comes from these scripts; nothing is key-framed by hand. Units: G = 1, masses 3, 4, 5 (N-body units).

| Step | Command | What it does |
|---|---|---|
| 1 | `python3 simrun.py single` · `python3 simrun.py other` | the three-star reference run (80-bit Gragg–Bulirsch–Stoer, tolerance 1e-17, sampled every 0.0005), the exact two-star ellipses, the figure-eight (DOP853) |
| 2 | `python3 simrun.py ens` | the 1,000 copies (one separate 80-bit run each; about 21 minutes on 4 cores) |
| 3 | `python3 ens_stats.py` | gap table for the meter, how many copies have thrown a star out → `ens_stats.json` |
| 4 | `python3 bl_render.py 0 1995 4 K` for K = 0..3 | Blender (bpy 5.3, Cycles, CPU, emission only): stars, trails, grid ribbons and the point clouds of the 1,000 copies → linear float frames |
| 5 | `python3 audio.py` | sound from the simulation (bells at close passes), pad, one impact → `mix.wav` (not committed) |
| 6 | `python3 comp.py frames` · `python3 comp.py mux` | glow and tone curve, background stars, text cards, gap meter, ×1,000,000 inset → `../three-body-problem.mp4` |
| 7 | `python3 thumb.py 31.0 2.9 0.2 0.9` | thumbnail (one extra Blender frame of the same run) |
| 8 | `python3 qc.py` · `python3 ../compute.py` | measured checks → `../qc_measure.json`, `../compute_output.txt` |

Files: `sim.py` (equations, start values), `gbs.py` (extended-precision integrator), `simdata.py` (read-only access to the arrays), `tl.py` (timeline: scenes, cards, camera, simulation-time mapping; also the camera as plain maths), `develop.py` (linear → display).
Arrays are written to `/tmp/em3b/sim/` (too big for git: the 1,000 runs are 158 MB). Small ones are kept in `data/`: the 1,000 nudges (`ens_dr.npy`), the un-nudged run every 0.01 (`ens_ref.npy`), the gap table (`ens_gap_pair.npy`), the two-star and figure-eight parameters.
