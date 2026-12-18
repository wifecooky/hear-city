#!/bin/sh
# Run from the repository root. All inputs except the optional song are in Git.
set -eu
mode=$1
src=src/harbin
work=build/harbin
out=outputs/harbin
py=$PYTHON
export PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH="$PWD/skills/hear-city/scripts"
mkdir -p "$work"
if [ "$mode" != harbin-sound ]; then
    "$py" "$src/movie.py" check
    if [ "$mode" = harbin-check ]; then exit 0; fi
fi
if [ "$mode" = harbin-mux ] && [ ! -s "$work/master.mp4" ]; then
    echo "需要先用 make harbin 生成 1080p 母片" >&2
    exit 1
fi
if [ -f "$work/Chengdu-A.m4a" ]; then
    "$py" "$src/sound.py" "$work/Chengdu-A.m4a"
    audio="$work/mix.wav"
    name=harbin-ice
else
    echo "未提供成都 A 原曲，本次输出独立拟音版。"
    "$py" "$src/sound.py"
    audio="$work/effects.wav"
    name=harbin-ice-effects
fi
if [ "$mode" = harbin-sound ]; then exit 0; fi
if [ "$mode" = harbin ]; then "$py" "$src/movie.py" master; fi
mkdir -p "$out"
hd="$out/$name-1080p48.mp4"
lite="$out/$name-720p48.mp4"
# Encode AAC once, then copy it into both MP4s with its measured bitrate.
ffmpeg -nostdin -v error -y -i "$audio" -vn -c:a aac -ar 48000 -b:a 256k "$work/release.m4a"
ffmpeg -nostdin -v error -y -i "$work/master.mp4" -i "$work/release.m4a" \
    -map 0:v:0 -map 1:a:0 -map_metadata -1 -metadata title="听见哈尔滨 · 一江冰，一座城" \
    -c copy -movflags +faststart "$hd"
ffmpeg -nostdin -v error -y -i "$hd" -map 0:v -map 0:a -vf scale=1280:720:flags=lanczos,setsar=1 \
    -c:v libx264 -threads 5 -preset fast -crf 21 -pix_fmt yuv420p -colorspace bt709 \
    -color_primaries bt709 -color_trc bt709 -c:a copy -movflags +faststart "$lite"
for film in "$hd" "$lite"; do
    "$py" skills/hear-city/scripts/verify.py "$film" --project "$src" \
        --tracks "$work/tracks.json" > "$work/$(basename "$film" .mp4).json"
    echo "$film"
done
