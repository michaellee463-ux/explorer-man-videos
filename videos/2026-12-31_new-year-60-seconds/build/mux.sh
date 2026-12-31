#!/bin/bash
# Joins the rendered segments, encodes twice (two-pass, below GitHub's 100 MB file limit) and adds the mix.
set -e
cd "$(dirname "$0")"; S=/tmp/em_work/segs; O=../new-year-60-seconds.mp4; B=${1:-10200}
ls $S/seg_*.mp4 | grep -v part | sort | sed "s/.*/file '&'/" > /tmp/em_work/list.txt; [ "$(wc -l < /tmp/em_work/list.txt)" = 24 ]
V="-c:v libx264 -preset slow -b:v ${B}k -maxrate 20000k -bufsize 30000k -pix_fmt yuv420p -g 60 -bf 3 -aq-mode 3 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv -passlogfile /tmp/em_work/x264"
ffmpeg -y -loglevel error -f concat -safe 0 -i /tmp/em_work/list.txt -an -r 30 $V -pass 1 -f null /dev/null
ffmpeg -y -loglevel error -f concat -safe 0 -i /tmp/em_work/list.txt -i mix.wav -map 0:v -map 1:a -r 30 $V -pass 2 -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart $O
ls -l $O
