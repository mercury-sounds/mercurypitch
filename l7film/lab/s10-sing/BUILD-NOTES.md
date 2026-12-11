# s10-sing and s11-your-turn: build notes (group D)

Both scenes' notes live here; `lab/s11-your-turn/` holds S11's proofs.

## State (keep current: the container can restart)
- [x] S10 written; S11 written; merc-tags written for both, --check clean; clock-lint silent; root check 0 errors.
- [x] proofs S10: stills, 30 fps draft, measure (plain and hosts masked), clearance 0, seek order 0, contrast.
- [x] proofs S11: stills, 30 fps draft, 60 fps move clips (push1, push2, pull, turn), measure, "ng" tracked
      through the moves, seek order 0, contrast 56/56 + 38/38; full clearance re-run on the final code.
- [ ] hand back (the report is the hand-back message).

## Decisions
- World type: one composited type layer in both scenes, rastered at 1.5 (F-sing), so nothing changes at the S10
  cut; S6's whole pixels at rest. (First built with will-change auto as S8/S9: the 60 fps tracking of "ng" showed
  whole-pixel y steps in both pushes, so it went back to S6's way, per the lead's lesson 4.)
- Card "Sing it": S4's knockout (sides cut round the title's ink, rects by a 6 px soft edge); the card from the cut
  + 0.15 (at('sing')); band names and the shelf hide linearly over 0.12 s from the cut.
- Swaps without an empty frame: bands leave over 0.5 s while the rows draw in lit (0.3, to 0.1 after); S11's care
  card, listener and "Your siren" leave under the question's arrival; the feel block leaves whole over 0.3 s as
  the rows come back lit, the hill after (FBOUT + 0.3).
- No slow settles on SVG type (they snapped by whole pixels): landings by alpha, word-tied pulses instead.

## Local builds (report in the hand-back)
- glider (light gliding a hill's pair); small-hill glint per part and through the break; parts lit in ink;
  ring heads while the care rings draw (S10); ring wave through b36; a pair lit once (opacity, chrome to ink,
  width 2 to 3); a model's lit pair fading 0.6 s; stop lines 2 and 3 at ink-2 lit as said; feel lines lit by
  parts; underlines lit once in `rest`; the merge as a glide of both pairs to j 8; kicker pulse via its layer.

## Fix pass 01 (brief l7-fix-D-01, LEAD-ANSWERS 163/164): work list
1 11j exits at HANDOFFS times (listener 405.34-405.64; card by lines, outline with its last line, gone 406.04;
  "Your siren" 406.01-406.31). 2 remove the amber gliders at 345.31, 352.31, 361.09 (cover with ink-2 to ink type
  or chrome). 3 what crosses "Sing it" to 0 linearly 308.03-308.13. 4 rows draw from ~309.0 under the card, cut
  round its ink; bands leave with the card. 5 capsules fill chrome 18 % as the feel light passes. 6 feel block:
  capsule text 56, h 96, line slot 48. 7 copy under q1. 8 tag on a plate; off "Your siren"'s line at F-sing.
  9 turn head shrinks r 7.5 to 4 as it fades. 10 bokeh behind the apex 341.3-341.7. 11 board up to date.

### Fix pass 01: state
- [x] code: items 1-9 in both scenes (pre-fix copies: $S/s10-pre-fix01.html, $S/s11-pre-fix01.html). Item 10: L.room has
  no per-scene offset or mask (only bokeh on/off), so it goes to the kit pass (report). Feel line slot at 504 (clearance:
  the capsules' 1.08 pulse took 501 to 11.8 px).
- [x] clock-lint silent, merc-tags --check clean (after code). S10 clearance 0 failures.
- [ ] drafts 30 fps both (rendering), holds/measure, amber runs, lit count 308.9-310.6, 60 fps pull clip, S11 clearance,
  contrast, seek order, root check, cuts. [ ] board (STORYBOARD 10a-11n, HANDOFFS, board-geom, board-sweep, CHANGES.md).
- 166 item 2: S10 passes no overlaps to the bands' draw (kit default alpha 0), and no longer shows/knocks them.
- S10 hold 309.83-310.43 (after the card clears, rows only) covered: the title lands by parts at ink-2 from "Next,"
  (309.90), each part to ink as said (WARM, ONE). STORYBOARD 10a-11n and HANDOFFS edited (backups in $S/*.pre-fixD01.md).
- [x] board: STORYBOARD rows + fill rows, HANDOFFS, board-sweep (0 failures), board-geom (0 failures), CHANGES.md.
- [x] S10 draft (final code incl. 166): holds.py masked 0 runs >= 0.4 s (3.1 s short runs); measure 0.2 s holds;
  lit count 308.9-310.6 rises 16184 to 42853, least ratio to neighbours 0.97 (lab/s10-sing/litcount-308.9-310.6.txt);
  frame 0 without overlap shading (clip-still-0.00.png).
- S11 draft 1 of the fix (holds.py masked): 6.4 s of in-line runs >= 0.4 s. Covers added (labels out in turn, "easy
  low note" by words, Tavi's head on "up?", "Your siren" ink-2 to ink on "And", question in 0.4 s, feel light 410.25
  and 0.6 s down, line 1 at ink-2 on "That's", reading line wipes between doctor lines, EW 439.45, "done" -0.1).
  Board/HANDOFFS/sweep/CHANGES updated for them. Draft 2 and full S11 clearance rendering.
- Item 10 for the kit pass: the disc behind the apex is L.ROOM.BOKEH[19] (x 1295, y 395, r 21, a 0.051; rng 89's
  small ring), lifted x5 by the rig during push1. L.room has no per-scene offset/mask; moving it would change S8-S11.
- S11 draft 3: in-line runs 0.0 s (holds.py masked; runs left only in pauses 395.19-395.99, 403.59-404.79,
  433.29-434.19); measure 2.8 s holds (0.8 per 30 s), -20.8 LUFS. S11 clearance 0 failures (final geometry).
  Amber 340.9-391.0: only the board's lights + the model sweeps (lab/s11-your-turn/amber-340.9-391.0.txt).
- Feel light: a 0.45 s rise read as a hold (409.99-410.59); back to 0.3 s up / 0.6 s down / 0.4 s apart from
  410.25 (to 412.35): still 410.09-410.39 (0.4 s, in "uncomfortable?") and singles at 410.59, 412.39 (Easy's rise and
  the last fall too small). Now a light band (640 px, 800 px/s along the row, gaps skipped) 410.10-412.47: one edge
  always over a capsule, a constant change (model: mean 0.13 per sample single-edge). Board etc. carry 410.10-412.47.
- 60 fps pull/push2 clips rendering (lab names them clip-<from>.mp4: rename to clip60-pull/-push2).
- [x] Feel window re-rendered (lab/s11-your-turn/clip-68.90.mp4, with sound): holds 410.29-412.39 none, in-line runs
  0.0 s; samples in lab/s11-your-turn/holds-feel-window.txt. Seek order at 70.00 after 72.5, 68: 0 px.
- [x] 60 fps clips: lab/s11-your-turn/clip60-pull.mp4 (404.79-407.79), clip60-push2.mp4 (391.59-394.59). Card exit at 60 fps:
  the outline leaves with "uncomfortable." (both end 406.04), never empty. S11 contrast 75/75 AA at 10 times (contrast.txt).
- Saved: holds-draft.txt (both scenes), seek-order.txt, root-check.txt (0 errors, 23 warnings). Done; hand-back sent.

## Fix pass 02 (brief l7-fix-D-02, LEAD-ANSWERS 170): work list
1 (A) remove S10's amber hill light 318.74-319.43 ("Choose listening") and the brighter rest to 324.70; a hold
  >= 0.4 s inside the line gets the six empty rings' strokes lit on "Choose" (chrome), boarded in 10d.
2 (B) Tenor and Alto hide whole (fills and strokes) linearly 308.03-308.13; the other bands leave with the card.
3 (C) S11 guide light 354.59-355.09 ("have to") goes, unless holds show >= 0.4 s in-line without it (then board 11b).
4 confirm board-sweep 11n rows ending 451.85 and HANDOFFS ~711 agree with S11 (report only, E's side).
5 fresh 30 fps drafts both scenes with sound; holds/measure; cuts vs s09 fix02 t49.75 and s12 still-0.00;
  clearance; seek 308.10, 308.20, 319.0, 354.8; clock-lint; merc-tags; root check.
### Fix pass 02: state
- [ ] started 2026-12-04 after a worker restart (/dev/shm emptied). Pre-fix copies: $S/s10-pre-fix02.html, $S/s11-pre-fix02.html.
- [x] code: A (S10 hill light and its override removed), B (Tenor, Alto: bands(i).a = hide), C (S11 HAVE light removed,
  pending holds 354.3-355.3). Board for B: STORYBOARD 10a, HANDOFFS S9-to-S10, sweep 10a (0 failures). Backups $S/*.pre-fixD02.*
- [ ] queue b3tscd5cm: S10 full draft (stills 0.05,0.10,0.20,0.30), then S11 window 13.00+2 s. Tools: $S/gd-hill.py, $S/gd-boxlit.py.
- [x] S10 draft (after A and B): hill amber every frame 318.5-325.0 constant (R p95 122, max 136, 0 px over R 160, no
  step; hill-amber-318.5-325.0.txt); holds 318.5-320.0 one single sample (318.73), no run (holds-318.5-320.0.txt), so
  no ring cover. Title box x 740-1180 y 340-535: 1416 lit px at 308.03, 77, 56, then 9-14 (dust) to 308.20, title from
  308.23 (titlebox-308.03-308.40.txt); stills clip-still-0.05/0.10/0.20/0.30.
- [x] C: without the light S11 stands still 354.19-354.89 (0.7 s in "Do I have to"): light restored (S11 file = pre-fix02
  copy) and boarded in 11b (STORYBOARD, HANDOFFS, sweep E 354.49-355.19). CHANGES.md entry written. Sweep, geom 0 failures.
- [x] item 4: board-sweep 11n L rows end 451.85; HANDOFFS 738 and 955 say S12 takes them out 451.55-451.85; S11 keeps both
  at full alpha to its end; S12 (s12-recap.html: NOUT = GL0 + 0.15, rise 0.3 s) uses L.TURN.NOTICE on the same pixels. Agree.
- [ ] queue bk03yngak ($S/gd2-queue.sh): S11 full draft, lab stills, seek order, clearance x2, root check, measure x2.
- [x] queue done. S11 full draft (unchanged scene, fresh): holds.py in-line runs 0.0 s (17.6 s masked short holds; runs only
  in pauses); measure S10 0.2 s (longest 0.1), -19.9 LUFS; S11 2.7 s (0.7 per 30 s, longest 0.2), -20.8 LUFS. Seek order
  0 px at 308.10, 308.20, 319.0, 354.8. Clearance 0 failures both. Root check 0 errors, 23 warnings. Cuts: S9 t49.75 vs S10
  frame 0 outside hosts max 9 (C's still has no hosts drawn); S11 last vs S12 still-0.00 max 21, 0 px > 24, 25/25 rows whole.
  Deleted: clip-68.90.mp4 (superseded by the full draft). Fix pass 02 done; hand-back sent.
