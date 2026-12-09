import json, sys, os
os.environ['KOKORO_DIR'] = '/root/kokoro'
sys.path.insert(0, '/home/claude/explorer-man-videos/tools')
from voice import phonemes
for s in json.load(open('lines.json')):
    print(s['key'], '|', s['say']); print('    ', phonemes(s['say']))
