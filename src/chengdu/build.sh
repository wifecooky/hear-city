#!/bin/sh
# Keep the original project's generated audio, film.json and shot cache outside src.
set -eu
mode=$1
src="$PWD/src/chengdu"
out="$PWD/outputs/chengdu"
fonts="$PWD/assets/fonts"
tools="$PWD/skills/hear-city/scripts"
py=$("$PYTHON" -c 'import sys; print(sys.executable)')
export PYTHONDONTWRITEBYTECODE=1
export PYTHONPATH="$src:$tools"
mkdir -p build/chengdu
cd build/chengdu
if [ "$mode" = chengdu-cover ]; then
    exec "$py" "$src/cover.py"
fi
mkdir -p build audio proof
cp "$src/film.json" film.json
if [ "$mode" = chengdu-mux ] && [ ! -s build/master.mp4 ]; then
    echo '请先用 make chengdu-picture 生成静音母片。' >&2
    exit 1
fi

if [ "$mode" != chengdu-sound ]; then
    "$py" "$tools/story.py" plan . --legacy > proof/plan.log
    cp "$src/sources/Suno-Styles.txt" build/Suno-Styles.txt
    "$py" "$src/typecheck_film.py" "$fonts"
    "$py" "$src/audit.py" "$fonts"
    "$py" "$tools/continuity.py" . --tracks build/tracks48.json --strict > proof/geometry.json
    "$py" "$src/gallery.py" "$fonts" proof
    if [ "$mode" = chengdu-check ]; then exit 0; fi
fi

if [ "$mode" != chengdu-picture ]; then
    "$py" "$src/sound.py"
    "$py" "$tools/cues.py" .
    if [ -f Chengdu-A.m4a ]; then
        "$py" "$src/scorecut.py"
        audio=build/mix.wav
        name=chengdu-orioles
    else
        echo '未提供成都 A 原曲，本次输出独立拟音版。'
        audio=build/effects.wav
        name=chengdu-orioles-effects
    fi
    if [ "$mode" = chengdu-sound ]; then exit 0; fi
fi

if [ "$mode" != chengdu-mux ]; then
    "$py" "$src/render_shots.py" "$fonts"
    "$py" "$src/render_shots.py" "$fonts" join
    "$py" "$src/decode_check.py" > proof/motion.log
    "$py" "$src/check_transition.py" > proof/transition.log
    if [ "$mode" = chengdu-picture ]; then exit 0; fi
fi

# Encode the soundtrack once. Both deliverables share the exact AAC stream.
ff() { ffmpeg -nostdin -xerror -v error -y "$@"; }
ff -i "$audio" -c:a aac -b:a 288k build/release.m4a
ff -i build/master.mp4 -an -vf scale=720:1280:flags=lanczos,setsar=1 \
   -c:v libx264 -crf 17 -threads 6 -preset fast -maxrate 5M -bufsize 8500k \
   -pix_fmt yuv420p build/lite.mp4
mkdir -p "$out"
video=build/master.mp4
for edge in 1080 720; do
    file="$name-${edge}p48.mp4"
    ff -i "$video" -i build/release.m4a -map 0:v:0 -map 1:a:0 \
       -c copy -movflags +faststart "build/$file"
    "$py" "$tools/verify.py" "build/$file" --project . --tracks build/tracks48.json \
        > "proof/verify$edge.json.tmp"
    mv "proof/verify$edge.json.tmp" "proof/verify$edge.json"
    if [ "$edge" = 1080 ]; then
        "$py" "$src/handcheck.py" "build/$file"
        ff -ss 34.42 -i "build/$file" -vf crop=640:465:276:861 -frames:v 1 -q:v 1 proof/grip.jpg
    fi
    mv "build/$file" "$out/$file"
    echo "$out/$file"
    video=build/lite.mp4
done
