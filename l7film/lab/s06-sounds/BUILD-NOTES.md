# s06-sounds: build notes

Scene 105.865 to 167.195 (61.330 s). STORYBOARD 6a to 6k. Kit: L.rangeChart, L.chapterCard, L.key, L.workbench
(L.lips, L.sideView), L.pill, L.ringTimer, L.plate / L.para, L.mercGate with L.HOSTS.toPlace. World type layer at
max 1.1 (F-listen), as S5's.

## Anchors (scene time = film - 105.865)
- 6a: card 02 `tIn = at('act2') - 0.10` (105.915), `tOut = at('o5') - 0.48` (107.235); dim 105.915 to 106.115.
- 6b: undim from `at('o5') - 0.10` (107.615, 0.2 s); hosts to Small on `at('o5')` (0.7 s); key on `word('o5','lip')`.
- 6c: second entry lights on `word('b12','lip')`; workbench, lips drawn on (0.8 s) and "brrr" on
  `word('b12','loose')`; flutter from `word('b12','buzzing')` for 1.2 s.
- 6d: pills on `word('b12a','Will')` and `word('b12a','change')` (each scales 1.08 as it lands); ring timer over
  `q-trill`; soft light along the plain line from `at('q-trill') + 0.165` (0.9 s).
- 6e: `siren-trill`, zoom F0 to F-listen with `L.steady`; the head up 0.2 s before; dashes laid behind it, lit while
  it sounds, settling 0.6 s after; the lips flutter while it sounds.
- 6f: check and dim on `word('b12b','same')`; pills, "brrr", lips up fast from `at('b12b','end') + 0.02`.
- 6g: `word('b13',0)` the third entry lights, the chart dims (0.3 s), the grow (0.8 s power2.inOut, empty); side view
  draws on from the grow's end (1.4 s); "as in “sing”" on `word('b13','sing')`; tongue from
  `word('b13','sing','end') + 0.03` (0.7 s); its back up on `word('b13','back')` (0.5 s); "soft palate:" and its
  gloss on `word('b13','soft')` (the palate lit); nose arrow on `word('b13','leaves')` (0.6 s); ease back from
  `at('siren-ng') - 0.66` (0.66 s), the type leaving as it starts, the chart up from 0.2 s into it (0.3 s).
- 6h: `siren-ng`, the pair laid behind the head; the nose arrow lights while it sounds (rest 55 %, see below).
- 6i: pull on `word('o6',0)`; light along all three strokes on `word('o6','shape')` (0.8 s); entries light in turn
  from `word('o6','sound')` (0.15 s apart); summary on `word('o6','choice')`; samples light on `word('b13a',0)`;
  entries 2 and 3 scale 1.08 on `word('o6a','those')`.
- 6j: `word('b14',0)` dims and grows again, the lips back at the right; flutter on `word('b14','lip')` (0.6 s);
  arrow draws again on `word('b14','ng')` (1.0 s; out over the 0.2 s before); four arrows on
  `word('b14','partly')` (0.6 s); "partly closed" on `word('b14','close')`; a little more and back from
  `word('b14','out','end') - 0.03` (0.7 s); lips lit on "teachers", side view on "therapists", entries 2 and 3 on
  "used".
- 6k: drawings and "partly closed" out from `at('b14','end')` (0.2 s); the question on `word('o7',0)`; "?" scales on
  `word('b15','open')` and `word('b15','no')`; second line on `word('b15','Studies')`, lit on `word('b15','few')`.

## Built locally (the kit might offer these)
- **Card ink crossing**: the card's ink box (numeral and title, `L.measure` at the card's fit and its 1.03 breath,
  2 px margin); under the card every line, edge, hatch and the hill that crosses it stands at 0, with the dim
  (column `lineA` / `outlineA`; the field's lines, edges and hatch and the plain line afterwards, by `L.show`).
- **A light on part of the path** (as S5): a 5 px core with a halo; 6i's halo is 34.5 px across the three strokes.
- **The key's lights**: an amber halo (34 px, 22 %) behind each sample, in the entry's group so it scales with it;
  the names of the trill and "ng" at ink-2 until said (the kit's names are ink only).
- **The lips drawn on** (6c): the kit's L.lips has no draw-on; its outline is dashed on by pathLength (0.8 s) and
  its opening fades in over the second half.
- **The nose arrow's light** (6h): its stroke-opacity, 1 as it draws and rests, easing to 55 % with the ease back,
  lit to 1 while "ng" sounds, out before it draws again in b14.
- **The two closing arrows at the back of the mouth** (6j): two `L.arrow`s in the side view's own units
  (x 128, y 22 to 48 and 150 to 128; ink, 3 units, head 9, the side view's stroke width), drawn with the lips' two;
  "a little more and back" is a 4 px translate of the lips' two arrows and 2 units of these.
- **The lips and the side view lit** (b14): their chrome strokes mixed to ink once (the soft palate keeps the kit's).

## Labels
All by alpha alone (0.2 s linear); pills and chips leave up fast.

## Not as written
- The kit's workbench type and drawings come and go by alpha only (no up-fast rise for "brrr" and the lips).

## Fix pass 01 (critic B-01; LEAD-ANSWERS 147 and 151)
Written (clock-lint silent); proofs in `$S/tmp/l7-fixB01/scenes.log`. Backups: `$S/tmp/l7-fixB01/scenes-old/`.
- 147: "brrr" and the small lips leave up fast with the pills at 126.45 (L.fade upFast: 16 px on power3.in, alpha
  linear over 0.3 s; the board's "up fast". Call 147's "12 px" is the board's replacement slide, not this).
- 8: the whole workbench translated 18 (1 - grow) px: the small panel y 542 to 718, "brrr" baseline 642; grown as before.
- 2 (6g): the side view shows from 126.70; skull and face draw with the grow (0.8 s), the passage behind the nose, the
  throat and both palates 127.50 to 128.50. A stroke with nothing drawn yet is hidden (a 0 dash with round caps paints
  a dot; the tongue had one from 127.5 to 129.4 before).
- 9: the side view +108 px in the group's units after the ease back (centred, x 1370 to 1570), back in the 6j grow's
  first 0.5 s; the lips at its right from 149.50 (0.3 s). The nose arrow rests at 85 % (was 55 %) and widens 1.4 x
  while "ng" sounds: it reads at the small size (still 40.13).
- 7: the two closing arrows inside the tongue's back, parallel (direction 0.62, -0.78), head 7: (104.9, 92.7) to
  (114.9, 80.1) and (114.0, 102.9) to (124.0, 90.4); tips 8.2 and 7.5 px from the slit's midline grown. The nasal
  airway over the soft palate carries the nose arrow, so neither comes from there. "A little more": 2 units along it.
- 6: `types.draw(t, cam, 1.0002); types.draw(t, cam)` after the chart draws: the dx changes and back, so the world
  type is laid out again on every frame, after its words show or hide.
- 6, the cause: F-listen's offset is fractional (y -38.4) and the composited type layer keeps the sub-pixel phase it
  was last rastered at. With the camera at rest the layer is now placed on whole pixels (at most 0.5 px against the
  world, once, 0.05 s after a move ends): "29.8,25" and "34.135,30,25" read 0 px.
- The stanza (hidden under the card) in S5's parts, for the S5 to S6 cut.
- 3, added motions on words (the critic's 17 stretches): o5 the key's trill and "ng" samples light across (0.4 s) on
  "trills," and "ng", held to "and" and to the end of "sound?", and those entries pulse 1.08; b12 entry 2 pulses on
  "trill", a run along the plain line on "sends" (1.2 s); b12b the second pill pulses on "line."; b13 the tongue
  blinks on "tongue" and "touches", the gloss on "palate,", the passage behind the nose on "so", the key's "ng" glow
  on "sound", a light travels the nose arrow on "through your nose."; o6 the summary pulses as it lands on "choice";
  b14 the flutter runs through "trill" (to 150.52), the key's "ng" glow on "sound", the nose arrow widens on
  "sound's", the lips' outline blinks on "way", a short flutter on "voice", "partly closed" pulses on "have"; o7 and
  b15 the question's parts light as said ("help", "singers?"; "studies" "that" "test" "singers:" "still few"), the
  "?" pulses also on "singers?" and "still", the studies' line pulses on "and", and (147) a soft ink light runs along
  it on "comparison group.".

## Fix pass 02 (critic B-02; LEAD-ANSWERS 158)
State: done and proved, 4 December 05:02 (scratch and logs: `$S/tmp/l7-fixB02/`, backups in `old/`).
- Proof: the critic's `work/holds.py` on the new draft (with the voice): runs of 0.4 s or more inside a line 0.0 s
  (critic: 7.1 s), masked holds 5.4 s (critic: 12.6 s); measure.py 0.7 s (0.3 per 30 s), longest 0.3 s. Each light
  over the strokes it lights (`$S/tmp/l7-fixB02/s06-lights.txt`): 2.1 to 21 levels on average (the lips 11.3, the
  face 15.2, the studies' line 15.3, the tongue 21.2, the contact 7.8, the nose arrow 2.1 to 3.8 over the arrow, the
  chart's lights 3.7 to 6.0, the inner lines' draw 0.8 over the whole head). Card 02: `cards-02-03.jpg` (0.05, 0.15, 0.30: the labels gone by 0.15, nothing through the title). 6k: lit
  pixels in the panel frame by frame 158.63 to 159.00, least 9096 at 158.83 (`$S/tmp/l7-fixB02/blink6k.txt`).
  Debris: no amber outside the grown panel above the key at 156.0 and 133.5; `debris-156.0-crop.png`. Clearance 0
  failures (least 12.4 px). Contrast 31 of 31. Seek order 0 px at "0.15,0.05,0", "25.635,25,20", "52.97,52.5,50",
  "50.135,30,45", "29.8,25". The cut to S7: 2 px differ by 16 or more (largest 17), hosts masked, as before.
- Card 02 (158, item 1): from the cut (105.865) S5's labels (the plate, the stanza, the care card) and what crosses the
  card's ink hide linearly over 0.1 s; the card's alpha starts at 106.015 (the cut + 0.15); the drawing dims from 106.015.
- Holds (158, item 2): `runL` lights at a constant pace. The plain line on "sound?" (110.13, 0.8 s) and "Then" (147.37,
  0.6 s); all three strokes on "sound" (144.74, 0.85 s) and "Yes." (146.50, 0.85 s); the inner lines draw 127.50 to
  128.90 (was 128.50); a light along the tongue on "tongue" (130.755, 0.5 s); on "touches" (131.235) the contact
  between the tongue's back and the soft palate lit (amber, breathing r 6 +/- 2.5 units at 2.2 a second) until "soft";
  the nose arrow's light (`trace`, an amber halo five strokes across under an ink core) on "through" (to "nose." end),
  on "sound" (151.96, 0.5 s) and over "sound's way out," (153.41, 1.0 s); on "teachers" a light along the lips'
  outline, on "therapists" along the face, both on "used" (0.55 s); the lit strokes also widen to 1.5x (double the
  gain); the "?" pulses on "That's" (160.43) instead of "still"; on "singers" (163.37) the studies' line's ink lifts
  whole (0.7 s) and the soft light runs along it (0.75 s), its peak 0.24 (was 0.16).
- 6k (158, item 3): the drawings and "partly closed" leave 158.74 to 158.94; the question lands on "Do" (158.84): 0.1 s
  overlap.
- Debris (158, item 6): under the grown workbench the strokes go to 0 (with `dBench`); S7 starts with them at 0.
