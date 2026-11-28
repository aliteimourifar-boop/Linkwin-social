#!/usr/bin/env bash
# v2 build for Ali's 1 Dec 2026 ship Reel. Footage untouched: one lanczos upscale + one x264 encode (NO grade / vignette / grain).
# Layers come from render_2026-12-01_ali_reel_v2.py (full-frame PNGs), cropped to their alpha bbox here to keep ffmpeg memory low.
# usage: build_2026-12-01_ali_reel_v2.sh <source.mp4> <music.wav> <layers_dir> <out.mp4> [crf=15] ; DUR=<s> to build a short test
set -euo pipefail
SRC=$1; WAV=$2; L=$3; OUT=$4; CRF=${5:-15}; DUR=${DUR:-71.7}; FADE=${FADE:-0}  # FADE=1.2 => fade picture+sound out over the last 1.2 s (Story)
VF=""; AF=""; if [ "$FADE" != 0 ]; then VF=",fade=t=out:st=$(python3 -c "print($DUR-$FADE)"):d=$FADE"; AF=",afade=t=out:st=$(python3 -c "print($DUR-$FADE)"):d=$FADE"; fi
C=$(mktemp -d)
python3 - "$L" "$C" << 'PY'
import sys, json
from PIL import Image
L, C = sys.argv[1:3]; pos = {}
for n in ['logo','l1','l2','b1','b2','url']:
    im = Image.open(f'{L}/{n}.png').convert('RGBA')
    x0,y0,x1,y1 = im.getchannel('A').point(lambda a: 255 if a else 0).getbbox()
    x0 &= ~1; y0 &= ~1
    im.crop((x0,y0,x1,y1)).save(f'{C}/{n}.png'); pos[n] = (x0,y0)
json.dump(pos, open(f'{C}/pos.json','w'))
PY
P() { python3 -c "import json;print(json.load(open('$C/pos.json'))['$1'][$2])"; }
# beat-grid times (video seconds) from the music's beat grid: drop = 5.341 s, one bar = 1.7647 s
T_L1=5.341;  T_L2=7.117;  OUT1=16.011
T_B1=48.008; T_B2=49.784; OUT2=55.125
T_URL=65.783
# each layer is a short looped still, started at its own time (itsoffset) so ffmpeg never buffers 70 s of frames
in_layer() { echo "-framerate 30 -loop 1 -itsoffset $2 -t $3 -i $C/$1.png"; }
ease() { echo "$2+$3*pow(1-min(max((t-$1)/1.0,0),1),2)"; }   # quad ease-out slide: +dist px -> 0
ffmpeg -y -v error -stats -i "$SRC" \
  $(in_layer logo 0 "$DUR") $(in_layer l1 $T_L1 12) $(in_layer l2 $T_L2 10.5) \
  $(in_layer b1 $T_B1 8.5) $(in_layer b2 $T_B2 7) $(in_layer url $T_URL 7) -i "$WAV" \
-filter_complex "
[0:v]scale=1080:1920:flags=lanczos+accurate_rnd+full_chroma_int,setsar=1[bg];
[1:v]format=rgba,fade=in:st=1.0:d=1.2:alpha=1,colorchannelmixer=aa=0.66[logo];
[2:v]format=rgba,fade=in:st=$T_L1:d=0.9:alpha=1,fade=out:st=$OUT1:d=0.8:alpha=1[l1];
[3:v]format=rgba,fade=in:st=$T_L2:d=0.9:alpha=1,fade=out:st=$OUT1:d=0.8:alpha=1[l2];
[4:v]format=rgba,fade=in:st=$T_B1:d=0.9:alpha=1,fade=out:st=$OUT2:d=0.8:alpha=1[b1];
[5:v]format=rgba,fade=in:st=$T_B2:d=0.9:alpha=1,fade=out:st=$OUT2:d=0.8:alpha=1[b2];
[6:v]format=rgba,fade=in:st=$T_URL:d=1.0:alpha=1[url];
[bg][logo]overlay=$(P logo 0):$(P logo 1):format=auto[v1];
[v1][l1]overlay=$(P l1 0):'$(ease $T_L1 $(P l1 1) 18)':format=auto[v2];
[v2][l2]overlay=$(P l2 0):'$(ease $T_L2 $(P l2 1) 18)':format=auto[v3];
[v3][b1]overlay=$(P b1 0):'$(ease $T_B1 $(P b1 1) 18)':format=auto[v4];
[v4][b2]overlay=$(P b2 0):'$(ease $T_B2 $(P b2 1) 18)':format=auto[v5];
[v5][url]overlay=$(P url 0):'$(ease $T_URL $(P url 1) 14)':format=auto,format=yuv420p${VF}[v]" \
-map "[v]" -map 7:a -t "$DUR" \
-c:v libx264 -preset slow -tune film -crf "$CRF" -profile:v high -level 4.1 -pix_fmt yuv420p -r 30 -g 60 -maxrate 18M -bufsize 36M \
-color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv \
-af "alimiter=limit=0.82:level=disabled${AF}" -c:a aac -b:a 192k -ar 44100 -ac 2 -movflags +faststart "$OUT"
rm -rf "$C"
