#!/bin/bash
# measure.py (the motion-designer skill's) on every kit clip (LEAD-ANSWERS 71): each clip's summary in
# lab/kit-<name>/measure-<clip>/ and one table of holds and low-motion runs in lab/kit-probe/MEASURE.md.
# Run from the film's root inside the heavy helper:  $S/bin/heavy bash lab/kit-src/measure.sh [lab/kit-x/clip.mp4 ...]
# The script is read from the repository the skill lives in (MEASURE overrides it).
set -e
M=${MEASURE:-/home/user/mercurypitch/.claude/skills/motion-designer/scripts/measure.py}
clips=("$@")
[ ${#clips[@]} -eq 0 ] && clips=(lab/kit-lift/clip.mp4 lab/kit-open/clip.mp4 lab/kit-coldopen/clip-0.70.mp4 lab/kit-hosts/clip.mp4
  lab/kit-specimen/clip.mp4 lab/kit-stairs/clip.mp4 lab/kit-gap/clip.mp4 lab/kit-guide/clip-5.50.mp4 lab/kit-turn/clip-4.00.mp4
  lab/kit-mixup/clip-5.40.mp4 lab/kit-recap/clip.mp4 lab/kit-recap/clip-4.00.mp4 lab/kit-board/clip-4.00.mp4 lab/kit-room/clip.mp4
  lab/kit-coldopen/clip.mp4 lab/kit-column/clip.mp4 lab/kit-column/clip-4.50.mp4 lab/kit-swap/clip.mp4)
# MEASURE_TABLE=1: only write the table again from the summaries already there (no measuring)
for c in "${clips[@]}"; do
  [ -n "$MEASURE_TABLE" ] && break
  [ -f "$c" ] || { echo "missing $c"; continue; }
  out="$(dirname "$c")/measure-$(basename "$c" .mp4)"
  python3 "$M" render "$c" --out "$out" > /dev/null
  echo "measured $c -> $out"
done
python3 -I - "${clips[@]}" <<'EOF'
import os, re, sys
rows = ['# measure.py on every kit clip', '',
        'Written by `lab/kit-src/measure.sh` (LEAD-ANSWERS 71): the motion-designer skill\'s `measure.py render` on each clip; '
        'its full summary is in the clip\'s `measure-<clip>/summary.md`. A lab page is not a scene: its static stretches '
        '(a module standing finished while nothing else is drawn) are not the film\'s holds, so each row says what the '
        'clip shows and its holds are read against that.', '',
        '| Clip | fps | Length | Holds inside (longest) | Low-motion runs (largest change) | Single-frame events |', '| - | - | - | - | - | - |']
for c in sys.argv[1:]:
    out = os.path.join(os.path.dirname(c), 'measure-' + os.path.basename(c)[:-4], 'summary.md')
    if not os.path.exists(out):
        continue
    s = open(out).read()
    fps = re.search(r'\| Picture \| \S+ ([\d.]+) fps', s)
    dur = re.search(r'\| Duration \| ([\d.]+) s', s)
    inside = re.search(r'\*\*Inside the film:\*\* ([^\n]*)', s)
    holds = re.findall(r'^\| ([\d.]+) s \| ([\d.]+) s \| ([^|]*)\|$', s.split('## Low motion')[0].split('## Holds')[-1], re.M)
    low = s.split('## Low motion')[-1].split('## Single-frame')[0]
    lows = re.findall(r'^\| ([\d.]+) s \| ([\d.]+) s \| (\d+) \| ([^|]*)\|$', low, re.M)
    ev = s.split('## Single-frame events')[-1].split('## Loop seam')[0]
    evs = re.findall(r'^\| ([\d.]+) s \| (\w+) \|', ev, re.M)
    rows.append(f'| `{c}` | {fps.group(1) if fps else "?"} | {dur.group(1) if dur else "?"} s | {inside.group(1) if inside else "-"} | '
                + ('; '.join(f'{a} s +{b} s ({n})' for a, b, n, _ in lows) or 'none') + ' | '
                + ('; '.join(f'{a} s {k}' for a, k in evs) or 'none') + ' |')
READ = {
    'lab/kit-lift/clip.mp4': 'S1 at F-lift (0 to 3.2) and S7 at P7 (3.2 to 8.0). The rest before the lift (0 to 0.6) and after the '
        'settle (2.0 to 3.2) are the lab\'s: in the film 1e\'s ring runs before it and 1g\'s singing starts 0.1 s after. The pop '
        'at 3.2 is the lab\'s cut between its two slides. The hover (3.65 to 5.62) is in `lab/kit-lift/LIGHT.md`.',
    'lab/kit-open/clip.mp4': 'S1\'s end into the bead (0 to 1.3), the title (1.3 to 4.9), S3\'s landing and its line drawn (4.9 '
        'on). The first 0.5 s is the lab\'s start (the film is mid-hook there).',
    'lab/kit-coldopen/clip-0.70.mp4': '1j and 1k. The jumps every 1/30 s are the hosts\' passes (30 fps video) stepping in a 60 fps '
        'render.',
    'lab/kit-hosts/clip.mp4': 'Every host move. The jumps are the passes\' 30 fps frames; the short holds are the passes\' own '
        'still frames between moves (merc/PASSES.md), which the scenes do not change.',
    'lab/kit-specimen/clip.mp4': 'Chapter 2 in the film\'s order. Each jump is a label landing (0.2 s, linear).',
    'lab/kit-stairs/clip.mp4': 'The rise (0.6 to 1.9) and the letters after it. The hold at 2.1 is the lab standing finished (the '
        'film\'s 4b has the question and Merc\'s leap next).',
    'lab/kit-gap/clip.mp4': 'The measure drawn and its rows counted (0.1 to 2.4); after the count the lab stands finished.',
    'lab/kit-guide/clip-5.50.mp4': '11c: the sweep and its counter on each onset on the plain dashed path, nothing filling (LEAD-ANSWERS 87), at F0 (133.3 px a second; 160 on screen at F-turn, as the board has it).',
    'lab/kit-turn/clip-4.00.mp4': '11e: the reading mark down the doctor lines at 88 px a second and the underlines: no hold.',
    'lab/kit-mixup/clip-5.40.mp4': 'The miniatures\' shrink and drop and the copy drawn; the lab has no dust and no hosts, so its '
        'short holds between steps are the lab\'s (in the film the hosts idle through them).',
    'lab/kit-recap/clip.mp4': 'The matched cut\'s glide and card 1.',
    'lab/kit-recap/clip-4.00.mp4': '12k: the practise cards\' drift (4.6 to 5.8, 14 px, sine.inOut, one composited layer). The lab '
        'has no dust and no hosts: the stand before and after the drift is the lab\'s. The pop at 0.917 is the drift\'s ease-in '
        'crossing measure.py\'s threshold (`frames.csv`: the changed share climbs steadily from 0.0003 to 0.008), not a glitch.',
    'lab/kit-board/clip-4.00.mp4': 'The board\'s opening; it then stands finished in the lab (in the film the hosts and the next '
        'line follow).',
    'lab/kit-room/clip.mp4': 'Every framing and move, 60 fps (36.8 s: it measures the camera; LEAD-ANSWERS 89), the slow pushes '
        'at far 0 and near 2.5 (LEAD-ANSWERS 88). The lab has no hosts and no type that moves: its holds are its rests '
        'between moves and the slow ends of the slow pushes, where a 3 or 6 % push moves less than measure.py\'s threshold '
        'in 0.1 s at 320 px (the longest, 0.8 s at 30.0, the end push\'s sine.inOut start just after the matched cut); in '
        'the film the hosts, the type and the end card move through those spans (`lab/kit-room/MOVES.md`).',
    'lab/kit-coldopen/clip.mp4': '1h\'s end into 1i (0 to 0.7): the seven "≠" on their plates, "+6 semitones" leaving up fast, the hook landing.',
    'lab/kit-column/clip.mp4': 'S12 to S13, the carry (film 514.00 to 516.00): the Leap card\'s glyph beads carried into the column, '
        'its first octave\'s rows in. 60 fps (LEAD-ANSWERS 89).',
    'lab/kit-column/clip-4.50.mp4': 'S13 to S14, the shrink (film 524.00 to 526.00): the hook leaving up fast, the column flying to '
        'the end card\'s box, the lockup\'s wipe. 60 fps (LEAD-ANSWERS 89).',
    'lab/kit-swap/clip.mp4': 'L.swap on 11d\'s switch (0.5): the old label out over 0.12 s, then the new in over 0.13 s, never both '
        '(LEAD-ANSWERS 85); before and after it the lab stands, the label alone.',
}
rows += ['', '## Reading each clip', '']
for c in sys.argv[1:]:
    if c in READ:
        rows.append(f'- `{c}`: {READ[c]}')
open('lab/kit-probe/MEASURE.md', 'w').write('\n'.join(rows) + '\n')
print('\n'.join(rows[5:]))
EOF
