#!/bin/bash
# Cuts every anim-*.mp4 into a beat-synced reel with music. Run from brands/inu-by-ikon: bash videos/build_reel.sh
# 120 bpm → 0.5 s per beat; each clip holds 4 beats (2 s). Output 1080x1350 (4:5) for the feed.
set -e
cd "$(dirname "$0")"
W=_work; mkdir -p $W; rm -f $W/seg-*.mp4 $W/list.txt
i=0
for v in anim-*.mp4; do
  case "$v" in *tug-of-war*|*sheepdog-stack*) continue;; esac  # letterboxed / background drifted
  i=$((i+1)); n=$(printf "%02d" $i)
  ffmpeg -loglevel error -y -ss 1.2 -t 2 -i "$v" -an -vf "scale=1080:1350:force_original_aspect_ratio=increase,crop=1080:1350,fps=30,setsar=1" -c:v libx264 -preset fast -crf 18 -pix_fmt yuv420p $W/seg-$n.mp4
  echo "file 'seg-$n.mp4'" >> $W/list.txt
done
ffmpeg -loglevel error -y -f concat -safe 0 -i $W/list.txt -c copy $W/cut.mp4
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $W/cut.mp4)
F=$(python3 -c "print(max(0,float('$D')-0.8))")
ffmpeg -loglevel error -y -i $W/cut.mp4 -i $W/music-a.mp3 -map 0:v -map 1:a -t "$D" -af "afade=t=out:st=$F:d=0.8" -c:v copy -c:a aac -b:a 192k -movflags +faststart reel-01-perros-con-musica.mp4
echo "reel: $i clips, $D s"
