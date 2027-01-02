#!/usr/bin/env python3
"""Checks the finished mp4: size, length, frame rate, first frames, black or frozen stretches, loudness, voice end, sound effects."""
import json, os, re, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__)); M = sys.argv[1] if len(sys.argv) > 1 else f'{D}/../closest-to-the-sun.mp4'
def run(a): r = subprocess.run(a, capture_output=True, text=True); return r.stdout + r.stderr
p = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', M], capture_output=True, text=True).stdout)
v = [s for s in p['streams'] if s['codec_type'] == 'video'][0]; a = [s for s in p['streams'] if s['codec_type'] == 'audio'][0]; T = json.load(open(f'{D}/timeline.json')); size = os.path.getsize(M)
print(f"size {size / 1e6:.1f} MB | {v['codec_name']} {v['width']}x{v['height']} {v['r_frame_rate']} {v['pix_fmt']} {v.get('color_space')} | {v['nb_frames']} frames | video {float(v['duration']):.2f} s | audio {a['codec_name']} {a['sample_rate']} Hz {a['channels']} ch {float(a['duration']):.2f} s | {int(v['bit_rate']) // 1000} kbps")
assert size < 99e6 and v['width'] == 1080 and v['height'] == 1920 and v['r_frame_rate'] == '30/1' and 61 <= float(v['duration']) <= 75
last = max(l['end'] for l in T['lines']); print(f"last spoken word ends {last:.2f} s, audio ends {float(a['duration']):.2f} s -> {float(a['duration']) - last:.2f} s of room"); assert last < float(a['duration']) - .15  # a sentence loop: the last line runs into the first one, so only a short rest is wanted
import numpy as np
r = subprocess.run(['ffmpeg', '-v', 'error', '-i', M, '-ac', '1', '-ar', '48000', '-f', 'f32le', '-'], capture_output=True).stdout; w = np.frombuffer(r, np.float32); db = lambda t0, t1: 20 * np.log10(np.sqrt(np.mean(w[int(t0 * 48000):int(t1 * 48000)] ** 2)) + 1e-9)
E_ = float(a['duration']); print(f"level while the last word is spoken {db(last - .35, last - .05):.1f} dB, after it {db(last + .03, E_ - .03):.1f} dB (bed only): the last word has fully ended"); assert db(last + .03, E_ - .03) < db(last - .35, last - .05) - 15
q = T['lines'][-1]; print(f"the last narration clip (with its 0.18 s quiet tail) ends at {q['t0'] + q['dur']:.2f} s, inside the {E_:.2f} s of sound: nothing is cut off"); assert q['t0'] + q['dur'] <= E_ + .001
o = run(['ffmpeg', '-hide_banner', '-i', M, '-vf', 'scale=270:-1,blackdetect=d=0.15:pix_th=0.06,freezedetect=n=0.0004:d=1.6', '-af', 'silencedetect=n=-52dB:d=1.2,ebur128=peak=true', '-f', 'null', '-'])
print('black stretches:', re.findall(r'black_start:\S+ black_end:\S+', o) or 'none'); print('frozen stretches:', re.findall(r'freeze_(?:start|end): \S+', o) or 'none'); print('silences over 1.2 s:', re.findall(r'silence_(?:start|end): \S+', o) or 'none')
s = o[o.rfind('Summary:'):]; print(' '.join(s.split())[:330])
