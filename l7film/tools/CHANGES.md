# Tool changes

These tools came from Lesson 6's film project (`l6film/tools/` in the session scratchpad) on 3
December 2026 at 03:01 UTC, as they stood then, with Lesson 6's film in its final run. The sha256
of each of Lesson 6's tools at the copy is in `tools/l6-tools.sha256`, and of each kit file
(`assets/lib/`, `assets/merc-lib/`, `assets/vendor/`, `assets/brand/`) in `tools/l6-kit.sha256`.
Every change made for Lesson 7 is logged here, newest first: the date, the tool, what changed and
why. A change that alters output says which outputs to regenerate. Lesson 6's history stays in
Lesson 6's own `tools/CHANGES.md`, as Lesson 5's stayed in Lesson 5's.

Not copied: `tools/__pycache__/`, Lesson 6's `tools/CHANGES.md`, its `tools/l5-tools.sha256` and
its frozen board clock, `tools/board-cues.json` (below).

Environment variables, the same names as Lessons 1 to 6: `MERCURYPITCH_REPO`, `TTS_PYTHON`,
`KOKORO_MODEL`, `KOKORO_VOICES`, `ESBUILD_MODULE`, `PLAYWRIGHT_MODULE`, `CHROMIUM_PATH`, `MIX`, and
one new one, `MERCURYPITCH_COMMIT` (`facts-check.py`, below). This project has no Python
environment and no models of its own: it uses Lesson 5's by path, and installs nothing.

```bash
S=<the session scratchpad>; P5=$S/l5film
export KOKORO_MODEL=$P5/models/kokoro-v1.0.onnx KOKORO_VOICES=$P5/models/voices-v1.0.bin
$S/bin/heavy $P5/.venv/bin/python tools/cues.py      # speak what changed, then the clock (heavy)
MIX=voice python3 -I tools/gen-root.py               # the scene table, the root, the placeholders
python3 -I tools/script-md.py                        # SCRIPT.md, the clock as a script
python3 -I tools/script-draft.py                     # SCRIPT-DRAFT.md, with pictures and facts
python3 -I tools/facts-check.py                      # the sounds, counts and carried lines against the page's code
HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_TELEMETRY=1 $S/bin/heavy npx --yes hyperframes@0.8.97 check
```

Every heavy run (a render, a Chromium pass, `check`, the Kokoro run) goes through the scratchpad's
heavy helper on this shared machine, one at a time.

## 2026-12-12 (Lesson 7, the final run, LEAD-ANSWERS 187: critic F-02's calls and Part C, film-final-60; brief `briefs/l7-final-run.md`)

Copies first of every file the round touches: `lab/final-run/before-187/` (`merc-shots.py`, S11 and its lab files, the
shots, `merc/review/`, `PASSES.md`, `final-report.md`, the 19 piece records and PIECES.md, the 9 chunks the shots
change, the captions). Every edit carries a comment naming LEAD-ANSWERS 187 and its item. No kit file, `script.json`,
FACTS, STORYBOARD or HANDOFFS was changed.

- **Item 1 (Fix A), `tools/merc-shots.py`: no listening wink for either host from b29's start (316.765) to b53's end
  (512.330), and on b51.** `NO_WINK_SPAN` and `span_lines()`: Tavi (m-orange) idles through all 26 of Merc's lines in
  the span and b51, Merc (m-blue) through o13a, o13b, o13c, o13d and o14 (and o10, o11, as 185 had it); no line
  straddles the span's edges. Outside it the wink stays. With the span this long, `Track.one_blink` (185's step 2b)
  found no cue on two lines: b40 (449.85) and b47 (481.74) kept idle's double blink. Why (a read-only probe of every
  0.02 s step, `dbg187/why.py` in the scratchpad): on b40 the double blink's second half (450.53) is a blink planned
  in Merc's breath at 450.32, and any cue before it cancels it; the one place a cue moves it within its pause and
  leaves no blink cut short by the next cue (453.26) steps the idle breath 0.9 %. On b47 the listening idle runs from
  479.495 to beyond 491.67, a blink planned in the pause after b48, which any cue in it cancels. So `one_blink` now
  has `recue`'s two allowances, and one guard: (a) a planned blink of the state's own after the cue moves to the cue's
  first blink when that is in the same pause, and any other planned blink after it is planned again in its pause by
  `blink_in` (or the cue is not made); (b) where no such cue leaves the breath where it is, the one that steps it
  least, up to BREATH_STEP_CUT (1.2 %), BOUNCE or more before a cut; (c) no other NO_WINK line of the host is left
  with more than one blink, or more than it had. Step 2b takes the lines in time order and counts each when its turn
  comes (a cue restarts the blinks after it). Results (`merc/final-report.md`): b40's cue at 449.37 (its planned
  blink moved to 450.47, in the same pause; the breath steps 0.9 %, the one step over 0.7 % this round adds), b47's at
  482.44, its planned blink at 491.67 (the pause after b48) planned again by a second cue at 490.69 (491.79, in
  the same pause, the breath where it is). Nothing moves before 316.765; outside the
  span only two `listen` starts move, from the pause blinks now planned beside them: b50's from 512.930 to 513.105
  (after Tavi's blink at 512.865) and b52's from 534.285 to 534.205. Checks: `lab/final-run/nowink-blinks.py
  merc/shots` 0 of 34 lines bad (the 185 shots: 18), and (new in it) every line's speaker in `sing` through it;
  `lab/final-run/wink-count.py` (new): the wink left per host, from the shots (`listen` time, and the other host's
  lines it covers by 0.2 s or more): Tavi 44 lines and 119.4 s before (the critic's eye tracker: 45 and 110 s), 31
  and 84.5 s after; Merc 17 and 35.3 s before (critic: 17 and 30 s), 12 and 26.0 s after; none inside the span or on
  b51. `tools/merc-inputs.py lab/final-run/before-187/merc/shots --touch`: 9 chunks change (m-blue s11 to s14,
  m-orange s10 to s14), the rest marked current; rendered again by `lab/final-run/run-passes-187.sh`. The queue, 01:11 to
  02:33 (332, 978, 937, 960, 1,028, 254, 217, 85 and 101 s); roots and joins exit 0 (24 of 24 boundaries join; the one
  part boundary inside m-blue-s06 that is not byte for byte is Part A's, unchanged); tags check 56 tags, 0 stale, 0
  problems; on the view root (336 dump links, 0 broken, 0 new) verify 28 files, 66,994 frames, 1 problem, the
  standing m-blue-s09 frame 12686 of Part A and 185 (coding noise; s09 unchanged); extents, PASSES.md and the sheets
  exit 0, installed by `cp -p` into `merc/review/` (verify.md, extents.md, extents.json, contact-sheet.png) and
  `merc/PASSES.md`. The eye measure (`lab/final-run/eyes.py`, every frame; `lab/final-run/eyes-187/`, the old chunks
  from `before-187/assets-merc/` against the new) over 316.765 to 512.330 and 527.145 to 533.955, held one-eyed runs
  (0.3 s or more): m-orange-s10 1 to 0, m-orange-s11 3 to 0, m-orange-s12 7 to 0 in the span and 1 to 0 on b51;
  m-blue-s11 4 (o13a to o13d) to 0, m-blue-s12 1 (494.13 to 495.03) to 0; m-blue-s10, unchanged, 0. Every run left
  is a blink's edge (one or two frames), but two on Merc at 501.35 (0.15 s) and 502.00 (0.17 s), his hops before
  b53, where his turn hides an eye, as in the old chunk. Each speaker talks through its line: `nowink-blinks.py` reads every line's speaker
  in `sing` throughout, and the passes sheet shows Merc's mouth open on b53 at 502.61.
- **Item 2 (Fix B), `compositions/s11-your-turn.html`: "How did that feel?" on "How".** `QIN` = "How" - 0.135
  (415.300): the question fades in linear over 0.3 s, whole by 415.600 ("How" is 415.435, 415.45 in the muxed sound);
  `fbA` turns the block on from QIN; `FEEL` is gone (nothing else read it). The viewer's hill leaves over the pull's
  first 0.6 s (`goneH`, 414.815 to 415.415, eased `power2.out`, see below; it took the whole 1.2 s pull); the guide's lines keep `gone` (1.2 s). The
  care card stays gone by 415.395 (CCOUT, 185). The board's rule against a label landing inside a camera move of 2.2 s or
  less is waived for this one label by the lead (call 187.2). `board-sweep.py` checks the storyboard's own data, not the
  scene, and STORYBOARD's row still lands the question on "feel?": neither is edited here (the brief), so the board
  and the scene differ by this one landing, by the lead's call. **One change the call did
  not name:** with only the hill and the question changed, clearance read 2 failures at 415.331 (`lab/final-run/
  checks-187/s11-your-turn-first/`): the tag ("ng" -31.7 px, and its sample's line -4.2 px), which is world type and
  rides the pull across the question's place, was still at a fifth of its ink as the question started (it left from
  "How" - 0.34 over 0.3 s, to 415.395). It now leaves from the same time over 0.2 s (`tagA`), gone by 415.295, before
  the question's first frame; its board time (the start of its exit) is kept. My 185 note ("the hill alone ... and
  clearance passes") was wrong about this. Then: check 0 errors (25 standing warnings), clock-lint silent, the probe 0
  new errors (the one 404 is 185's too), clearance 0 failures (`lab/final-run/checks-187/s11-your-turn/`). The question is
  HUD type (`L.feelBlock(hud)`), so it stands in the same place on every frame of the pull: it does not ride the camera
  and does not smear. **Two more changes the call did not name**, from the 60 fps clip (`lab/final-run/checks-187/
  s11-your-turn-second/`, `clips-187/s11-your-turn-60-second.mp4`): (1) frame by frame, brightened three times
  (`pull-frames-sheet.png` there), the hill's last trace at a linear fade (19 to 6 % of its ink) ran through the
  bottom of "feel?" for frames 3877 to 3881 (415.312 to 415.378) while the question came in; clearance counts
  neither at those inks, but the eye would. `goneH` now eases `power2.out` over the same 0.6 s (from 414.815, gone by
  415.415): it is under 4 % by the question's first frame, and no trace of it reaches the question (the crops again,
  `lab/final-run/checks-187/s11-your-turn/pull-frames-sheet.png`, frames 3874 to 3885). (2) The masked holds rose 0.3
  s (20.1 against draft-02's 19.9; `dbg187/holddiff.py`, samples 416.19 to 416.39): with the question landing 0.3 s
  earlier, "Your siren" (YOUT, "that", 406.01) had finished its 0.3 s fade and the frame stood still inside "feel?".
  Its fade is now 0.6 s from the same time (to 406.61, under the question), so the frame keeps moving through
  "feel?". Third run (`run-187.sh pre` then `clip`, 02:07 to 02:28): check 0 errors (25 standing warnings),
  clock-lint silent, the probe exit 0 (the one 404 as before), clearance 0 failures over 6,692 frames (least pair
  12 to 13 px: 1, as 185), the clip exit 0 with no extract-cache entry added; stills at 415.30 (the fade's first
  frames, the question faint, the care card leaving), 415.45, 415.60 and 416.00 (`lab/final-run/checks-187/
  s11-your-turn/stills/`): the question legible from 415.45 and clear of the hill and the tag on every frame;
  measure.py 1.4 s inside the scene, longest 0.3 s (draft-02's clip 1.9 s, longest 0.4 s); masked holds 19.9 s
  (draft-02's 19.9): `holddiff.py` against `clips-185/s11-your-turn-60.mp4` shows one sample added by Fix B (416.39)
  and Fix A's hosts moving the others (+354.39, -404.80, 413.0 and 413.1 swapped, -451.69); contrast 58 of 58 and
  49 of 49, 0 findings.
  The seek rule again at S11's four piece starts (`run-seek-187.sh`, after both edits): 4 of 4 at 0 px.
- **Part C, the pieces (`lab/final-run/render-pieces-187.sh`).** `pieces-stale.py` after the merc queue: pieces 10 to
  18 differ from their records (10 by m-orange-s10; 11 to 15 by S11 and its two chunks; 15 to 18 by the s12 chunks; 18
  also by the s13 and s14 chunks), 0 to 9 match (the WAVs' sha256 as draft-02's, so no audio change). Their 9 MP4s
  removed by literal path, then rendered 02:34 to 03:07: check 0 errors (25 warnings), each piece lint 0 errors,
  157 to 209 s of frames, peak use 6.2 to 8.4 GiB, no extract-cache entry added; after them every record matches.
- **Part C, the final (`lab/final-run/finish-final.sh all`, 03:08 to 03:33; `review/final-film/`,
  `review/final-measure/`).** Joined 33,654 frames; `renders/film-final-60.mp4` and `film-final-60-music-only.mp4`,
  560.900 s each, sound +800 samples against the WAVs at all six times. Joins: `joincheck.py` most changed 17,402 px
  (join 5, as draft-02), joins 1 to 10 the same counts as draft-02's; `joins-motion.py` (run by hand into
  `review/final-film/joins-motion.md`): no repeat or skip; join 16 (480.0) now sits on a near-still stretch (the
  steps either side 0.004 to 0.015, draft-01's 0.008 to 0.037), so its key-frame step (0.228, draft-01's 0.251) is 35.7 times the steps around it;
  by PSNR 48.4 dB across it against 57.1 to 60.2 dB either side (join 5: 42.3 against 43.9 to 44.6, as the lead read
  on draft-02): on the look list. Frame 0 draft-01's to the pixel. Holds 5.5 s, longest 0.4 s (443.60, S11), no
  final hold; 107 single-frame events, the largest 0.59 %. -16.0 LUFS, LRA 4.3, -2.8 dBTP; music-only -30.6. Sync on
  the muxed sound: 53 read, median -0.4 ms, -51.7 to +24.9 ms, 3 over 33 ms, every row draft-02's within 0.5 ms.
  Cuts as draft-02's (the report retitled from "film-draft-01", as 185 did). Sheets copied to `renders/`. sha256 in
  `lab/final-run/logs/187-films-final.sha256`. Fix B's four times pulled from the film into `review/final-film/fixB/`.
- **Part C, the deliverables.** Captions and chapters regenerated 01:15 (`tools/captions.py`, `tools/chapters.py`):
  the same bytes as 11 December's, the clock unchanged; 142 cues, two under the length limit ("MERC: Yes." 0.78 s,
  "MERC: Right." 0.73 s), as before; they are on the WAVs' clock, 16.7 ms ahead of the films' sound, and were not
  shifted. `LEDGER.md` (new: the final run's three rounds, the drafts' sha256) and `DELIVERY.md` (new).
- **Deletions (LEAD-ANSWERS 187.7), 03:34 to 03:35, by literal path, after the final was proved**
  (`lab/final-run/NOTES.md`, `logs/187-deletions.txt`): `renders/pieces/` (the records and PIECES.md copied first to
  `lab/final-run/pieces-final-records/`), `$S/l7film-pieces/`, `lab/final-run/before-185/`, draft-01's two films, the
  PNG frames under `review/film-01-measure/` (its .md, CSVs and JPEG sheets kept), draft-02's two films. 5,149 MB
  free before, 6,671 after. Critic F-01's and F-02's folders kept.

## 2026-12-11 (Lesson 7, the final run, LEAD-ANSWERS 185: critic F-01's calls, film-draft-02; brief `briefs/l7-final-run.md`)

Copies first of every file the round touches: `lab/final-run/before-185/` (`before-185.sha256`). Every edit carries a
comment naming LEAD-ANSWERS 185 and its item. No kit file, `script.json`, FACTS, STORYBOARD or HANDOFFS was changed: each
fix is made in its scene (or in `merc-shots.py` and `mix.py`).

- **Item 1, `tools/merc-shots.py`: no listening wink on the care lines.** `NO_WINK` (Tavi on Merc's lines from b30
  to b42a and on b41; Merc on o10 and o11) keeps `listen` off those lines in `score()`, so the listener holds both eyes
  open; `NO_WINK_TURNS` turns Tavi to Merc for b30 to b32 (TOWARD, the guide's GUIDE_T from b30 + 3 s), and in S11 she
  already faces Merc from `turn`'s end. New `plan_final` step 2b and `Track.one_blink`: where a NO_WINK line's window
  (its start to the earlier of start + 3 s and its end + 0.12 s, `listen`'s own reach) held more than one idle blink,
  the track's cue is moved back (0.02 s steps) to a place with at most one, adding no move at a cut and no cut-short
  blink; three were moved (o10 at 197.865, b34 at 350.695, b39 at 415.415). Every blink is 0.22 s (BLINK_LEN), under the
  call's 0.25. Checks: `lab/final-run/nowink-blinks.py merc/shots` (each line: one blink or none, no `listen`) and the
  eye measure `lab/final-run/eyes.py` (a held one-eyed run is a ONE class of 0.3 s or more; on the old chunks it finds
  the critic's 3 runs in S10, 9 in S11 and 2 for Merc in S8: `eyes-185/old-*.txt`). The 12 chunks the shots change
  rendered again by `run-passes-185.sh` (16 marked current: `logs/185-merc-inputs.md`). Results: the eye measure
  finds no held one-eyed run on the new chunks (m-blue-s08 over o10 and o11; m-orange-s10, was 3; m-orange-s11, was
  9: `eyes-185/new-*.txt`); `nowink-blinks.py` 0 lines bad, and each line's speaker is in `sing` through it; merc-tags
  56 tags, 0 stale, 0 problems. Verify, extents, PASSES.md and the sheet met the 3 December dumps again in the project
  (11 false problems; feet()'s IndexError), so they were run on Part A's view root (`lab/final-run/run-view-185.sh`)
  and installed as in Part A: verify 1 problem, m-blue-s09's frame 12686 as in Part A (coding noise at the test's
  floor); extents' limits unchanged, with 1,991 fewer of Tavi's and 360 fewer of Merc's frames in `listen`.
  Interpretation for the lead: "at most one blink" is held inside `listen`'s own window on each line (its start to
  the earlier of start + 3 s and end + 0.12 s); the idle blinks after that go on as everywhere (o10, 5.8 s long, has a
  second blink at 201.12, after its window).
- **Item 2, `s06-sounds.html`: the siren strokes in lanes.** The kit lays the trill's dashes on the oo line and the
  ng's two lines astride it; S6 draws both again after the kit's draw (`ch.el.trill`, `ch.el.ng`), on lanes offset
  from the path (`LANE`, `laneOf`: points moved along each segment's normal, mitred at the corners, cut to the path's
  own x): the dashes centred 14 px below the oo line (edge 7 px clear), the ng's pair 10.25 and 17.75 px above it
  (the nearer 7 px clear). The path, the oo line and its head stay the kit's, so the head's turns are where they were.
  The light along the strokes covers the lanes (2 x 19 px).
- **Item 3, `s09-types.html` and `s10-sing.html`: the shaded overlaps.** Each neighbouring pair's shared stretch (the
  kit's `overlaps(k)`) gets the kit's tint and a fine hatch (`OVERHATCH`: 45 degrees, 8 px apart, chrome 30 %, 1 px,
  feathered as the tint), its lines on one grid for the whole frame, so where two stretches meet in a band their lines
  fall on each other. In from "spans" (310.25) to "overlap." (310.83), standing to the cut; S10's frame 0 draws the same
  and dims them with the fills (Tenor's and Alto's parts with their bands).
- **Item 4, landings on their words.** `s03-promise.html`: the three labels on "warm", "start" and "know", lit as
  they land; the kicker now leaves from "know" - 0.25 (KOUT; it left after "know"), so with the three labels up no more
  than 20 words stand (STORYBOARD § Type). `s01-cold-open.html`: the "comfortable middle" chip on "comfortable"
  (43.37). `s11-your-turn.html`: the care card's lines leave from "How" - 0.44 (CCOUT), gone by 415.395. **Not made:
  the question on "How" (415.435).** "How" falls inside the 1.2 s pull out of F-sing (414.815 to 416.015), and the board
  lands no label inside a camera move of 2.2 s or less (`board-sweep.py` check 4; LEAD-ANSWERS 63 (8): "the title's
  switch lands after the pull, on 'feel?'"). Landed there in the first check run, it also stood on the leaving guide's
  hill (clearance: 1 failure, -1.3 px at 415.48: `checks-185/s11-your-turn-first/`). So it stays on "feel?" (415.985),
  as the coordinator's rule has it (a fix that would break a board time: stop on it and report). If the lead wants
  it on "How", the hill alone can leave over the pull's first 0.6 s (the guide still hidden from the pull's end) and
  clearance passes; the landing inside the pull is then the board's to waive.
- **Item 5, `s09-types.html`:** the six band beads land one by one, each on its note's onset (`ON[i]`, over 0.08 s),
  lit as it lands (they landed together). With the beads on their onsets the silence before the first note
  (277.685 to 278.005) held nothing (mholds: a new 0.4 s hold at 277.57), so a light runs over the band fills there
  (`NOTEX`, "band-notes" - 0.305: Soprano's fill at 277.70, then down 0.05 s apart to Baritone's at 277.90). Bass's own
  fill is left out of it: lit, it sat in the sync check's window before the first note (onset - 0.25 to - 0.03), so the
  bead's light was not read against a steady fill and note 1 went unread (first try, crossing all six from Bass at
  277.675: `checks-185/s09-types-second/`).
- **Item 6, `s01-cold-open.html`:** the hatch and the words "middle" and "the ends" fade in from 1.6 to 2.0 s (`ZW`,
  keyed to "more" - 0.07, so clock-lint reads no typed time) and stay while the column is lit and dimmed (the hatch
  as two paths of its own over the end boxes, faded with the look; the words not); they no longer land again at about
  14 and 16 s. Frame 0 is unchanged.
- **Item 7.** (a) `s09-types.html`: Tenor's and Alto's bands, names and beads leave from `band-notes`' end over 0.25 s
  (TAOUT), gone before Singer A's bar draws up on its word. (b) `s12-recap.html`: the practise card's items show as its
  panel's foot passes each (PFOOT, `rv`), so the outline never stands empty. Each item is revealed from its foot
  (its baseline + 0.3 of its size), not its top: revealed from the top, eight showed while still below the panel's
  foot (clearance, first run: 8 outside their own outline, to -37.5 px; `checks-185/s12-recap-first/`). (c) `s11-your-turn.html`: the soft light
  that passed over the four capsules in turn in the `feel` pause is gone; the four pulse once together (the pill's
  long pulse, 0.1 s into `feel`) and share one light (`L.envA`, no fill). The light rises from the line's end (FEELL,
  420.725: up 0.4 s, held 0.6 s, down 1.1 s to the pause's end), because the silence before `feel` (420.725 to 421.025)
  had only the passing light over it ("the holds rule still applies"; with the light from FEELP mholds found 0.7 s
  still at 420.39 to 421.10, and a 0.5 s run at 422.50 inside the pause). The together pulse is about
  the row's centre (x 960), set after the block's draw: about each capsule's own centre two neighbours growing at once
  closed the 24 px gap ("Effortful" touched "Uncomfortable" in the first probe). (d) The end card's clap grid: Lesson
  6's end card does not label its carried column, so nothing changed; it goes on the owner's look list.
- **Item 8, `tools/mix.py`: the whooshes' high shelf** is -9 dB from 1.5 kHz (it was -6 dB from 2 kHz); FX_DB is
  unchanged. `lab/final-run/whoosh-shelf.py` tried shelves on the stems first: measure.py's 2-8 kHz lift sits against its
  -50 dBFS floor there (the music under a whoosh is quieter), and reads about 2.9 dB higher on a stereo file than on one
  channel, so -9 dB at 1.5 kHz was chosen for the critic's worst (act2, 6.6 dB) to come under 4 with a margin.
- **Item 9: the sound one frame later.** `lab/final-run/finish-film-02.sh` muxes both films with
  `adelay=delays=800S:all=1,atrim=end_sample=<the WAV's samples>`; `lab/final-run/mux-lag.py` reads where a film's sound
  sits against its WAV by cross-correlation (draft-01: 0 samples at all six times; a 10 s test: +800, the length kept).
- **New in `lab/final-run/`:** `run-185.sh` (the changed scenes' checks, as `run-183.sh`), `run-seek-185.sh` (the seek
  rule at the piece starts in the changed scenes), `pieces-stale.py` (which piece records no longer match),
  `finish-film-02.sh` (Part B's `finish-film.sh` for draft-02, with item 9), `quick-probe-185.sh`, `sheet185.py`.
  Also `run-view-185.sh` (the merc checks on Part A's view root), `mux-lag.py`, `eyes.py`, `nowink-blinks.py`,
  `whoosh-shelf.py`, `fx-files.py`.
- **The checks of the changed scenes** (`run-185.sh`; `checks-185/<scene>/`, the first runs kept beside them as
  `-first` and `-second`): every scene's probe 0 FAIL, clearance 0 failures, contrast all pass, mholds as Part A's
  but where named here; S1's masked holds (mask `right`, as Part A) 21.8 s, with 14.60 to 16.60 now one 2.0 s hold
  (the second landings gone, as called) and 41.70 to 43.30 (the chip on "comfortable"); S9 and S11 as above. S6's
  siren rows in the scene clip move by -2.0 to +3.5 ms but the ng set-off, -17.5 ms (1.05 frames): the head's bright
  core sits where it did frame by frame (`checks-185/s06-sounds/head-core.txt`), so the tracker reads the new lanes'
  light, not a moved head; its turns move 0 and +2.5 ms. The root check: 0 errors, 25 warnings (two new, file size:
  S1 at 325 lines and S3 at 315 cross 300). The seek rule at every changed piece start: 0 px.
- **Draft-02** (`render-pieces-185.sh`, `finish-film-02.sh`): all 19 pieces rendered again (each holds a changed scene
  or pass), lint 0 errors each, the extract cache unchanged; joined 33,654 frames; the joins as draft-01's but join 5
  (150.0 s, S6), 17,402 changed px above y 520 against 13,194, on the siren's three lanes of thin strokes (encoder
  noise along them; `joins/`). Both films 560.900 s; their sound +800 samples (+16.667 ms) against the WAVs at all six
  times, the sample count as draft-01's (`review/film-02/mux-lag.txt`); -16.0 LUFS, true peak -2.8 dBTP; the
  music-only -30.6 LUFS. Frames 0 to 2 against the root as draft-01's, frame 0 the same as draft-01's to the pixel.
  measure.py: 5.5 s inside (0.3 s per 30 s), longest 0.4 s (draft-01: 6.0 s, 0.5 s). Cuts as draft-01's (the S9 to
  S10 matched cut 0.35 mean, 2 new cells). Sync on the muxed sound: 53 read, 0 not found, 3 over 33 ms (twinkle notes
  2, 3 and 5: -36.5, -43.6, -51.7 ms; call 184 had four, with the ng set-off); every row moved by -8.1 to -36.1 ms,
  median -17.2 (the 16.7 ms delay); the ng set-off +17.8 ms (184's +37.2 less S6's lane reading), the trill set-off
  +24.9 (184: +28.1), Tavi's turn +15.5 (184: +17.3), twinkle note 5 -51.7 (184: -51.2). `film-cuts.py` titles its
  report "film-draft-01"; draft-02's (`review/film-02/cuts/cuts.md`) was retitled. Nothing was deleted for room: from
  21:26 the disk held 6.7 GB or more free, so draft-01's films and its measure frames are kept.

## 2026-12-11 (Lesson 7, the final run, Part B: the 60 fps film in pieces, film-draft-01; brief `briefs/l7-final-run.md`)

- **The six scripts, copied from Lesson 6's `lab/final-run/` into `lab/final-run/`** (each read before it runs):
  `render-pieces.sh`, `piece-root.py`, `piece.mjs`, `finish-film.sh`, `joincheck.py`, `straddle.sh`. Changed: the
  paths (`l7film`, `$S/l7film-pieces`, `/dev/shm/l7-plan`, `/dev/shm/l7-cache`, `review/film-01/`,
  `review/film-01-measure/`, `renders/film-draft-01.mp4` and `-music-only.mp4`, the sheets in `review/film-01/`, logs
  `B1-` and `B2-`), the film's length (560.895 s: 33,654 frames, 19 pieces of 1,800, the last 1,254), the meta id
  `lesson-07-piece-NNN`, and these, each for this brief's rules:
  - the disk floor before a piece: 1,100 MB (the brief's 1 GB and a piece; Lesson 6's was 350 MB), and in
    finish-film.sh before the join (1,100 + 250 MB) and the two muxes (1,100 + 500 MB);
  - no `rm -rf` by a variable: the plan and cache folders by their literal paths; the extract cache's new entries
    (none expected: the cache is relocated to `/dev/shm/l7-cache`) listed in `lab/final-run/cache-new-*.txt` to remove
    by hand; finish-film's snapshot stops if its folder is already there instead of removing it;
  - a lock in finish-film.sh (Lesson 6's had none);
  - each piece's record, `renders/pieces/piece-NNN.json` (its frame span, the sha256 of every scene file it shows, of
    the hosts' passes those scenes play, of `index.html` and of the kit) and `renders/pieces/PIECES.md`;
  - Lesson 6's cuts came from its draft-03 copy (`film-cuts-l6.py`); this film's are `tools/film-cuts.py --fps 60`,
    and `film-events.py` gets `--fps 60` too (Lesson 6 ran it at its default 30 on a 60 fps film).
- **`film-cuts.py`: `HOSTS` and `MATCHED` are this film's** (they were Lesson 5's scene ids, so the tool stopped on
  `s05-siren`; this table's row below names the first film draft as its step). HOSTS from HANDOFFS § Shared formulas
  (the places at each cut: none into S2, Corners into S3 to S6, S11 and S12, Small into S7 to S10, Right into S13 and
  S14); MATCHED from HANDOFFS § The cuts: S1 to S2's hook (box 567, 75 to 1353, 220), S7 to S8's column at P3 (515, 115
  to 940, 732), and the matched cut S11 to S12's 25 guide lines (835, 110 to 1805, 645) and the noticing line with its
  answer (170, 325 to 760, 470). The engine is unchanged. The copy before: `lab/final-run/before-B/film-cuts.py`.
- **Seek residuals on the final clock** (`lab/final-run/run-seek-B.sh`, `seek-B/`, 15:34 to 15:41 UTC; each case a
  frame reached directly against the same frame after t - 0.1 and t - 1/60, or after a longer history):
  - S7, the range beads' rims (x 954 to 968, y 113 to 733): 0 px from S7 0.25 to 7.75; differing from 8.0 to 11.0
    (8 to 30 px, by at most 23 to 49 levels) and 12.25 to 14.25 (8 to 18 px, at most 23); 0 px at 11.25 to 12.0 and
    14.5 to 15.75; 14 px at 16.0 (at most 27) and 6 px at 16.5 (at most 12); 0 px at 16.25, 16.75 and 17.0. So the
    residual is no longer only 12.5 to 13.3: it covers most of S7 8.0 to 16.5 on this clock.
  - **Piece 6's first frame, film 180.0 (frame 10800, S7 8.875), is inside it**: 22 px differ (at most 31) after
    8.775 and 8.858; 0 px after 0, 5 and 8.858. **So that boundary moves** (the brief: "move that piece boundary and
    say so"): to film 175.0 (frame 10500, S7 3.875), 0 px reached directly against each of four histories (t - 0.1
    and t - 1/60; 0 and t - 1/60; 1, 2, 3 and t - 1/60; 3.5 to 3.8 and t - 1/60). The plan's chunks are a uniform grid,
    so piece 5 is chunk 6 of a 1,500-frame grid (frames 9000 to 10499) and piece 6 chunk 5 of a 2,100-frame grid
    (frames 10500 to 12599); every other piece is the 1,800-frame grid's (`render-pieces.sh`, `span`). The whole S7
    residual is then inside piece 6, rendered continuously from S7 3.875. The other grid choices were film 200.0
    (S8 3.985, also 0 px, but pieces of 3,000 and 600 frames) and keeping 180.0 with a straddle proof, which the
    seek result above says would show the rims. joincheck.py and finish-film.sh take the joins from the pieces'
    records.
  - S8, the climb's zoom landing (scene 33.30, film 229.315): the type's edges differ (7,218 px, at most 110, x 175 to
    1468, y 40 to 513) at 33.30, 33.3167, 33.32, 33.3333 and 33.34, and 0 px from 33.35 to 38.0 (13 times, through
    the pull at 34.715): on this clock it lasts about 0.05 s, three 60 fps frames (film 229.317 to 229.350), and
    ends as the type is laid out after the landing, before the camera next moves. No piece starts near it (S8's
    are at 13.985 and 43.985, both 0 px, 43.985 also after a history through the landing and the pull).
  - Every other piece start (film 30 k, at its scene time) is 0 px after t - 0.1 and t - 1/60.
- **The pieces** (`render-pieces.sh`, 15:42 to 17:11 UTC): `check` 0 errors (23 warnings), then 19 pieces, each lint 0
  errors, plan 16 to 46 s (1.1 to 3.8 GB in `/dev/shm`), frames 195 to 344 s, peak use 6.7 to 10.5 GiB; 165 MB in all
  (5.3 to 21.2 MB a piece; `renders/pieces/PIECES.md`, `piece-NNN.json`). No extract-cache entry added.
- **The film** (`finish-film.sh all`, 17:11 to 17:50 UTC): joined 33,654 frames (all wanted), key frames only at the 18
  joins; `renders/film-draft-01.mp4` and `renders/film-draft-01-music-only.mp4`, 560.900 s, 1920x1080 60 fps H.264
  High, AAC 48 kHz, 178 MB each; full mix -16.0 LUFS, LRA 4.3, true peak -2.7 dBTP (measure.py); music-only -30.6 LUFS.
- **The joins:** `joincheck.py` against root snapshots (`review/film-01/joins.md`): above y 520, 18 to 13,194 changed
  px a frame, the largest at join 5 (film 150.0, both sides alike: the lip trill's fine dotted stroke in S6, where a
  snapshot and the H.264 picture part); Lesson 6's draft read up to 6,695. So three joins were proved again against a
  continuous render (`straddle.sh`, `review/film-01/joins-straddle.md`, frames s - 2 to s + 1 from a 1,300-frame range
  that crosses the join): join 5, 0 to 75 px over 24 (at most 48 levels, mean 0.58: two encodes of the same fine
  stroke); join 6 (the moved boundary, film 175.0), 0 or 1 px; join 12 (film 360.0), 0 to 6 px. In motion
  (`lab/final-run/joins-motion.py`, `review/film-01/joins-motion.md`): no join repeats or skips a frame; each carries
  the key frame's small step (mean 0.10 to 0.38, 1.8 to 11.5 times the steps around it), as Lesson 6's did (0.21 to
  0.83).
- **Frames 0 and 1** are the finished first picture (the kicker, the column, the bracket and "2 octaves", both hosts):
  against root snapshots mean |dluma| 1.38, 0.018 % and 0.014 % of pixels over 24. A frame from each scene's middle
  (`review/film-01/scene-*.png`, looked at in `lab/final-run/look183/frames-0-1-and-scenes.jpg`): each is its scene;
  S12's (film 502.10) falls in the `break` pause (501.25 to 502.25), the room and the hosts only, the quick check gone
  and the rest card not yet in (`look183/s12-around-502.jpg`).
- **Measure** (`review/film-01-measure/`): holds 6.0 s inside the film, 0.3 s per 30 s, longest 0.5 s at 443.30 (S11,
  92.60 s in, the viewer's turn); no final hold; most in a 30 s window 1.2 s (390 to 420 s, S11). 104 single-frame
  events (`events.md`): 34 in S8, most the climb's 24 steps; the strongest pop, 196.450 (0.52 %), is chapter card 04's
  type rising.
- **The cuts** (`tools/film-cuts.py --fps 60`, `review/film-01/cuts/cuts.md`): the 13 hold what their HANDOFFS rows
  say. Carried objects on the same pixels: the hook (S1 to S2) shift (0, 0), luma 0.01; the column at P3 (S7 to S8)
  (0, 0); the matched cut S11 to S12, the guide's 25 lines (0, 0), the noticing line and its answer (0, 0), each 0.00 %
  of pixels over 24. The cuts that change at once change as their rows say: S8 to S9, S7 to S8, S9 to S10 and S6 to S7
  begin their linear hides from the cut (1.56 %, 0.05 %, 0.04 %, 0.08 % of pixels outside the hosts).
- **Sync** (`tools/sync-check.py --film`, `review/film-01/sync/film-draft-01.md`; against the sound step's stills,
  `lab/final-run/tools-B/sync-lag.py`, `review/film-01/sync/LAG.md`): 53 events read, 0 not found; 4 over 33 ms:
  `twinkle-col` note 5 light -34.5 ms (-24.1 on stills), `siren-trill` set-off +44.8 (+22.0), `siren-ng` set-off +53.9
  (+30.6), `model-tavi` first turn +34.0 (+13.0). **The draft shows the picture one 60 fps frame late:** draft less
  stills, the climb's 24 moves +9.2 to +23.6 ms (median +16.7; on the draft every move reads +15.9 to +17.1), S9's six
  lights +23.0 to +23.9, the turns +10.0 to +21.0 (median +18.2), all 53 median +18.5 ms. The audio is not shifted:
  muxing it one frame (16.7 ms) later is the director's call (the brief). With that frame taken off, the trill's
  set-off (+28.1) and Tavi's turn (+17.3) would be under 33 ms, the ng set-off would still read +37.2, and S1's note 5,
  which reads early (the bead's ramp fit, SYNC.md: nothing of it lights before its onset), would read -51.2.
- **Sheets:** `review/film-01/film-draft-01-contact-2s.jpg` (every 2 s, 1920 x 4896) and
  `review/film-01/film-draft-01-contact-6s-small.jpg` (every 6 s, 1920 x 1080).

## 2026-12-11 (Lesson 7, the final run, Part A: the hosts' final passes at 60 fps; brief `briefs/l7-final-run.md`)

The run's notes and state: `lab/final-run/NOTES.md`. Copies of everything it rewrites, as they stood:
`lab/final-run/before/` (`before.sha256`).

- **The clock:** the import (part 3) reported no clock-lint coincidence, so nothing was marked; `clock-lint.py` is
  silent (`lab/final-run/logs/01-clock-lint.txt`, empty). `check`: 0 errors, 23 warnings, among them the runtime
  warning `L.mercGate s12-recap` of the passes on the old clock (`logs/01-check.txt`).
- **`merc-shots.py --final`, adapted to this film.** It stopped with Lesson 6's profile; now it runs. What the tool
  already did under `--final` and keeps: Lesson 5's DECISIONS 245 profile (the talk cycle, the breath in before a
  phrase, the blinks in the pauses, no eye move within 0.2 s of a cut, S13's chunks at S14's size, 60 fps). What
  the scratch path already did and the final path now shares: the 0.3 s sung breath before every sound a host
  makes (the brief's item 8; Lesson 6's 0.15 s `BREATH_IN` before sung cues is not this film's), the turns and
  Tavi's looks as the pose bias (`facing`, which the final path left out), the rides and their mouths, S6's
  three parts, S12's light, the rise of `breathe`, and the chunks' `floorOff` (item 1, LEAD-ANSWERS 141).
  Dropped as Lesson 6's only: `MERC_IN` (its Merc entrance; this film has none) and the docstring's "twenty-one
  sung cues". Kept: `CHUNK_SIZE_FINAL` (S13 at 400), since this film's S13 shows the hosts at 300 and S14 at 300
  growing to 400, as Lesson 6's did.
  Added, under `--final` only:
  - item 2: `FINAL_NO_LISTEN`: Merc `idle`, turned to Tavi, through o1 and o2 (the eyes held on her);
  - item 3: `LAND_CUT` (0.588 s): each S2 leap's `celebrate` ends at touchdown plus two renderer steps, so the
    landing face turns to the next state's (Merc's talk for b5, Tavi's `idle`) at 52.038, 0.27 s before the cut
    (52.31). The landing's squash and splash are the cycle's, fired on touchdown, so they stay;
  - item 4: Tavi's blink on S4's first frame was the profile's own case; on the final clock nothing moves an eye at
    S3 to S4 (62.545). Four eye moves were left on cuts by the profile itself (Tavi's blinks at 76.04 and 350.58,
    her glance at 314.50, her `listen` to `idle` at 461.36); they are cleared by two additions to `plan_final`:
    `Track.shift_entry` moves a `listen` to `idle` change (the `listen` kept 2.0 to 3.25 s, `SHIFT_LISTEN`) where no
    cue of `idle`'s own can clear the cut, and a `listen` the short-run rule joins to a leap's end (Tavi, on the
    S2 to S3 cut) starts `CUT_CLEAR` after the cut, `idle` before it. `merc/final-report.md`: no eye move left
    within 0.2 s of any cut;
  - item 5: `TOP_BEAD_T`: Tavi's eyes at frame 0 up and left, on the column's top bead (lookX 0.55, lookY 0.32
    against `COLUMN_T`'s 0.35 and 0.15); her turn to Merc over 0.15 to 0.55 and her turn right as o2 ends are the
    scratch path's (`EXIT_T`), unchanged. Looked at on stills (`lab/final-run/stills/sheet.png`);
  - item 6: `LISTEN_END`: Tavi's `listen` to b31 ends at the board's 320.73 (329.924, keyed to its word), 0.25 s
    before her first look (330.17); `CARD_T_FINAL` (yaw 0.58, lookX 0.62, lookY 0.12, against `CARD_T`'s 0.4, 0.5,
    0.12) turns her head with each of the six looks. Looked at on stills: the head turns, both eyes open;
  - `frozen`: no cue the blink planner adds may fall in the rise of `breathe` (2.25 s before the pause to its end),
    where a cue of `idle` would restart the breath the rise is made of;
  - `SPLIT_QUIET_FINAL` (0.35 s): on the final clock Merc's longest silence between the trill and his next sound is
    0.40 s (134.955 to 135.355, in b13), under `SPLIT_QUIET`'s 0.6, so the final path puts S6's `buzz` to closed
    part boundary there. The non-final path keeps 0.6 and so stops on the final clock, as the old tool does;
  - `check_pauses` now runs on the final shots too. A final pass may hold a silent `sing` a little into a pause
    while the talker's planned blink ends (the state after it waits); allowed only where none of his voice
    sounds, the arcs 0 as before. One place: Merc into `card` (540.36 to 540.40);
  - `final_report`'s count of sung sounds is the sounds a host makes (6), not every sound.
  Proof without `--final` (`lab/final-run/nonfinal-check/result.txt`): on the scratch inputs the old and the new tool
  write the four shots byte for byte the same, and the same as `merc/shots/` before the run; on the final clock both
  stop on the same `buzz_parts` assertion.
- **The shots, written:** `merc/shots/` (four), `merc/talk/` (79 talk envelopes), `merc/final-report.md`. 66,994
  frames in 28 jobs at 60 fps (`lab/final-run/plan-A.md`, about 4.1 h by the queue's estimate).
- **The tags:** `merc-tags.py` on every scene: 56 tags rewritten (only the `<video>` lines changed:
  `logs/02-scene-diff.txt`); `--check` 56 tags, 0 stale, 0 problems; `--margins` 66,918 film frames over 28 tags,
  the nearest pass-frame boundary 7.50 ms away, none on another pass frame.
- **The jobs:** `lab/final-run/run-passes-A.sh` (lock and state of its own), started 09:27:05 UTC detached under
  `timeout 10h`: `merc-queue.py --order=final` (each job through `bin/heavy`), then roots, joins, verify, extents,
  the tags check and margins, PASSES.md and the sheet, each logged in `lab/final-run/logs/03-*.txt`.
- **S8's probe re-keyed** (`lab/s08-middle/checks.js`; the old one in `lab/final-run/before/lab-files/s08-middle/`):
  the "not least" window held film times of the scratch clock (192.025 as the scene's start, 220.105 to 220.855);
  it is now scene time from the climb's own start, `p.climb[0] + 2.02` to `+ 2.75` (n 8's arrival to n 9's leaving,
  LEAD-ANSWERS 179), so it follows the scene wherever the clock puts it. The F-climb row's trigger was the scratch
  clock's 33.5 (the landing at 33.08 + 0.42); it is now `p.climb[0] + p.climb[1] + 0.42` (33.72 on the final clock,
  the climb from 26.30 scene, 222.315 film). No typed film time is left in the file.
- **The checks:** `lab/final-run/run-checks-A.sh` (lock, state, resumable; waits on the passes' lock and runs only
  if they finished): the root's `check`; the kit's gauge probe (`lab/kit-src/probe.mjs gauge`, the probe step of
  `prove.sh gauge probe` without its last line, which removes `lab/kit-gauge/proj`, not this run's); seek order with
  `--dom` on the moves the scenes draw from the new roots (S2's leap and its floor light, S12's hops); for each scene
  the probe, clearance (its reports kept in `lab/final-run/checks-A/<id>/`, the scene's own put back), a 60 fps
  draft clip of the whole scene, `measure.py`, masked holds (`lab/final-run/mholds.py`: the critic B-02 method at
  any frame rate, the hosts' places masked: corners, right of the column in S1, S13 and S14, both in S12) and
  contrast at ten even times. The lab projects it builds are put back as they were at the end.
- **The jobs, done:** 28 of 28 at 60 fps, 09:27:05 to 13:40:42 UTC (4 h 14 min; `merc/render.log`). Roots 28
  chunks (`assets/merc/roots.js`); joins 24 of 24 boundaries rendered identical (S12 to S13 at 300 to 400 px: sizes
  differ by design), and inside m-blue-s06's parts 1 of 2 byte for byte: the `buzz` to `closed` boundary in the
  0.40 s silence (frames 5032 to 5034, film 135.32 to 135.35; `SPLIT_QUIET_FINAL`) differs on 111 to 221 scattered
  edge pixels, up to 115 levels as seen over obsidian, nothing a viewer can tell (`lab/final-run/look/s06-part-5033.png`).
  Tags check 56 tags, 0 stale, 0 problems; margins as written.
- **Verify, extents, PASSES.md and the sheet on a view root:** `merc/lab/dump/` also holds 210 files from the
  3 December passes (30 fps frame numbers), not this run's and not removed by it. verify compared them with this
  run's frames (11 false problems, "9 dumped frames, the queue dumps 6") and merc-passes' feet() read a root index
  outside the new chunks, which stopped extents, PASSES.md and the sheet. As Lesson 6's final run did, they were run
  on `lab/final-run/view-root/` (`run-view-A.sh`: the project linked, `merc/` real with only this run's 336 dump
  files linked), and their outputs installed in `merc/review/` (verify.md, extents.md and .json, contact-sheet.png)
  and `merc/PASSES.md`. verify: 28 files, 66,994 frames, 1 problem: m-blue-s09 "decoded frame 12686 looks like
  rendered frame 12685" on the 140 pixels that tell the two apart (5.59 levels to its own dump, 4.98 to 12685's; the
  frames change by 0.07 levels on average); decoded 12686 is nearer its own against 12687 (3.64 to 8.89) and decoded
  12687 is its own (5.39 to 8.09), so no frame was doubled or dropped: coding noise at the test's floor.
- **Item 6, read on the shots:** in S10 the bias rows add a glance compensation (lookX +0.70 at 332.13 and 340.13
  with the yaw unchanged) before the second and fourth looks: that is `glance_bias` cancelling the renderer's own
  listening-idle away glance, so the eyes stay on the guide; on the frames the eyes do not move until the head turns.
- **The checks, done** (`lab/final-run/run-checks-A.sh`, 13:43 to 15:12 UTC; `run-checks-A.state`, outputs in
  `lab/final-run/checks-A/`, clips in `lab/final-run/clips/`): the root's `check` 0 errors, lint's 23 warnings as
  before, runtime 0 warnings (the old-clock `L.mercGate s12-recap` warning is gone); the kit's gauge page 191 of 191
  rows (8.70: "the fill least while the note is on n 8", 84.00 px, want 84), its rows in `lab/kit-probe/RESULTS.md`
  and `results.json` and its stills in `lab/kit-gauge/` now this run's (the old ones in
  `lab/final-run/before/lab-files/`); seek order 0 px in all 8 cases (S2's leap 4, S12's hops 4; S12's `--dom`
  lists elements built on first reach, the singers' bars and the range chart's gradient, with no pixel apart);
  probes 0 FAIL rows on every scene (S8: climb 420 frames, 25 notes, 0 frames not least from 28.320 to 29.050, every
  F-climb row ok, every "top dot (24)" row ok), each page's one console line the 404 every scene had in the kit pass;
  contrast every label at ten times on every scene passes, 0 findings; no extract-cache entry added.
- **Clearance: S8 fails twice (a finding for the director, the scene not changed):** at scene 54.95 (film 250.97,
  b22 after "Right.") the mix-up card's panel fades in while "middle" and "the ends" still stand at full ink across
  its left outline (`lab/final-run/checks-A/s08-middle/shots/montage.png`, 54.85 to 55.10); they fade from about
  55.0. On the scratch clock (3 December) S8 had 0 failures: the voice re-time brought the card's arrival forward of
  the labels' leaving. Every other scene: 0 failures.
- **Holds** (`lab/final-run/holds-table.py`): measure.py on the 60 fps clips (hosts in) is under 1 s per 30 s on every
  scene (most 0.7, S4 and S13; S11 0.5 s per 30 s with its longest 0.5 s at scene 92.6, the viewer's turn). With the
  hosts masked (the critic's method) every scene but S2 is over 1 s per 30 s, as the scene drafts' masked numbers
  were. S4's still run inside "note, what are your": 0.6 s with the hosts masked (scene 4.90 to 5.50, film 67.45 to
  68.05, on "note, what"), so 0.4 s or more: the director keys a motion to "what" (LEAD-ANSWERS 177).
- **Erratum (LEAD-ANSWERS 183.4), no re-run:** `merc/review/contact-sheet.png`'s footer says "60 fps passes on the
  scratch clock": they are the final clock's; and `merc/PASSES.md` says the leaps "open a little after the board's
  time" where they open 0.005 s before it (51.450 against the board's 51.455).
- **LEAD-ANSWERS 183, two scene fixes** (the scenes as they were: `lab/final-run/before-183/`):
  - S8 (183.1): the column's two words (`words`, the chart's draw) leave over 0.3 s, linear, from
    `Math.min(OUT2, SHRINK - 0.3)`, OUT1 on this clock (scene 54.55, the end of "Right."), so they are gone when the
    mix-up card's panel starts at SHRINK (54.85, "good"); the faint lines (`field`) stay on OUT2.
  - S4 (183.2): the note's bead gives one counted pulse more, `WHAT - 0.15` added to its pulse times (`[SWELL,
    WHAT - 0.15, PULSE]`, `L.PULSE.bead`), its peak on "what" with the question's lit "what". Nothing else.
  - Each edit carries a comment naming LEAD-ANSWERS 183. Their checks: `lab/final-run/run-183.sh`
    (`checks-183/`, `clips-183/`), 15:19 to 15:34 UTC: `check` 0 errors (23 warnings), clock-lint silent; S8
    clearance **0 failures** (was 2; the same 2 pairs at 12 to 13 px and 6 inside their own outline as before), the
    words half gone at 54.70 and gone when the panel is up at 54.95 (`lab/final-run/look183/s08-exit.png`); S4
    clearance 0 failures; probes 0 FAIL (S8's rows as Part A's, the climb's start and landing + 0.42 included);
    contrast 0 findings on both (S4 31 and 33 labels, S8 43 and 55); measure.py with the hosts in S4 0.7 and S8 0.3 s
    per 30 s (as before); masked holds S4 3.31 s per 30 s (was 4.19), S8 3.77 (as before). S4's run in "note, what
    are your" is now 0.3 s (scene 4.90 to 5.20, "note,") and 0.1 s (5.40 to 5.50, "what"): under 0.4 s. The one run
    of 0.4 s left inside a line in S4 is "Lesson 3:" (2.20 to 2.60), as in Part A. Lab projects put back; no
    extract-cache entry added.
- **Item 3, the landing's drops (a finding, not changed):** the leap is the board's (title + 2.745, 51.45 film, in
  sync with the bead's lift), so Merc lands at 52.03 and his landing splash runs about 0.27 to 0.29 s, to about
  52.32: some 0.01 s past the S2 to S3 cut at 52.31 (strip of the S2 chunk, `lab/final-run/look/s02-blue-drops.png`).
  Ending them before the cut needs the leap about 0.25 s earlier, which moves a board time: the director's call.
  The talk after the landing is off the cut (`LAND_CUT`, eyes open by about 52.10 to 52.12).

## 2026-12-11 (Lesson 7, the final voices, part 3: b54 "Next time." retaken once; LEAD-ANSWERS 181)

Working notes and logs: `$S/l7-voices/NOTES.md` and `$S/l7-voices/part3/`. No tool changed.

- **One generation call, the only one this step made** (the director's leave for this line alone): Merc
  `Ivp5Jej5rXt8Jl5NLW1B`, `eleven_v3`, flow `YmvpZYopfZwUxvEpeF4Q`, one take, prompt "Next time.", 5 credits
  (`voice-takes/ledger.jsonl` row 80, `report.md` § Retake; 2,811 credits in all). The first take is kept as
  `voice-takes/takes/b54.take1.mp3`, the retake also as `b54.take2.mp3`.
- **The retake kept** (`voice-takes/DECISIONS.md` item 6; measured as `import.py` measures a take, `$S/l7-voices/b54-edges.json`):
  the first take starts inside "Next" (1.5 dB under its loudest at the cut, its first 10 ms at -10 dBFS) and ends
  15 dB under (-22 dBFS); the retake starts after 35 ms of silence (-82 dBFS) and ends 17 dB under (-27 dBFS). Both
  files are 0.640 s; the service's own word times put the end of "time." at 0.80 s, so the end stays cut in both. The
  words check hears the retake as "NEXT GOT" (the first: "NEXT DOT").
- **Re-imported** (`import.py b54`, then `--report`): b54 0.65 s (was 0.68 s); 23 edges cut in 22 takes.
- **The clock again, as part 2**: `cues.py --no-tts` 560.895 s (part 2: 560.930); only b54's end and the three events
  after it move, by -0.035 s. `MIX=full gen-root.py` in place: only s13-next's `data-duration`, 12.520 to 12.485 (the
  pre-voices backup's 12.690); the diff against the backup still passes, only `data-duration`. `mix.py` without
  `--let` (0 let through, -16.0 LUFS, -2.8 dBTP), `sound-measure.py` (same summary as part 2), `captions.py` (the same
  two short-caption warnings), `chapters.py` (unchanged), the audio cache removed, `script-md.py`. Checks as part 2:
  0 errors (runtime warning now at film 501.903), clock-lint silent, merc-tags 52 problems, the board tools 0 failures.
- **Listening copies** rebuilt: full -16.0 LUFS, 4.3 LU, -2.8 dBTP; voice -15.9 LUFS, 4.9 LU, -2.8 dBTP; 560.928 s.

## 2026-12-11 (Lesson 7, the final voices, part 2: all 79 imported, the film re-timed, the listening copies; LEAD-ANSWERS 176 to 180)

Working notes, logs and every command: `$S/l7-voices/` (`NOTES.md`). Backups of everything this step rewrites:
`backup-pre-voices/` (46 MB, `before.sha256` per file; not the mixes and stems, which `mix.py` rebuilds). No tool
changed: each ran as the sound step and Lesson 6 left it.

- **`tools/import.py`, all 79 takes** (`W2V_MODEL=$S/l5film/models/w2v`, through the heavy helper): every line in
  `assets/voice/_elevenlabs.json`, no stand-ins. Speech 433.8 s against the scratch takes' 422.3 s (1.03). The words
  check (`voice-takes/ASR.md`): 20 lines with a word to hear first, 26 spelling only, 33 as written. 24 edges in 22
  takes cut by the service in the sound (`voice-takes/IMPORT.md`). `voice-takes/DECISIONS.md` written for this import
  (the director's leave, LEAD-ANSWERS 180), carried into IMPORT.md by `import.py --report`.
- **`tools/cues.py --no-tts`**: 560.930 s (9:20.9) against the scratch clock's 549.435 s, +11.495 s. `PACING.md` is
  "the voiced clock": 143 words a minute while speaking (Merc 139, Tavi 163), 20 lines faster and 30 slower than 140
  to 165. No scratch take copied in (`assets/voice/` sha256 equal before and after).
- **`MIX=full tools/gen-root.py`, in place**: `assets/scenes.js`, `index.html` (now on `assets/audio/full.wav`; it
  played `voice.wav`) and twelve scenes' root `data-duration`, nothing else in a scene (`$S/l7-voices/scene-diff.txt`,
  `scene-lengths.md`): s01 46.505 to 48.710, s03 9.635 to 10.235, s04 13.430 to 13.695, s05 32.695 to 33.860, s06
  61.330 to 61.025, s07 24.830 to 24.890, s08 66.245 to 66.855, s09 49.760 to 52.045, s10 32.860 to 35.780, s11
  110.470 to 111.290, s12 79.185 to 80.225, s13 12.690 to 12.520; s02 3.600 and s14 6.200 unchanged.
- **The sound step's rebuild, without `--let`**: `mix.py` (sound-kit 8 sound cues from 6 scenes, 0 let through, no
  stop; 18 pad windows; gain -0.90 dB to -16.0 LUFS, 4.3 LU, -2.8 dBTP), `sound-measure.py --out $S/l7-voices/sound-measure`
  (19 voices and notes, max 0.93 cents; pad missing none; 0 lines over a sound; `review/sound-01/` as it was),
  `captions.py` (142 captions, 20 sound; two warnings, new: "MERC: Yes." at 151.15 s for 0.78 s and "MERC: Right."
  at 250.06 s for 0.73 s, under the 5/6 s floor), `chapters.py` (12); `assets/audio/cache` removed. Then `script-md.py`
  ("Script (voiced)", 9:20).
- **Checks.** `hyperframes@0.8.97 check`: 0 errors (lint 23 warnings, runtime 1: `L.mercGate s12-recap` at film
  501.934, a pass on the old clock; contrast 68 of 68; layout 0). `clock-lint.py` silent. `merc-tags.py --check`:
  56 tags, 0 stale, 52 problems (s02 to s13: no chunk holds the pass frames; s14: the passes miss the scene), the
  hosts' passes being on the old clock. `board-clock.py` read-only: +11.50 s (+2.1 %); the hook (o2) ends at 0:47.4
  against BRIEF § Hook's 0:42.5 to 0:45.2. `board-geom.py` and `board-sweep.py` 0 failures on the frozen board clock
  (`board-cues.json` unchanged). The check left 28 media files (20.6 MB) in `.transcode-cache/`.
- **Listening copies**: `renders/voices-final-listen.mp3` (the full mix) and `renders/voices-final-voice-only.mp3`
  (the voice stem), libmp3lame 192 kbps, each raised 0.26 dB, the level the encoder takes off (measured on a test
  encode: RMS -19.73 to -19.99 dB). Full: -16.0 LUFS, 4.3 LU, -2.8 dBTP, against the sound step's mix's -16.0, 4.5,
  -1.8. Voice: -15.9 LUFS, 4.9 LU, -2.8 dBTP.
- Regenerate, the next step: the hosts' passes on this clock (`merc-tags.py`'s 52 problems), then every render; the
  storyboard's typed times map through `board-clock.py`.

## 2026-12-11 (Lesson 7, the sound step: brief `briefs/l7-sound.md`)

Working notes: `review/sound-01/NOTES.md`; Lesson 6's versions of the six tools, as copied, and scratch work in
`$S/sound-work-l7/`. Every tool below was Lesson 6's; each now reads this film's numbers, none typed.

- `tools/sound-kit.mjs`, rewritten: the picture's numbers for every sound, read in node from the scenes and the kit
  (each scene's own statements, resolved and run; never edited): the tune's cells (slice), the sirens' charts
  (chart.js's own `pathOf`), the models' hills (guide), the climb (`L.GAUGE.climb`, by bisection) and the six beads
  (bands), each with the file and line it came from, plus the trill's rate and the title chime's offsets. Writes
  `assets/audio/kit-sound.json` with the sha256 of every file it read. Its resolver no longer takes an arrow
  function's own parameter for a scene name (S6's `off`).
- `tools/mix.py`, rewritten for FACTS 101 to 103: each note its own voice, each path one voice, in the page's timbres
  (`ooh`, `ng`, `trill` with its breath from the page's own seed, `soft`), from `facts-check.py`'s `SOUNDS`; a
  sound's length must equal its cue's, and its notes and paths must equal `kit-sound.json`'s or the run stops naming
  the file and line (`--let <cue>` lets a named difference through and records it; the sound still follows
  `SOUNDS`). The bed is the open fifth on E in the 8 act transitions and under 11 pauses only, room tone alone in
  the five quiet pauses; one whoosh per act mark; Lesson 1's chimes as they were (A major). Lesson 6's duet trim
  and its pad lists are gone. Levels, limiters and the master target are Lesson 6's (the series' level).
- `tools/sound-measure.py`, rewritten: each voice's pitch tracked at a 10 ms hop along its own drawn path (cents
  error per note, max and RMS; each onset against `SOUNDS`; the path's lag; the climb's moves where the pitch
  crosses half-way), the vibrato's rate, depth and growth, the pad's windows against FACTS 103, the five silences,
  lines against sounds and the viewer's turn, stem levels, the full mix's loudness, and `measure.py audio`. Section 9
  says whether any sound was mixed with `--let`.
- `tools/captions.py`, `tools/chapters.py`: this film's words, kept quotes, sound captions (STORYBOARD's, word for
  word), quiet pauses and sung colours; 12 chapters as STORYBOARD gives them.
- `tools/sync-check.py`, rewritten: lights (the hosts masked: they react to the sound they sing; read within 10 px
  of the rise's peak, on the pixels that were still dark at the onset, the ramp fitted from 25 %), a moving path's
  set-off (its head found where the last two frames differ, followed back, and the start of its motion fitted by a
  hinge), its turns by a hinge against the pitch's own, and the climb's moves (the k-th jump of the picture against
  the k-th move of the sound). `--times` prints the scene times its stills need, and it reads a lab still at the
  frame it shows: hyperframes 0.8.97's snapshot floors every time to its canonical 30 fps (`renderSeek`), so a
  still asked for at t shows floor(30 t) / 30. `--from` places a cut lab clip's frames on the render's own grid.
  Found with it, for the director (`review/sound-01/sync/SYNC.md`): a render shows in its frame k what a still shows
  at frame k - 1, so every clip reads about 33 ms later than its stills.
- `tools/sync-stills.py`, new (read-only): renders the stills `--times` asks for through an unchanged copy of
  `tools/lab.mjs` run from a mirror root outside the project (compositions/ and assets/ linked to the live ones), so
  it never writes in `lab/`; a scene's stills are all made again when its file or the kit is newer than them.
- `tools/listen.py`, new (read-only): the listening copies, each on the newest 30 fps lab clip that covers its whole
  scene (video copied), for every scene that plays a sound or a sting in `mix-report.json`.
- Outputs (regenerate after the re-time): `assets/audio/` full.wav, music-only.wav, stems/*.flac,
  kit-sound.json, mix-report.json; `captions/lesson-07.en.srt`, `.vtt`, `chapters.json`; `review/sound-01/`;
  `renders/listen/`; and mix.py's ffmpeg cache, `assets/audio/cache/` (about 39 MB, safe to delete after a run).

## 2026-12-11 (Lesson 7, the climb's picture onto its sound: LEAD-ANSWERS 178; brief `briefs/l7-fix-gauge.md`)

Working files, proofs and crops: `$S/l7-fix-gauge/` (the kit file as it was: `gauge.pre.js`).

- `assets/lib/gauge.js:47`, `L.GAUGE.climb`'s `at(k)` for k over 8: `G.STEP * 8 + G.HOLD + G.STEP * (k - 9)` (was
  `(k - 8)`, which held n 8 for 1.0 s and made every move from n 9 on 0.25 s late). n 9 now leaves at 2.75 s and n 24
  at 6.5 s, as FACTS 102 and `facts-check.py`'s `climb_path` give them: the climb as `sound-kit.mjs` reads it equals
  SOUNDS' `climb` at all 50 points, 0.000 ms apart. The header already said so; unchanged.
- Only S8 calls `L.GAUGE.climb` (the kit lab page `lab/kit-src/gauge.html` and `tools/sound-kit.mjs` call it too;
  S9 draws the whole trace, k 24, with no climb). In S8 the newest dot, the climbing note and the gauge's fill move
  from 2.75 s into the climb (220.855) to its top; the stills before and at its end are unchanged to the pixel.
- `lab/s08-middle/checks.js`: the "top dot" row (and the hairline's) asked only while the fill follows the climb,
  from the trace's fade-in to "least" in b21; its five failures (LEAD-ANSWERS 177) were the probe's, not the
  picture's (`lab/s08-middle/BUILD-NOTES.md`, the gauge fix).
- Regenerate: `assets/audio/kit-sound.json` (its gauge.js sha256 is the old file's) and every S8 render, clip or
  still made before this entry that shows the climb past 220.855. `mix.py` should now pass its kit check without
  `--let climb`.

## 2026-12-11 (Lesson 7, the final voices, part 1: the aligner's calibration checked; brief `briefs/l7-voices-import.md`)

Working notes and logs: `$S/l7-voices/` (`NOTES.md`). Nothing in the film was written but this entry.

- **The scratch takes.** `assets/voice/` (what the film plays today) and `assets/voice-kokoro/` (tts.py's output,
  which `import.py` reads as the scratch take and `ctc_align.py --calibrate` as the reference) each hold the 79 lines'
  Kokoro takes, `<id>.wav`, `.env.json` and `.words.json`: 237 files each, byte for byte equal. `voice-kokoro/` also
  holds `_lines.json`, tts.py's record of each line's text, voice and speed. Every word file's words equal
  `script.json`'s line (1,032 words), and `voice-takes/batch.json`'s 79 texts equal `script.json`'s.
- **`tools/ctc-calibration.json`: unchanged.** Its constants, +35.0 ms (starts) and +5.0 ms (ends), are Lesson 5's
  measurement (71 takes, 1,034 words), which Lesson 6 re-measured on its own takes and kept (sha256 cf10003e... in all
  three films; the tool table in the pre-production entry calls them Lesson 6's takes: they are Lesson 5's). Checked on
  this film's 79 Kokoro takes, 1,032 words (`$S/l7-voices/work/calib_l7.py`, adapted from Lesson 6's; result
  `$S/l7-voices/calibration-l7.json`, log `calib.log`): this film's own constants come out at +35.0 ms and +7.0 ms,
  0 and 2 ms from the file's, under the 10 ms that would call for `ctc_align.py --calibrate`. Placed with the file's
  constants: starts median error 0 ms, |error| median 10 ms, 90th percentile 47 ms (worst 210 ms, b6 "folds"); ends
  median 0 ms, |error| median 17 ms, 90th percentile 67 ms (worst 535 ms). With this film's own, the same to the ms
  (ends 90th percentile 66.9 against 66.8). A silence places 297 starts and 278 ends; as aligned, before placing, starts
  are 40 ms late at the median (90th percentile 100 ms). Lesson 6 met 10 and 45 ms (starts), 15 and 70 ms (ends).
- Regenerate: nothing.

## 2026-12-11 (Lesson 7, the kit pass: LEAD-ANSWERS 143 to 175's kit items; `KIT-PASS.md`)

- `assets/lib/marks.js`: `floatStage.place` composites the layer only while it moves, with a 0.01 degree turn
  added (a pure translate baked its fraction into the raster when first drawn mid-move), and lays its type out
  again whenever the scale changes (a `dx` naming the scale); `L.chapterCard` is uncomposited, lays its title out
  each frame, and takes the knockout as an option (`knock`, `knockEl`, `cutSide`, `inkBoxes`, `alpha`; a 6 px soft
  edge; only what crosses the title's ink goes to 0, moving with the card); `L.label`'s plate draws its up-and-down
  feather as crisp rows of the fill at the ramp's alpha instead of a mask (a mask kept raster from earlier frames).
- `assets/lib/frames.js`: `L.typeLayer` sets `text-rendering: geometricPrecision`, offsets fractional while the
  camera moves and whole at rest, and lays its type out every frame; after each bokeh opacity it calls
  `room.holdBokeh()`.
- `assets/lib/lesson.js`: `L.room(root, { floor, bokehHold })` and `room.holdBokeh()`: a held disc keeps its rest
  level while the room's layer fades (S11's disc 19 behind the hill's apex).
- `assets/lib/chart.js`: `MARKS.turn` at 1200/292, its pulse about 1120/252 (S5's place).
- `assets/lib/grid.js` (the lockup Lesson 7 draws) and `assets/lib/tease.js` (Lesson 6's copy, not loaded here, kept
  the same): the lockup's gradient tspan carries `color` and `data-contrast-as="#58a6ff"` for the contrast check
  (S14 20/20; no pixel change).
- Scenes: `s04-recall` "A higher note:" lights on "higher" (64.02); `s05-siren` the hill lights an 8 px core over a
  20 px halo at 0.32; `s06-sounds` the card's knockout from the kit, and the nose arrow at full and 2.2 times as
  wide while each light runs (its trace's halo 0.9); `s07-range` the card's knockout from the kit; `s11-your-turn`
  `bokehHold: [19]`.
- `lab/kit-src/chart.html` (the turn's place) and `lab/kit-probe/board.json` regenerated (kit probe 75/75).
- `BUILD-GUIDE.md` (the type layer, the float layer and the card, the card's API, `L.room`), `HANDOFFS.md` (the
  card's knockout, "A higher note:", S11's held disc, the plates), `STORYBOARD.md` rows 4b, 5f and 6g. The board
  tools unchanged: `board-geom.py` and `board-sweep.py` already had the turn at 1200/292; 0 failures.
- Regenerate: every scene's renders and lab stills or clips made before this entry (the kit draws all fourteen);
  the stills that differ and why are in `KIT-PASS.md` § Log.

## 2026-12-04 (Lesson 7, group E's fix pass 02 after critic E-02: LEAD-ANSWERS 173 and 174)

- `board-sweep.py`: the noticing lines (11n) stand to 451.97 (were 451.85: S12 takes them out 451.67 to
  451.97); 12a's glide 451.50 to 452.70 and its light 452.70 to 453.10 (were 451.40 to 452.60 and 452.60 to
  453.00); QUICK CHECK lands on "Quick" at 451.83 (was 451.90: LEAD-ANSWERS 174, item 4); 12k's drift is gone
  (174, item 5: inside `card`, so no silence outside a pause changes) and the grid's lines come in 530.15 to
  530.27 (were 529.95 to 530.25: 174, item 3). 0 failures; 137 silences outside the pauses, as before.
- `board-geom.py`, S12: 12a's label (the noticing lines leave 451.67 to 451.97, the kicker lands 451.83), and a
  new move, the kicker landing while the noticing lines leave (451.67 to 452.28, 38 frames, least clearance
  19.7 px; the kicker at its place, its slide in being every kicker's entrance). 64 stills, 72 moves and
  pulses, 0 failures.
- `STORYBOARD.md` rows 12a, 12k, 13a and 13b (v2.2, LEAD-ANSWERS 174), and § The world's "Motion with the sound
  off" (`card` holds, the hosts idle: 173). `HANDOFFS.md`: § Moving type (the drift's example gone), the
  noticing line, § The recap and the cards (the kicker; the cards stand still; how a moving card is
  composited), § The tease and the end card (the hook's gap and its ink's end), and E's side of § The cuts
  (S11 to S12: the leave, the glide, the kicker; S12 to S13: the carry's start, the grid's lines, the
  practise card's type).
- Scenes (no kit file changed; `recap.js` as it was): `s12-recap` and `s13-next` composite a float layer only
  while it moves, with a 0.01 degree turn added (seek order: a pure translate baked its fraction into the
  raster when first drawn mid-move, up to 125 levels), and question 2's pulse scales a group inside its
  layer by attribute, never the layer (13,431 px composited, 436 px uncomposited); `s12-recap`: the glide
  0.1 s later, the noticing lines' leave 451.67 to 451.97, the kicker on "Quick" (0.1 s in), no drift, the
  practise card's type and glyph to 20 % by 530.15 and out by 530.35, its rules ahead of them (so clearance never takes a
  rule for the card's outline once the outline's 25 % stroke is under 12 %), the grid's lines from 530.15
  (0.12 s), the carry from the glyph's own dots (14 px down, to 0 as they land; `s13-next` the same);
  `s13-next`: the hook's gap before "1" (dx 8). `s14-end` unchanged.
- Regenerate: nothing outside group E.

## 2026-12-04 (Lesson 7, group E's fix pass 01 after critic E-01: LEAD-ANSWERS 169 and 172)

- `board-sweep.py`, rows 12a to 12k: QUICK CHECK lands at 451.90 (was 452.35); the column's two words
  leave at 473.16 (was 475.28); question 2's answer, "not really" (469.76) and "· only a slice"
  (472.96), with "slice" lit from ink-2 (473.46) and the column's words leaving as it lands whole; the
  six chrome runs boarded (LEAD-ANSWERS 169, question 10): on "exactly" (475.96), "always:" (484.19),
  "voice" (485.80), "how" (487.17, now up both bars, never down the gap: 172, item 8), "count"
  (488.23) and "today?" (494.56); the rest card's move (500.61 to 501.25); the title rule's own light
  (518.05 to 518.80) and the run on "measurement," (519.00 to 519.60) give way to one run along the
  rule (518.05 to 519.45); the underline under each part as said (524.37 to 528.38, was 524.35 to
  528.66); the grid's lines in while the cards leave (529.95 to 530.25; each card's panel fill fades ahead of
  its type, so the lines show through it); the light on the hill to 461.90 and
  along the bar's top edge to 478.85 (were 461.65 and 478.60: each left a 0.4 s hold inside its line, holds.py
  with the hosts masked). 0 failures; at most 20 words outside the cards.
- `board-geom.py`, S12: question 2's answer at 471.0 and 474.5 (the column's words gone at 474.5); the
  rest card at its large place (1.5 times, x 110 to 1094, y 228 to 666) and its move to its place
  (39 frames, least clearance 16.9 px); the kicker's time in 12a's label. 64 stills, 71 moves and
  pulses, 0 failures.
- `STORYBOARD.md` rows 12a, 12b, 12d, 12e, 12f, 12h, 12i, 12j, 12k, 13a and 13b (marked v2.2), and the
  history row for 58 (3): the recap's bar draws from 475.15 (LEAD-ANSWERS 169, question 5).
  `HANDOFFS.md`: § The recap and the cards (S12), § The tease and the end card (the hook's figures),
  and E's side of § The cuts (S11 to S12: the kicker, the lines' 24 %; S12 to S13: the grid's lines).
- Scenes (no kit file changed; `recap.js` as it was): `s12-recap` builds its own `pass`/`passOf` path runs (dash
  gap 1 + len + 0.05, offset +len to -1, fading while moving), the rest card's large place and eased move (a CSS
  matrix inside its layer), the cards uncomposited (2D translate; seek order 0 px), the underline's knots, the 24 %
  field lines to the column, question 2's answer, and each card's panel fill fading ahead of its type; `s13-next`
  the grid's lines on S12's curve and the hook's figures in Outfit 600. `s14-end` unchanged.
- Regenerate: nothing outside group E.

## 2026-12-04 (Lesson 7, group D's last fix pass after critic D-02: LEAD-ANSWERS 170)

- `tools/board-sweep.py`, S10: 10a's event at the cut names Tenor and Alto leaving whole, strokes included
  (308.03 to 308.13; 170, item 2). S11: 11b's guide light on "have" (354.49 to 355.19) boarded as an event (170,
  item 3: without it the holds method finds 354.19 to 354.89 still inside "Do I have to"). 0 failures.
- `tools/board-geom.py`: no change (no geometry moved). 0 failures.
- No board change for S10's hill light on "Choose" (318.74 to 319.43): it was not on the board, and it is gone
  from the scene with its brighter rest (170, item 1); no cover needed (the holds method finds no run in 318.5 to
  320.0).
- `STORYBOARD.md` rows 10a (Tenor and Alto whole; the other four bands leave with the card) and 11b (the guide
  light on "have"); `HANDOFFS.md` (the S9-to-S10 cut; S11's guide light beside Tavi's questions).

## 2026-12-04 (Lesson 7, group C's last fix pass after critic C-02: LEAD-ANSWERS 166)

- No kit change: S9 orders its own step-out (its `out` function, rank (1, 3, 5, 4, 2, 0): the farthest first),
  so `bands.js` and its lab are as they were; `L.BANDS.stepOut` (low to high) is still the kit's.
- `tools/board-sweep.py`, S9: the bare column at the bands' resting look and the step-out farthest first as one
  event (259.85 to 261.50; 166, items 1 and 3); the overlaps' shading (303.32 to 305.12) out, the D4 line
  (303.92 to 304.51) and the fills it lights (to 305.42) in, the line leaving with "yours." (to 307.45; item 2).
  0 failures.
- `tools/board-geom.py`, S9: `step_out` in the new order, the bare column to 261.22; a still at 305.0 with the D4
  line (x 222 to 1698, y 394, 2 px); the 307.5 still without shading. 0 failures.
- `STORYBOARD.md` rows 9a, 9b and 9j, the S9-to-S10 line of the cuts table and the s09 note on "the spans
  overlap"; `HANDOFFS.md` (the step out, the overlap, the S9-to-S10 cut, the provisional values); `FACTS.md` 41's
  note (the D4 line carries "the spans overlap").

## 2026-12-04 (Lesson 7, group D's fix pass 01 after critic D-01: LEAD-ANSWERS 163, 164 and 166)

- `tools/board-sweep.py`, S10: 10a's card in at 308.18 (was 308.08); what crosses the title's ink, the names and
  the shelf go 308.03 to 308.13; the guide's lines draw in lit under the card, 309.00 to 309.78 (was 309.40 to
  311.20, in 10b); the bands leave with the card, 309.40 to 309.78. 10b's title lands by parts at ink-2 from
  "Next," (309.90; was 310.49), each part lit as said (310.49, 311.59); the lines go to rest 310.49 to 311.09.
- `tools/board-sweep.py`, S11: "easy low note" lands at ink-2 on "on" (345.73; was 346.17) and lights on "easy";
  the head pulses on "speaking" and "volume." and fades 353.55 to 353.75 (was 352.65 to 352.95); "voice flips?"
  lands at ink-2 on "my" (361.09; was 361.87), its dashes 361.39 to 361.87, ink on "flips"; the two models' labels
  leave by 391.30 (was 391.65); the tag moves with the push; the turn's head shrinks as it fades; the `feel` light
  fills each capsule; 11n's lines come back lit 444.30 to 444.60, the hill 444.60 to 445.00 (was the guide 444.40
  to 444.80). The masked holds (critic B-02's `holds.py`) found still runs inside lines, covered and re-timed here:
  the three hill labels leave in turn (352.65, 353.30, 353.92; were all 353.92) and "easy low note" lights word by
  word; Tavi's head comes up on "up?" (384.26; was 383.90); "Your siren" lights to ink with "And" (395.95); the
  `feel` light 410.10 to 412.47 (was 410.35 to 412.35, four envelopes in turn): a 640 px light at 800 px/s along the row; the question at ink-2, to ink as "feel?" ends (406.73); "enough singing for today" lands at ink-2 on "That's" (413.71; was
  413.92); the outlines of "Easy" and "Workable" from 439.45 (was 439.65). Run: 0 failures.
- `tools/board-geom.py`: the "ng" tag's name on a plate, moving down 70 with the push to F-sing (`ng_at`,
  `ng_low`) and standing low at F-sing and in the pull; "copy the slide, not the notes" at baseline 352, under its
  question (was 240); the feel capsules at 56 px type, 96 high, the row centred on x 960 (was 48, 80 high, from x
  365.2); the line slot 48 px at baseline 504 (was 40 at 498); the care card in the pull's sample to 406.04 (was
  405.64), "Your siren" to 406.31; the turn's head shrinking to r 4 on screen as it fades. Run: 0 failures.
- `STORYBOARD.md` rows 10a to 11n and the frame-fill rows 11j to 11m and 11k (69 %, 29 %; 69 %, 60 %);
  `HANDOFFS.md` § The guide and the turn (the lines, the head table, the tag, the world labels, the feel block, the
  title, the guide's return), § The cuts S9 to S10 (S10's side), the feel capsules' rule and the F-sing row of
  § The frames: the same. Regenerate: nothing outside group D.

## 2026-12-04 (Lesson 7, group E's build: LEAD-ANSWERS 162)

- `tools/board-sweep.py`: 12e re-timed to the lead's call (162): the field's strokes inside the bar's box go
  474.98 to 475.13, the rest of the chart fades 474.98 to 475.73, the bar draws up 475.15 to 475.75 (was the
  chart 474.98 to 475.38, then the bar 475.40 to 476.00); the column's two words ("PR words") gone by 475.28
  (was 475.38). `board-geom.py` holds no 12e timing and is unchanged. Regenerate: nothing outside group E.
- `STORYBOARD.md` row 12e and `HANDOFFS.md` § The recap and the cards (card 3): the same times.
- 12a, nothing runs through text: the noticing line and its answer leave 451.55 to 451.85 (was 452.00 to 452.30),
  gone before the gliding lines' left ends come within 12 px of their ink (`L.RECAP.glide`'s x0 = 840 - 260 v
  passes x 767 at 451.87). `board-sweep.py`: the two lines' L rows (listed under 11n) end at 451.85.
  `board-geom.py`: the 12a still of the carried lines at 451.6 (was 451.9). `STORYBOARD.md` row 12a and
  `HANDOFFS.md` (§ The recap and the cards, § The cuts S11 to S12): the same.
- 12k, the cards' leave (LEAD-ANSWERS 164, item 3): each card's lines fade ahead of its outline (the panel's stroke
  stands at 25 %), so the outline goes with the last line; the address lights part by part without a scale (at 1.08
  its right end came within 2 px of the card's edge). `STORYBOARD.md` row 12k.
- 12b to 12j, holds inside speech (holds.py, hosts masked, on the first draft: 12 runs of 0.4 to 1.0 s): "steps" lights
  from ink-2 on its own word; the gold frame's light, the bar's edges, outline and brackets are runs along their paths (chrome:
  LEAD-ANSWERS 164) on their words; "9 of 24"'s rule draws linearly; on "voice." a light runs up the slice; the
  practise card has runs round it on "it.", "middle" and "It" (was "shows") and along its rule from "Range" (to
  "glide"), on "range." and on "measurement,"; two keys corrected to the words the board names ("today.#2", 496.63; "range.#2", 514.68: they
  matched the line's first "today" and "range"); the rule under the practise card's title draws on "Practise" (504.32,
  was 504.60), and "Practise it." is no longer scaled (the lab check's overlap with the title, 504.37 to 504.90).
  `STORYBOARD.md` rows 12b, 12d, 12e, 12f, 12i, 12j; `board-sweep.py`.
- 13a and 13b, holds inside speech (holds.py, hosts masked, on the first draft: 0.6 s in "time.", 0.5 s in "does the
  same", 0.4 s before "instead"): the numbers land in turn, 0.08 s apart (531.35 to 532.11), and the hook's words land
  at ink-2 and each lights to ink as Tavi says it (0.15 s). `STORYBOARD.md` rows 13a and 13b, `HANDOFFS.md` § The
  tease and the end card, `board-sweep.py` (two events).
- 13b to 14, no dip (157, item 1): the end card's lockup wipes in from 542.935 to 543.435, across the cut (was
  543.385 to 543.885), and the grid's numbers fade with its shrink, 542.925 to 543.535 (was to 543.325), gone before the
  shrink brings them within 12 px of its lines. `board-sweep.py`: the numbers to 543.535, the lockup's wipe as an event. `board-geom.py`:
  the shrink's move holds the lockup from its start (543.235). `STORYBOARD.md` rows 13b and 14 and
  `HANDOFFS.md` § The cuts (S13 to S14): the same.

## 2026-12-04 (Lesson 7, group B's fix pass 02 after critic B-02: LEAD-ANSWERS 158)

- `assets/lib/marks.js` (kit): `L.PLATE` to `{ pad: 4, a: 0.80, feather: 12 }` (was 0.92 and 7): a plate's ground
  at 80 % and its edge feathered to nothing over 12 px past its 4 px pad (158, item 4). Every `L.plate` label
  changes: "never the whole range" in S5 and S6, the chart lab's plates, and group C's next. Regenerate: the chart
  lab (`lab/kit-src/prove.sh chart`), S5's and S6's stills with the plate.
- `tools/board-sweep.py`: card 02 from 106.015 and card 03 from 167.345 (the cut + 0.15), S5's labels and S6's
  gone by the cut + 0.1 (105.965, 167.295); 6g's inner lines to 128.90; 6k's drawings leave 158.74 to 158.94; the
  fix pass's lights as events (5b, 5f, 6b, 6g, 6i, 6j, 6k, 7b, 7c, 7d). 0 failures.
- `tools/board-geom.py`: 6g's inner lines 127.50 to 128.90. 0 failures, and 0 with `--tight`.
- `STORYBOARD.md` rows 5b, 5f, 6a, 6b, 6g, 6i, 6j, 6k, 7a to 7d and `HANDOFFS.md` (the grown workbench's table and
  dim, the S5-to-S6 and S6-to-S7 cuts): the same times, the strokes at 0 under the grown workbench (158, item 6),
  and the lights.

## 2026-12-04 (Lesson 7, group C's scene fix pass after critic C-01: LEAD-ANSWERS 157)

- `assets/lib/bands.js` (157 items 3 and 6; the one kit file this pass may change):
  - `FILL` 0.08 (was 0.025): the bands' resting fill.
  - `LIT_FILL` 0.2 (new): `bands(i).lit` lights the band's fill from `FILL` to `LIT_FILL`; the sides and caps
    stay chrome (they went to ink before).
  - The overlaps: each neighbouring pair's shared rows (`top(k)` to `foot(k + 1)`) are shaded inside each of
    the two bands' own columns (`x(j)`, `W`), not centre to centre across the gap. Each pair is a group of two
    rects at `OVERLAP` (10 %), feathered `OVER_FEATHER` (12 px, new) at their top and foot by a vertical
    gradient. `el.overlaps[k]` is now that group.
  - `open` by default: `clamp(out / 0.1)` (was `clamp((out - 0.6) / 0.4)`). An outline loses its caps in the
    first 10 % of its way, so no closed box flies through a band that has landed.
  - `stretch`: the names ride the top's stretch (`translate(0, -stretch)`).
  - Pages drawn with it: s09-types, s10-sing (group D: its first frame follows S9's last; not edited here),
    the kit's `bands` lab page. S3 reads `L.BANDS.SOFT` and `SIDE` only, which did not change.
  - Regenerate: `lab/kit-bands/` (done in this pass), S9's proofs, and S10's when group D next proves.
- `lab/kit-src/bands.html`: the overlap check follows the new geometry (x 222 to 690, two rects); the lab's
  stretch is 24 px.
- `tools/board-sweep.py`, S8 and S9: card 04 from 192.175 and card 05 from 258.42 (the cut + 0.15), what stands
  hidden by the cut + 0.12 (192.145, 258.39) (157, item 2); her belief from 196.48 and the study's label from
  199.68, word by word; the pills from 211.40 and 212.96; the kind line in two lines (228.66, 228.99); the
  mix-up card's rows by word (245.48, 247.92), its axis and "push" (246.28); the bare column from 259.85 under
  the leaving card, the bar from 274.45 over the leaving bands, and the 9j cross-fade 300.00 to 300.60 (157,
  item 1); the chip by word from 262.64; the range bracket and "same range" (275.25, 275.63; item 5); the
  stretch and overlaps as drawn; every word light of items 4 and 6 as an event. 0 failures.
- `tools/board-geom.py`, S8 and S9: her belief at x 760, baseline 531, its dashes at y 545 (12 px clear of
  the line n 9) and the study's label at x 740, baseline 534, 48 px, both plated; the kind line in two plated
  lines at x 940, 22 px over and under the first pill's baseline; the mix-up card's panel to x 1420 and its
  axis (x 946 to 1380, y 628) with "push" right-aligned at x 1380, baseline 670; the range bracket (x 686, y 150
  to 636) and "same range" (right-aligned at x 666, baseline 407, 40 px) in 9e, 9f and 9g. 0 failures.
- `STORYBOARD.md` rows 8a to 8c, 8e, 8g to 8j, 9a to 9c, 9e and 9g to 9j, and `HANDOFFS.md` (S8's frame-fixed
  type, the mix-up card, the bands, the singers, the S7-to-S8 and S8-to-S9 cuts): the same times and places,
  the alphas (bands 8 %, lit 20 %) and the new drawings (the bracket, the axis).

## 2026-12-04 (Lesson 7, group A's fix pass 02 after critic A-02: LEAD-ANSWERS 156)

Copies of the files as they stood before this pass: `tmp/l7-fixA01/board-old/*.fix02pre.*` and
`tmp/l7-fixA01/scenes-old/*.fix02pre.html` beside the session's work, not in the project. No kit file changed.

- **STORYBOARD.md rows 1b, 1c and 1g, and HANDOFFS § The column, the bracket (156, 3).** The bracket rests at 60 %:
  as `b1` ends it eases there (7.09 to 7.39, sine.inOut), after the push has landed (5.61), before the light on
  "voice type," (8.105), in no camera move; frame 0 stays Lesson 6's, at full. A stroke that lights goes to full
  ink with a halo under it (a blurred ink copy, about 4 px on screen at F-col): the run on "voice type," (8.105 to
  10.83), the ticks (11.05), the halves (11.62, 12.01) and both halves on "twenty-four." (31.46).
- **STORYBOARD.md rows 3a to 3c and HANDOFFS § The promise (156, 2 and 4).** The first two labels land at ink-2 with
  the kicker (50.22, 50.32) and light as they are said (51.51, 54.03; 0.3 s, linear). The third lands lit on
  "voice" (57.13), as before: with the kicker up, all three would stand 23 words, and the board fails on 21
  (§ Type). The six outlines' fill is 8 %, S3's own (not `L.BANDS.FILL`, which S9 keeps); on "can't" (58.44)
  the stretch they share lights as a feathered wash (chrome, 30 % at the light's peak, smoothstepped over 10 px
  across each edge and softened with each band's ends), with no hard edge.
- **STORYBOARD.md row 4b and HANDOFFS § The recall (156, 2).** The question lands at ink-2 0.15 s after "3:"
  (62.52), and lights word by word from "what" (65.06; "A higher note:" with "what") to "doing?" (66.50).
- **board-sweep.py (rows 1b, 3a to 3c and 4b).** The bracket's rest (7.09 to 7.39); the kicker and the first two
  labels as one landing (group `promise`, 50.12), and their lights as events; the stretch's wash; the question's
  landing at 62.52 and its light (65.06 to 66.80). 0 failures; 136 landings, the closest 0.40 s apart; 20 words
  at most (57.13, as before); the one hold left is group B's.
- **board-geom.py (rows 3a and 4b).** The glide's frames carry both dim labels, and the hop's frames the question.
  61 stills and 70 moves and pulses, 0 failures.

## 2026-12-04 (Lesson 7, group B's scene fix pass after critic B-01: LEAD-ANSWERS 147 and 151)

The pass's brief is `briefs/l7-fix-B-01.md` in the session scratchpad. Copies of every file it changes, as they
stood, are beside the session's work (`tmp/l7-fixB01/`: `kit-old/`, `scenes-old/`, the board files), not in the
project.

- **The kit, `assets/lib/range.js` (151, item 1).** The drift's schedule only: `L.RANGE.TOP` and `FOOT` are new
  (five visits of eight move both ends the same way, two part them, none mirrors), and `L.RANGE.LAG` (new) starts the
  foot's schedule 0.5 s after the top's. The ghost ticks follow each end's own schedule. Home and settle are as they
  were: the foot home by 189.84, the top by 190.54, the ticks at 25 % by 191.90, so S7's last frame (the B-to-C cut)
  is unchanged. S12's drift takes the same schedule from the kit. Regenerate: S7's and S12's renders,
  `lab/kit-range/`.
- **The kit, `assets/lib/marks.js` (151, item 5).** `L.plate`'s edge only: `L.PLATE.feather` (7 px) past the 4 px
  pad, the plate's fill fading to nothing over it (a horizontal gradient and a vertical mask), so the hatch reads as
  passing behind it. A label with no `feather` (Lesson 6's NEQ plate) is drawn as before. Regenerate: S5's render
  ("never the whole range"), `lab/kit-chart/`.
- **The kit, `assets/lib/bench.js` (151, item 11).** The trill's gap and its side ticks at `TRILL_HZ` 7.5 a second
  (was 27; the ticks at that rate too, not twice it). Regenerate: S6's render, `lab/kit-bench/`.
- **`lab/kit-src/range.html`.** Its probe's checks follow the new schedule (the foot home first; the top's visits;
  the ticks building below both ends); the check on the bracket's length during a move is gone, since the ends now
  move apart in time.
- **board-geom.py (rows 5d, 6c to 6j, 7d, call 151).** 5d: "turns round here" inside the band at (1200, 292), no
  plate, the bracket's 10 px end ticks (item 4). The small workbench lowered 18 px (y 542 to 718; item 8), the grows
  starting from there; the side view drawn on with the 6g grow and its inner lines after (item 2); the side view
  centred in the small panel after the ease back and leaving the centre in the 6j grow's first 0.5 s, the lips at its
  right from 149.50 (item 9); the drift on the new schedule (item 1). The 5d pulse scales about the bracket's top on the band's edge (1120, 252),
  not its middle, so the label inside the band scales away from the edge (12.9 px least). 0 failures, `--tight` 0
  failures; least clearance 12.0 px.
- **board-sweep.py (rows 6g, 6j, call 151).** 6g: the side view draws on with the grow (126.70 to 127.50), its inner
  lines after (127.50 to 128.50). 6j: the lips flutter through "trill" (149.53 to 150.52; item 3). 0 failures.
- **STORYBOARD.md and HANDOFFS.md, rows 5a to 7d only (calls 147 and 151).** Rows 5d, 5e ("turns round here" fades in
  place: inside the band a rise would cross its edge), 6c, 6f, 6g, 6j, 6k, 7c and 7d; HANDOFFS § Plates (feathered), chapter 1's marks, the workbench (the small panel, the lips, "brrr", the side
  view's place, the grows), the drift, and the provisional values for the plate and the drift.

## 2026-12-04 (Lesson 7, group A's follow-up: LEAD-ANSWERS 152)

Copies of the files as they stood after the fix pass: `tmp/l7-fixA01/board-old/*.fix01.*` and
`tmp/l7-fixA01/scenes-old/*.fix01.html` beside the session's work, not in the project.

- **STORYBOARD.md row 2 and HANDOFFS § The title (152, 3).** The sting's five chimes sound on the notes' landings
  (46.855 + 0.09 k, 46.855 to 47.215), never at the hops' starts (46.555 + 0.09 k): the sting does not exist yet,
  so it is made to fit the picture. The picture is unchanged (S2's notes already land 0.3 s after their hops
  start); S2's comments say so. For the sound round: make the title's sting to these five times.
- **STORYBOARD.md row 1c and HANDOFFS § The column, the bracket (152, 1).** On "voice type," the whole bracket and
  "2 octaves" light once: a light runs up the bracket from its foot (8.105 to 9.005, "voice" - 0.45 to "type,"),
  "2 octaves" pulses 1.2 on "type," (9.005 to 9.755), and the light runs back down from "tenor" (9.98 to 10.83),
  out before the ticks light (11.05) and before "middle" lands (12.005).
- **board-sweep.py (rows 1c and 2).** The light's three events in 1c; row 2's event says the notes land on their
  chimes. 0 failures; the closest landings 0.40 s; the one hold left is group B's.
- **board-geom.py (row 1c).** The pulse of "2 octaves" on "type," (46 frames, least clearance 16.9 px). 70 moves
  and pulses, 0 failures.

## 2026-12-03 (Lesson 7, group A's scene fix pass after critic A-01: LEAD-ANSWERS 150)

The pass's brief is `briefs/l7-fix-A-01.md` in the session scratchpad. Copies of every file it changes, as they
stood, are beside the session's work (`tmp/l7-fixA01/`), not in the project.

- **The kit, `assets/lib/folds.js` (150, item 2).** `L.FOLDS.SHIMMER` 6 a second, then 9 once stretched and
  "faster." is said (was 18 and 27: 27 a second aliased to about 3 at 30 fps and strobed at 60). The film's rule:
  every drawn flicker samples cleanly at 30 and 60 fps, at most 9 a second. Regenerate: S4's and S5's renders,
  `lab/kit-folds/`.
- **The kit, `assets/lib/slice.js` (150, item 5).** The beads are drawn over the gold frame, each on a 2 px keyline
  in the ground colour (`L.SLICE.KEY`). Regenerate: S1's, S8's and S12's renders, `lab/kit-slice/`.
- **board-sweep.py (rows 1c to 4b, call 150).** "middle" lands on "octaves," (12.01) and the hatch and "the ends"
  on "semitones." (13.71), neither inside "a voice type, such as tenor or alto," (item 11); the count eases back by
  32.16 (item 10); "you choose where" is gone by 37.70 (item 7); the hosts lean from 45.155 (item 12); the slice
  holds and fades 46.10 to 46.40 (item 4); S2's lines come up 48.93 to 49.71 and S4's ring on "3:" 62.37 to 62.62
  (item 4). Still 0 failures; the closest landings 0.40 s; the one hold left is group B's (b11, 0.49 s).
- **board-geom.py (rows 1c, 1i, 3c, call 150).** The 1c still moves from 10.5 to 14.5 (both zone words up, the
  longer label); "you choose where" leaves the pull at 37.70 and the 1i still; S3's six outlines are two sides
  each, with no top or foot edge (item 3). 0 failures (with group B's 5d and 6g changes in the same file).
- **STORYBOARD.md and HANDOFFS.md, rows 1a to 4d only (call 150).** Rows 1c, 1f, 1g, 1i, 1j, 1k, 2, 3a, 3c, 4b and
  4d; HANDOFFS § The column (the close, group A's line levels, the hatch's and the words' times, `plain` from
  48.93), § The slice (the keyline; 1g's count), § The cold open ("you choose where"), § Shared formulas'
  entrances (the lean), § The title (the notes, the column), § The promise (the open outlines, 40 %), § The recall
  (the ring, the shimmer), § The cuts S1 to S2 and S2 to S3.

## 2026-12-03 (Lesson 7, fix round 02 after kit critic 02: LEAD-ANSWERS 120 to 140)

The round's brief is `briefs/l7-kit-fix-02.md` in the session scratchpad. Copies of every tool as it stood before
the round are beside the session's work (`tmp/l7-fix02/tools-old/`), not in the project.

- **merc-pass.mjs.** A chunk's `floorOff` ([[a, b], ...], pass frames; `--floor-off=a-b,...` for a lab): on those
  frames the renderer's floor light is off (`setLook` with the pool, wash, foot streak and ring at 0, only when the
  state changes), and on each range and one frame either side the floor uniforms the renderer sets are recorded
  (`uColor`, `uShape`, `uRing`, through a `uniform4fv` wrapper) with the root. The sidecar gains `floor`: { off,
  light, view, footC, footR, note, frames: [frame, root x y z, emis, glow, sq, cos yaw, sin yaw, ring x 4] }. A lab
  run without video writes `<dumpDir>/<outId>-floor.json`. A chunk with both `parts` and `floorOff` is refused.
  Without `floorOff` nothing changes: frames outside the ranges are byte for byte as before.
- **merc-shots.py.** `floorOff` for the chunks with a leap or a hop (`JUMP_AIR`: celebrate 0.15 s crouch and 0.43 s
  up, hop 0.12 and 0.41; a pass frame is off when any of its 60 fps film samples falls strictly inside the air):
  m-blue-s02 and m-orange-s02 [[5, 17]], m-blue-s12 [[13203, 13215], [13223, 13234]]. The `--final` path has no
  `floorOff` yet: add it there before the final passes. Regenerate: the shots (done), then the three chunks.
- **merc-inputs.py.** `floorOff` is a render input. This round: 3 of 28 chunks change.
- **merc-roots.py.** `assets/merc/roots.js` carries each chunk's `floor` table (chunk-relative `off` and `rows`,
  `light`, `view`, `footC`, `footR`) and checks it against the chunk's `floorOff`; a chunk that asks for `floorOff`
  with no table in its sidecar stops the run.
- **merc-passes.py.** PASSES.md: the floor-off ranges, the floor light under a lifted host, hop 1's carry ending at
  touchdown (LEAD-ANSWERS 129), and § Placing's roots.js line (loaded by `scripts.txt`, LEAD-ANSWERS 107; 134).
- **merc-sheet.py.** The hop's placement at the carry that ends at touchdown (x 405 at the top); the leaps' and
  hops' rows say the floor light in the air is the kit's.
- **board-geom.py.** The workbench's pivot `WB_C` computed from the kit's boxes and asserted (1732, 764); the type
  12 px right of the side view; "partly closed" under the two (1200, 660); the `b13` grow empty and the side view's
  draw-on its own move (127.50 to 128.90); the 5e still without "no steps" and the turn's label (136); the stale
  comment on HANDOFFS' prose gone (134). Regenerate: `board-export.py` (done: 61 stills, 1011 boxes).
- **board-sweep.py.** "no steps" leaves by 95.25 and "turns round here" by 95.42, on "a siren"; the hatched ends
  light on "range." (97.195 to 97.945); the moves are "slow zoom" (133); Merc is carried to (1290, 840) by touchdown,
  490.43, and the hops' motion ends with the state's landing in place, 490.56 (129). Run: 0 failures, one hold left, 0.49 s at 97.94 in the pause after "range.".
- **The lab sources** (`lab/kit-src/`, not tools but logged here): `hops.html` drawn at frame 0
  (`L.afterFonts(() => draw(tl.time()))`) and checking the floor light and the carry; `leaps.html` new (both leaps
  with their s02 roots); `bench.html`, `bands.html` and `chart.html` for 130 to 132 and 136; `summary.py` lists
  `leaps`.

## 2026-12-03 (Lesson 7, fix round 01 after kit critic 01: LEAD-ANSWERS 108 to 119)

The round's brief is `briefs/l7-kit-fix-01.md` in the session scratchpad. Copies of every tool as it stood before
the round are beside the session's work (`tmp/l7-fix01/tools-old/`), not in the project.

- **merc-shots.py.** Merc's frame 0 is Lesson 6's last turn (`L6_LAST`, yaw 0.32, lookX 0.35, lookY 0; `check_l6()`
  reads it from Lesson 6's `m-blue-s13` last frame while that file is there): m01-blue starts turned to Tavi and has
  no turn at `o1`. Tavi turns to her way out (`EXIT_T`) from `o2`'s end over 0.3 s. A talker's arcs are out by the
  first frame of each breath before a sung sound, either host's (`score`), and `check_pauses` checks every breath's
  frames for arcs. S6's chunk of m-blue carries `parts` (closed, `buzz` from pass frame 2083, closed from 2423;
  `BUZZ`, `buzz_parts`, `own_voice`, `longest_quiet`, `SPLIT_QUIET`), S12's carries `light` (`CHUNK_LIGHT`: the
  `dots` slot at 0). Regenerate: the shots (done), then the chunks `tools/merc-inputs.py` lists.
- **merc-pass.mjs.** A chunk's `light` (slots over the shot's) and `parts` ([{ from, glideMouth }]: each part its own
  page and mount, pre-rolled to the frame before its `from`; the three frames about each boundary rendered by both
  parts, compared byte for byte, recorded in the sidecar's `partJoins` and dumped as `<chunk>-p<k>-f<frame>.rgba`;
  one WebM). The sidecar gains `light`, `parts` and `partJoins` where a chunk has them; without them nothing changes.
- **merc-queue.py.** `--jobs=<ids>`: only those jobs, in the order given, each still skipped while done.
- **merc-inputs.py (new).** Compares every chunk's render inputs between an earlier copy of the shot files and
  today's (`merc/review/inputs.md`); `--touch` marks the unchanged chunks current (their WebM and sidecar times), so
  the queue and `merc-verify.py` read them so. This round: 7 of 28 chunks change, the brief's seven.
- **merc-joins.py.** Also proves a chunk's part boundaries (from the part dumps and the sidecar's `partJoins`).
- **merc-passes.py.** PASSES.md: how a pass is scaled (drawn at three quarters of its `size`, shown up to its size),
  frame 0's facing, S6's parts and S12's light, the hops' arc.
- **merc-sheet.py.** The contact sheet follows the round: frame 0's Merc turned to Tavi, Tavi's slide-out to the
  right, each sung sound's breath shown 0.055 s after its first frame (the first critic's 80.20, 135.70, 375.90,
  384.70), the trill's `buzz`, and the hop's placement at the scene's constant-speed carry and arc (`place(lift)`).
- **clearance.mjs.** A plate's type is measured against its own outline (the plate's child marked `data-outline`,
  else its largest stroked child), and a plate whose outline is marked `data-outline` also holds its drawings: type
  or a drawing across its outline or outside it, on any frame, fails. Its report gains a section, "Inside its own
  outline". The kit pages proved before this round were proved without it.
- **board-geom.py.** The workbench's grown drawings at twice the small ones about the panel's corner (LEAD-ANSWERS
  109; the grows carry the drawings) and "turns round here" at baseline 234 (116; HANDOFFS updated).
- **lab/kit-src/** (not tools, logged here): `board-export.py` leaves no `__pycache__` in tools/; `frame0.mjs` and
  `frame0.py` compare frame 0 with the hosts shown; new page `hops.html`; `bench.html`, `folds.html` and
  `guide.html` follow the kit.

## 2026-12-03 (Lesson 7, the hosts' passes on the scratch clock: DECISIONS 106 to 115)

The step's brief is `briefs/l7-film-merc.md` in the session scratchpad. Outputs: `merc/shots/*.json`,
`assets/merc/*-merc.webm` and `.json`, `assets/merc/roots.js`, `merc/PASSES.md`, `merc/render.log`,
`merc/review/` (the join proof, the whole-file check, the extents, the contact sheet). Lesson 6's
copies of the three tools changed most are kept beside the session's work, not in the project.

- **merc-shots.py: this film's performances.** Its docstring is the specification. What changed
  from Lesson 6's:
  - `NOTES`, and now `PATHS` and `SINGER`, read this film's `SOUNDS` (FACTS 102: a voice is a
    host or none, with notes or a path). A tune is sung as before (`sing`, a voice entry a note);
    **a siren is ridden**: state `ride` over the sound, the voice on the siren's own path in
    entries of a sixtieth of a second, each a fractional MIDI number, meeting exactly. A sound
    with no host (`climb`, `band-notes`) leaves both hosts idle with their eyes held on the
    drawing; the tool asserts that those two are the only ones and that no two hosts sing at once.
  - **A breath in before every sound a host makes** in the scratch profile too (`SUNG_BREATH`,
    0.3 s: Lesson 6 had 0.15 s, in its final profile only): the mouth's small o in `sing`, no
    arcs. The sound's arcs fade in from its first frame, not in the breath.
  - **Where a host is turned** is a track of the pose bias (`base`, `turns`, `facing()`):
    `glance_bias()` now writes the facing and the cancelled glances together, a key on every
    frame the bias changes. Lesson 6 had one facing for a whole pass, and its turn to the voice
    (4a, a short `listen`) is gone.
  - `no_listen` (lines a host does not `listen` to), `rise` (a fresh `idle` 2.25 s before
    `breathe`, so the idle's own breath rises through the pause), `watch` kept for `turn`.
  - `QUIET` is every pause of this script; `HOLDS` names the board's. A pause that ends as a
    line starts (`breathe`, `break`) keeps the talker's arcs out to its last frame, as one that
    starts as a line ends did. `check_pauses()` also checks every sound: its singer rides or
    sings it, the other host is idle with no arcs.
  - The leaps (both from `title` + 2.745), the hops (from b49's end + 0.185, before `break`),
    the m01 pair's end (the board's 46.00), `CHUNK_SIZE` and `GLIDE_MOUTH` (below) are this
    film's.
  - **`--final` stops with a message.** The final profile is still Lesson 6's code (the talk
    cycle, the blinks, the cuts): the final passes' step adapts it to the rides, the turns and
    the 0.3 s breath. Regenerate: `python3 -I tools/merc-shots.py`, then the queue.
- **merc-pass.mjs: a chunk's own mouth.** `chunks[i].glideMouth`, when a chunk has one, is the
  mount option for that chunk's render (the renderer's `glideMouth`: one for a render), and the
  sidecar records the mouth used. Nothing else changed; a shot without it renders as before.
  Used once: `m-blue-s05` is `open` (the siren on "oo").
- **merc-passes.py: the guide's text.** The moments, the scene table, "What the hosts do", the
  leaps and the hops are this film's; the clock's length is read from `cues.json`; a line names
  the chunks rendered with a mouth of their own.
- **merc-sheet.py: the sheet's moments.** This film's rows (frame 0 and Tavi's turn, the leaps,
  the tune, the five rides with their breaths, the sounds with no singer and the pauses, Tavi's
  look to the care card, `breathe`, the hops, the end) and placements (S1 right of the column);
  it reads board times through `board-clock.py`. `--hops` starts 0.6 s before hop 1 and carries
  him at a constant speed.
- **merc-extents.py: `ride`.** Lesson 6's tool knew no `ride` state and stopped on it: a frame in
  `ride` is now its own group, "ride a siren, arcs on", counted with the sung frames in the screen
  table; the `sing` frames with no arcs are named for what they are here ("sing, no arcs (a breath
  in, or between sounds)", Lesson 6's "mouth shut between sounds"); the docstring's hop note names
  b53. Regenerate: `merc/review/extents.md` and `.json`, then `merc/PASSES.md` (both done).
- **merc-passes.py: three wording fixes, found on the first run.** The ride's lean is given as a
  lean of 0.076 against the renderer's full ride lean (0.17) and `listen`'s 0.24, with a line that
  `ride` does not raise the body with the pitch; S6 to S10 (not S6 to S9) show 300 renders at 240;
  hop 2 ends 0.11 s before b53, named by its first words (Lesson 6's line said "Practise").
  Regenerate: `merc/PASSES.md` (done).
- **Run unchanged:** `merc-queue.py` (its `END_SCENE` and its default scene hold here),
  `merc-joins.py`, `merc-verify.py`, `merc-roots.py`, `merc-sheet.py` (as adapted above) and
  `merc-pass.mjs --stills` (one lab, `merc/review/ride-vs-reach.png`). Not run: `merc-tags.py`
  (the scene builders'), `merc-whole.py`.
- **`assets/lib/scripts.txt` is not touched** (the kit's): its `assets/merc/roots.js` line is still
  commented out, and the file exists from this step on, so the lead restores the line.

## 2026-12-03 (Lesson 7, the kit step)

The kit itself (`assets/lib/`) is described in `BUILD-GUIDE.md` § The kit and in each file's header;
what the step did, found and left is `lab/KIT-NOTES.md`. The tools:

- **clearance.mjs**: three additions, none of which changes what an earlier scene's run would
  report. (1) A path marked `data-clear-zone` (the column's hatch) is measured as its whole box,
  as the board's `Z`: type may not touch it or stand within the minimum of it unless it is on a
  plate; a hatch's own lines are too many to sample one by one. (2) Type inside an element marked
  `data-plate` (a pill, a chip, a term's chip, the workbench, a card) stands on its own ground, as
  type on a `.label-plate` already did: it is not paired with what passes under that ground.
  (3) A kit lab page may name kit files the film does not load in its root's `data-kit-extra`
  (below).
- **lab.mjs**: a kit lab page's root may carry `data-kit-extra="a.js,b.js"`: kit files in
  `assets/lib` that `scripts.txt` no longer loads (Lesson 6's own modules), loaded after the kit
  for that page only (`lab/kit-src/legacy.html`).
- **seek-order.mjs** (new): seek order for a scene or a kit lab page. Each case is one target time
  rendered on a fresh page directly, and on a fresh page after the earlier times given, and the
  two PNGs are compared pixel by pixel; `--dom` also compares every element's attributes and
  inline style, hidden ones too, and names what differs. `node tools/seek-order.mjs <scene-id |
  kit:name> "<target,earlier,earlier>" ... [--dom]`; 0 px is the pass. Its header lists what the
  kit step found (soft layers that are faded or moved over, masks, things left at alpha 0, world
  type under a push).
- **`lab/kit-src/`** (new, the kit labs' own tools; not used by a scene's build):
  `board-export.py` (every still's boxes from `tools/board-geom.py` to `lab/kit-probe/board.json`),
  `probe.mjs` (a kit lab page against the board: each tagged element's box against the board's box
  of that name, the page's own checks, a JPEG still a checkpoint, the seek cases; writes
  `lab/kit-probe/RESULTS.md` and `results.json`), `seekcmp.py` (`lab/kit-probe/SEEK.md`),
  `seekdom.mjs` (the two pages' DOMs side by side, for a seek difference), `frame0.mjs` and
  `frame0.py` (frame 0 against Lesson 6's last tease frame: `lab/kit-frame0/COMPARE.md`),
  `prove.sh <name> [probe seek clear clip check]` (every proof of one kit page, one heavy job
  after another).

Nothing to regenerate: no scene exists yet. `board-geom.py`, `board-sweep.py`, `board-clock.py`,
`clock-lint.py` and `gen-root.py` are as the storyboard step left them.

## 2026-12-03 (Lesson 7, storyboard v2.1: LEAD-ANSWERS 82 to 96, DECISIONS 99 to 105)

The two tools as critic 02 read them are in `review/storyboard-02/before/`.

- **board-geom.py**: the cold open's pull is checked with the band and the hatch at full (call
  85); the grown panel's ease back is 135.30 to 135.96 with the chart up from 135.50 (84); 6k's
  "?" is r 90 and its question 64 px (92); the six outlines step out from the card's place,
  0.4 s each (88); the singers' bar is 520 px and parts down its middle, in S9 and S12, with the
  pills and labels moved right of it (91); the guide's head is r 5, with a still for its places
  at a hill's start and end (89, 92); the echo rings stop at r 28 (92); "NOTHING LISTENS" is a
  kicker and stands in every still to the turn's end (86); the feel block is 100 px lower (92);
  **a new move, the reading line**, sampled over 416.86 to 433.25 (87); the gauge's bar is noted
  as stroked inside its box (90: the model already had no outside stroke). The fill table no
  longer counts the key or the doctor lines, and gains rows for 9e to 9f, 9g, 11k and 12e (94).
  Last run: 61 stills, 68 moves and pulses, 7,992 frames, 0 failures; least clearance 12.5 px
  still, 12.7 px in motion.
- **board-sweep.py**: the gauge's print lands alone at 201.40 (83); the kicker "NOTHING LISTENS"
  stands 312.80 to 451.20 (86); "QUICK CHECK" lands at 452.35 and the two carried lines leave by
  452.30 (92); the branch lines' times (92); new events for Tavi's turn at 0.15, the head's
  comings and goings, the dim trace's fade, the reading line as one continuous event, and the
  lights of DECISIONS 100; the "Effortful" dashes are gone (93). Last run: 138 landings, the
  closest 0.40 s apart; 93 rows, 239 word keys; at most 20 words; 137 silences, 0 holds; 0
  failures.
- **Run both with the system `python3 -I`** (call 96): PIL is there, and not in the l5film venv.

## 2026-12-03 (Lesson 7, storyboard v2: LEAD-ANSWERS 56 to 76, DECISIONS 88 to 98)

- **board-geom.py: rewritten for Lesson 7** (Lesson 6's copy is in its own film's `tools/`). It
  holds STORYBOARD v2's and HANDOFFS v2's places as data, on `board_lib.py`'s measured type:
  60 stills, and 67 moves and pulses sampled on every 60 fps frame (7,016 frames). It fails on
  type within 12 px of the floor, a host's box, a stroke or other type; on a hatch or a field's
  band edge under type that has no plate; on type outside x 120 to 1800; on anything under
  30 px; on an essential label under 48 px. Lesson 6's interface is kept: `--tight`, `--dump
  <still>`, and `--moves`, `--fill` (the frame-fill table of STORYBOARD § Camera plan). Run with
  the system `python3 -I` (it needs PIL). Last run: 0 failures; least clearance 12.5 px in a
  still, 12.7 px in motion.
- **board-sweep.py: rewritten for Lesson 7.** It holds every label (from landing to gone) and
  every other event of the board, and the camera moves. Six checks: landings 0.4 s apart; each
  landing's time in its row of STORYBOARD.md; each `on "word" (time)` in a row against
  `board-cues.json`, and each cue a row names inside the row's span; no landing inside a camera
  move of 2.2 s or less; at most 20 words outside the cards; every silence of 0.3 s or more
  outside the pauses covered by an event (the hosts' idle is not one). `--md`, `--gaps`,
  `--words`. Last run: 137 landings, 93 rows, 243 word keys, 137 silences, 0 holds, 0 failures.
- **board_lib.py, board-clock.py, board-cues.json: unchanged.** The board clock is as frozen.
- **gen-root.py: not run.** The scene table is unchanged.

## 2026-12-03 (Lesson 7, the storyboard: DECISIONS 70 to 87)

- **board-clock.py**: its header, `ACT_NAMES` (this film's chapters), the note `--freeze` writes
  and the hook's time in the drift report are Lesson 7's; nothing else changed. `--freeze` then
  wrote **`tools/board-cues.json`** (114 events, 549.435 s): the board clock of `STORYBOARD.md`
  and `HANDOFFS.md`. Never regenerate it.
- **board-geom.py, board-sweep.py: still Lesson 6's data.** The storyboard's checks ran inline on
  `board_lib.py` (61 stills, 133 landings, 0 failures: STORYBOARD § Build checks). Both tools
  take this board's stills and landings in the fix round or the kit step (STORYBOARD § Open for
  the director, 6); until then neither is run.
- **gen-root.py: not run.** The scene table is unchanged.

## 2026-12-03 (Lesson 7, the last script pass: LEAD-ANSWERS 26 to 39)

DECISIONS 54 to 69. The script as the second critic read it (9:03.6) is in
`review/draft-2/as-read-by-critic-02/`, with the tools and documents as they stood. The one-off
scripts of this pass are in `review/draft-3/`.

- **script.json is written by `review/draft-3/apply-calls.py`**, from the copy the critic read,
  so the pass can be run again; `PACE=0` leaves out the pace changes. New ids: b13a, o6a, o13d,
  b40b, the sound `band-notes` (3.0 s) and the hold `notice` (1.5 s). 114 events, 79 lines.
  Regenerate: everything below.
- **cues.py, tts.py, gen-root.py, script-md.py: unchanged.** Three runs of `cues.py` through the
  heavy helper spoke 21 lines in all (`review/draft-3/cues-run-1.log` to `-3.log`): 9:25.7,
  9:17.6, 9:09.4. A take of a line that did not stay ("The same type?", o12a) was removed from
  `assets/voice-kokoro/` and `assets/voice/`, with its entry in `_lines.json`.
- **script-draft.py** (by `review/draft-3/pictures.py`): new picture notes for calls 26 to 39,
  each saying what leaves as the next thing lands; the header states the rule for text on
  screen (about 20 words outside the cards); the footer adds Tavi's longest silence, computed
  from `cues.json` (her lines and her sung siren). Regenerate `SCRIPT-DRAFT.md`.
- **facts-check.py: 109 checks (80 before).**
  - `SOUNDS` holds `band-notes`: the six bands' middle notes, low to high, 0.5 s each, in the
    soft tone at 0.65 of the "ooh", no host. `band_middle` and `band_notes` build it from
    `BANDS`.
  - Against the page's code: the soft tone's partials, lowpass and level (`kit/sound.ts`);
    `bandMiddle`, `BAND_SEC` and `playBand`'s soft tone (`lesson-07/range-data.ts`,
    `range-toy.ts`).
  - The last pass's rules: the term first said in b4, with its definition; b1, b2, b3, b11,
    b19, b20, b21, b22, b29, b31 (the page's sentence, word for word), b38, b40a, b40b, b41,
    b44 and o13d as the calls word them; every predict and recap hold at 2.0 s; the chapter
    leads at 2.2 s; the six notes straight after the six names; the feeling branches' order;
    "Yes.", "Then why those two?", then the answer; b22 and b51 with the words the director
    kept.
  - New, `the_pictures`: reads `SCRIPT-DRAFT.md`'s fourteen picture notes for the words the
    calls bar ("bowl", a counter, a note name on a voice-type bar, "a fair guess" where Tavi
    has not guessed, a singer's span as a lit band) and for what they must hold (the chip at
    the gauge's "less" end, the practise card's two new lines). Run `script-draft.py` first.
  - Fixed: `--md` named two constants of draft 1's climb that no longer exist and raised an
    error; it prints the climb from the film's own step and dwell, and every level.
- **clock-lint.py, check:** silent, and 0 errors and 0 warnings (`review/draft-3/check.log`).

## 2026-12-03 (Lesson 7, draft 2 accepted with b21 restored: LEAD-ANSWERS 25)

DECISIONS 53. Draft 2 as first handed back (8:57.2) is in `review/draft-2/as-accepted/`.

- **script.json: one line back.** b21, after b20: "Where singing feels easiest is your
  comfortable middle. Singers call it your tessitoora." `review/draft-2/build-script.py` no
  longer reproduces `script.json`, which is the source.
- **script-draft.py, script-md.py:** "tessitoora" is back in `SAY` and in both headers; s08's
  picture note lands the chip with Merc's definition. Outputs: `SCRIPT-DRAFT.md`, `SCRIPT.md`.
- **facts-check.py: one check more** (80): b21's words, and its place between b20 and o11.
- **tts.py, cues.py: run unchanged**, once, through the heavy helper
  (`review/draft-2/cues-run-5.log`): one line spoken (6.05 s, with its word times). The clock:
  108 events, 543.575 s (9:03.6), under the locked script's ceiling of 9:04; `PACING.md`: 147
  words a minute while speaking, Merc 142, Tavi 176.
- **gen-root.py: run unchanged.** `s08-middle` is now 3:09.7 to 4:14.4 (64.7 s); every scene
  after it starts 6.4 s later.
- **clock-lint.py:** silent. **`hyperframes@0.8.97 check`**, once, through the heavy helper
  (`review/draft-2/check-2.log`): lint, runtime, layout, motion and contrast at 0 errors and 0
  warnings. Nothing was rendered.

## 2026-12-03 (Lesson 7, script draft 2: the fix round after the director's calls and script critic 01)

Three tools changed, for `LEAD-ANSWERS.md` 1 to 24 (DECISIONS 38 to 52). Regenerate in the order
at the top of this file: `cues.py`, `gen-root.py`, `script-md.py`, `script-draft.py`,
`facts-check.py`. Draft 1's `script.json`, documents and these three tools as they stood are in
`review/draft-1/`.

- **gen-root.py: two first cues and two titles** (`SCENES`). `s04-recall` starts on `act1`
  (chapter 1's card comes before the recall, LEAD-ANSWERS 22), `s05-siren` on `o3`, and
  `s11-your-turn` on `b34`; the fourteen scenes and `MARKS` are otherwise unchanged. Outputs
  rewritten: `assets/scenes.js`, `index.html`, the placeholders.
- **script-draft.py: draft 2's picture notes, and its clock.** `PICTURE` is rewritten for every
  scene but the last two, by a one-off kept as `review/draft-2/pictures.py`. **Every time in
  `SCRIPT-DRAFT.md` now comes from `cues.json` and `assets/scenes.js`**, the footer included
  (LEAD-ANSWERS 24): draft 1 printed a word-rate estimate, so its footer (9:04.9) disagreed with
  `SCRIPT.md` (8:53). It stops if `cues.json` lacks an event, so run `cues.py` and `gen-root.py`
  first. The footer also prints Tavi's share of the words and the lines. `SAY` loses
  "tessitoora": the word is no longer said. Output: `SCRIPT-DRAFT.md`.
- **script-md.py: its header's spellings** (two strings). Output: `SCRIPT.md`.
- **facts-check.py: draft 2's sounds and rules.** `SOUNDS` loses `siren-duo` and gains
  `siren-ng-tavi` (Tavi's siren alone, an octave up); `climb` is 7.0 s (0.25 s a note, 0.5 s
  more at the curve's lowest point, 0.5 s on the top note: `CLIMB_STEP`, `CLIMB_DWELL`,
  `CLIMB_TOP`); the viewer's turn is checked as the siren's length and 2.0 s. New checks: the
  model in turn; the hook in type with Tavi's own words; the promise with its two changes; the
  six conditions' words in b31; the slice voiced three times and never of songs in general; no
  "Thanks for saying so."; the rest card before "Practise it"; no number from either study;
  "push" and never "pressure"; no "rows"; no bare "ng"; at most three Tavi lines opening on
  "So"; Tavi's guess after two predicts. 79 checks, all passing.
- **tts.py, cues.py: run unchanged**, four times through the heavy helper (logs in
  `review/draft-2/`): 9:11.6; 9:00.4 and 8:57.7 (a working version that took the reserve's
  third cut out of order, undone); and 8:57.2, the draft as it stands. Every take has its word
  times. The takes of dropped lines (b9, b10, b18, b21, b23, o9) were removed from
  `assets/voice/` and `assets/voice-kokoro/`. The clock: 107 events, 537.220 s (8:57.2);
  `PACING.md`: 147 words a minute while speaking, Merc 143, Tavi 176.
- **clock-lint.py:** silent, exit 0. **`hyperframes@0.8.97 check`**, once, through the heavy
  helper: lint, runtime, layout, motion and contrast at 0 errors and 0 warnings
  (`review/draft-2/check.log`). Nothing was rendered.
- **For the sound round** (nothing changed yet): `mix.py` must sing the model twice, in turn
  (`siren-ng` at `model-merc`, `siren-ng-tavi` at `model-tavi`), never together; its bed list
  is FACTS 103's (the pad now also under `predict` and `q-trill`).

## 2026-12-03 (Lesson 7, pre-production: the scaffold, script draft 1 and the scratch clock)

### Changed for Lesson 7

- **gen-root.py: Lesson 7's scene table and title** (`SCENES`, lines 22 to 37; the root's comment,
  line 99). Fourteen scenes: `s01-cold-open`, `s02-title` (on `title`), `s03-promise` (`b5`),
  `s04-recall` (`b6`), `s05-siren` (`act1`), `s06-sounds` (`act2`), `s07-range` (`act3`),
  `s08-middle` (`act4`), `s09-types` (`act5`), `s10-sing` (`sing`), `s11-your-turn` (`b33`),
  `s12-recap` (`recap`), `s13-next` (`next`), `s14-end` (`end`). `MARKS` is unchanged: this film
  has the same eight act marks, each cut 0.15 s before it. Run with `MIX=voice`, so the root plays
  the scratch voice (`assets/audio/voice.wav`). Outputs: `assets/scenes.js`, `index.html`,
  fourteen placeholders in `compositions/`. Regenerate after every `cues.py`.
- **script-draft.py: Lesson 7's spellings, pictures and header.** `SAY` maps the voice's
  "tessitoora", "metso-soprano" and "mercurypitch dot com slash vocal range test" to what captions
  and the picture write (FACTS 100). `PICTURE` holds this film's fourteen scenes. The closing line
  prints the hook's end and the viewer's one turn (`turn`), where Lesson 6's printed its two. The
  rates are unchanged (Merc 2.32 and Tavi 3.08 words a second, Lesson 2's voiced pace). Output:
  `SCRIPT-DRAFT.md`.
- **script-md.py: Lesson 7's title, folder and spellings** (three strings). Output: `SCRIPT.md`.
- **facts-check.py: rewritten, read-only.** Lesson 6's held a tune's notes. This film's sounds
  are mostly glides, so `SOUNDS` is now, for each sound, a list of voices, each with its host (or
  none), its timbre (`ooh`, `ng`, `trill`), its level against the "ooh" and a path of
  `[seconds, MIDI]` points (or, for the tune, notes). It reads the lesson page's code with
  `git show <commit>:<path>` in the repository (`MERCURYPITCH_REPO`, default
  `/home/user/mercurypitch`; `MERCURYPITCH_COMMIT`, default `d6394254e`, the commit the series
  documents were read at), never a working tree, since the checkouts in this machine are older
  than main. It checks the tune, the siren, the column, the push curve, the bands, the two
  singers, the three timbres and the voice presets against that code; every sound of
  `script.json` against `SOUNDS`, with its length; the counts the script says or the picture
  shows; each sung sound inside its voice's presets; and the lines the film carries word for
  word (the hooks and the tease, Lesson 3's question, the cold open, the promise, the comfort
  check, the feel lines, the rest card) against `learn/07.html` and the page's modules. `--md`
  prints FACTS 102's tables. It writes nothing and exits 1 on a failure. **`mix.py`,
  `sound-measure.py` and `sync-check.py` read Lesson 6's `SOUNDS` shape (a list of
  `(voice, midi, at, dur)`), so each needs this film's shape when it is taken up** (below).
- **board-cues.json: not copied.** It is Lesson 6's frozen board clock. This film has no board
  yet, so `board-clock.py`, `board-sweep.py` and `merc-shots.py`, which read it, stop on its
  absence. Freeze this film's own with `board-clock.py --freeze` when the storyboard is timed.
- **assets/lib/scripts.txt: one line off.** `assets/merc/roots.js` is written by
  `tools/merc-roots.py` once passes exist; a missing script breaks `check`, so the line is
  commented out with a note to restore it. Nothing else in `assets/lib/` was touched.
- **meta.json, package.json:** the project's name is `lesson-07`.

### Run in this step, unchanged

- **tts.py, cues.py.** Read in full before the first run. Local Kokoro through the heavy helper,
  with Lesson 5's environment and models by path, three times (logs in `review/draft-1/`). Run 1
  spoke a working draft under working ids (9:00.4); its takes were then cleared, the ids
  renumbered in order, and run 2 spoke all 70 lines, every take with its word times from the
  model (no fallback to the plain model; lag 38 to 165 ms, median 71). Run 3 re-spoke the one
  line reworded after it (b16). The clock: 103 events, 533.725 s (8:53.7). `PACING.md`: 149
  words a minute while speaking, Merc 145, Tavi 169. Both tools' headers still say "Recreated
  for Lesson 5": history, not behaviour.
- **clock-lint.py:** silent on the fourteen placeholders (it skips them), exit 0.
- **`hyperframes@0.8.97 check`** on the generated root, once, through the heavy helper: lint,
  runtime, layout, motion and contrast at 0 errors and 0 warnings (one info: `s01-cold-open`'s
  long placeholder title overflows its card by 38.9 px). Nothing was rendered.
- **scratch-voices.json: unchanged.** Merc `am_michael` at 0.84, Tavi `af_heart` at 0.78, as
  Lessons 5 and 6 left them; `script.json`'s `voices` give the same two.

### Still Lesson 6's: each waits for its step

Nothing below was changed. Each carries Lesson 6's tables or names. The third column says what it
does today on this film, from the code; none was run, because each would stop or write Lesson 6's
names.

| Tool | What in it is Lesson 6's | On this film today | Its step |
| ---- | ------------------------ | ------------------ | -------- |
| `captions.py` | `WORDS` (the `/pitch-training` address, the solfège and F♯ spellings), `KEEP` (the two tunes' titles and syllables), `SOUNDS`, `QUIET` and `SUNG` (Lesson 6's sounds and pauses); the output names, `captions/lesson-06.en.srt` and `.vtt` | stops before it writes: a sound, pause or sting with no entry stops the run | captions, after the storyboard's sound table |
| `chapters.py` | `CHAPTERS`: Lesson 6's twelve chapters by scene id | stops on the first scene id this film does not have (`s05-shape`) | with the storyboard's scene table |
| `board-clock.py` | `ACT_NAMES` (Lesson 6's chapter names); the header's 8:50.6 board | stops: no `tools/board-cues.json`. `--freeze` would write a board from this film's `cues.json`: do it when the storyboard is timed, not before | the storyboard |
| `board-geom.py` | all of its data: every still of Lesson 6's board as boxes and strokes (the frames, the stairs, the specimen, the letters, the guide, the care block's lines, the recap's panel) | would check Lesson 6's board, not this film's: do not run it until its data is this board's | the storyboard |
| `board-sweep.py` | `L`, every landing on Lesson 6's board, and `RETIMED` (its `end` sting) | stops: no `tools/board-cues.json` | the storyboard |
| `board_lib.py` | the engine is general; `LINES`, `AULD`, `X`, `Y` (the tune chart's units) and `HOSTS` (the hosts' places) are Lesson 6's | imported by `board-geom.py` only | the storyboard |
| `merc-shots.py` | the three performances (`PASSES`), `NOTES` (which host sings which notes of a sound: it imports `facts-check.py` and reads `SOUNDS` in Lesson 6's shape, steady notes only), `HOLDS` (Lesson 6's pauses), `CHUNK_SIZE` and `CHUNK_SIZE_FINAL` by Lesson 6's scene ids | stops as it loads: this film's `SOUNDS` is a different shape, and there is no board clock | the Merc performances: a siren needs a pitch path for the host who rides it (MERC-BIBLE § 5, `hum` and `ride`) |
| `merc-passes.py`, `merc-sheet.py` | the guide's text and the contact sheet's moments, by Lesson 6's passes, lines, sounds and scenes (`line-c`, `octave`, `sing-d`, `turn-d`, `b48`) | not run: no shots, no passes | after the passes |
| `merc-queue.py` | `END_SCENE = 's14'` (true here too) and the default scene `s01-cold-open` for a pass without chunks; the order is general | not run | the Merc performances |
| `merc-verify.py`, `merc-extents.py`, `merc-joins.py`, `merc-roots.py`, `merc-whole.py` | general engines; their headers name Lesson 6's chunks as examples, and `merc-verify.py` holds the pin (Chromium build 1243, Playwright 1.63.0, the bundle built at `b5ddaf2d7`) | not run: no passes | after the passes |
| `mix.py` | `SOUNDS` read in Lesson 6's shape; one timbre, `ooh(midi, dur, amp)`, a steady note; the pad on C (`PAD_NOTES`); `BED_PAUSES` and `SILENT` (Lesson 6's pauses); it runs `sound-kit.mjs` first | not run: by its code it stops in `sound-kit.mjs`, or on the first sound | the sound round. FACTS 101 to 103 are its specification: a voice on a path (Lesson 5's `ooh(base, cents, ...)` in `l5film/tools/mix.py` is the model), the "ng" lowpass, the lip trill's wobble and breath, the pad on E, this film's lists |
| `sound-kit.mjs` | `SPEC`: each of Lesson 6's sounds mapped to the scene statement that lights it (`L.TUNE`, the guide, `pairOn`) | not run: those scenes do not exist here | the sound round |
| `sound-measure.py` | measures steady notes against `SOUNDS` in Lesson 6's shape; its turns are `turn-d` and `turn-f` | not run | the sound round (a glide needs a pitch track against a path, as Lesson 5's measured its contours) |
| `sync-check.py` | finds a light as Lesson 6's kit makes one (`L.TUNE.litAt`: a bead's fill, the guide's path) | not run | the sound round |
| `film-cuts.py` | the hosts' boxes and the matched cuts' regions, scene by scene, still under Lesson 5's scene ids (`HOSTS`, `MATCHED`, lines 40 to 64: Lesson 6 left them as they were) | not run | the first film draft |
| `film-compare.py` | a list of typed times for one earlier decision and the clean break's hops | not run | the second film draft |
| `import.py`, `ctc_align.py`, `ctc-calibration.json` | general; the calibration is from Lesson 6's 71 Kokoro takes (1,034 words) | not run | the final voices: calibrate again on this film's takes (`ctc_align.py --calibrate`) |
| `build-merc.mjs`, `merc-pass.mjs` | general; the pin reads `assets/merc-lib/BUILD.json`, which is Lesson 5's build from `b5ddaf2d7` | not run | re-pin on purpose if the renderer moves (the lesson page asks for `ride` and `hum`, which the renderer has) |

General engines with only earlier lessons' examples or history in their headers, not run in this
step because nothing exists for them to work on: `lab.mjs`, `clearance.mjs`, `clock-lint.py`,
`merc-tags.py`, `film-events.py`.

### The kit (`assets/lib/`), copied as it stood

| Module | Whose | Note |
| ------ | ----- | ---- |
| `lesson.js`, `lesson.css`, `fonts.css.txt`, `motion.js`, `marks.js`, `frames.js`, `hosts.js` | the series' | the clock, the room, the title, timing helpers, type and marks (pills, chips, brackets, the chapter card), the camera, the hosts' layer. `KIT-HYGIENE.md` lists what this film's first build step moves into them; nothing in it was acted on here |
| `column.js` | Lesson 6's, and this film's start | Lesson 7's two-octave column as Lesson 6's tease draws it: 24 rows, three beads, the bracket and "2 octaves", the middle half lit. It is this film's frame 0: reuse its geometry, so the two films' pictures agree. Its carry, its flight to the end card and its words are Lesson 6's |
| `tune.js` | Lesson 6's | beads on semitone rows and their lights: "Twinkle" on the column may reuse its beads; the lift, the slide, the strips and the gap numbers are not in this film |
| `turn.js` | Lesson 5's and 6's | the care and feel blocks are this film's too, with new text; the hold ring and the two-version flow are not |
| `recap.js`, `mixup.js` | Lesson 5's and 6's | the recap frame, the panel and the mix-up card's rows carry over; the cards' glyphs and rows do not |
| `guide.js` | Lesson 6's | the sing-along's path, sweep and counter: the viewer's siren needs the sweep, on a hill with no names |
| `gap.js`, `stairs.js`, `specimen.js`, `board.js`, `tease.js` | Lesson 6's | the measure, Lesson 4's staircase, the specimen, the anchor board, Lesson 5's tease figure and Lesson 6's end card: none is in this film |

This film's kit step adds the range chart (the column on its window, the lit band and the hatched
ends, the siren's glowing line, the beads of "Twinkle" and their gold bracket, the slide, the push
gauge, the six bands and the two singers), the siren guide for the viewer's turn and Lesson 8's
tease figure, and cuts `scripts.txt` to what the film loads.
