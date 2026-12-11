#!/bin/bash
# Group B's polish pass (LEAD-ANSWERS 121): every heavy proof, one job at a time through the heavy helper. This round's
# frame-exact stills go to lab/<scene>/polish/<set>/ (fix-snap.sh writes to lab/<scene>/fix/<set>/ and is moved on);
# the fix round's clips, clip stills and measure folders are in lab/<scene>/pre-polish/.
# Run from the film's root:  bash lab/s05-shape/polish-run.sh <step> ...   steps: snaps render plus4 cuts clear contrast root
S=/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
export HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_TELEMETRY=1
# the card at 0.4, 1.2 and 2.0 (S7 also through the card's out, 1.87 to 2.25, and the specimen's leave from 2.35);
# "+4": every frame of the whole scene's 60 fps render from 29.2 to 29.9 (frames 1752 to 1794: the snapshot quantises
# some times, 29.80 and 29.8167 gave one image, so the frames come from the render, after `render`)
CARD=0.4,1.2,2.0
S7_CARD=0.4,1.2,2.0,2.1,2.2,2.25,2.3,2.45
snap() {   # snap <scene> <set> <times>: fix-snap.sh, then its folder moved to polish/
  bash lab/s05-shape/fix-snap.sh "$1" "_p-$2" "$3"
  mkdir -p "lab/$1/polish"; rm -rf "lab/$1/polish/$2"; mv "lab/$1/fix/_p-$2" "lab/$1/polish/$2"
}
for step in "$@"; do
  echo "== $step $(date -u +%T)"
  case $step in
    snaps)
      snap s05-shape card "$CARD"
      snap s07-slide card "$S7_CARD"
      snap s06-far card "$CARD" ;;
    plus4)
      d=lab/s07-slide/polish/plus4-clip; rm -rf $d; mkdir -p $d
      ffmpeg -hide_banner -loglevel error -y -i lab/s07-slide/clip-60fps.mp4 -vf "select='between(n\,1752\,1794)'" -fps_mode passthrough -start_number 1752 $d/f%04d.png
      for f in $d/f*.png; do n=$(basename $f .png); n=${n#f}; mv $f $d/still-$(python3 -c "print(f'{$n / 60:.2f}')").png; done
      python3 -I lab/s05-shape/fix-crops.py $d 1220,180,1440,360 9 lab/s07-slide/polish/sheet-plus4.png
      python3 -I lab/s07-slide/polish/plus4-track.py > lab/s07-slide/polish/PLUS4.md ;;
    render)
      bash lab/s05-shape/render-b.sh s05-shape s07-slide
      bash lab/s05-shape/cut-b.sh s05-shape s07-slide ;;
    cuts)
      python3 -I lab/s05-shape/cuts-b.py | tail -4 ;;
    clear)
      for n in s05-shape s07-slide; do $S/bin/heavy node tools/clearance.mjs $n 2>&1 | tail -4; done ;;
    contrast)   # the card, and the settled labels the fix round checked (the lab project is the last render's)
      $S/bin/heavy npx --yes hyperframes@0.8.97 check lab/s05-shape/proj --at=0.4,1.2,2.0,6.2,26.0,38.9 > lab/s05-shape/polish/check-contrast.log 2>&1; tail -3 lab/s05-shape/polish/check-contrast.log
      $S/bin/heavy npx --yes hyperframes@0.8.97 check lab/s07-slide/proj --at=1.2,2.3,20.6,30.0,30.6,32.5,42.0,46.0 > lab/s07-slide/polish/check-contrast.log 2>&1; tail -3 lab/s07-slide/polish/check-contrast.log ;;
    root)
      $S/bin/heavy npx --yes hyperframes@0.8.97 check > lab/s05-shape/polish/ROOT-CHECK.txt 2>&1; tail -5 lab/s05-shape/polish/ROOT-CHECK.txt ;;
  esac
done
echo "== done $(date -u +%T)"
