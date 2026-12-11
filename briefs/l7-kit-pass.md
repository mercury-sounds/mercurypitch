# Brief: Lesson 7's film, the kit pass (after the five scene groups)

All fourteen scenes are finished: groups A to E have had their critic rounds and fix passes. Over
those rounds the lead sent a list of items "to the kit pass": the film kit's own fixes that show on
screen, a few scene edits held back for it, and local builds that could move into the kit. You run
that pass. Its first rule: no scene's picture changes, except where an item below says it should,
and every changed pixel is accounted for.

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l7film
SKILL_DIR = /home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer (read only)

## Read, lean (the model budget is tight)
- `$S/briefs/l7-film-scenes-common.md`: the series' rules, the standing calls and the Prove
  section.
- `P/LEAD-ANSWERS.md`, calls 143, 146, 148, 157 to 159, 161, 163 to 165, 168 to 170 and 172 to 175.
  Each sends something to the kit pass. Read only what each says about it.
- `P/BUILD-GUIDE.md` § Proving a scene; `P/lab/KIT-NOTES.md`; `P/tools/CHANGES.md`'s newest
  entries.
- The build notes of a scene only where an item below points to its local code.

## Sort first
Write `P/KIT-PASS.md` before you change anything. List every item the reading turns up, sorted
three ways.

1. **On screen now:** a fix the film shows. They are:
   - **The chapter cards (148, 157, 161, 173).**
     - Under every card, what crosses the title's ink goes to 0 in one way, S4's: only the
       crossing part, with a 6 px soft edge that moves with the card's transform. It becomes one
       kit option, and S6 and S7 move onto it. Faint lines still read through the titles of
       cards 02 and 03.
     - The card layer passes seek order mid-card. Its `will-change` was the cause in group C's
       type layers. Group E's last pass found the mechanism (175):
       - a composited pure translate bakes its fraction into the raster when it is first drawn
         mid-move;
       - uncomposited and SVG attribute moves are seek-safe, but snap to whole pixels;
       - a composited move with a 0.01 degree turn added is seek-safe, at sub-pixel positions.
       E's `settle()` (`compositions/s12-recap.html` and `s13-next.html`) composites a layer, with
       the turn, only while it moves, and takes it out of compositing at rest. Weigh it for the
       card layer, and prove seek order at 0 px mid-card on every card.
   - **`L.typeLayer` while the camera moves (159, 163).**
     - Type is fractional while it moves and on whole pixels at rest, as S6's local code does.
     - The layer's right edge no longer alternates by up to 0.85 px under S11's pushes (the kit
       lays the type out again at the layer's 1.5 raster).
     - Find every scene whose world type rides a camera move, and prove each, seek order
       mid-move included (175's finding applies here too).
   - **The weak lights (161):** S6's nose arrow (2.1 to 3.8 levels) and S5's hill lights (4.5 to
     6.0) are raised to the other lights' level. They must be seen on a phone: a fill lit, a
     stroke taken well past its rest, or type taken from ink-2 to ink.
   - **S4's "A higher note:" lights on "higher" (64.02):** `QAT[0] = HIGHER` (159).
   - **The room's disc behind the hill's apex (164, 168, 170).** `L.ROOM.BOKEH[19]` (x 1295,
     y 395, r 21) flares behind the hill's apex at 341.39 to 341.79, lifted by push 1. Move it,
     or give the room a mask, and prove every scene whose room changes (S8 to S11 at least).
   - **`L.plate`'s feathered edge (165, 168)** renders 1 to 2 levels differently with seek history
     (S8 at 13.2: 5611 px; S11 at 20.40: 328 px). Make it deterministic.
   - **The hosts' end moves (143, 148)** hop on Lesson 6's timing, with `L.carry`'s 0.1 s settle.
     Compare `L.HOSTS.endMoves` with `$S/l6film`'s, and say what differs before you change it.
   - **`chart.js` `MARKS.turn` (158)** moves to S5's place for "turns round here" (1200/292,
     pulsing about 1120/252), so that the chart's lab page agrees.
   - **The end card's lockup (169):** the gradient tspan is marked for the contrast check, which
     reads it as one colour ("Pitch" at 1.22:1; its stops measure 7.49, 10.17 and 7.51 to 1).
   - **Seek order on every scene.** A frame at rest passes either way, so pick frames inside
     moves: type leaving, a camera push, a card arriving. Render each directly, then again after
     t - 0.1 and t - 1/60, and compare, as group E did (`$S/e-jobs/movetest.mjs`,
     `lab/s12-recap/seek-order-fix02.txt`). The kit's `floatStage.place` composites a pure
     `translate3d`: find every scene that moves type with it. Where a scene fails, fix it in the
     kit if the cause is the kit's, or in the scene.
2. **Docs and board tools now:** HANDOFFS, STORYBOARD, BUILD-GUIDE and the board tools catch up
   with what this pass changes. Every number comes from the scenes and tools as they stand, never
   from memory.
3. **Later, not in this pass:** moving the local builds into the kit. These carry risk for this
   film and pay off only in the next one. List each in `P/KIT-HYGIENE.md`, under a new heading
   for Lesson 8's first step, with the files and lines it touches and how to prove it:
   - the six outlines (S3's maker and S9's copy) (148);
   - the hook as one unit, an `L.TITLE` maker (146, 148);
   - an up-fast exit for the workbench's pieces, a tick's scale, a kicker standing at full, and
     the note leaving the slice (148);
   - the step-out's 0.12 s fade-in in `L.bands` (157);
   - D's local builds (163, 168): a light gliding a pair, the glints, the ring wave, a lit pair
     fading after its sound, the feel light's band, the reading line wiping, the row cut round a
     card, and a tag's sample moving with its plate;
   - E's local builds (169, 173, 175): `settle()` with its turn, `pass`/`passOf`, `flat()`,
     `band`, `runOf`, `rise`, `ringAt`, the landing squash, the numbers landing in turn, a card's
     lines fading ahead of its outline, the pulse by attribute (`q2G`), `GR.carry`'s start (S12
     and S13 each add 14 (1 - u)), and a card's type alpha apart from its layer alpha
     (`pracType`);
   - E's proof tools in `$S/e-jobs`, moved into `P/tools` (175);
   - `clearance.mjs`'s two blind spots (175): it counts type as visible by CSS opacity alone, and
     takes the largest stroked child for the outline once the outline is under 12 %.

`floorOff` in `merc-shots.py --final` (141, 148) belongs to the final run, not to this pass.

If an item does not fit this sorting, or a fix would change a scene's picture in a way its item
does not name, stop that item and say so in the hand-back.

## Prove
- **Before any change**, render a baseline. For each of the fourteen scenes, take eight stills
  spread across the scene, plus the first and last frame of every cut, through `tools/lab.mjs`.
  Keep only what you need to compare against later: a hash per still, or reduced copies.
- **After the changes**, render the same set and compare. Every still that differs must be
  explained by an item in group 1, with a crop of before and after. A difference no item explains
  is a regression: fix it before you hand back.
- **For each group 1 item**, its numbers:
  - each card's lit pixels inside the title's box from its cut to the title's arrival, and seek
    order mid-card;
  - the type layer's per-frame position under each camera move, fractional while moving and whole
    at rest;
  - each raised light's measured rise;
  - the room's pixels at 341.3 to 341.8;
  - the seek-order differences per scene, before and after.
- **The checks**, on every scene a change touched:
  - the probe;
  - `tools/clearance.mjs`, 0 failures;
  - contrast;
  - the critic's holds method (`P/review/critic-scenes-B-02/work/holds.py`, hosts masked) on a
    fresh 30 fps clip of each changed window, and measure.py.
- **And once for the film:**
  - the root check (`hyperframes check`), 0 errors;
  - clock-lint, silent;
  - `merc-tags.py <scene-id> --check` for each scene id, never without one;
  - `board-geom.py` and `board-sweep.py`, 0 failures.

## What you may change
- The kit in `P/assets/lib/` (back it up first into `$S/l7-pre-kit/`).
- The scene files, only where an item in group 1 needs it (back each up first).
- `P/HANDOFFS.md`, `P/STORYBOARD.md` and `P/BUILD-GUIDE.md`, by exact replacement only. Never
  rewrite them whole.
- The board tools, to match.
- `P/KIT-PASS.md`, `P/KIT-HYGIENE.md` and `P/lab/KIT-NOTES.md`.
- Log every change in `P/tools/CHANGES.md`.
- Do not touch:
  - `script.json`, `cues.json`, `assets/audio/`, `captions/`, `FACTS.md`, `DECISIONS.md` or
    `LEAD-ANSWERS.md`;
  - the hosts' passes (`P/merc/`, `P/assets/merc/`).
  The voice step runs at the same time and owns the audio.

## Rules
- Every heavy job (browser, render, ffmpeg, frame loading) goes through `$S/bin/heavy`. Run long
  jobs in the background and wait for them.
- Keep `P/KIT-PASS.md` current as you go, so the pass can resume if a limit or a worker restart
  stops you.
- **Disk:** about 4 GB is free, and it is shared with the voice step. Keep this pass's own files
  under 300 MB, and remove only files this pass made.
- No voice, image, video or music service. Never production. No commits or pushes. No
  attribution, emojis or model names in any file.

## Hand back
- The sorted list, and what you did with each item.
- The regression comparison: how many stills, how many differ, and each difference with its item.
- The checks.
- What you put in `KIT-HYGIENE.md`.
- Anything you decided or could not do.
