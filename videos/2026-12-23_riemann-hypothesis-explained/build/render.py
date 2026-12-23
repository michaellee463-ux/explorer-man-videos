"""Render the video.
  python3 render.py frames [seg ...]   render all (or the listed) segments in parallel -> /tmp/em_work/segs/seg_XX.mp4 (near-lossless intermediates)
  python3 render.py mux [crf]          join the segments, encode H.264 (BT.709 tagged) and add mix.wav -> ../riemann-hypothesis-explained.mp4
Frames come from scenes.frame(t); audio from audio.py (mix.wav)."""
import sys, os, subprocess
from multiprocessing import Pool
import base as B
NSEG = 16; SEGDIR = '/tmp/em_work/segs'; OUT = os.path.join(B.HERE, '..', 'riemann-hypothesis-explained.mp4')
BT709 = ['-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv']

def seg_range(i): return i * B.NFRAMES // NSEG, (i + 1) * B.NFRAMES // NSEG

def work(i):
    import scenes
    a, b = seg_range(i); out = f'{SEGDIR}/seg_{i:02d}.mp4'; tmp = out[:-4] + '.part.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{B.W}x{B.H}', '-r', str(B.FPS), '-i', '-',
                          '-vf', 'scale=out_color_matrix=bt709:out_range=tv', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '10', '-pix_fmt', 'yuv420p', *BT709, tmp], stdin=subprocess.PIPE)
    for f in range(a, b): p.stdin.write(scenes.frame(f / B.FPS).tobytes())
    p.stdin.close(); p.wait(); assert p.returncode == 0, i
    os.replace(tmp, out); return i, a, b

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'frames':
        os.makedirs(SEGDIR, exist_ok=True)
        segs = [int(x) for x in sys.argv[2:]] or list(range(NSEG))
        with Pool(4) as pool:
            for i, a, b in pool.imap_unordered(work, segs): print('segment', i, 'frames', a, b - 1, flush=True)
        print('TOTAL', B.TOTAL, 'frames', B.NFRAMES)
    elif mode == 'mux':
        lst = f'{SEGDIR}/list.txt'; open(lst, 'w').write(''.join(f"file '{SEGDIR}/seg_{i:02d}.mp4'\n" for i in range(NSEG)))
        crf = sys.argv[2] if len(sys.argv) > 2 else '20'
        subprocess.check_call(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-i', os.path.join(B.HERE, 'mix.wav'),
                               '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'slow', '-crf', crf, '-g', '300', '-maxrate', '8M', '-bufsize', '16M', '-pix_fmt', 'yuv420p', *BT709,
                               '-r', str(B.FPS), '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', OUT])
        print('wrote', os.path.abspath(OUT), os.path.getsize(OUT) / 1e6, 'MB')
