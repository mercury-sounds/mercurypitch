#!/bin/bash
# Part B, steps 3 to 5 after render-pieces.sh (Lesson 5's finish-film.sh, copied and extended): join the pieces, count
# the frames, mux full.wav and music-only.wav onto the one picture (video stream copied), check every join against
# snapshots of the root (joincheck.py), frames 0 and 1 against snapshots, a frame from every scene, measure.py render
# and film-events, the cuts (draft 03's film-cuts-l6.py) and the sync check as draft 03 ran them, the loudness and the
# two contact sheets (every 2 s, 240 px a frame, 1,920 px wide; every 6 s, 192 px, 1,920 px wide). Heavy steps through $S/bin/heavy. Snapshot cache entries it adds are removed.
#   setsid nohup bash lab/final-run/finish-film.sh [step] > lab/final-run/logs/B4-finish.out 2>&1 &
# step: all (default) | join | mux | joins | frames | measure | cuts | sync | sheets
S=/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P=$S/l6film
cd "$P" || exit 1
H=$S/bin/heavy
F=$P/lab/final-run
LOG=$F/logs
ST=$F/finish-film.state
R=review/final-film
B=$S/l6-draft03-bin
SKILL=/home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer
DC=/tmp/hyperframes-extract-cache-0
FILM=renders/film-final-60.mp4; MO=renders/film-final-60-music-only.mp4; PIC=renders/pieces/picture.mp4
export HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_TELEMETRY=1
note() { echo "$(date -u +%FT%TZ) $*" | tee -a "$ST"; }
TOTAL=$(python3 -c "import math;print(math.ceil(562.105 * 60 - 1e-9))"); CHUNK=1800; N=$(( (TOTAL + CHUNK - 1) / CHUNK ))
step=${1:-all}
mkdir -p $R
snapshot() {   # snapshot <dir> <times>: hyperframes snapshot of the root, its cache entries removed after
  ls -A $DC 2>/dev/null | sort > $F/cache-before-B4.txt
  rm -rf "$1"
  $H npx --yes hyperframes@0.8.97 snapshot . --at "$2" --no-end -o "$1" > "$1.log" 2>&1; local rc=$?
  comm -13 $F/cache-before-B4.txt <(ls -A $DC 2>/dev/null | sort) | while read -r e; do [ -n "$e" ] && rm -rf "$DC/$e"; done
  return $rc
}
frame() { ffmpeg -v error -y -i "$1" -vf "select=eq(n\,$2)" -frames:v 1 "$3"; }

if [[ $step == all || $step == join ]]; then
  n=$(ls renders/pieces/piece-[0-9][0-9][0-9].mp4 | wc -l)
  [ "$n" = $N ] || { note "STOP: $n pieces, not $N"; exit 2; }
  for f in renders/pieces/piece-[0-9][0-9][0-9].mp4; do echo "file '$P/$f'"; done > renders/pieces/list.txt
  ffmpeg -v error -y -f concat -safe 0 -i renders/pieces/list.txt -c copy -movflags +faststart $PIC || { note "STOP: concat failed"; exit 3; }
  frames=$(ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 $PIC)
  note "joined: $frames frames ($TOTAL wanted), $(du -h $PIC | cut -f1)"
  [ "$frames" = $TOTAL ] || { note "STOP: frame count"; exit 4; }
fi
if [[ $step == all || $step == mux ]]; then
  for v in full:$FILM music-only:$MO; do
    ffmpeg -v error -y -i $PIC -i assets/audio/${v%%:*}.wav -map 0:v:0 -map 1:a:0 \
      -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart ${v#*:} || { note "STOP: mux ${v%%:*}"; exit 5; }
    note "muxed ${v#*:}: $(du -h ${v#*:} | cut -f1), $(ffprobe -v error -show_entries format=duration -of csv=p=0 ${v#*:}) s"
  done
  ffprobe -v error -count_frames -show_entries stream=codec_type,codec_name,profile,width,height,r_frame_rate,nb_read_frames,duration,sample_rate:format=duration,size -of json $FILM > $R/probe.json
  : > $R/loudness.txt
  for x in $FILM $MO assets/audio/full.wav assets/audio/music-only.wav; do
    echo "$x: $(ffmpeg -hide_banner -nostats -i $x -af ebur128=peak=true -f null - 2>&1 | grep -A12 'Summary' | grep -E 'I:|LRA:|Peak:' | tr -s ' ' | tr '\n' ' ')" >> $R/loudness.txt
  done
  note "probe and loudness done"
fi
if [[ $step == all || $step == joins ]]; then
  J=$R/joins; mkdir -p $J
  at=$(python3 -c "print(','.join(f'{f/60:.6f}' for k in range(1,$N) for f in (k*$CHUNK-1, k*$CHUNK)))")
  snapshot $J/snap "$at"; note "join snapshots exit $?: $(ls $J/snap/*.png 2>/dev/null | wc -l) frames"
  for k in $(seq 1 $((N - 1))); do for f in $((k * CHUNK - 1)) $((k * CHUNK)); do frame $PIC $f $J/film-f$f.png; done; done
  python3 -I $F/joincheck.py $J > $R/joins.md 2>&1; note "join check exit $?: $(tail -1 $R/joins.md)"
fi
if [[ $step == all || $step == frames ]]; then
  D=$R/frame01; mkdir -p $D
  for f in 0 1 2; do frame $FILM $f $D/film-f$f.png; done
  snapshot $D/snap "0,0.016667,0.033333"; note "frame 0 to 2 snapshots exit $?"
  python3 -I - "$D" > $D/compare.txt <<'EOF'
import glob, os, sys
import numpy as np
from PIL import Image
D = sys.argv[1]
snaps = sorted(glob.glob(os.path.join(D, 'snap', 'frame-*-at-*.png')), key=lambda p: int(os.path.basename(p).split('-')[1]))
for f in range(3):
    a = np.asarray(Image.open(os.path.join(D, f'film-f{f}.png')).convert('L'), dtype=np.float32)
    line = f'film frame {f}: mean luma {a.mean():.2f}, luma spread (std) {a.std():.2f}'
    if f < len(snaps):
        b = np.asarray(Image.open(snaps[f]).convert('L'), dtype=np.float32)
        d = np.abs(a - b)
        line += f'; against the root snapshot at {f}/60 s: mean |dluma| {d.mean():.2f}, {100 * (d > 24).mean():.3f} % of pixels over 24'
    print(line)
EOF
  note "frames 0 to 2: $(tr '\n' ' ' < $D/compare.txt | cut -c1-400)"
  python3 - <<'EOF'
import re, subprocess
for l in open('index.html'):
    m = re.search(r'id="host-(s\d\d[^"]*)".*data-start="([\d.]+)" data-duration="([\d.]+)"', l)
    if m:
        f = round((float(m.group(2)) + float(m.group(3)) / 2) * 60)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'renders/film-final-60.mp4', '-vf', f'select=eq(n\\,{f})',
                        '-frames:v', '1', f'review/final-film/scene-{m.group(1)}-f{f}.png'], check=True)
EOF
  note "scene frames: $(ls $R/scene-*.png | wc -l)"
fi
if [[ $step == all || $step == measure ]]; then
  mkdir -p review/final-measure
  $H python3 $SKILL/scripts/measure.py render $FILM --out review/final-measure --every 2 > $LOG/B4-measure.txt 2>&1
  note "measure render exit $?"
  $H python3 tools/film-events.py $FILM --measure review/final-measure > $LOG/B4-events.txt 2>&1
  note "film-events exit $?"
fi
if [[ $step == all || $step == cuts ]]; then
  $H python3 $B/film-cuts-l6.py $FILM --out $R/cuts > $LOG/B4-cuts.txt 2>&1
  note "cuts exit $?"
fi
if [[ $step == all || $step == sync ]]; then
  $H python3 -I tools/sync-check.py $FILM --film --out $R/sync > $LOG/B4-sync.txt 2>&1
  note "sync exit $?"
fi
if [[ $step == all || $step == sheets ]]; then
  ST1="drawtext=text='%{pts\:hms}':x=6:y=6:fontsize=18:fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=3"
  ffmpeg -v error -y -i $FILM -vf "select='not(mod(n\,120))',scale=240:-2,$ST1,tile=8x36" -frames:v 1 -fps_mode passthrough -q:v 3 renders/film-final-60-contact-2s.jpg
  note "sheet (every 2 s) exit $?: $(python3 -c "from PIL import Image;print(Image.open('renders/film-final-60-contact-2s.jpg').size)")"
  ST2="drawtext=text='%{pts\:hms}':x=3:y=3:fontsize=13:fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=2"
  ffmpeg -v error -y -i $FILM -vf "select='not(mod(n\,360))',scale=192:-2,$ST2,tile=10x10" -frames:v 1 -fps_mode passthrough -q:v 4 renders/film-final-60-contact-6s-small.jpg
  note "small sheet (every 6 s) exit $?: $(python3 -c "from PIL import Image;print(Image.open('renders/film-final-60-contact-6s-small.jpg').size)")"
fi
note "finish $step done"
