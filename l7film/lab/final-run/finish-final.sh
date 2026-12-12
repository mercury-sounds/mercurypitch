#!/bin/bash
# LEAD-ANSWERS 187, item 5 (Part C): the final, renders/film-final-60.mp4 and film-final-60-music-only.mp4, measured into
# review/final-film/ and review/final-measure/ (the brief's Part C). finish-film-02.sh copied; changed only: the paths,
# logs 187-C-*, state finish-final.state, lock finish-final.lock, cache list cache-before-187-C.txt, the sheets' names.
# finish-film-02.sh's header follows. LEAD-ANSWERS 185, step 5 and 6: film-draft-02. Part B's finish-film.sh, copied;
# changed: the paths, logs, state, lock and cache list, and item 9: both muxes put the
# sound 800 samples later (adelay 800 samples of silence at the head, atrim to the WAV's own sample count, so 800 come
# off the tail and the length stays 560.900 s), checked by lab/final-run/mux-lag.py (+800 samples against the WAV, and
# draft-01's 0); the sync check reads the sound as muxed (--audio=self); frame 0 against draft-01's frame 0 (Lesson 6's
# last frame, item 6).
# Part B's notes, kept: join the pieces, count
# the frames, mux full.wav and music-only.wav onto the one picture (video stream copied), check every join against
# snapshots of the root (joincheck.py), frames 0 and 1 against snapshots, a frame from every scene, measure.py render
# and film-events, the cuts (tools/film-cuts.py) and the sync check (tools/sync-check.py --film), the loudness and the
# two contact sheets in review/final-film/ (every 2 s, 240 px a frame, 1,920 px wide; every 6 s, 192 px, 1,920 px wide). Heavy steps through $S/bin/heavy. Snapshot cache entries it adds are removed.
#   setsid nohup timeout 3h bash lab/final-run/finish-final.sh [step] > lab/final-run/logs/187-C-finish.out 2>&1 &
# step: all (default) | join | mux | lag | joins | frames | measure | cuts | sync | sheets
S=/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P=$S/l7film
cd "$P" || exit 1
H=$S/bin/heavy
F=$P/lab/final-run
LOG=$F/logs
ST=$F/finish-final.state
R=review/final-film
SKILL=/home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer
DC=/tmp/hyperframes-extract-cache-0
FILM=renders/film-final-60.mp4; MO=renders/film-final-60-music-only.mp4; PIC=renders/pieces/picture.mp4
export HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_TELEMETRY=1
note() { echo "$(date -u +%FT%TZ) $*" | tee -a "$ST"; }
TOTAL=$(python3 -c "import math;print(math.ceil(560.895 * 60 - 1e-9))"); CHUNK=1800; N=$(( (TOTAL + CHUNK - 1) / CHUNK ))
step=${1:-all}
mkdir -p $R
# Lesson 7: a lock (never two copies) and the brief's disk floor (1 GB) before the steps that write films
exec 9> $F/finish-final.lock
flock -n 9 || { echo "another finish-final.sh is running"; exit 1; }
floor() { local mb; mb=$(df -BM --output=avail / | tail -n 1 | tr -dc 0-9); [ "$mb" -ge $(( 1100 + $1 )) ] || { note "STOP: $mb MB free on disk, under 1,100 MB plus the $1 MB the next step writes"; exit 11; }; }
snapshot() {   # snapshot <dir> <times>: hyperframes snapshot of the root, its cache entries removed after
  ls -A $DC 2>/dev/null | sort > $F/cache-before-187-C.txt
  [ -e "$1" ] && { note "STOP: $1 is there from an earlier run; remove it by its literal path first"; exit 12; }   # Lesson 7: no rm -rf by a variable
  $H npx --yes hyperframes@0.8.97 snapshot . --at "$2" --no-end -o "$1" > "$1.log" 2>&1; local rc=$?
  comm -13 $F/cache-before-187-C.txt <(ls -A $DC 2>/dev/null | sort) > "$1.cache-new.txt"   # removed by hand, by literal path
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
    # LEAD-ANSWERS 185, item 9: the sound 800 samples (one 60 fps frame) later: 800 samples of silence at the head, and
    # cut to the WAV's own sample count, so 800 come off the tail and the length is kept
    ns=$(python3 -I -c "import wave,sys;print(wave.open(sys.argv[1]).getnframes())" assets/audio/${v%%:*}.wav)
    ffmpeg -v error -y -i $PIC -i assets/audio/${v%%:*}.wav -map 0:v:0 -map 1:a:0 \
      -c:v copy -af "adelay=delays=800S:all=1,atrim=end_sample=$ns" -c:a aac -b:a 192k -ar 48000 -movflags +faststart ${v#*:} || { note "STOP: mux ${v%%:*}"; exit 5; }
    note "muxed ${v#*:}: $(du -h ${v#*:} | cut -f1), $(ffprobe -v error -show_entries format=duration -of csv=p=0 ${v#*:}) s"
  done
  ffprobe -v error -count_frames -show_entries stream=codec_type,codec_name,profile,width,height,r_frame_rate,nb_read_frames,duration,sample_rate:format=duration,size -of json $FILM > $R/probe.json
  : > $R/loudness.txt
  for x in $FILM $MO assets/audio/full.wav assets/audio/music-only.wav; do
    echo "$x: $(ffmpeg -hide_banner -nostats -i $x -af ebur128=peak=true -f null - 2>&1 | grep -A12 'Summary' | grep -E 'I:|LRA:|Peak:' | tr -s ' ' | tr '\n' ' ')" >> $R/loudness.txt
  done
  note "probe and loudness done"
fi
if [[ $step == all || $step == mux || $step == lag ]]; then
  # LEAD-ANSWERS 185, item 9: where each film's sound sits against its WAV (+800 samples), and draft-01's (0)
  : > $R/mux-lag.txt
  for v in full:$FILM music-only:$MO; do
    { echo "## ${v#*:} against assets/audio/${v%%:*}.wav"; python3 -I $F/mux-lag.py ${v#*:} assets/audio/${v%%:*}.wav; echo; } >> $R/mux-lag.txt 2>&1
  done
  # draft-01's, measured before it could be deleted (LEAD-ANSWERS 185, addendum): lab/final-run/draft-01-keep/
  cat $F/draft-01-keep/mux-lag-draft-01.txt >> $R/mux-lag.txt
  note "mux lag: $(grep -E '^median' $R/mux-lag.txt | tr '\n' ';')"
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
  # LEAD-ANSWERS 185, item 6: frame 0 stays Lesson 6's: the final's frame 0 against draft-01's (kept as a PNG in
  # lab/final-run/draft-01-keep/, so draft-01 may be deleted first: LEAD-ANSWERS 185, addendum)
  cp -p $F/draft-01-keep/draft-01-f0.png $D/draft-01-f0.png
  python3 -I -c "
import numpy as np, sys
from PIL import Image
a, b = (np.asarray(Image.open(p).convert('RGB'), dtype=np.int16) for p in sys.argv[1:3])
d = np.abs(a - b).max(2)
print(f'frame 0, the final against draft-01: {int((d > 0).sum())} pixels differ, {int((d > 8).sum())} by more than 8 levels, largest {int(d.max())}')
" $D/film-f0.png $D/draft-01-f0.png > $D/frame0-vs-draft01.txt 2>&1
  note "$(cat $D/frame0-vs-draft01.txt)"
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
  floor 250
  mkdir -p review/final-measure
  $H python3 $SKILL/scripts/measure.py render $FILM --out review/final-measure --every 2 > $LOG/187-C-measure.txt 2>&1
  note "measure render exit $?"
  $H python3 tools/film-events.py $FILM --measure review/final-measure --fps 60 > $LOG/187-C-events.txt 2>&1
  note "film-events exit $?"
fi
if [[ $step == all || $step == cuts ]]; then
  $H python3 -I tools/film-cuts.py $FILM --out $R/cuts --fps 60 > $LOG/187-C-cuts.txt 2>&1
  note "cuts exit $?"
fi
if [[ $step == all || $step == sync ]]; then
  # LEAD-ANSWERS 185, item 9: the sound as muxed (the film's own track), not full.wav on the film clock
  $H python3 -I tools/sync-check.py $FILM --film --audio=self --out $R/sync > $LOG/187-C-sync.txt 2>&1
  note "sync exit $?"
fi
if [[ $step == all || $step == sheets ]]; then
  ST1="drawtext=text='%{pts\:hms}':x=6:y=6:fontsize=18:fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=3"
  ffmpeg -v error -y -i $FILM -vf "select='not(mod(n\,120))',scale=240:-2,$ST1,tile=8x36" -frames:v 1 -fps_mode passthrough -q:v 3 $R/film-final-60-contact-2s.jpg
  note "sheet (every 2 s) exit $?: $(python3 -c "from PIL import Image;print(Image.open('$R/film-final-60-contact-2s.jpg').size)")"
  ST2="drawtext=text='%{pts\:hms}':x=3:y=3:fontsize=13:fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=2"
  ffmpeg -v error -y -i $FILM -vf "select='not(mod(n\,360))',scale=192:-2,$ST2,tile=10x10" -frames:v 1 -fps_mode passthrough -q:v 4 $R/film-final-60-contact-6s-small.jpg
  note "small sheet (every 6 s) exit $?: $(python3 -c "from PIL import Image;print(Image.open('$R/film-final-60-contact-6s-small.jpg').size)")"
fi
note "finish $step done"
