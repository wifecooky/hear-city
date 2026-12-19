#!/bin/sh
# Run from repository root, through the beijing-postcard Make targets.
set -eu
mode=${1:-beijing-postcard}
src=src/beijing/postcard
run=build/beijing-postcard
out="$PWD/outputs/beijing-postcard"
lake="$PWD/build/lake48/suno/A.m4a"
hangzhou="$PWD/build/silkcut/suno/A.m4a"
py=${PYTHON:-python3}
case "$py" in /*) ;; */*) py="$PWD/$py";; esac
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONPATH

# Stage only source inputs under build/. The previous Beijing film keeps its own
# 60 s timeline, fonts and native library. No network, browser or Suno requests.
mkdir -p "$run"/beijing "$run"/tools "$run"/build "$run"/sources "$run"/audio/field "$run"/assets/fonts "$out"
cp "$src"/*.py "$src"/film.json "$src"/spots.sh src/film.py "$run/"
for module in __init__ architecture arrival art bike evening foley imperial morning pigeon synth walk wing; do
    cp "src/beijing/$module.py" "$run/beijing/"
done
cp "$src"/timeline.py "$run/beijing/"
cp assets/fonts/* "$run/assets/fonts/"
case "$(uname)" in Darwin) flag=-dynamiclib;; *) flag=-shared;; esac
"${CXX:-c++}" -std=c++17 -O3 -ffast-math -fPIC -DPRINT_GRAIN_GAIN=.69f "$flag" src/fx.cpp -o "$run/fx.so"
if [ "$mode" = beijing-postcard-cover ]; then
    cd "$run"
    exec "$py" cover.py "$out"
fi

for tool in continuity framing media story travel visitor verify; do
    cp "skills/hear-city/scripts/$tool.py" "$run/tools/"
done
cp assets/suzhou/water.wav "$run/audio/"
cp assets/beijing/field/*.mp3 "$run/audio/field/"
cd "$run"
"$py" tools/story.py plan . --legacy
"$py" check.py
if [ "$mode" = beijing-postcard-check ]; then
    "$py" smoke.py
    "$py" keyart.py "$out"
    exit 0
fi

if [ -f "$lake" ] && [ -f "$hangzhou" ]; then
    "$py" score.py "$lake" "$hangzhou"
    "$py" sync.py
    prefix=beijing-postcard-foley
else
    echo '没有同时找到两首 Suno A 原曲，本次仅生成拟音。'
    "$py" sync.py --effects-only
    prefix=beijing-postcard-no-music
fi
if [ "$mode" = beijing-postcard-sound ]; then exit 0; fi
if [ "$mode" = beijing-postcard-mux ]; then
    for fps in 24 48; do
        test -s "build/$fps/movie.mp4" || { echo '请先运行 make beijing-postcard' >&2; exit 1; }
    done
else
    "$py" movie.py 24
    "$py" movie.py 48
fi

for fps in 24 48; do
    if [ "$fps" = 48 ]; then fmt=1080p48; else fmt=720p24; fi
    ffmpeg -hide_banner -loglevel error -y -i "build/$fps/movie.mp4" -i audio/mix.wav \
      -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 256k -ar 48000 -movflags faststart \
      -metadata title="听见北京 · 等一声鸽哨（拟音精修版）" "$out/$prefix-$fmt.mp4"
done
sh spots.sh "$out" "$prefix"
"$py" keyart.py "$out"
"$py" tools/verify.py "$out/$prefix-1080p48.mp4" --project . --tracks build/tracks.json > build/verify-48.json
"$py" tools/verify.py "$out/$prefix-720p24.mp4" --fps 24 --seconds 80 --aspect 16:9 > build/verify-24.json
echo "$out"
