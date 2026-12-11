#!/bin/bash
# Part B, after finish-film.sh: three joins proved against a continuous render with straddle.sh (each join's frames
# s - 2 to s + 1 rendered inside one 1,300-frame range that crosses it, against the joined picture): join 5 (frame
# 9000, the most pixels apart from its snapshots: the lip trill's fine stroke), join 6 (frame 10500, the boundary moved
# out of S7's seek residual) and join 12 (frame 21600, the largest one-sided difference, 223 levels on frame 21599).
# Waits for finish-film.sh (its lock), then one heavy slot.
#   setsid nohup timeout 1h bash lab/final-run/run-straddle-B.sh > lab/final-run/logs/B2-straddle.out 2>&1 &
S=/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
cd "$S/l7film" || exit 1
exec 9> lab/final-run/run-straddle-B.lock
flock -n 9 || { echo "another run-straddle-B.sh is running"; exit 1; }
ST=lab/final-run/run-straddle-B.state
note() { echo "$(date -u +%FT%TZ) $*" >> "$ST"; }
note "start (pid $$); waiting for finish-film.sh"
flock lab/final-run/finish-film.lock true
mb=$(df -BM --output=avail / | tail -n 1 | tr -dc 0-9)
[ "$mb" -ge 1300 ] || { note "STOP: $mb MB free, under 1,300"; exit 2; }
{ echo '| join frame | frame | changed px over 24 | over 8 | largest | mean |'; echo '| --- | --- | --- | --- | --- | --- |'; } > review/film-01/joins-straddle.md
HEAVY_MIN_GIB=6 "$S/bin/heavy" bash lab/final-run/straddle.sh 9000 10500 21600 >> review/film-01/joins-straddle.md 2> lab/final-run/logs/B2-straddle.err
note "straddle exit $?: $(grep -c '^| [0-9]' review/film-01/joins-straddle.md) rows; new extract-cache entries $(wc -l < lab/final-run/cache-new-straddle.txt 2>/dev/null)"
note "finished"
