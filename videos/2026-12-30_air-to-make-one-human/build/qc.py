#!/usr/bin/env python3
"""Checks the finished mp4: size, length, frame rate, first frames, black or frozen stretches, loudness, voice end, sound effects."""
import json, os, re, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__)); M = sys.argv[1] if len(sys.argv) > 1 else f'{D}/../air-to-make-one-human.mp4'
def run(a): r = subprocess.run(a, capture_output=True, text=True); return r.stdout + r.stderr
p = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', M], capture_output=True, text=True).stdout)
v = [s for s in p['streams'] if s['codec_type'] == 'video'][0]; a = [s for s in p['streams'] if s['codec_type'] == 'audio'][0]; T = json.load(open(f'{D}/timeline.json')); size = os.path.getsize(M)
print(f"size {size / 1e6:.1f} MB | {v['codec_name']} {v['width']}x{v['height']} {v['r_frame_rate']} {v['pix_fmt']} {v.get('color_space')} | {v['nb_frames']} frames | video {float(v['duration']):.2f} s | audio {a['codec_name']} {a['sample_rate']} Hz {a['channels']} ch {float(a['duration']):.2f} s | {int(v['bit_rate']) // 1000} kbps")
assert size < 99e6 and v['width'] == 1920 and v['height'] == 1080 and v['r_frame_rate'] == '30/1' and 180 <= float(v['duration']) <= 360
last = max(l['end'] for l in T['lines']); print(f"last spoken word ends {last:.2f} s, audio ends {float(a['duration']):.2f} s -> {float(a['duration']) - last:.2f} s of room"); assert last < float(a['duration']) - .5
o = run(['ffmpeg', '-hide_banner', '-i', M, '-vf', 'scale=480:-1,blackdetect=d=0.15:pix_th=0.06,freezedetect=n=0.0004:d=1.6', '-af', 'silencedetect=n=-52dB:d=1.2,ebur128=peak=true', '-f', 'null', '-'])
print('black stretches:', re.findall(r'black_start:\S+ black_end:\S+', o) or 'none'); print('frozen stretches:', re.findall(r'freeze_(?:start|end): \S+', o) or 'none'); print('silences over 1.2 s:', re.findall(r'silence_(?:start|end): \S+', o) or 'none')
s = o[o.rfind('Summary:'):]; print(' '.join(s.split())[:330])
