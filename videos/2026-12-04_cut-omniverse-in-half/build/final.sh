#!/bin/bash
# Join the rendered picture segments, add the sound mix, and write the deliverable plus a light review copy.
# Usage: ./final.sh     after: python3 audio.py, then the three picture segments (any split works; each starts on a keyframe):
#   python3 render.py seg 0 4400 seg/a.mp4 ; python3 render.py seg 4400 6560 seg/b1.mp4 ; python3 render.py seg 6560 8725 seg/b2.mp4
set -e
cd "$(dirname "$0")"
OUT=../cut-omniverse-in-half.mp4
printf "file 'a.mp4'\nfile 'b1.mp4'\nfile 'b2.mp4'\n" > seg/list.txt
ffmpeg -v error -y -f concat -safe 0 -i seg/list.txt -c copy seg/video.mp4
# video untouched (-c:v copy); AAC 160k; moov atom first so it plays straight from a link
ffmpeg -v error -y -i seg/video.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -ar 48000 -shortest -movflags +faststart seg/final.part.mp4
mv seg/final.part.mp4 "$OUT"
ffprobe -v error -show_entries format=duration,size,bit_rate -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,color_space,color_range,sample_rate,channels -of default=nw=1 "$OUT"
# review copy for the delivery page (must stay under 15 MB): 960x540, two-pass
V=300k
ffmpeg -v error -y -i "$OUT" -vf scale=960:540:flags=lanczos -c:v libx264 -preset slow -b:v $V -pass 1 -passlogfile seg/rv -an -f mp4 /dev/null
ffmpeg -v error -y -i "$OUT" -vf scale=960:540:flags=lanczos -c:v libx264 -preset slow -b:v $V -pass 2 -passlogfile seg/rv -c:a aac -b:a 72k -ac 2 -movflags +faststart seg/review.part.mp4
mv seg/review.part.mp4 seg/review.mp4
ls -la "$OUT" seg/review.mp4
