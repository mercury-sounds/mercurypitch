# Group E build notes (s12-recap, s13-next, s14-end)

Kept current so the work can resume. Briefs: $S/briefs/l6-film-scenes-E.md and l6-film-scenes-common.md.

## Status
- [x] reading done
- [x] s12-recap built (draft 1)
- [x] s13-next built (draft 1)
- [x] s14-end built (draft 1)
- [x] probes: S12 53/54 (only the cut's line level: waits on D), S13 17/17, S14 11/11 (lab/<scene>/PROBE.md; run: $S/bin/heavy node lab/s12-recap/probe.mjs <scene>)
- [x] stills + clips (60 fps, prove.sh) and look
- [x] measure.py, clearance, contrast, root check, seek order, cuts
- [x] CUT_LINE_A = 0.24 (HANDOFFS § The cuts, S11 to S12)
- [ ] hand-back sent (then: the critic's report)

## Log
- 27 Nov: started; lab folders made. Compositions s12/s13/s14 were placeholders.

## Read (27 Nov)
BUILD-GUIDE whole; STORYBOARD rows 12a-14, Persistent actors, Codes, Type, Build checks; HANDOFFS shared formulas,
recap/cards, tease/end card, framings, moves, cuts; kit: recap.js, column.js, tease.js (header), hosts.js, frames.js
(roomCut), tune.js (lift, draw), gap.js, mixup.js beliefRow, marks.js header; kit labs recap.html, column.html;
S11 (last frame: guide rows only at F-turn); S10's dx relayout trick (LEAD-ANSWERS 128).

## Anchors chosen (scene time from cues and words)
S12 (start 442.66):
- glide + kicker: at('recap') (442.81), 1.2 s power2.inOut; rows 0-2 fade in after the glide
- line C draws: word('b43','line') 0.6 s; copy lifts six rows: word('b43','then'), L.TUNE.lift quick, travel 0.5 (0.8 s total)
- Q1: word('b43','What'); ring: q1; numbers: word('b44','The') + 0.06 i; answer: word('b44','between'); gold pairs: word('b44','every') + 0.15 (g-1)
- 12c leave: word('b45','Listen.') + 0, 0.1, 0.2, 0.32 (to 456.20); Q2: word('b45','a'); beads: at('fourth-q') + PAIR (0.6, 0.15, 0.8, as S9); ring: q2
- 12d: word('o13a','A'), word('b46','Yes:'), word('b46','five'), word('b46','perfect'), word('b46','like')
- 12e: leave word('b46a','Listen.'); switch word('b46a','Is'); swapped: L.TUNE.onsets(at('swapped-q')); ring q3
- 12f: word('b47','No:'), 'intervals', 'ups', index 12 ("the" before "sizes")
- 12g: leave at('break','start',0.2) + 0.07 k; hops L.HOSTS.hops(at('break','start',0.6), at('break','start',1.25)) (PASSES 485.695, 486.345)
- 12h-12k: words of b48, b49, b50, b51; tap word('b49','training.',+0.08); care at('b49','end',+0.16); Leap glyph word('b51','Leap.','end',+0.075); Leap address word('b51','needs',+0.11)
- drift at('card','start',0.2) 1.2 s; cards leave from drift end, 0.1 s apart; carry L.COLUMN.carry (card + 1.62)

## Lead's note (27 Nov, during the build): the matched cut must be seen
LEAD-ANSWERS 129 item 5: group D raises the guide's row lines to 20-25 % from 442.10. S12 matches with one parameter,
`CUT_LINE_A` in compositions/s12-recap.html (now 0.22, a placeholder): the chart's row lines start at that alpha and at
the guide's width on screen (1 world unit at F-turn, 1.2 px) and ease to the chart's own (ink 6 %, 1 chart unit) over
the glide. SET CUT_LINE_A to the value the lead sends / HANDOFFS § The cuts "S11 to S12" gives, then re-run the cut probe.

## Files
- compositions/s12-recap.html (first full draft written; clock-lint clean; merc tags written)
- lab/s12-recap/probe.mjs, probe-lib.js: copies of group D's (harness path changed)

## 27 Nov, after the first stills (look: OK; sheets lab/s12-recap/sheet-*.png, lab/s13-next/sheet-a.png)
- S12: motions on "stayed" (a run along both lines) and "notes:" (both lines to ink once), for holds inside speech.
- S12: the break's leave step 0.05 s (not 0.07) so the chart is gone by 485.80, before Merc's air (485.815).
  (The first prove run of S12 started BEFORE this change: re-render S12 after the holds are measured.)
- Background: prove.sh for s12, then s13, then s14 (lab/<scene>/prove.log). Next: clearance.mjs each, contrast.sh,
  root check, measure summaries; S14 seek-order check.
- S12 (after the first prove started, so not in its render): word-tied motions for holds inside speech: first beads pulse
  on "C," / "sharp."; run 1.1 s on "stayed"; lines to ink on "notes:"; gold pairs 0.18 s apart; measure rows 0.25 s
  apart; the pair pulses on "fourth,"; run 1.2 s on "ups"; swap numbers 1.08 on "changed.", tune numbers 1.2 on "sizes";
  IT glyph beads light again on "higher," / "sing" / "back."; the address, the rest card's eyebrow and body light part
  by part as said (tspans, § Type "Lines not yet said"); the Leap glyph's beads light in turn as it lands.
  Rows 0-2 now fade in from the glide's end - 0.1 over 0.6 s.
- S13: the tease line lights part by part as said (Books / often give / a voice type / two octaves.), the hook's second
  line likewise (worth more than / your highest note?), for holds inside speech (517.09-518.77 was 1.7 s).
- CUT_LINE_A set to 0.24: group D's S11 now has ROW_LINE_CUT = 0.24 (line 76 of s11-your-turn.html); probe matched
  S11's last frame at 0.240. Still to be confirmed by the lead / HANDOFFS § The cuts "S11 to S12" (not written there yet).
- S13 proof: holds 0.5 s (1.6 per 30 s), longest 0.2. Old S12 proof (before the hold motions): 3.5 s (1.4 per 30 s), longest 0.4.
- STORYBOARD 12g edited (exact replacement): the break's leave 0.05 s apart, not 0.07.
- Lead confirmed 0.24 (HANDOFFS § The cuts S11 to S12); S12 already starts at 0.24 and eases to 0.06 over the glide.
- S12 clearance run 1: 4 failures (kicker vs the cut's ghost bokeh; flyers under the leaving Leap address; glyph vs title 11.9x during the drift). Fixed: ghosts data-clear-skip; Leap card leaves first; glyph in its own CSS-drifted layer. Re-render + clearance pending.
- clearance run 2: 3 failures, the Leap address rising (up fast) into the glyph beads left behind; the Leap card now leaves by alpha alone (LEAD-ANSWERS 100). Chain2 stopped and restarted.

## Final state (27 Nov, 10:50)
- Probes: S12 54/54 (the matched cut row by row within 2 px, the line level 0.240 both sides), S13 17/17, S14 12/12.
- measure.py (60 fps, whole scene): S12 2.9 s of holds (1.2 per 30 s), longest 0.3; S13 0.5 s (1.6 per 30 s), longest
  0.2; S14 0.0 s.
- clearance.mjs: 0 failures in all three (S12 lists five pairs at 12.0 px: the Leap card's title against its eyebrow,
  its glyph and the beads leaving; its address line against its panel).
- contrast: all settled labels pass (S12 69/69 and 34/34; S13 14/14; S14 12/12). Root check: 0 errors.
- Seek order: S12, S13, S14 identical frames (S13 9.30: 136 px differ by 1 level).
- Cuts (rendered): S11-S12 rows (0, 0); S12-S13 and S13-S14 within one frame's own motion (3 px); probes at one film
  time read 0.00 px.
- S12 30 fps draft in two parts: clip-30-part1-12a-12g.mp4, clip-30-part2-12g-12k.mp4.

# Fix round (critic E-01; LEAD-ANSWERS 131), 27 November
Brief: $S/briefs/l6-fix-E-01.md. Backups of every file changed: $S/l6-pre-E-fix/. Scratch: $S/l6-E-fix-work/.

## Plan / status (tick as done)
- [x] 4 clock: script.json end gap 0.4 -> 1.3; cues.py --no-tts in a stage ($S/l6-cues-stage), diff, voice identity
      ($S/l6-E-fix-work/clock-proof.txt), written beside (.new) then mv'd (11:15); gen-root in the stage too (index.html,
      scenes.js: only s13/s14/total differ), mv'd; S13 data-duration 10.205. assets/voice untouched (diff -r identical)
- [x] passes on the old clock: S14 tags data-merc-lead -0.900 (27 pass frames, exact; merc-tags gives the same numbers);
      S13: main tags manual (as merc-tags had them, to film frame 15734) + a -hold tag pair per host (loop, media 9.383:
      the chunk's last frame) to the cut; mercHold/taviHold gates. merc-tags --check 0. NEEDS a render check (hold)
- [x] scene code for items 1,2,3,5,6,7,8 + hops, plates, copy (s12/s13/s14 edited; syntax + clock-lint clean)
- [x] stills1 looked at ($S/l6-E-fix-work/s1-a.png, s1-b.png, crop-12d.png, crop-b.png). S14 had no `clamp` (fixed).
- [x] probes: S12 62/62, S13 18/18, S14 12/12 (probe-checks moved to 131: 12d mapped at 1.4x, cells, rings, card whole,
      Ear, r 14 + glow, column rows; S13 rows at S12's level, ends 60 %, lines 24 %)
- [x] docs: HANDOFFS 17 replacements, STORYBOARD 23 (script: $S/l6-E-fix-work/edits/ho.py, sb.py); board-geom 0 failures
      (69 stills), board-sweep 0 failures (191 landings; RETIMED end +0.9); CHANGES.md entry appended
- [x] S13 hold: the held hosts breathe 1 % (the first S13 clip measured a 0.5 s hold at 9.40 with them frozen)
- [ ] prove-all.sh (S13, S14, S12 clips + measure) -> chain2.sh (S13 again, clearance, contrast2.sh, seek order, root
      check, root cut render $S/l6-E-fix-work/rootcut, cuts.py, merc-tags) : logs $S/l6-E-fix-work/prove-all.log, chain2.log
- [x] prove-all done 11:46. S12 measure 3.2 s holds (1.3/30 s), longest 0.4 (before 2.9, 1.2/30, 0.3); S14 0.0; S13 0.9 s,
      longest 0.5 at 9.40 (the beat after "note?", hosts on the stopgap hold; the 1 % breath did not register in measure).
- [x] tracked: hops apex 112 px (lift 75) -> lift 83; rises 13-18 px tracked (shift match, >= 10 % contrast; 24 nominal);
      rings/fills/Leap title/card landing on their frames ($S/l6-E-fix-work/track.py)
- [x] clearance S12 FAIL: the beads grown to r 11 at 514.25 came 11.9 px from the leaving Leap title -> growth now from
      514.285 (title gone) over 0.215 s, still r 14 by 514.50. S13 matches (BEAD_GROW0). HANDOFFS, CUT-FRAMES.md updated.
- [x] chain2 done 12:00: clearance S13/S14 0; contrast all pass (S12 69+61, S13 18, S14 12); seek order 0 (S13 9.30/9.90:
      136/252 px by 1 level, as before); root check 0 errors; merc-tags 16 tags 0 problems; root cut rendered.
- [x] seam (root cut, $S/l6-E-fix-work/seam.py): steps 10.53, 11.81 | 13.09 across the cut | 14.53, 15.99 (lab/s13-next/SEAM.md)
- [x] hook stands whole 0.995 s after "note?" (ink >= 99 % from 524.04 to 525.035)
- [x] look at S13/S14 stills: the lit middle read as a slab with light lines (the 24 % row lines sat in the 2 px gaps)
      -> bands 4 px apart (group C's) with the lines between them out while lit (all three files; only S13 changes)
- [x] chain3 stopped mid-run (its file was edited; its S12 render ran on) -> chain5.sh + chain4.sh, done 12:25.
- [x] hand-back written (below)

## Final state of the fix round (27 Nov, 12:30)
- Probes: S12 62/62, S13 18/18, S14 13/13. Clearance 0 failures in all three (S12: six pairs at 12.0 to 12.4 px, listed in
  CLEARANCE.md). Contrast: S12 69/69 and 61/61, S13 18/18, S14 12/12. Root check 0 errors. clock-lint silent. merc-tags 16
  tags, 0 problems. board-geom 0 failures, board-sweep 0 failures. Seek order 0 (S13 9.30/9.90: 136/252 px by 1 level).
- measure.py (60 fps, whole scene), before -> after: S12 2.9 s (1.2/30 s), longest 0.3 -> 3.3 s (1.4/30 s), longest 0.4
  (60.30: the pause after "today?"); S13 0.5 s (1.6/30 s), longest 0.2 -> 0.9 s (2.6/30 s), longest 0.5 (9.40: the beat
  after "note?", hosts on the stopgap hold); S14 0.0 -> 0.0.
- Hops apex 120 px (lift 83). Hook whole 0.995 s after "note?". Rises tracked 12 to 18 px (24 nominal).
- Seam from the root: 10.47, 11.87 | 13.06 | 14.54, 16.03 px a frame (lab/s13-next/SEAM.md).
- Open: the passes' s13/s14 chunks on the new clock (retires the S14 lead, the S13 hold and Tavi's sparkles).
- [ ] docs: HANDOFFS + STORYBOARD rows 12a-13b, 14 (exact replacement); board-sweep (L, the `end` shift), board-geom
- [ ] 1 beads r14 + glow by 514.50; column rows from 514.60 at 20-24 % (in S12 too)
- [ ] 2 column rows/outline 24 %, middle half as row bands with gaps; end card outline >= 20 %
- [ ] 3 12c hollow rings on "first note"/"second", fill on onsets
- [ ] 5 12d five bands, 2 px gaps, ticks at row lines; pair 1.4x about its centre 465.50-469.65, back before Q3; dx relayout
- [ ] 6 12h card lands whole, unsaid lines ink-2, lit as said
- [ ] 7 leaves rise 16-24 px power2.in (Q1 clear, break, cards, tease line, hook)
- [ ] 8 Leap title on "Ear" (509.88)
- [ ] small: hops apex ~120; 12f plates; copy (always; FACTS 93 words); seam; sparkles (see below)
- [ ] proofs (brief's list)

## Decisions so far
- Sparkles: frames of the old S14 clip at 0.68-0.82 s ($S/l6-E-fix-work/spark-sheet.png) show a landing burst on
  BOTH sides of Tavi, toward Merc as well; the bible's celebrate fans sparkles away from the other host, on every second
  jump. So by call 131 they drop. They are baked in the pass (m-orange-s14 chunk; the shot says sparkles none): dropping
  them needs that chunk re-rendered, which is the passes' owner's (not this group's files). Flagged with the re-time.

# Polish pass (critic E-02; LEAD-ANSWERS 136), 27 November
Brief: $S/briefs/l6-polish-E-02.md. Backups of every file changed: $S/l6-pre-E-polish/ (taken before any edit; also
the fix round's PROBE/CLEARANCE/measure summaries as "before"). Scratch: $S/l6-E-polish-work/. Only S12 and S13 change;
S14 and the hosts are not touched (136 item 6 is the HOSTS' PASSES' job). measure.py before: S12 3.3 s (1.4/30 s),
longest 0.4; S13 0.9 s (2.6/30 s), longest 0.5; S14 0.0.

## Plan / status (tick as done)
- [x] 1 12e: seven hollow rings on "Is" (470.27) at the swapped beads' places, each out as its bead fills (swOn);
      cut at the chart box's sides x 310/1609 (rows' rule): at 1.4x rings 1 and 7 stand at x 220/1726, ring 1 inside
      Merc's keep-out (x <= 209.5) and arc (to 229.5) -> they come in with the zoom-out (470.77 to 470.87)
- [x] 2 12c: ZOOM_IN = pairOn[1][0] (onset 460.845; first 60 fps frame 460.855), 0.8 s sine.inOut; back as before
- [x] 3 leaves: outUp in S12 (kicker, Q1, Q3, nums, answer, guess, P4, like, changed, sizes, numsF, chart, card-1 lines,
      IT + rest cards) and S13 (kicker, tease line, hook); `out` kept for the pair/measure and the Leap card. NOTE: GSAP
      power2.in is u^3, so at the call's 40 % hold the alpha is 0.5 at 8.3 px up (0.34 at 12 px); 136 expected ~12 px
      (that is a quadratic). HOLD 0.59 would put half at 12 px: flagged, not changed (exact call)
- [x] 4 12h: itPanel a = cardIn (fadeIn from PRACTISE 487.315, 0.2 s); FOOT_D gone
- [x] 5 Leap beads: r = min(growth, (gap - 4)/2) in S12 and S13 (gap = centre distance). GSAP power2.inOut is cubic, so the
      gap reaches 32 px only at 514.60: beads 4.00 px apart 514.367-514.600, r 14 from 514.60 (not 514.50); glow full by
      514.50 as before. S12 probe check moved to 514.605
- [x] FACTS 92: b47's printed form ("2 intervals changed", 80's figures; exact replacement, rewrapped 358-362);
      facts-check: 35 ok, all passed ($S/l6-E-polish-work/facts-check.log)
- [x] docs: HANDOFFS 8 replacements ($S/l6-E-polish-work/ho.py), STORYBOARD 8 in rows 12c 12d 12e 12h 12k 13b (sb.py);
      board-sweep (12e landing renamed: question 3 and its seven rings) 0 failures; board-geom + stills '12c 462.0' and
      '12e 471.5' -> 72 stills, 0 failures. Saved before the S12 render: S12's old first/last frames and clip-60 in backup
- [x] probes (12:5x): S12 62/62, S13 18/18, polish lab/s12-recap/polish/PROBE.md 33/33 (per-frame tracks); clock-lint silent
- [x] clearance S12 0 (six 12.0-12.4 px pairs as before), S13 0; contrast S12 69/69 + 61/61, S13 18/18; root check 0
      errors, 88/88 text; merc-tags 16 tags 0 problems; board-sweep 0, board-geom 0
- [x] chain done 13:35: $S/l6-E-polish-work/chain.sh (log chain.log): S13+S12 prove (prove.sh's ffmpeg now via heavy),
      clearance, contrast2, root check, merc-tags, root render rootcut/root-s11-s14.mp4 (S11..S14, root = film - 384.225)
- [x] clips 60/30 S12, S13 + measure (S13 done 12:58: 1.0 s, 2.9/30 s, longest 0.5 at 9.40; +0.1 at 6.30, an idle;
      S12 done 13:07: 3.0 s, 1.2/30 s, longest 0.4 (before 3.3, 1.4, 0.4): 15.10, 18.70 gone, 26.80 0.2 -> 0.1)
- [x] frames.py on the lab clips (13:10): 12h panel and type together from 487.322; 12e sheet (rings 1/7 cut, come in
      470.77-470.87); 12c sheet; leaves by pixels: Q1 ink 0.46 at 7 px, 0.33 at 12, 0.18 at 17 (to 21 px); hook 0.53 at
      7, 0.32 at 13, 0.12 at 19; S12 first frame identical to before (mean 0, largest 0). Root parts wait for the render
- [x] done 13:40: $S/bin/heavy python3 -I lab/s12-recap/polish/frames.py $S/l6-E-polish-work/rootcut/root-s11-s14.mp4
      $S/l6-pre-E-polish/lab/s12-recap/clip-60-before.mp4  (12h, 12e, 12c sheets; leaves; beads; cuts; S12 first frame)
- [x] root parts: beads 514.3-516.2 never empty (bright px >= 512 every frame; column row lines over row middles 0 at
      514.6, 13.6 at 514.78, 15.9 at 514.84, 22 from 515.3); beads-zoom.png: two beads, a dark gap, 514.375-514.625.
      Cuts from the root: S11-S12 frame mean 0.36, rows box 0.66 (largest 27), shift 0,0; S12-S13 box 3.63, shift -3,0
      (the beads' step); S13-S14 box 6.35, shift 3,-3 (the column's step). S12 first frame = before (0 change)
- [x] CHANGES.md entry appended; hand-back sent
- S14 was not rendered through the lab (unchanged): lab.mjs rmSync's lab/<id>/proj before each run (line 91), so the
  critic's proj is replaced on the next S14 lab render; no S14 lab clip was used here (the S13-S14 cut is the root's).

## Film fix round F-01, side B (27 November)
The status of this round, for every side-B scene, is in `lab/s08-swap/BUILD-NOTES.md` § Film fix round F-01, side B.

## Film polish after F-02 (LEAD-ANSWERS 145), 27 November
The status of this round is in `lab/s08-swap/BUILD-NOTES.md` § Film polish after F-02.
