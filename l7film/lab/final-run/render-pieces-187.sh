#!/bin/bash
# LEAD-ANSWERS 187, item 5 (Part C): render-pieces-185.sh copied for the final, the pieces whose records no longer match
# their inputs after Fix A (the 9 merc chunks) and Fix B (S11); as 185's otherwise. 185's header follows.
# LEAD-ANSWERS 185, step 4: render-pieces.sh copied for draft-02, the pieces whose records no longer match their inputs
# (lab/final-run/pieces-stale.py); each such piece's MP4 is removed by its literal path first, and this script renders
# every piece that has none, as before. Changed only: its own state (render-pieces-187.state), logs (187-B1-*), cache
# lists (cache-before-187-B1.txt, cache-new-187-B1-<i>.txt), and the name it calls itself by. The lock is the same file
# as Part B's (render-pieces.lock), so the two can never run at once.
# Part B, step 1 of Lesson 7's final run (Lesson 6's render-pieces.sh, copied: paths and this film's numbers): the 60 fps
# picture in pieces, as Lesson 5's (its DECISIONS 265 to 268;
# piece-root.py and piece.mjs are its copies). check first (0 errors), then each 1,800-frame piece in turn: its own
# project (the film's root with only the scenes on screen in the piece, no soundtrack), `lint` on it with errors
# blocking (render --strict's gate: the API's plan has no lint of its own), the renderer's plan in /dev/shm/l7-plan
# (the extract cache in /dev/shm/l7-cache, cleared once the plan has its copies), the piece's frames by a fresh process
# with one browser, then /dev/shm cleared, a failed piece included. Quality 'high', 1920x1080, 60 fps, video only.
#   setsid nohup timeout 8h bash lab/final-run/render-pieces-187.sh > lab/final-run/logs/187-B1-render-pieces.out 2>&1 &
# Each piece takes one heavy slot ($S/bin/heavy), so other work gets its turns between pieces. A piece waits
# for 6 GiB free under the memory cap (up to 20 minutes), and a watchdog stops it cleanly under 1.5 GiB. It stops
# before a piece if the disk has under 1,100 MB free (the brief's floor, 1 GB, plus a piece and margin).
# Resumable: a piece already in renders/pieces/ is kept. State: lab/final-run/render-pieces-187.state.
S=/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P=$S/l7film
cd "$P" || exit 1
F=$P/lab/final-run
LOG=$F/logs
ST=$F/render-pieces-187.state
MEM=$LOG/187-B1-memory.tsv
OUT=$P/renders/pieces
PROJ=$S/l7film-pieces
PLAN=/dev/shm/l7-plan
XC=/dev/shm/l7-cache
DC=/tmp/hyperframes-extract-cache-0
CHUNK=1800
GiB=1073741824
export PRODUCER_MAX_WORKERS=1 HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_TELEMETRY=1
export HYPERFRAMES_EXTRACT_CACHE_DIR=$XC HYPERFRAMES_EXTRACT_CACHE_MAX_MB=8192
note() { echo "$(date -u +%FT%TZ) $*" | tee -a "$ST"; }
gib() { awk -v b="$1" 'BEGIN{printf "%.2f", b/1073741824}'; }
CG=/sys/fs/cgroup/memory$(awk -F: '$2 ~ /(^|,)memory(,|$)/ {print $3; exit}' /proc/self/cgroup)
free_bytes() {   # bin/heavy's formula: the limit, less what is used, plus the inactive page cache
  local lim use inact
  lim=$(cat "$CG/memory.limit_in_bytes"); use=$(cat "$CG/memory.usage_in_bytes")
  inact=$(awk '$1 == "total_inactive_file" {print $2}' "$CG/memory.stat")
  echo $(( lim - use + ${inact:-0} ))
}
disk_kb() { df -k / | awk 'NR==2 {print $4}'; }
TOTAL=$(python3 -c "import math;print(math.ceil(560.895 * 60 - 1e-9))")
N=$(( (TOTAL + CHUNK - 1) / CHUNK ))
# Lesson 7's brief, its seek rule: no piece starts inside a seek residual. On this clock S7's range beads' rims differ
# with seek history from S7 8.0 to 14.25 s (lab/final-run/seek-B/), and film 180.0 (frame 10800, S7 8.875) is inside;
# so that one boundary moves to film 175.0 (frame 10500, S7 3.875, 0 px with every history tried). Piece 5 is then
# frames 9000 to 10499 (chunk 6 of a 1,500-frame grid) and piece 6 frames 10500 to 12599 (chunk 5 of a 2,100-frame
# grid); every other piece is chunk i of the 1,800-frame grid. span <piece>: its grid's chunk size and its chunk index.
span() { case $1 in 5) echo '1500 6' ;; 6) echo '2100 5' ;; *) echo "$CHUNK $1" ;; esac; }

if [ "${1:-}" = one ]; then
  # one piece, run inside a heavy slot: render-pieces.sh one <i>
  i=$2; f=$(printf '%s/piece-%03d.mp4' "$OUT" $i)
  read -r c j <<< "$(span $i)"; nc=$(( (TOTAL + c - 1) / c ))   # this piece's grid: chunk size c, index j, nc chunks
  ls -A $DC 2>/dev/null | sort > $F/cache-before-187-B1.txt
  (
    while true; do
      use=$(cat "$CG/memory.usage_in_bytes"); fb=$(free_bytes)
      ex=$(du -sck $PLAN $XC 2>/dev/null | tail -1 | cut -f1); ex=${ex:-0}
      awk -v t="$(date -u +%FT%TZ)" -v p="piece-$i" -v u="$use" -v f="$fb" -v e="$ex" -v d="$(disk_kb)" \
        'BEGIN{printf "%s\t%s\t%.2f\t%.2f\t%.2f\t%.2f\n", t, p, u/2^30, f/2^30, e/2^20, d/2^20}' >> "$MEM"
      sleep 30
    done
  ) &
  LOGGER=$!
  # Lesson 7's rules: rm -rf by literal path only, so the extract cache's new entries (none expected: the cache is in
  # /dev/shm/l7-cache) are listed for removal by hand, not removed by a variable
  trap 'kill $LOGGER 2>/dev/null; rm -rf /dev/shm/l7-plan /dev/shm/l7-cache; rm -f "${f%.mp4}.tmp.mp4"; comm -13 $F/cache-before-187-B1.txt <(ls -A $DC 2>/dev/null | sort) > $F/cache-new-187-B1-$i.txt' EXIT
  run_watched() {   # "$@" in its own process group, watched every 2 s; sets PEAK_USE and MIN_FREE
    setsid "$@" &
    local pid=$! fb use
    PEAK_USE=0; MIN_FREE=$((99 * GiB))
    while kill -0 $pid 2>/dev/null; do
      fb=$(free_bytes); use=$(cat "$CG/memory.usage_in_bytes")
      [ "$use" -gt "$PEAK_USE" ] && PEAK_USE=$use
      [ "$fb" -lt "$MIN_FREE" ] && MIN_FREE=$fb
      if [ "$fb" -lt $((3 * GiB / 2)) ]; then
        note "WATCHDOG: $(gib $fb) GiB free, stopping piece $i"
        kill -TERM -- -$pid 2>/dev/null; sleep 10; kill -KILL -- -$pid 2>/dev/null
        wait $pid 2>/dev/null
        return 99
      fi
      sleep 2
    done
    wait $pid
  }
  w=0
  while [ "$(free_bytes)" -lt $((6 * GiB)) ]; do
    [ $w -ge 1200 ] && { note "STOP: under 6 GiB free for 20 minutes before piece $i"; exit 6; }
    sleep 10; w=$((w + 10))
  done
  dk=$(disk_kb)
  [ "$dk" -lt 1126400 ] && { note "STOP: $((dk / 1024)) MB free on disk before piece $i, under 1,100"; exit 8; }
  t0=$(date +%s)
  scenes=$(python3 $F/piece-root.py $j $c "$PROJ/p$i")
  npx --yes hyperframes@0.8.97 lint "$PROJ/p$i" --json > "$LOG/187-B1-piece-$i-lint.json" 2>&1
  le=$(python3 -c "import json,sys;s=open(sys.argv[1]).read();d=json.loads(s[s.index('{'):]);print(d.get('errorCount', d.get('totalErrors', len([x for x in d.get('findings', []) if x.get('severity') == 'error']))))" "$LOG/187-B1-piece-$i-lint.json" 2>/dev/null)
  [ "$le" = 0 ] || { note "STOP: piece $i lint errors: ${le:-unread} (logs/187-B1-piece-$i-lint.json)"; exit 10; }
  rm -rf /dev/shm/l7-plan /dev/shm/l7-cache
  run_watched node $F/piece.mjs plan $PLAN "$PROJ/p$i" $c > "$LOG/187-B1-piece-$i-plan.txt" 2>&1; rc=$?
  pk1=$PEAK_USE; mf1=$MIN_FREE; shm=$(du -sh $PLAN 2>/dev/null | cut -f1)
  rm -rf /dev/shm/l7-cache
  [ $rc = 0 ] || { note "STOP: piece $i plan exit $rc (logs/187-B1-piece-$i-plan.txt)"; exit 5; }
  pl=$(grep '^PLAN ' "$LOG/187-B1-piece-$i-plan.txt" | tail -1 | cut -c6-)
  python3 -c "import json,sys;p=json.loads(sys.argv[1]);sys.exit(0 if p['totalFrames']==$TOTAL and p['chunkCount']==$nc and p['fps']==60 else 1)" "$pl" \
    || { note "STOP: piece $i plan is not the film's grid ($TOTAL frames, $nc chunks of $c, 60 fps): $(echo "$pl" | cut -c1-300)"; exit 9; }
  t1=$(date +%s)
  run_watched node $F/piece.mjs chunk $PLAN $j "${f%.mp4}.tmp.mp4" > "$LOG/187-B1-piece-$i.txt" 2>&1; rc=$?
  rm -rf /dev/shm/l7-plan
  [ $rc = 0 ] || { note "STOP: piece $i exit $rc after $(( $(date +%s) - t1 )) s (logs/187-B1-piece-$i.txt)"; exit 7; }
  mv "${f%.mp4}.tmp.mp4" "$f"
  # Lesson 7's brief: each piece's frame span and the sha256 of every scene file it shows (and of the hosts' passes
  # those scenes play, the root and the kit), so a later fix re-renders only the pieces it changes
  python3 -I - "$P" $i $j $c $TOTAL "${f%.mp4}.json" $scenes <<'EOF'
import hashlib, json, os, re, sys
P, i, j, n, total, out, scenes = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6], sys.argv[7:]
sha = lambda p: hashlib.sha256(open(os.path.join(P, p), 'rb').read()).hexdigest()
a, b = j * n, min((j + 1) * n, total)
kit = hashlib.sha256()
for e in sorted(os.listdir(os.path.join(P, 'assets/lib'))):
    kit.update(e.encode() + b'\0' + open(os.path.join(P, 'assets/lib', e), 'rb').read())
rec = {'piece': i, 'grid': [n, j], 'frames': [a, b - 1], 'film_s': [round(a / 60, 4), round(b / 60, 4)], 'scenes': {}, 'passes': {},
       'index.html': sha('index.html'), 'assets/lib': kit.hexdigest()}
for s in scenes:
    src = f'compositions/{s}.html'
    rec['scenes'][src] = sha(src)
    for m in sorted(set(re.findall(r'assets/merc/[A-Za-z0-9._-]+\.webm', open(os.path.join(P, src)).read()))):
        rec['passes'][m] = sha(m)
json.dump(rec, open(out, 'w'), indent=1)
EOF
  [ $pk1 -gt $PEAK_USE ] && PEAK_USE=$pk1
  [ $mf1 -lt $MIN_FREE ] && MIN_FREE=$mf1
  note "piece $i (frames $((j * c)) on, $c-frame grid; $scenes): lint 0 errors, plan $((t1 - t0)) s ($shm), frames $(( $(date +%s) - t1 )) s, $(du -h "$f" | cut -f1), peak use $(gib $PEAK_USE) GiB, least free $(gib $MIN_FREE) GiB, disk $(( $(disk_kb) / 1024 )) MB free"
  exit 0
fi

exec 9> $F/render-pieces.lock
flock -n 9 || { echo "another render-pieces.sh is running"; exit 1; }
mkdir -p "$OUT" "$PROJ"
[ -s "$MEM" ] || printf 'utc\tpiece\tcgroup_usage_gib\tfree_gib\tplan_shm_mib\tdisk_free_gib\n' > "$MEM"
note "start (pid $$): $TOTAL frames, $N pieces of $CHUNK"
$S/bin/heavy npx --yes hyperframes@0.8.97 check > "$LOG/187-B1-check.txt" 2>&1; rc=$?
if [ $rc != 0 ] || grep -Eq '(^|[^0-9])[1-9][0-9]* error' "$LOG/187-B1-check.txt"; then
  note "STOP: check exit $rc or errors (logs/187-B1-check.txt)"; exit 4
fi
note "check: 0 errors, $(grep -Eo '[0-9]+ warning\(s\)' "$LOG/187-B1-check.txt" | head -1)"
for ((i = 0; i < N; i++)); do
  f=$(printf '%s/piece-%03d.mp4' "$OUT" $i)
  [ -s "$f" ] && continue
  HEAVY_MIN_GIB=6 $S/bin/heavy bash $F/render-pieces-187.sh one $i; rc=$?
  [ $rc = 0 ] || { note "STOP: piece $i ended $rc"; exit $rc; }
done
python3 -I - "$OUT" <<'EOF' > "$OUT/PIECES.md"
import glob, json, os, sys
D = sys.argv[1]
print('# The pieces of film-final-60 (60 fps; LEAD-ANSWERS 187 rendered again the pieces whose records no longer matched; 1,800 frames each, but pieces 5 and 6: their boundary moved out of S7\'s seek residual)\n')
print('Each piece-NNN.json holds its frame span and the sha256 of every scene file it shows, of the hosts\' passes those')
print('scenes play, of the root and of the kit (`assets/lib/`). A later fix re-renders the pieces whose hashes it changes.\n')
print('| Piece | Frames | Film (s) | Scenes | Size (MB) |')
print('| --- | --- | --- | --- | --- |')
for j in sorted(glob.glob(os.path.join(D, 'piece-[0-9][0-9][0-9].json'))):
    r = json.load(open(j))
    mb = os.path.getsize(j[:-5] + '.mp4') / 1e6
    sc = ', '.join(os.path.basename(s)[:-5] for s in r['scenes'])
    print(f"| {r['piece']:03d} | {r['frames'][0]} to {r['frames'][1]} | {r['film_s'][0]:.3f} to {r['film_s'][1]:.3f} | {sc} | {mb:.1f} |")
EOF
note "all $N pieces rendered; renders/pieces/PIECES.md"
