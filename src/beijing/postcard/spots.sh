#!/bin/sh
set -eu
out="${1:-exports}"
mkdir -p "$out"
ffmpeg -nostdin -v error -y -i build/24/movie.mp4 -i audio/foley.wav -map 0:v:0 -map 1:a:0 -c:v copy -af volume=2.5dB -ar 48000 -c:a aac -b:a 224k -movflags +faststart -metadata title="听见北京 · 拟音精修" "$out/beijing-postcard-effects-only-720p24.mp4"
ffmpeg -nostdin -v error -y -i build/48/movie.mp4 -i audio/mix.wav -filter_complex '
[0:v]split=3[v1][v2][v3];
[1:a]asplit=3[a1][a2][a3];
[v1]trim=end=5,setpts=PTS-STARTPTS,fade=t=out:st=4.65:d=0.35[h1];
[a1]atrim=end=5,asetpts=PTS-STARTPTS,afade=t=out:st=4.43:d=0.57[s1];
[v2]trim=start=18:end=23,setpts=PTS-STARTPTS,fade=t=in:st=0:d=0.19,fade=t=out:st=4.68:d=0.32[h2];
[a2]atrim=start=18:end=23,asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.29,afade=t=out:st=4.72:d=0.28[s2];
[v3]trim=start=64:end=72,setpts=PTS-STARTPTS,fade=t=in:st=0:d=0.23,fade=t=out:st=7.51:d=0.49[h3];
[a3]atrim=start=64:end=72,asetpts=PTS-STARTPTS,afade=t=in:st=0:d=0.24,afade=t=out:st=7.32:d=0.68[s3];
[h1][s1][h2][s2][h3][s3]concat=n=3:v=1:a=1[cut][sound];
[cut]scale=1280:720[q]
' -map '[q]' -map '[sound]' -r 48 -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 256k -ar 48000 -movflags +faststart "$out/${2:-beijing-postcard-foley}-18s.mp4"
