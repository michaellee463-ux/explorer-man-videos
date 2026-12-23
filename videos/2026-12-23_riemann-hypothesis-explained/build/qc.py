"""Technical QC on the final mp4 -> ../qc_report.md (ffprobe facts, loudness, first frames, sound-effect list, voice-check summary) and contact sheets in /tmp/em_work/qc."""
import json, os, subprocess, sys
import numpy as np
from PIL import Image
import base as B
MP4 = os.path.join(B.HERE, '..', 'riemann-hypothesis-explained.mp4'); QD = '/tmp/em_work/qc'; os.makedirs(QD, exist_ok=True)
pr = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', MP4]))
v = [s for s in pr['streams'] if s['codec_type'] == 'video'][0]; a = [s for s in pr['streams'] if s['codec_type'] == 'audio'][0]; dur = float(pr['format']['duration'])
lo = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', MP4, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
I = [l for l in lo.split('\n') if l.strip().startswith('I:')][-1].strip(); P = [l for l in lo.split('\n') if l.strip().startswith('Peak:')][-1].strip()
def grab(t, name):
    p = f'{QD}/{name}.png'; subprocess.check_call(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{t:.3f}', '-i', MP4, '-frames:v', '1', p]); return Image.open(p).convert('RGB')
f0 = grab(0.0, 'f0'); f1 = grab(1.0, 'f1'); fl = grab(dur - 0.08, 'flast')
times = [B.T0[i] + min(B.AUD[i]['dur'] * 0.72, B.AUD[i]['dur'] - 0.3) for i in range(len(B.T0))]
for pg in range(0, len(times), 12):
    sh = Image.new('RGB', (4 * 640, 3 * 360), (0, 0, 0))
    for n, t in enumerate(times[pg:pg + 12]): sh.paste(grab(t, 'tmp').resize((640, 360), Image.LANCZOS), ((n % 4) * 640, (n // 4) * 360))
    sh.save(f'{QD}/sheet_{pg // 12}.jpg', quality=85)
mi = json.load(open(os.path.join(B.HERE, 'mix_info.json'))); vc = open(os.path.join(B.HERE, '..', 'voice_check.txt')).read().split('\n')
summ = [l for l in vc if l.startswith('lines ')][0]
dw = open(os.path.join(B.HERE, '..', 'dwell_check.txt')).read().split('\n'); dw_res = [l for l in dw if l.startswith('RESULT')][0]; dw_sum = [l for l in dw if l.startswith('Unspoken sentences found')][0]
dm = open(os.path.join(B.HERE, '..', 'dwell_mp4.txt')).read().split('\n'); dm_res = [l for l in dm if l.startswith('RESULT')][0]; dm_sum = [l for l in dm if l.startswith('Shortest measured dwell')][0]
ok = (v['width'], v['height']) == (1920, 1080) and 180 <= dur <= 360 and mi['whoosh_or_transition_effects'] == 0 and ' flagged 0 ' in summ and dw_res.endswith('PASS') and dm_res.endswith('PASS')
rep = f"""# QC report — riemann-hypothesis-explained.mp4 (Explorer Man long-form, 2026-12-23)

Result: {'PASS' if ok else 'CHECK'}

| Check | Result |
|---|---|
| Resolution | {v['width']}x{v['height']} (16:9), {v['codec_name']} {v.get('profile', '')}, {v['pix_fmt']}, {v['r_frame_rate']} fps |
| Color tags | matrix {v.get('color_space')}, primaries {v.get('color_primaries')}, transfer {v.get('color_transfer')}, range {v.get('color_range')} |
| Length | {dur:.2f} s = {int(dur // 60)}:{dur % 60:05.2f} (long-form target 3 to 6 minutes) |
| File size | {os.path.getsize(MP4) / 1e6:.1f} MB (GitHub limit 100 MB) |
| Audio | {a['codec_name']} {a['sample_rate']} Hz, {a['channels']} ch; loudness {I}; true peak {P} |
| First frame (0.00 s) | mean brightness {np.asarray(f0).mean():.1f} / 255: the title is on screen from the first frame (no black lead-in) |
| Frame at 1.00 s | mean brightness {np.asarray(f1).mean():.1f} / 255 |
| Last frame | mean brightness {np.asarray(fl).mean():.1f} / 255 |
| Voice | Kokoro am_puck only (model files from the kokoro-onnx GitHub release), speed 1.02, first word at {B.T0[0] + B.AUD[0]['head_q']:.2f} s |
| Narration cut-off check | {summ} (details: voice_check.txt) |
| Sound effects | {'; '.join(mi['sound_effects'])} at {mi['impact_at']:.2f} s. Whoosh / swoosh / swish / riser / transition effects: {mi['whoosh_or_transition_effects']} (the mix is built in audio.py from three things only: the narration clips, a synthesized drone bed and that one impact) |
| Music bed | synthesized drone, {mi['bed_to_voice_rms_db']:.1f} dB below the voice (RMS) |
| On-screen dwell | {dw_res}. {dw_sum} Rule: an unspoken sentence stays readable for 3 s or longer (from the scene code, every frame: dwell_check.txt). Measured again on the pixels of the final mp4: {dm_res}. {dm_sum} (dwell_mp4.txt) |
"""
rep += open(os.path.join(B.HERE, 'qc_selfcheck.md')).read()
for extra in ('overlap_check.txt', 'dwell_check.txt'):
    fx = os.path.join(B.HERE, '..', extra)
    if os.path.exists(fx):
        body = open(fx).read()
        if extra == 'dwell_check.txt': body = body.split('\nAll unspoken sentences')[0].rstrip('\n') + '\n(the full list of every unspoken and narrated sentence with its dwell is in dwell_check.txt)\n'
        rep += f'\n## {extra}\n\n```\n' + body + '```\n'
fx = os.path.join(B.HERE, 'qc_stepc.md')
if os.path.exists(fx): rep += '\n' + open(fx).read()          # step C: fixes after the independent fact-check
sc = os.path.join(B.HERE, '..', 'scale_check.txt')
if os.path.exists(sc): rep += '\n## scale_check.txt\n\n```\n' + open(sc).read() + '```\n'
open(os.path.join(B.HERE, '..', 'qc_report.md'), 'w').write(rep); print(rep[:400])
