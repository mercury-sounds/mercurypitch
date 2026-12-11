#!/bin/bash
# Part B, step 3 of Lesson 6's final run: the 60 fps picture in pieces, as Lesson 5's (its DECISIONS 265 to 268;
# piece-root.py and piece.mjs are its copies). check first (0 errors), then each 1,800-frame piece in turn: its own
# project (the film's root with only the scenes on screen in the piece, no soundtrack), `lint` on it with errors
# blocking (render --strict's gate: the API's plan has no lint of its own), the renderer's plan in /dev/shm/l6-plan
# (the extract cache in /dev/shm/l6-cache, cleared once the plan has its copies), the piece's frames by a fresh process
# with one browser, then /dev/shm cleared, a failed piece included. Quality 'high', 1920x1080, 60 fps, video only.
#   setsid nohup bash lab/final-run/render-pieces.sh > lab/final-run/logs/B3-render-pieces.out 2>&1 &
# Each piece takes one heavy slot ($S/bin/heavy), so the Lesson 7 builders get their turns between pieces. A piece waits
# for 6 GiB free under the memory cap (up to 20 minutes), and a watchdog stops it cleanly under 1.5 GiB. It stops
# before a piece if the disk has under 350 MB free (the coordinator's floor, about 300 MB, plus a piece).
# Resumable: a piece already in renders/pieces/ is kept. State: lab/final-run/render-pieces.state.
S=/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P=$S/l6film
cd "$P" || exit 1
F=$P/lab/final-run
LOG=$F/logs
ST=$F/render-pieces.state
MEM=$LOG/B3-memory.tsv
OUT=$P/renders/pieces
PROJ=$S/l6film-pieces
PLAN=/dev/shm/l6-plan
XC=/dev/shm/l6-cache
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
TOTAL=$(python3 -c "import math;print(math.ceil(562.105 * 60 - 1e-9))")
N=$(( (TOTAL + CHUNK - 1) / CHUNK ))

if [ "${1:-}" = one ]; then
  # one piece, run inside a heavy slot: render-pieces.sh one <i>
  i=$2; f=$(printf '%s/piece-%03d.mp4' "$OUT" $i)
  ls -A $DC 2>/dev/null | sort > $F/cache-before-B3.txt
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
  trap 'kill $LOGGER 2>/dev/null; rm -rf $PLAN $XC "${f%.mp4}.tmp.mp4"; comm -13 $F/cache-before-B3.txt <(ls -A $DC 2>/dev/null | sort) | while read -r e; do [ -n "$e" ] && rm -rf "$DC/$e"; done' EXIT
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
  [ "$dk" -lt 358400 ] && { note "STOP: $((dk / 1024)) MB free on disk before piece $i, under 350"; exit 8; }
  t0=$(date +%s)
  scenes=$(python3 $F/piece-root.py $i $CHUNK "$PROJ/p$i")
  npx --yes hyperframes@0.8.97 lint "$PROJ/p$i" --json > "$LOG/B3-piece-$i-lint.json" 2>&1
  le=$(python3 -c "import json,sys;s=open(sys.argv[1]).read();d=json.loads(s[s.index('{'):]);print(d.get('errorCount', d.get('totalErrors', len([x for x in d.get('findings', []) if x.get('severity') == 'error']))))" "$LOG/B3-piece-$i-lint.json" 2>/dev/null)
  [ "$le" = 0 ] || { note "STOP: piece $i lint errors: ${le:-unread} (logs/B3-piece-$i-lint.json)"; exit 10; }
  rm -rf $PLAN $XC
  run_watched node $F/piece.mjs plan $PLAN "$PROJ/p$i" $CHUNK > "$LOG/B3-piece-$i-plan.txt" 2>&1; rc=$?
  pk1=$PEAK_USE; mf1=$MIN_FREE; shm=$(du -sh $PLAN 2>/dev/null | cut -f1)
  rm -rf $XC
  [ $rc = 0 ] || { note "STOP: piece $i plan exit $rc (logs/B3-piece-$i-plan.txt)"; exit 5; }
  pl=$(grep '^PLAN ' "$LOG/B3-piece-$i-plan.txt" | tail -1 | cut -c6-)
  python3 -c "import json,sys;p=json.loads(sys.argv[1]);sys.exit(0 if p['totalFrames']==$TOTAL and p['chunkCount']==$N and p['fps']==60 else 1)" "$pl" \
    || { note "STOP: piece $i plan is not the film's grid ($TOTAL frames, $N chunks, 60 fps): $(echo "$pl" | cut -c1-300)"; exit 9; }
  t1=$(date +%s)
  run_watched node $F/piece.mjs chunk $PLAN $i "${f%.mp4}.tmp.mp4" > "$LOG/B3-piece-$i.txt" 2>&1; rc=$?
  rm -rf $PLAN
  [ $rc = 0 ] || { note "STOP: piece $i exit $rc after $(( $(date +%s) - t1 )) s (logs/B3-piece-$i.txt)"; exit 7; }
  mv "${f%.mp4}.tmp.mp4" "$f"
  [ $pk1 -gt $PEAK_USE ] && PEAK_USE=$pk1
  [ $mf1 -lt $MIN_FREE ] && MIN_FREE=$mf1
  note "piece $i ($scenes): lint 0 errors, plan $((t1 - t0)) s ($shm), frames $(( $(date +%s) - t1 )) s, $(du -h "$f" | cut -f1), peak use $(gib $PEAK_USE) GiB, least free $(gib $MIN_FREE) GiB, disk $(( $(disk_kb) / 1024 )) MB free"
  exit 0
fi

exec 9> $F/render-pieces.lock
flock -n 9 || { echo "another render-pieces.sh is running"; exit 1; }
mkdir -p "$OUT" "$PROJ"
[ -s "$MEM" ] || printf 'utc\tpiece\tcgroup_usage_gib\tfree_gib\tplan_shm_mib\tdisk_free_gib\n' > "$MEM"
note "start (pid $$): $TOTAL frames, $N pieces of $CHUNK"
$S/bin/heavy npx --yes hyperframes@0.8.97 check > "$LOG/B3-check.txt" 2>&1; rc=$?
if [ $rc != 0 ] || grep -Eq '(^|[^0-9])[1-9][0-9]* error' "$LOG/B3-check.txt"; then
  note "STOP: check exit $rc or errors (logs/B3-check.txt)"; exit 4
fi
note "check: 0 errors, $(grep -Eo '[0-9]+ warning\(s\)' "$LOG/B3-check.txt" | head -1)"
for ((i = 0; i < N; i++)); do
  f=$(printf '%s/piece-%03d.mp4' "$OUT" $i)
  [ -s "$f" ] && continue
  HEAVY_MIN_GIB=6 $S/bin/heavy bash $F/render-pieces.sh one $i; rc=$?
  [ $rc = 0 ] || { note "STOP: piece $i ended $rc"; exit $rc; }
done
note "all $N pieces rendered"
