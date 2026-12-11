#!/bin/bash
# Part B, steps 2 and 3 after render-pieces.sh (Lesson 6's finish-film.sh, copied for Lesson 7's final run: paths and
# this film's numbers; Lesson 5's, extended): join the pieces, count
# the frames, mux full.wav and music-only.wav onto the one picture (video stream copied), check every join against
# snapshots of the root (joincheck.py), frames 0 and 1 against snapshots, a frame from every scene, measure.py render
# and film-events, the cuts (tools/film-cuts.py) and the sync check (tools/sync-check.py --film), the loudness and the
# two contact sheets in review/film-01/ (every 2 s, 240 px a frame, 1,920 px wide; every 6 s, 192 px, 1,920 px wide). Heavy steps through $S/bin/heavy. Snapshot cache entries it adds are removed.
#   setsid nohup bash lab/final-run/finish-film.sh [step] > lab/final-run/logs/B2-finish.out 2>&1 &
# step: all (default) | join | mux | joins | frames | measure | cuts | sync | sheets
S=/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P=$S/l7film
cd "$P" || exit 1
H=$S/bin/heavy
F=$P/lab/final-run
LOG=$F/logs
ST=$F/finish-film.state
R=review/film-01
SKILL=/home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer
DC=/tmp/hyperframes-extract-cache-0
FILM=renders/film-draft-01.mp4; MO=renders/film-draft-01-music-only.mp4; PIC=renders/pieces/picture.mp4
export HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_TELEMETRY=1
note() { echo "$(date -u +%FT%TZ) $*" | tee -a "$ST"; }
TOTAL=$(python3 -c "import math;print(math.ceil(560.895 * 60 - 1e-9))"); CHUNK=1800; N=$(( (TOTAL + CHUNK - 1) / CHUNK ))
step=${1:-all}
mkdir -p $R
# Lesson 7: a lock (never two copies) and the brief's disk floor (1 GB) before the steps that write films
exec 9> $F/finish-film.lock
flock -n 9 || { echo "another finish-film.sh is running"; exit 1; }
floor() { local mb; mb=$(df -BM --output=avail / | tail -n 1 | tr -dc 0-9); [ "$mb" -ge $(( 1100 + $1 )) ] || { note "STOP: $mb MB free on disk, under 1,100 MB plus the $1 MB the next step writes"; exit 11; }; }
snapshot() {   # snapshot <dir> <times>: hyperframes snapshot of the root, its cache entries removed after
  ls -A $DC 2>/dev/null | sort > $F/cache-before-B2.txt
  [ -e "$1" ] && { note "STOP: $1 is there from an earlier run; remove it by its literal path first"; exit 12; }   # Lesson 7: no rm -rf by a variable
  $H npx --yes hyperframes@0.8.97 snapshot . --at "$2" --no-end -o "$1" > "$1.log" 2>&1; local rc=$?
  comm -13 $F/cache-before-B2.txt <(ls -A $DC 2>/dev/null | sort) > "$1.cache-new.txt"   # removed by hand, by literal path
  return $rc
}
frame() { ffmpeg -v error -y -i "$1" -vf "select=eq(n\,$2)" -frames:v 1 "$3"; }

if [[ $step == all || $step == join ]]; then
  floor 250
  n=$(ls renders/pieces/piece-[0-9][0-9][0-9].mp4 | wc -l)
  [ "$n" = $N ] || { note "STOP: $n pieces, not $N"; exit 2; }
  for f in renders/pieces/piece-[0-9][0-9][0-9].mp4; do echo "file '$P/$f'"; done > renders/pieces/list.txt
  ffmpeg -v error -y -f concat -safe 0 -i renders/pieces/list.txt -c copy -movflags +faststart $PIC || { note "STOP: concat failed"; exit 3; }
  frames=$(ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames -of csv=p=0 $PIC)
  note "joined: $frames frames ($TOTAL wanted), $(du -h $PIC | cut -f1)"
  [ "$frames" = $TOTAL ] || { note "STOP: frame count"; exit 4; }
fi
if [[ $step == all || $step == mux ]]; then
  floor 500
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
  # Lesson 7: the joins from the pieces' records (one boundary is off the 1,800-frame grid: render-pieces.sh, span)
  JOINS=$(python3 -I -c "import glob,json;print(' '.join(str(s) for s in sorted(json.load(open(p))['frames'][0] for p in glob.glob('renders/pieces/piece-[0-9][0-9][0-9].json'))[1:]))")
  at=$(python3 -I -c "import sys;print(','.join(f'{f/60:.6f}' for s in map(int, sys.argv[1:]) for f in (s - 1, s)))" $JOINS)
  snapshot $J/snap "$at"; note "join snapshots exit $?: $(ls $J/snap/*.png 2>/dev/null | wc -l) frames"
  for s in $JOINS; do for f in $((s - 1)) $s; do frame $PIC $f $J/film-f$f.png; done; done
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
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'renders/film-draft-01.mp4', '-vf', f'select=eq(n\\,{f})',
                        '-frames:v', '1', f'review/film-01/scene-{m.group(1)}-f{f}.png'], check=True)
EOF
  note "scene frames: $(ls $R/scene-*.png | wc -l)"
fi
if [[ $step == all || $step == measure ]]; then
  mkdir -p review/film-01-measure
  $H python3 $SKILL/scripts/measure.py render $FILM --out review/film-01-measure --every 2 > $LOG/B2-measure.txt 2>&1
  note "measure render exit $?"
  $H python3 tools/film-events.py $FILM --measure review/film-01-measure --fps 60 > $LOG/B2-events.txt 2>&1
  note "film-events exit $?"
fi
if [[ $step == all || $step == cuts ]]; then
  $H python3 -I tools/film-cuts.py $FILM --out $R/cuts --fps 60 > $LOG/B2-cuts.txt 2>&1
  note "cuts exit $?"
fi
if [[ $step == all || $step == sync ]]; then
  $H python3 -I tools/sync-check.py $FILM --film --out $R/sync > $LOG/B2-sync.txt 2>&1
  note "sync exit $?"
fi
if [[ $step == all || $step == sheets ]]; then
  ST1="drawtext=text='%{pts\:hms}':x=6:y=6:fontsize=18:fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=3"
  ffmpeg -v error -y -i $FILM -vf "select='not(mod(n\,120))',scale=240:-2,$ST1,tile=8x36" -frames:v 1 -fps_mode passthrough -q:v 3 $R/film-draft-01-contact-2s.jpg
  note "sheet (every 2 s) exit $?: $(python3 -c "from PIL import Image;print(Image.open('$R/film-draft-01-contact-2s.jpg').size)")"
  ST2="drawtext=text='%{pts\:hms}':x=3:y=3:fontsize=13:fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=2"
  ffmpeg -v error -y -i $FILM -vf "select='not(mod(n\,360))',scale=192:-2,$ST2,tile=10x10" -frames:v 1 -fps_mode passthrough -q:v 4 $R/film-draft-01-contact-6s-small.jpg
  note "small sheet (every 6 s) exit $?: $(python3 -c "from PIL import Image;print(Image.open('$R/film-draft-01-contact-6s-small.jpg').size)")"
fi
note "finish $step done"
