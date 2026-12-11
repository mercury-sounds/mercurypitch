# Notes: Lesson 7 film (so a restart can resume)

Briefs: `briefs/l7-preproduction.md` in the session scratchpad, then the coordinator's messages
for draft 2, for call 25 and for the last script pass (the director's calls are
`LEAD-ANSWERS.md`, 1 to 39; the critic's rounds are `review/script-01/REPORT.md` and
`review/script-02/REPORT.md`). S = the scratchpad, P7 = `$S/l7film` (this project), P6 =
`$S/l6film` (the model, read only), P5 = `$S/l5film` (its `.venv` and `models/` are used by path,
read only). The series documents are read in `$S/series-main` (origin/main `d6394254e`,
2 December 2026); the lesson page's code is read with `git show d6394254e:<path>` in the
repository (read only). Nothing outside P7 was written. No voice, music, image or video service
was called; nothing was rendered; nothing was committed.

**Current state: storyboard v1 is written and handed back; see "Storyboard" at the end of this
file.** What follows first is the script's record.

## State: the last script pass is done and handed back (3 December 2026)

The script stands at **9:09.4** on the scratch clock (549.435 s; 79 lines, 1,032 words: Merc 58
lines, Tavi 21), under the ceiling of 9:10 (LEAD-ANSWERS 35). Every call, 26 to 39, is taken.
There is no third critic round: the director checks this pass, and the script locks for the
storyboard. Do nothing more until the director says so. No storyboard, no sound, no picture.

The ceiling is held by pace, with no line lost to it (DECISIONS 68): with every call in its
shortest form the clock was 9:18.6. If the director moves the ceiling, DECISIONS 68 lists what
comes back, in order. If the director wants a different trade, the candidates it considered and
did not take are there too.

**`script.json` is written by `review/draft-3/apply-calls.py`** from the copy the second critic
read (`review/draft-2/as-read-by-critic-02/script.json`). To change a line, change it in that
script and run it, so the pass stays reproducible; `PACE=0` writes the script without the pace
changes (9:16.6).

## Steps

- [x] 1. Scaffold (03:01 UTC), `tools/CHANGES.md`, `FACTS.md`, `BRIEF.md`, `script.json` draft 1,
  the scratch clock (8:53.7), `DECISIONS.md` 1 to 37 and Q1 to Q9, `check` at 0 errors. Handed
  back. Draft 1 as it stood is in `review/draft-1/`.
- [x] 2. Draft 2. `review/draft-2/build-script.py` built `script.json` from the calls
  (**`script.json` is the source: edit it directly from here**). Ids are draft 1's; new lines
  take a letter; dropped ids (b9, b10, b18, b21, b23, o9) are not reused.
- [x] 3. The scratch clock again, four runs of `cues.py` through `$S/bin/heavy`
  (`review/draft-2/cues-run-*.log`): 9:11.6; 9:00.4 and 8:57.7 (a working version that took the
  reserve's third cut out of order: undone); 8:57.2. Stale takes of dropped lines removed.
- [x] 4. Tools: `gen-root.py` (s04 on `act1`, s05 on `o3`, s11 on `b34`), `script-draft.py`
  (draft 2's pictures; every time from `cues.json`; by `review/draft-2/pictures.py`),
  `script-md.py` (header), `facts-check.py` (new sounds, 79 checks, the director's rules).
- [x] 5. `SCRIPT.md` and `SCRIPT-DRAFT.md` regenerated (its footer from the clock).
- [x] 6. `FACTS.md` (draft 2: 100 to 116 reworded, § 3 marks what is new or changed),
  `BRIEF.md` (D6 in place of "the owner allows 10"), `DECISIONS.md` (draft 2 notes under 3 to
  26; decisions 38 to 52), `tools/CHANGES.md`.
- [x] 7. `facts-check.py`: all 79 pass. `clock-lint.py`: silent. `check` through the heavy
  helper: 0 errors, 0 warnings (`review/draft-2/check.log`). Handed back (8:57.2; kept in
  `review/draft-2/as-accepted/`).
- [x] 8. Call 25: b21 restored after b20 in `script.json`. One run of `cues.py` through the
  heavy helper (`review/draft-2/cues-run-5.log`). `facts-check.py`: all 80 pass. `check`: 0
  errors (`review/draft-2/check-2.log`). Handed back at 9:03.6; that state is kept in
  `review/draft-2/as-read-by-critic-02/`.
- [x] 9. The last pass, calls 26 to 39. `review/draft-3/apply-calls.py` (the script),
  `pictures.py` (the picture notes, header and footer of `tools/script-draft.py`),
  `facts-1.py` to `facts-3.py`, `brief.py`, `decisions.py` (the documents). Three runs of
  `cues.py` through the heavy helper (`review/draft-3/cues-run-1.log` to `-3.log`): 9:25.7 with
  the longer forms, 9:17.6 with the shorter, 9:09.4 with the pace. Then `gen-root.py`,
  `script-md.py`, `script-draft.py`. `facts-check.py`: all 109 pass
  (`review/draft-3/facts-check.log`). `clock-lint.py`: silent. `check` through the heavy
  helper: 0 errors, 0 warnings (`review/draft-3/check.log`). FACTS, BRIEF, DECISIONS 54 to 69
  and `tools/CHANGES.md` updated. Handed back.

## The clock by scene (after the last pass)

| Scene | Starts | Length |
| ----- | ------ | ------ |
| s01-cold-open | 0:00.0 | 46.5 s |
| s02-title | 0:46.5 | 3.6 s |
| s03-promise | 0:50.1 | 9.6 s |
| s04-recall (card 01, then the recall) | 0:59.7 | 13.4 s |
| s05-siren (chapter 1) | 1:13.2 | 32.7 s |
| s06-sounds (chapter 2) | 1:45.9 | 61.3 s |
| s07-range (chapter 3) | 2:47.2 | 24.8 s |
| s08-middle (chapter 4; b21 at 3:52.2) | 3:12.0 | 66.2 s |
| s09-types (chapter 5; the six notes at 4:31.2) | 4:18.3 | 49.8 s |
| s10-sing | 5:08.0 | 32.9 s |
| s11-your-turn (the viewer's 8.0 s from 6:37.0; the noticing hold at 7:26.8) | 5:40.9 | 110.5 s |
| s12-recap (quiz; the rest card from 8:10.7; "Practise it" from 8:21.8) | 7:31.4 | 79.2 s |
| s13-next | 8:50.5 | 12.7 s |
| s14-end | 9:03.2 | 6.2 s |

## To run again

```bash
S=<the session scratchpad>; P5=$S/l5film; cd $S/l7film
python3 -I review/draft-3/apply-calls.py          # script.json, from the copy the critic read
export KOKORO_MODEL=$P5/models/kokoro-v1.0.onnx KOKORO_VOICES=$P5/models/voices-v1.0.bin
$S/bin/heavy $P5/.venv/bin/python tools/cues.py   # speaks only the lines whose words changed
MIX=voice python3 -I tools/gen-root.py && python3 -I tools/script-md.py && python3 -I tools/script-draft.py
python3 -I tools/facts-check.py                   # reads the page's code with git show d6394254e
HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_TELEMETRY=1 $S/bin/heavy npx --yes hyperframes@0.8.97 check
```

A dropped line's takes stay in `assets/voice-kokoro/` and `assets/voice/` until removed by hand
(and its entry in `assets/voice-kokoro/_lines.json`). After any change to a line's words, a
sound's length or a scene's first cue, run all of the above. Keep the clock at or under 9:10.

## Size

About 70 MB: the scratch takes (twice), `assets/audio/voice.wav`, the fonts. The limit is 300 MB.

## Storyboard (brief: `$S/briefs/l7-storyboard.md`; 3 December, after the lock, call 40)

The storyboard artist writes only: `STORYBOARD.md`, `HANDOFFS.md`, the board clock
(`tools/board-cues.json`, with `tools/board-clock.py`'s header and names), `assets/scenes.js` and
the root through `tools/gen-root.py` (not needed: the scene table is unchanged), and notes in
`DECISIONS.md` (70 to 87), `tools/CHANGES.md` and here. The script, its sounds and its clock are
locked: nothing in `script.json`, `cues.json` or the voice files changed.

**State: storyboard v1 is written and handed back** (3 December, about 07:50 UTC). Do nothing more
until the director answers its 13 open questions (STORYBOARD § Open for the director) and sends
the critic's round.

- [x] 1. Reading (the skill's §§ 3 to 5 and shot grammar, the bible, the pipeline §§ 3 and 4,
  Lesson 6's board, hand-offs, build guide, kit pass and its director's calls on the board, the
  kit in `assets/lib`, `KIT-HYGIENE.md`, Lesson 6's board clock).
- [x] 2. The board clock is frozen: `tools/board-cues.json` (114 events, 549.435 s), by
  `python3 -I tools/board-clock.py --freeze`. Never regenerate it.
- [x] 3. `STORYBOARD.md` v1: the world, the camera plan (eight pushes, ten framings, the fill
  table), the persistent actors, three signature moments, codes, type, the scene table and what
  each cut carries, 93 shot rows, the hosts' performances, sounds and captions, build checks,
  the kit's needs (and the `KIT-HYGIENE.md` items the board relies on: 6, 10, 7 and 9, 4, 8, 1,
  11), the calls, what the picture does differently from the script's notes, 13 open questions.
- [x] 4. `HANDOFFS.md` v1: shared formulas, every place and label in pixels, the framings, the
  camera moves with their anchors, what is carried from Lesson 6, the thirteen cuts on both
  sides, the provisional values.
- [x] 5. `assets/scenes.js` and the root: unchanged, not regenerated; `check` not run again (the
  root is as the last script pass left it, 0 errors).
- [x] 6. `DECISIONS.md` 70 to 87, `tools/CHANGES.md`, and the hand-back.

How the board was checked, to run again after any change (nothing is saved as a script: the
brief names neither `tools/board-geom.py` nor `tools/board-sweep.py`, which still hold Lesson 6's
data). With `python3 -I` (the system one has PIL), `sys.path.insert(0, 'tools')`, then
`import board_lib as B`: build each still as `B.Moment(name, items, hosts)` from `B.T` (type),
`B.Para`, `B.R`, `B.G`, `B.C` and `B.capsule` on HANDOFFS' numbers, map world items through
`B.frame(s, ox, oy)` with `.xf(f)`, add `B.HOSTS['right'] = [(1290, 300, 'l'), (1800, 300, 'l')]`
for S1, and run `B.check(moment)`: 61 stills, 0 failures; the landing sweep is a sorted list of
the rows' landing times by scene (133, the least gap 0.40 s by design, then 0.44 s).

The numbers a restart needs (all in HANDOFFS):
- Places (lines y = foot - h n, n 0 to 24): C0 the tease column x 300-660, foot 778, h 22; P1
  the chart, column x 300-560, field to x 1640 (180 px a second), foot 648, h 22; P3 the column
  alone x 520-934, foot 727, h 25.3; P4 column x 420-700, foot 758, h 22, gauge x 720-1420,
  y 120-144, trace x = 720 + 700 (0.12 + 0.88 ((n - 8) / 16)^2); six bars 216 wide at
  x 222 + 252 i, y = 658 - 12 (m - 40); PR as P1 with foot 668; the guide x 900-1700, 25 lines
  y = 600 - 18 j, hills from j 2 (Merc), 14 (Tavi), 8 (the viewer).
- Framings: F-col {1.3, -90, -198}; F-siren 1.06 about (970, 384); F-listen 1.1 about
  (640, 384); F-range 1.09 about (960, 424); F-climb 1.08 about (800, 494); F-singers 1.08
  about (1130, 393); F-turn {1.2, -240, -81.6}; F-sing {1.5, -750, -156}.
- Hosts: S1 right (1290 and 1800 at 300); corners from 49.25; small 107.72 to 308.20; Merc right
  again from 490.53; end at 400.
- The column's two labels ("middle", and "the ends" once, at the top end) stand 16 px left of
  it; the gold slice is a frame 2 px outside it.
- One still was taken: `review/storyboard-00/l6-draft03-tease-524.60.jpg` (Lesson 6's last
  tease frame, from its draft 03), to place frame 0.

## Size after the storyboard

About 71 MB (the storyboard added under 0.4 MB). The limit is 300 MB.

## Storyboard v2, the fix round (brief: `$S/briefs/l7-storyboard-fix-01.md`; 3 December)

Critic 01 (`review/storyboard-01/REPORT.md`, `work/silent-gaps.txt`): ONE MORE PASS. The
director's calls are LEAD-ANSWERS 56 to 76 (41 to 55 stand, except 53, which 71 replaces). This
round writes STORYBOARD v2, HANDOFFS to match, `tools/board-geom.py` and `tools/board-sweep.py`
(call 46), DECISIONS from 88, FACTS' picture notes for call 65, `tools/CHANGES.md`. The script,
its sounds and `tools/board-cues.json` stay locked. Critic 02 is the last round.

- [x] 1. Read the report, the calls, and Lesson 6's `board-geom.py` and `board-sweep.py`.
- [x] 2. Re-designed per the calls; the numbers are in `tools/board-geom.py`, the events in
  `tools/board-sweep.py`.
- [x] 3. `tools/board-geom.py`: 60 stills, 67 moves and pulses at 60 fps (7,016 frames), 0
  failures. `tools/board-sweep.py`: 137 landings (least gap 0.40 s), words at most 20, 137
  silences of 0.3 s or more outside the pauses with 0 holds left. Its checks (2) and (3) read
  STORYBOARD's rows, so they fail until step 4 is done.
- [x] 4. `STORYBOARD.md` v2 (1,064 lines; v1 kept in `review/storyboard-01/before/`) and `HANDOFFS.md` v2 (839 lines) are written. `board-sweep.py`: 0 failures on 93 rows, 243 word keys. `board-geom.py`: 0 failures, 60 stills, 67 moves, 7,016 frames. The drift in 7d rests 0.25 s a visit (board-geom too); the two cards' eyebrow rules became outline lights (board-sweep too).
- [x] 5. FACTS' four picture notes that said "dashed hill" now say the "ng" pair in chrome (call
  65; no source fact changed). DECISIONS 88 to 98. `tools/CHANGES.md` has the entry "storyboard
  v2". `KIT-HYGIENE.md` unchanged (the calls' needs are new modules, listed in STORYBOARD § For
  the kit step). `assets/scenes.js` and the root unchanged, so `check` was not run. No
  `tools/__pycache__` is left.
- [x] 6. Handed back (SubagentHandback) as the fix brief's "Hand back" section says.

## Storyboard v2.1, the last pass (critic 02: `review/storyboard-02/REPORT.md`; LEAD-ANSWERS 82 to 96)

- [x] 1. v2 copied to `review/storyboard-02/before/` (STORYBOARD, HANDOFFS, the two tools, BRIEF).
- [x] 2. Calls 83 to 94 made in `tools/board-sweep.py` and `tools/board-geom.py` first, then in
  STORYBOARD's rows and sections (header v2.1, a v2.1 table over v2's) and in HANDOFFS (v2.1).
- [x] 3. BRIEF: the four stale phrases (six places) and the one line under "# Brief".
- [x] 4. DECISIONS 99 to 105; `tools/CHANGES.md` (entry "storyboard v2.1"); this file.
- [x] 5. Handed back (SubagentHandback).

State: **the board is v2.1 and final for the build** (call 82: no third critic). To check it:
`python3 -I tools/board-geom.py` (61 stills; 68 moves and pulses, 7,992 frames; 0 failures; least
clearance 12.5 px still, 12.7 px in motion) and `python3 -I tools/board-sweep.py` (138 landings,
least gap 0.40 s; 93 rows, 239 word keys; at most 20 words; 137 silences, 0 holds; 0 failures).
What v2.1 changed against the short list below: the gauge's print lands 201.40; the grown panel
eases back 135.30 to 135.96; the zones dim at 38.95 (the words still hide at 37.60); "NOTHING
LISTENS" is a kicker (312.80 to 451.20); the reading line is linear in time; the column's
outline comes up at the card's place (x 760 to 934) and the six step out from there; the head is
r 5 and never travels between hills; the singers' bar is one 520 px bar (x 700 to 1220) that
parts down its middle, in S9 and S12; the feel block is 100 px lower (question 300, row 400, slot
498, doctor lines 600 to 780); no capsule is dashed; "QUICK CHECK" lands 452.35. Eight frame-fill
exceptions are listed in STORYBOARD § Open for the director, 1. Next step is the build: its
first step is `KIT-HYGIENE.md`.

The v2 state, as handed back before critic 02 (kept for the record):
State: storyboard v2 is DONE and handed back; critic 02 (the last round) reads it next. To check
it again: `python3 -I tools/board-geom.py` (60 stills; 67 moves and pulses, 7,016 frames; 0
failures; least clearance 12.5 px still, 12.7 px in motion) and `python3 -I tools/board-sweep.py`
(137 landings, least gap 0.40 s; 93 rows, 243 word keys; at most 20 words; 137 silences, 0 holds;
0 failures). Open for the director: STORYBOARD § Open for the director, items 1 to 8 (each with a
recommendation). If a call changes a place or a time: change the tool first, then the row and
HANDOFFS, and run both tools. The v2 design, in short (the tools hold all of it):
- Essential labels are 48 px (call 72): the column's two words, the key's three names, the six
  voice types ("Mezzo-soprano" in two lines), the four answers, "9 of 24", the two voices' lines.
- F-col is {1.3, -60, -198}; F-siren 1.06 about (760, 384); F-listen 1.1 about (540, 384);
  F-climb, F-turn, F-sing as v1. Six pushes (S7 and 9h play still; `act4` is a plain cut).
- P1 and PR: column x 360 to 580, field x 580 to 1660. P3, P4 as v1. S3 and S4: the column is
  plain lines (no band, hatch or words) until the chart opens at 73.59.
- S1: lines and band on "Books", "middle" on "voice", hatch and "the ends" on "such"; the beads
  slide after the push (6.29); the band and hatch dim to 25 % from 37.60 (the chip stands by
  Merc); the slice's travels 0.575 s, its rest 0.4 s.
- S5: the folds keep their size at (1380, 440) until 76.6; the care card lands at 93.56.
- S6: the workbench is small at x 1240 to 1700, y 524 to 700, and grows about its lower-right
  corner to x 700 to 1700, y 220 to 700 for b13 and for b14 to b15, the chart dimmed.
- S8: hairline from the dot to the field's top line; no "9 of 24" at the slice's return; "least"
  lands at 236.59; the card's figure at x 760 with the tune's label left of it.
- S9: six outlines step out of the column; the bands leave for 9e to 9i; bars 260 px wide.
- S10, S11: six rings r 18; the hills are the "ng" pair (amber for the hosts, chrome for the
  viewer); the head rests and fades over the window's last 2.0 s at F-sing; the pull follows;
  the feel block is centred, the guide hidden; four centred doctor lines.
- S12: the noticing lines are carried across the `recap` cut and leave by 452.70.
