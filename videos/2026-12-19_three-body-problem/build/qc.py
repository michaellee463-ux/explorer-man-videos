"""Measured checks on the finished mp4 -> ../qc_measure.json (numbers quoted in ../qc_report.md) + stills in /tmp/em3b/qc/.
  python3 qc.py"""
import subprocess, json, os, sys, re, glob, math
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tl import *
import simdata as SD
HERE = os.path.dirname(os.path.abspath(__file__)); MP4 = os.path.abspath(os.path.join(HERE, '..', 'three-body-problem.mp4')); Q = '/tmp/em3b/qc'; os.makedirs(Q, exist_ok=True)
out = {}
def run(cmd): return subprocess.run(cmd, capture_output=True, text=True)
pr = json.loads(run(['ffprobe', '-v', 'error', '-show_format', '-show_streams', '-of', 'json', MP4]).stdout)
v = [s for s in pr['streams'] if s['codec_type'] == 'video'][0]; a = [s for s in pr['streams'] if s['codec_type'] == 'audio'][0]
nfr = int(run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-count_frames', '-show_entries', 'stream=nb_read_frames', '-of', 'csv=p=0', MP4]).stdout.strip())
out['file'] = dict(path=MP4, bytes=os.path.getsize(MP4), duration_s=float(pr['format']['duration']), width=v['width'], height=v['height'], fps=v['r_frame_rate'], frames=nfr, vcodec=v['codec_name'],
                   profile=v.get('profile'), pix_fmt=v['pix_fmt'], color=[v.get('color_space'), v.get('color_primaries'), v.get('color_transfer'), v.get('color_range')],
                   video_duration_s=float(v['duration']), acodec=a['codec_name'], audio_rate=a['sample_rate'], audio_channels=a['channels'], audio_duration_s=float(a['duration']),
                   video_bitrate_kbps=round(int(v.get('bit_rate', 0)) / 1000))
# stills pulled from the mp4 itself
def grab(t, name, exact_frame=None):
    p = f'{Q}/{name}.png'
    if exact_frame is not None: run(['ffmpeg', '-y', '-loglevel', 'error', '-i', MP4, '-vf', f'select=eq(n\\,{exact_frame})', '-vframes', '1', p])
    else: run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{t}', '-i', MP4, '-vframes', '1', p])
    return np.asarray(Image.open(p).convert('RGB')).astype(np.float32)
f0 = grab(0, 'frame_0000', 0); f1 = grab(1.0, 'frame_1s', 30); fl = grab(None, 'frame_last', nfr - 1)
out['frame0'] = dict(mean_luma=float(f0.mean()), text_block_bright_pixels=int((f0[180:560].max(2) > 200).sum()))
out['loop'] = dict(mean_abs_diff_last_vs_first_all=float(np.abs(fl - f0).mean()), mean_abs_diff_picture_area=float(np.abs(fl[760:1440] - f0[760:1440]).mean()),
                   mean_abs_diff_consecutive_frames_0_1=float(np.abs(grab(None, 'frame_0001', 1) - f0)[760:1440].mean()))
for t in (2.0, 5.5, 9.5, 13.0, 17.0, 21.4, 25.0, 29.0, 32.5, 35.5, 38.0, 41.5, 45.5, 50.0, 52.1, 54.5, 58.0, 61.0, 64.5): grab(t, f't_{t:05.1f}')
# audio of the finished file
o = run(['ffmpeg', '-hide_banner', '-nostats', '-i', MP4, '-af', 'ebur128=peak=true', '-f', 'null', '-']).stderr; tail = o[o.rindex('Summary:'):]
out['audio'] = dict(integrated_lufs=float(re.search(r'I:\s+(-?[\d.]+) LUFS', tail).group(1)), loudness_range_lu=float(re.search(r'LRA:\s+(-?[\d.]+) LU', tail).group(1)), true_peak_dbfs=float(re.search(r'Peak:\s+(-?[\d.]+) dBFS', tail).group(1)))
run(['ffmpeg', '-y', '-loglevel', 'error', '-i', MP4, '-vn', '-ac', '2', '-ar', '48000', f'{Q}/a.wav'])
import soundfile as sf
x, sr = sf.read(f'{Q}/a.wav'); m = x.mean(1); n = int(0.5 * sr); hi_share = []; rms = []
for i in range(0, len(m) - n, n):
    S = np.abs(np.fft.rfft(m[i:i + n] * np.hanning(n))) ** 2; f = np.fft.rfftfreq(n, 1 / sr); hi_share.append(float(S[f > 4000].sum() / (S.sum() + 1e-20))); rms.append(float(20 * np.log10(np.sqrt((m[i:i + n] ** 2).mean()) + 1e-12)))
k = int(np.argmax(rms))
# no whoosh / riser / sweep: such effects are broadband noise or an upward glide. Check (1) energy above 4 kHz in every half second, (2) the spectral centroid never climbs steadily for a second or more
cent = []
for i in range(0, len(m) - n, n // 2):
    S = np.abs(np.fft.rfft(m[i:i + n] * np.hanning(n))) ** 2; f = np.fft.rfftfreq(n, 1 / sr); cent.append(float((S * f).sum() / (S.sum() + 1e-20)))
cent = np.array(cent); rise = 0; best = 0
for i in range(1, len(cent)):
    rise = rise + 1 if cent[i] > cent[i - 1] * 1.08 else 0; best = max(best, rise)
mi = json.load(open(os.path.join(HERE, 'mix_info.json')))
out['audio'].update(max_share_of_energy_above_4kHz_in_any_half_second=max(hi_share), loudest_half_second_starts_s=k * 0.5, loudest_half_second_rms_dbfs=rms[k], quietest_half_second_rms_dbfs=min(rms),
                    longest_run_of_rising_spectral_centroid_steps=int(best), synth_counts=mi['counts'], spectral_centroid_hz_min_max=[float(cent.min()), float(cent.max())])
# render data: every frame present, camera maths = Blender camera, text boxes inside the safe area
js = sorted(glob.glob('/tmp/em3b/lin/f_*.json')); worst = 0.0
for p in js[::7]:
    d = json.load(open(p)); q, _ = project(d['f'] / FPS, np.array([[1.0, 2.0, 0.0], [-3.0, -1.0, -0.5]])); worst = max(worst, float(np.abs(q - np.array(d['check'])).max()))
out['render'] = dict(frames_rendered=len(js), frames_expected=NF, camera_maths_vs_blender_max_px=worst)
import comp as C
wmax = 0
for c in CARDS:
    for (s, col) in c['lines']: wmax = max(wmax, C.tw(s, C.fit(s, 124, 990)))
    for key, size, font in (('kicker', 54, C.BLACKF), ('sub', 44, C.BOLDF)):
        if c.get(key): wmax = max(wmax, C.tw(c[key], C.fit(c[key], size, 980, font), font))
fines = [c['fine'] for c in CARDS if c.get('fine') and c['fine'] != '__EJECT__'] + [C.eject_note()]
out['text'] = dict(widest_headline_px=float(wmax), widest_small_print_px=float(max(C.tw(s, C.fit(s, 29, 1000, C.BOLDF), C.BOLDF) for s in fines)), smallest_small_print_font_px=int(min(C.fit(s, 29, 1000, C.BOLDF) for s in fines)),
                   smallest_headline_font_px=int(min(C.fit(s, 124, 990) for c in CARDS for (s, col) in c['lines'])),
                   cards=[dict(t0=c['t0'], t1=c['t1'], seconds=round(c['t1'] - c['t0'], 2), words=len((c.get('kicker', '') + ' ' + ' '.join(l[0] for l in c['lines']) + ' ' + c.get('sub', '') + ' ' + c.get('pill', '')).split())) for c in CARDS])
th = os.path.join(HERE, '..', 'thumbnail.jpg')
if os.path.exists(th): im = Image.open(th); out['thumbnail'] = dict(size=list(im.size), format=im.format, bytes=os.path.getsize(th))
json.dump(out, open(os.path.join(HERE, '..', 'qc_measure.json'), 'w'), indent=1); print(json.dumps(out, indent=1))
