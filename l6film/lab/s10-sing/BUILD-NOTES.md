# Group D build notes: s10-sing and s11-your-turn

Resume file. Keep current. (Both scenes' notes live here; s11's lab links to this file.)

## State
- 27 Nov: started. Read briefs D + common, BUILD-GUIDE, STORYBOARD rows 10a-11j, build checks, HANDOFFS
  § The guide and the turn / Framings / Camera moves / The cuts, guide.js, turn.js, kit labs guide/turn,
  s09-names.html (its last frame), LEAD-ANSWERS 113-127.
- Next: kit headers (tune/frames/marks/hosts/board), lab tools, then write s10.

## Clock (voiced = board today)
- s10: 353.64-384.23 (sing mark 353.79). b33 355.99, b34 360.95, b35 365.17, b36 372.49, b37 374.92,
  b38 378.79-383.62; sing-d 384.23.
- s11: 384.23-442.66. sing-d, count-d 389.32, turn-d 390.32-395.12, b39 395.73, rest 408.79-412.79,
  b40 413.09, sing-f 419.83, count-f 424.94, turn-f 425.94-430.74, b40a 431.33, feel 436.11-437.61,
  b41 437.95-441.61; recap cut 442.66.

## s10 progress
- compositions/s10-sing.html written (all rows 10a-10g). merc-tags written; clock-lint silent.
- lab/s10-sing/probe.mjs + probe-lib.js = copies of group A's (paths changed); probe-checks.js: cut S9->S10
  86/86 marks identical; geometry at F0 and F-turn all pass (PROBE.md).
- Rows: the guide's rows carry the chart's P5c rows from frame 0 (identical rects), rect= option for the wipe and glide.
- Cuts under the card (LEAD-ANSWERS 121): A3 bead, the octave measure and the board's panel cross "Sing it"'s ink box -> 0.

## s11 progress
- compositions/s11-your-turn.html written (11a-11j). merc-tags written; clock-lint silent.
- probe (lab/s11-your-turn/probe-checks.js): 37/37 pass; cut S10->S11 61/61 marks identical, room layers identical;
  last frame = rows only at L.RECAP.FROM.
- Local changes (report): full-size doctor lines + reading mark 2 px lower (504-804; "either way" 11.0 px rendered at 502,
  13.0 at 504); the voices' switch to F in sequence (L.swap) overriding the guide's simultaneous swap; do-row amber
  overlay rect (both scenes); feel block + full doctor lines in one floatStage (leave up fast); S10's stop line and
  small doctor lines in floatStages for the 110/87 px rise.
- Next: stills s11, prove.sh clips (60 fps), measure, clearance, contrast, root check.
- 27 Nov: started lab/s10-sing/chain.sh in the background (prove.sh s10, s11 at 60 fps + measure; clearance s10, s11).
  Logs: lab/<sid>/prove.log, render.log, measure.log, clearance.log; lab/s10-sing/chain.log says "chain done".

## Rows and anchors (scene code names in brackets)
### s10-sing (scene t = film - 353.635)
- 10a: dim + words hide on `sing` (SING, 0.2 s linear); card "Sing it" in at('sing') + 0.22, out at('b33') - 0.48 (act rule).
- 10b: board + octave leave from hidden and the left-third wipe on at('b33') (0.25 s linear); "Your turn." on "turn:";
  the glide on "one" (1.2 s power2.inOut, rows 25 % -> 100 %, keys 1 -> 0, left third grows back); the amber path draws on
  "Twinkle," (0.8 s; its group mapped onto the gliding rows); names land as the rows arrive (glide end, 0.3 s);
  "Nothing listens" on "from".
- 10c: comfort line on "Sore," + icon; "Just listen along." on "Just" (one data-own block); conditions at('b34','end') + 0.08.
- 10d: small doctor lines on "Otherwise," + 0.41 (365.60); Merc's line on "my"; Tavi's + "an octave up" on "Tavi's,";
  the ways on "on" (parts lit on "on", "on#2", "or#2"); names lit from "doh", 0.05 s apart (no scale).
- 10e: level on "at"; 10f: stop line on "Stop".
- 10g: bars run on "sing" (0.08 s apart, L.lit); bar 1 + do row (amber) on "one"; close on "to" (fade 0.3 linear, rise
  0.4 power2.out); status list at close + 0.75 (381.95); path brightens on "line"; push on "line" + 0.19 (L.MOVES), 1.2 s.
### s11-your-turn (scene t = film - 384.225)
- 11a-c: sing-d bars (L.TUNE.litAt on the 0.6 s grid, last to the cue's end); status current = Listen/Get ready/Sing with
  the line at sing-d/count-d/turn-d; count-d: sweep parked + counter "1", bar 1 + do row 0.8 s; amber out
  count-d end - 0.2 (0.2 s), back at turn-d end (0.3 s); sweep x = 1000 + 133.3 (t - turn-d), counter L.GUIDE.counterAt.
- 11d: L.swap "Your turn." -> question on "How"; capsules on "feel?"; Effortful lit on "Effortful?"; rest line on "rest";
  Uncomfortable lit (Effortful back) on "Uncomfortable?"; replacement from "Uncomfortable?" + 0.085 (401.50): stop + small
  doctor out 0.3 s rising 12 px, full doctor lines in 0.5 s from 12 px below (to 402.30); enough line on "enough";
  "either way" + bracket on "Either".
- 11e: reading mark from at('rest') (kit L.readingMark), faded over 0.3 s after rest ends; underlines by the kit.
- 11f: Easy + Workable lit on "Easy" (Uncomfortable back); bright on "one"; up fast on "note." (feel block + full doctor
  lines, one floatStage); block back at "note." + 0.4 (416.40, 0.3 s); Resting on "Now"; F3/F4 switch on "the" (L.swap,
  local); "+3 semitones" on "version,"; lift on "from" (L.TUNE.lift quick, n 3, 0.2/0.6/0.2), ghost to sing-f.
- 11g: as 11a-c from F (do row = row 3); status list, Resting, Nothing listens out at turn-f end (0.3 s).
- 11h: question on "How" (L.swap); capsules on "feel?"; Effortful + rest line on "Effortful"; Uncomfortable + enough line on
  "uncomfortable?"; replacement on "uncomfortable?" + 0.45 (434.00).
- 11i: underlines at('feel') + 0.2 and + 0.9 (0.6 s each).
- 11j: label + ghost on "One"; chip on "that's"; marks out at chip + 1.8 (0.3 s); doctor lines D - 0.35 to D (linear).
- s10 60 fps clip (first pass, before the "two"/"notes" lights): measure 2.3 s holds per 30 s, longest 0.3 s; holds in
  speech: 3.8, 5.9+6.2 (0.2 each, "two different notes"), 12.5, 12.9, 17.3, 22.6, 23.7 (0.1 each); the rest in pauses.
  Cut S9->S10 on pixels: best match (0, 0), box mean 0.86 (cuts.py, CUTS.md).
- Then added (local, 113): the first bar + do row light once on "two" and on "notes." (b33). s10 needs a re-render after.
- s11 first 60 fps clip: measure 1.4 s per 30 s, longest 0.3 s; no hold >= 0.4 s in speech. Pixel snaps (jumps) at
  401.6-402.1 and 434.1-434.6: the stop line's 12 px rise and the full doctor lines' 12 px slide in SVG.
  -> stop line + small doctor lines now in floatStages (as S10 leaves them), full doctor lines + reading mark in their own
  floatStage (docFF), moved with the feel block's up fast.
- clearance first run: failures were lines of one paragraph (no data-own) and three slides: the stop line rising 12 px
  under the Uncomfortable capsule (3.5 px), the D3 line rising toward the path's do bars (9.3), the F4 line rising
  over "Nothing listens" (8.0). Fixed: data-own on every paragraph (conditions, stop, doctor small/full); the stop
  line and the voices' switch by alpha alone (LEAD-ANSWERS 100). Re-run: s10 0 failures (7 pairs at 12.0), s11 0 failures
  (2 pairs at 12.0).
- 09:3x: started lab/s10-sing/chain2.sh (prove both, contrast both, seek order both, cuts). Log: lab/s10-sing/chain2.log.
- chain2: s10 measure 2.0 s per 30 s, longest 0.3 s (in speech: 0.1 s each at 3.8, 6.0, 12.5, 12.9, 17.3, 22.6, 23.7);
  contrast s10 92/92 and 44/44 pass (lint: only the pass/reflection duplicate warning), layout 0 errors.
- chain2: s11 measure 1.3 s per 30 s, longest 0.3 s (in speech, 0.1 to 0.3 s: 12.8, 13.5, 13.9, 16.0 (0.3,
  "sing again."), 17.0, 19.0, 19.2, 22.3, 23.4, 48.0, 48.8); the snap events at 401.6-402.1 gone. Contrast s11: 115/115,
  122/122, 99/99. Seek order s11: all 0 px. Cuts on pixels: S9->S10 (0,0) box mean 0.86; S10->S11 (0,0) box mean 1.31.
- Seek order s10: 30.59 after 10 differed (371 px, max 64) on the guide's type: Chromium lays SVG text out for the
  scale at its last attribute change (a CSS transform on the type layer does not re-lay it out). Fix (local): each frame
  a dx of under 0.01 px naming the camera's scale on every text in the type layer. Now 30.59 / 30.55: 0 px; others <= 1
  level. Probe adds a DOM seek-order check (0/0).
- chain3 started: s10 re-render + measure + contrast, cuts, s11 probe, root check.
- chain3 done. FINAL STATE (27 Nov): s10 measure 2.0 s / 30 s, longest 0.3 s; contrast 92/92 + 44/44; probe 28/28;
  s11 probe 37/37; clearance 0 failures both; root check passed (0 errors, 68/68 contrast); merc-tags --check clean;
  clock-lint silent. Lossless seek-harness frames: S10 at D and S11 at 0 identical (0 px of 1920x1080).
  s11 draft split for the critic: clip-30-part1-11a-11e.mp4 (0-27 s), clip-30-part2-11e-11j.mp4 (27-58.43 s).
- Handed back to the director. Next: the critic round's report.

## Fix round (LEAD-ANSWERS 129 and 128; brief briefs/l6-fix-D-01.md), 27 Nov from 09:52
- Backups of every file before change: $S/l6-pre-D-fix/ (scenes, HANDOFFS, STORYBOARD, board-geom, board-sweep, CHANGES,
  lab scripts, measure logs before).
- Scenes edited (both): card hands to "Your turn." (96 px) one frame early; rows' lines 24 % 353.79-358.45 and from
  442.10; doctor small lines step down as lines land (no hole); closed block narrow (stop 3 lines 419.., doctor 7 lines
  561..; +43 px room for Resting on "How" and before "Now"); layer rig (back .15, far .5, under/near 1.6, floor 1.5 about
  y 840; S11's last pull hands back K_REST = kit's F-turn); S11 camera F-turn -> F-sing {1.5,-650,-170} over sing-d/sing-f
  (sine.inOut 4.8 s), pulls 395.43 and 431.04 (0.8 s); tlay max 1.5 both; dx relayout in S11 too; capsules pad 14, lit =
  filled chip; status marker; either 32 px; doctor full DOC_DY 12 (514-814); doctor lines lit by the mark; names dim in
  feel blocks; replacements power3.in out / power3.out in from E - 1/60; feel block up fast 40 px.
- Next: stills (lab/s10-sing/fix-stills.sh, running), then HANDOFFS/STORYBOARD/board-geom/board-sweep, probes, clips.
- 10:2x: stills checked (lab/<sid>/still-*.png, fix-stills.sh). Board tools 0 failures (board-geom 68 stills; board-sweep 196
  landings). HANDOFFS (ho-edit.py, 17 + 3 replacements), STORYBOARD (sb-edit.py, 34 + 2), CHANGES.md logged. Lead told:
  S11->S12 rows' lines at 0.24 (SendMessage). Capsule pad 13.5 (14 gave 39.6 px rendered for item 6; now 40.6).
- Probes: s10 39/39, s11 70/70 (lab/<sid>/PROBE.md). merc-tags --check clean, clock-lint silent.
- Running: lab/s10-sing/fix-chain.sh (log lab/s10-sing/fix-chain.log): prove s10/s11 (60+30 fps, measure), contrast,
  clearance, seek order pixels, cuts, root check. Then: python3 -I lab/s10-sing/fix-sheets.py (frame sheets), rows'
  contrast at the cut from the last frame, the hand-back.
- 10:53 fix-chain done: s10 measure 1.8 s/30 s (longest 0.2), contrast 82/82 + 79/79, clearance 0 failures; s11 measure
  2.6 s (1.3/30, longest 0.3), clearance 0; root check 0 errors; cuts (0,0). One contrast finding at s11 29.0 (413.225,
  "Uncomfortable" mid-unlight, 1.14:1): the capsule type now switches ink -> ground at half light. S10 rows' lines also
  snapped to whole pixels at P5c (1.37:1 split -> 2.0:1 rendered, lossless seekorder PNGs t0.36, t3.20).
- 10:55 started lab/s10-sing/fix-chain2.sh (S11 again: probe, prove, contrast, clearance, seek order, cuts, sheets).
- 11:09 fix chain 2 done. FINAL STATE (fix round): probes s10 39/39, s11 70/70; measure s10 1.8 s/30 s (longest 0.2;
  before 2.0, 0.3), s11 2.5 s = 1.3 s/30 s (longest 0.3; before 2.5 s, 1.3, 0.3); contrast s10 82/82 + 79/79, s11
  123/123, 126/126, 129/129, 26/26; clearance 0 failures both; seek order on pixels all 0 px; cuts (0,0) box means 0.86
  and 1.63; root check 0 errors; board-geom 0 (68 stills), board-sweep 0 (196 landings); clock-lint silent; merc-tags
  clean. Sheets: lab/s10-sing/sheet-fix-*.png, lab/s11-your-turn/sheet-fix-*.png. S11 draft split re-cut (part1/2).
- Handed back to the lead. Next: the verification critic's report.

## Polish pass (LEAD-ANSWERS 133; brief briefs/l6-polish-D-02.md), 27 Nov
- Backups before change: $S/l6-pre-D-polish/ (both scenes, HANDOFFS, STORYBOARD, board-geom, board-sweep, CHANGES,
  lab BUILD-NOTES, prove.sh, probe-checks s11, measure summaries/logs before: s10 1.8 s/30 s longest 0.2; s11 2.5 s =
  1.3 s/30 s longest 0.3).
- Geometry dump harness: lab/s11-your-turn/polish/geom.mjs + geom-checks.js (before: 11g F-sing "la" ink x 669.9-730.0
  y 120.9-174.9 base 173.4; title x 260-621.2 y 130-201 base 200: gap 48.7 model, baselines 26.6 apart; stop 435-547,
  docS 582-815, docF 486-825 (x to 821.1); Uncomfortable capsule box y 362-418).
- s11 edited (only s11 changes; s10 untouched): LEAD 0.1, REPL_IN stays 0.5 (GSAP power3 = u^4: in at 65 % on the frame the out is gone),
  small doctor lines rise 16 px power2.in, stop line alpha alone (100: its rise passes the capsule stroke), UP_DY 40 ->
  24, BACK = SECOND - FRAME - 0.1 (416.18) with back2 flag for the closed block; 11h glide 42 px 0.6 s power2.inOut
  from GLIDE0 (landed, 434.58); 11g TITLE_DOWN 20 over the sing-f push (sine.inOut); 11e band (x DF.x-16, w widest+32,
  h 50, up 7.5, rx 14, chrome 8 %, blur 3).
- Known conflict to report: an overlap of in-place blocks is what clearance.mjs calls a cross-fade in place (motion
  FAIL); 133.2 orders the overlap. Expect those pairs, and only those, in clearance.
- Probe s11 96/96 (lab/s11-your-turn/probe-checks.js: 11e band rows, 11h glide row at DOCF2+1.4, 133.2 swap rows every
  1/120 s replacing 129.10's "never both above 8 %", 11g title/la rows). Before-ink on the fix-round clip
  (lab/s11-your-turn/polish/ink-before.md): least 9.3 % / 21.5 % / 8.1 % of settled (count 0) at 401.79 / 416.31 / 434.29.
- Before clips/stills kept: $S/l6-pre-D-polish/lab-s1{0,11}/clip-60-before.mp4, clip-still-last-before.png.
- prove.sh: ffmpeg steps now through heavy. contrast.sh s11 times + 27.0, 51.0 -> 51.3 (glided).
- Running (background): lab/s10-sing/polish-chain.sh, log lab/s10-sing/polish-chain.log (s11 prove + ink-after,
  clearance s11, contrast s11, s10 prove, cuts, root check). Then: board tools, HANDOFFS/STORYBOARD rows, CHANGES.md,
  S11 last vs S12 first, merc-tags --check, clock-lint.
- Board: HANDOFFS (../tmp/dpolish/ho-edit.py, 5 exact replacements in § The guide and the turn: "Your turn." row,
  416.18, doctor lines row, the replacement + 11h glide + band paragraph, the leave-up-fast sentence); STORYBOARD
  (../tmp/dpolish/sb-edit.py, 5: rows 11d, 11e, 11f, 11g, 11h). board-sweep 416.28 -> 416.18 (0 failures, 191
  landings); board-geom: 11e mark dropped (band is ground), yourturn_g at 220 for 11g, new 11h still (doc_full_up 474),
  11j uses doc_full_up, NOTES/FLIGHTS check (11g 48.7 px / baselines 46.6; 11h 25.8 px): 0 failures, 70 stills.
- STORYBOARD § Build checks closest-pairs table: its 11f pair (416.28/416.80, 0.52) removed (now 0.62 apart). Diffs of
  HANDOFFS/STORYBOARD against the backups: mine confined to § The guide and the turn and rows 11d-11h (+ that table
  line); the rest is group E's. clock-lint silent; merc-tags --check clean (both scenes, 4 tags each, 0 stale).
- Waiting on polish-chain.sh (s11 render ~50 % at 11:5x).
- 11:51 chain 1: s11 measure 3.0 s = 1.5 s/30 s, longest 0.3 (before 2.5 = 1.3/30): new holds 25.0, 25.3, 27.7 (0.3)
  in `rest` (band at 8 % = 14.9 luma levels, under measure.py's 16: its travel counts as a hold), 19.7, 52.6 (0.1).
  Ink after: least 66.3 % (401.81), 86.8 % (416.31), 64.7 % (434.29) [before 9.3 / 21.5 / 8.1]. Clearance s11: 45
  failures, ALL in the overlap windows 401.69-401.80, 416.18-416.30, 434.19-434.30, every one outgoing vs incoming
  (133.2's cross-fade in place); none elsewhere (stop line vs capsule clear, glide, title clear).
- Band -> 10 %, blur 1.5 (scene, probe, HANDOFFS, STORYBOARD 11e). Needs chain 2: s11 prove + ink + clearance +
  contrast, probe, cuts, root check.
- 12:06 chain 1 done: s10 measure 1.8 s/30 s, longest 0.2 (unchanged); s11 contrast (8 % band) 123/123, 125/125,
  129/129, 52/52; cuts S9->S10 (0,0) 0.86, S10->S11 (0,0) 1.63; root check 0 errors (88/88 text checks).
- 12:06 chain 2 started (lab/s10-sing/polish-chain2.sh, same log). Then: crops sheet (lab/s11-your-turn/polish/crops.py
  through heavy), CHANGES.md entry, hand-back.
- 12:26 chain 2 done. FINAL STATE (polish): probe s11 96/96; measure s11 2.5 s = 1.3 s/30 s, longest 0.3 (before the
  same; the 8 % run was 3.0 s); s10 1.8 s/30 s, longest 0.2 (unchanged); ink least 66.3 / 86.8 / 64.7 % of settled
  (before 9.3 / 21.5 / 8.1); clearance s11 45 failures, all inside the three 133.2 overlaps (outgoing vs incoming),
  0 elsewhere; contrast s11 123/123, 125/125, 129/129, 52/52; cuts S9->S10 (0,0) 0.86, S10->S11 (0,0) 1.63; S11 last
  vs before: rows box mean 0.07, largest 4, 0 % of pixels over 24; S11 last vs S12 first: rows box mean 1.22, largest
  26, 0.020 % over 24; root check 0 errors (88/88); clock-lint silent; merc-tags clean; board-geom 0 (70 stills),
  board-sweep 0 (191 landings). CHANGES.md logged. Crops: lab/s11-your-turn/polish/crops-polish.png.
- Handed back to the lead. Open: clearance's overlap failures (133.2 by design); the overlap frames read as an
  interleaved jumble on a single still (401.75), 0.1 s in motion.

## Polish, second set (LEAD-ANSWERS 134: the swaps as a line-by-line wipe), 27 Nov 12:3x
- Backups: $S/l6-pre-D-polish/set2/ (s11, HANDOFFS, STORYBOARD, board-geom, board-sweep, CHANGES, BUILD-NOTES,
  probe-checks, the 133.2 build's measure summary and ink tables, its 401.75 still).
- Rule: wipe front top to bottom over 0.4 s from 401.50 / 416.00 / 434.00; each outgoing line (or mark) leaves by alpha
  0.1 s linear, no rise, as the front reaches its ink top; each incoming lands by alpha 0.15 s linear, not before the
  front reaches it and not before every outgoing item within 12 px of its ink box (the clearance rule) is under 8 %
  (0.092 s into its fade). Schedule computed at runtime from L.measure ink boxes (afterFonts).
- Python sim before building (rough ink weights): swap 1 least ~50 %, swap 3 ~40 %, swap 2 ~69 % at 0.4 s (0.5 s:
  54 / 42 / 74; 0.6 s: 57 for swap 1): the 60 % target looks out of reach for swaps 1 and 3 under this rule.
- Scene: 133.2's constants (REPL_*, LEAD, RISE, UP_*, BACK) replaced by WIPE 0.4, W_OUT 0.1, W_IN 0.15, W_GONE 0.092,
  W_GAP 12; planWipes() (init + afterFonts) builds W1 (stop/docS -> docF, at 401.50 and 434.00) and W2 (feel block +
  docF -> title/status/stop/docS, both step places, at 416.00); per-line alphas via para lineA, pill/label alphas, the
  underlines with their lines; SECOND = LEAVE + 0.5; back2 = t >= LEAVE; GLIDE0 = DOCF2 + W1.end (434.598).
  Schedule (lab/s11-your-turn/polish/wipe-checks.json): W1 out 0 to +0.456, in +0.177 to +0.598; W2 out to +0.475,
  in +0.092 (title) to +0.617.
- Probe 61/61 (134 rows: no near pair both >= 8 % at any 1/120 s step, no rise; 11f row at SECOND).
- Running lab/s10-sing/polish-chain3.sh (log polish-chain.log).
- 12:53 chain 3 done. FINAL STATE (134): probe s11 61/61; clearance s11 0 failures; ink least 49.9 % (401.775), 71.2 %
  (416.425), 37.4 % (434.242) (sim had 50 / 69 / 40; under the rule even a 0.8 s front or 0.05/0.1 s fades reach only
  ~57 / 43 %); measure s11 2.4 s = 1.2 s/30 s, longest 0.3; contrast 123/123, 125/125, 129/129, 52/52; cuts S9->S10
  (0,0) 0.86, S10->S11 (0,0) 1.63; S11 last vs before rows box 0.07 / 4; vs S12 first rows box 1.22 / 26, 0.020 %
  over 24; root check 0 errors; board-geom 0 (70), board-sweep 0 (191); clock-lint silent; merc-tags clean.
  CHANGES.md logged. Crops lab/s11-your-turn/polish/crops-polish.png (wipe frames read clean). Handed back.

## Film fix round F-01, side B (27 November)
The status of this round, for every side-B scene, is in `lab/s08-swap/BUILD-NOTES.md` § Film fix round F-01, side B.

## Film polish after F-02 (LEAD-ANSWERS 145), 27 November
The status of this round is in `lab/s08-swap/BUILD-NOTES.md` § Film polish after F-02.
