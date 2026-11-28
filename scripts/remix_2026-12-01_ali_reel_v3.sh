#!/usr/bin/env bash
# v3 re-music of Ali's 1 Dec 2026 ship Reel. Video stream is COPIED from v2 (commit 988ddcf): no re-encode, picture/text/timing identical.
# Music: "Vanguard" by Scott Buckley (CC BY 4.0), https://www.scottbuckley.com.au/library/vanguard/ , Vanguard.mp3 (320 kbps / 44.1 kHz).
# Source BPM 133.336 (bar 1.800 s). Time-stretched +1.25 % (rubberband) to 135.0 BPM (bar 1.7778 s) so the break->drop lands on the text cue at 5.341 s
# and 8-bar phrases fall on 48.0 s ("To any destination": section change into the melodic middle part).
# usage: remix_2026-12-01_ali_reel_v3.sh <Vanguard.mp3> <v2-reel.mp4> <v2-story.mp4> <out-dir>
set -euo pipefail
MP3=$1; REEL=$2; STORY=$3; OUT=$4; S0=66.342   # = bar 28 of the track (drop = bar 31 at 71.75 s -> 5.341 s after stretch)
T=$(mktemp -d)
ffmpeg -y -v error -ss $S0 -t 75 -i "$MP3" -vn -af "rubberband=tempo=1.0125:pitch=1:transients=crisp:window=standard,aresample=44100" -c:a pcm_f32le $T/s.wav
mk() { # name duration fade-out
  ffmpeg -y -v error -i $T/s.wav -t $2 -af "afade=t=in:st=0:d=0.3:curve=qsin,afade=t=out:st=$(python3 -c "print($2-$3)"):d=$3:curve=qsin" -c:a pcm_f32le $T/$1.raw.wav
  L=$(ffmpeg -hide_banner -i $T/$1.raw.wav -af ebur128 -f null - 2>&1 | sed -n '/Summary/,$p' | grep -o "\-[0-9.]* LUFS" | head -1 | cut -d' ' -f1)
  G=$(python3 -c "print(round(-14-($L),2))")
  ffmpeg -y -v error -i $T/$1.raw.wav -af "volume=${G}dB,alimiter=limit=0.82:level=disabled:attack=5:release=60" -c:a pcm_s24le -ar 44100 $T/$1.wav
}
mk reel 71.7 2.6; mk story 58.9 1.2
ffmpeg -y -v error -i "$REEL"  -i $T/reel.wav  -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 192k -ar 44100 -ac 2 -movflags +faststart -t 71.7 "$OUT/2026-12-01-ships-your-cargo-en.mp4"
ffmpeg -y -v error -i "$STORY" -i $T/story.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 192k -ar 44100 -ac 2 -movflags +faststart -t 58.9 "$OUT/2026-12-01-ships-your-cargo-en-story.mp4"
rm -rf $T
