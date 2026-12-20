#!/bin/bash
# Final-quality Blender renders (sequential; Cycles already uses every core).
cd "$(dirname "$0")"
while ! grep -q "^EXIT" logs/sword_final.log 2>/dev/null; do sleep 5; done
run() { EARTH_ROT=0 python3 assets_bpy.py "$@" 2>&1 | grep -E "RAW|DONE|Error|Traceback|line |bubbles"; }
run omniverse 1440 48
run universe 1300 24
run milkyway 1300 24
run earth 1200 48
run laniakea 1200 24
run sun 1100 16
run person 1000 96
run atom 1200 24
run proton 1100 64
run dna 1200 96
run virus 1100 96
run rbc 1100 96
run foam 1100 32
echo ALLDONE
