#!/bin/bash
# Group B's fix round (LEAD-ANSWERS 111 to 116): every heavy proof, one job at a time through the heavy helper.
# Run from the film's root:  bash lab/s05-shape/fix-run.sh <step> ...   steps: prefix clear snaps render contrast root
S=/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
export HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_TELEMETRY=1
. lab/s05-shape/fix-times.sh
SC=(s05-shape s06-far s07-slide)
for step in "$@"; do
  echo "== $step $(date -u +%T)"
  case $step in
    prefix)   # the round's first clips replace the old ones: the old ones move to lab/<scene>/pre-fix/ (once)
      for n in "${SC[@]}"; do d=lab/$n; [ -d $d/pre-fix ] && continue; mkdir -p $d/pre-fix
        for f in $d/clip*.mp4 $d/clip-still-*.png $d/sheet-*.jpg $d/CLEARANCE.md $d/clearance.json $d/check-*.log; do [ -e "$f" ] && mv "$f" $d/pre-fix/; done
        for m in $d/measure-*; do [ -d "$m" ] && mv "$m" $d/pre-fix/; done
      done ;;
    clear)
      for n in "${SC[@]}"; do $S/bin/heavy node tools/clearance.mjs $n 2>&1 | tail -4; done ;;
    snaps)
      bash lab/s05-shape/fix-snap.sh s05-shape sweep "$S5_SWEEP"
      bash lab/s05-shape/fix-snap.sh s05-shape stretch "$S5_STRETCH"
      bash lab/s05-shape/fix-snap.sh s05-shape card "$S5_CARD"
      bash lab/s05-shape/fix-snap.sh s06-far panel "$S6_PANEL"
      bash lab/s05-shape/fix-snap.sh s06-far card "$S6_CARD"
      bash lab/s05-shape/fix-snap.sh s06-far ecopy "$S6_ECOPY"
      bash lab/s05-shape/fix-snap.sh s06-far minus1 "$S6_MINUS1"
      bash lab/s05-shape/fix-snap.sh s07-slide up "$S7_UP"
      bash lab/s05-shape/fix-snap.sh s07-slide down "$S7_DOWN"
      bash lab/s05-shape/fix-snap.sh s07-slide every "$S7_EVERY"
      bash lab/s05-shape/fix-snap.sh s07-slide arrows "$S7_ARROWS"
      bash lab/s05-shape/fix-snap.sh s07-slide def "$S7_DEF"
      bash lab/s05-shape/fix-snap.sh s07-slide card "$S7_CARD"
      # seek order through HyperFrames' own snapshot (the critic's way): 59.0 alone, then after 19.6 and 35.92
      bash lab/s05-shape/fix-snap.sh s07-slide seek-hf-first 59.0
      bash lab/s05-shape/fix-snap.sh s07-slide seek-hf-after 19.6,35.92,59.0 ;;
    render)
      bash lab/s05-shape/render-b.sh s05-shape s06-far s07-slide
      bash lab/s05-shape/cut-b.sh s05-shape s06-far s07-slide ;;
    contrast)   # the settled labels new or changed in this round (five times a run)
      $S/bin/heavy npx --yes hyperframes@0.8.97 check lab/s05-shape/proj --at=6.2,26.0,38.9 > lab/s05-shape/fix/check-contrast.log 2>&1; tail -3 lab/s05-shape/fix/check-contrast.log
      $S/bin/heavy npx --yes hyperframes@0.8.97 check lab/s06-far/proj --at=12.4,17.0,25.0,28.5,54.2 > lab/s06-far/fix/check-contrast.log 2>&1; tail -3 lab/s06-far/fix/check-contrast.log
      $S/bin/heavy npx --yes hyperframes@0.8.97 check lab/s07-slide/proj --at=20.6,30.6,32.5,42.0,46.0 > lab/s07-slide/fix/check-contrast.log 2>&1; tail -3 lab/s07-slide/fix/check-contrast.log ;;
    root)
      $S/bin/heavy npx --yes hyperframes@0.8.97 check > lab/s05-shape/fix/ROOT-CHECK.txt 2>&1; tail -5 lab/s05-shape/fix/ROOT-CHECK.txt ;;
  esac
done
echo "== done $(date -u +%T)"
