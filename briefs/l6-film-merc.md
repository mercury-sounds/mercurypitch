# Brief: Lesson 6's film, the hosts' passes on the scratch clock

You render Merc's and Tavi's performances for the film of Find Your Pitch, Lesson 6, as
pre-rendered WebGL passes (straight-alpha WebM, chunked per scene), as Lesson 5's step did, so
the scene builders and the critics see the hosts acting.

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
R = /home/user/mercurypitch/.claude/worktrees/fix (read-only checkout of main: change nothing in it,
never run pnpm there)
P = $S/l6film (this film's project: Lesson 5's `tools/merc-*`, `assets/merc-lib/` and the scratch
clock are in place)
P5 = $S/l5film (Lesson 5's film: read only, the model)

## Rules
- Write only in P:
  - `merc/` and `tools/merc-*`, with every tool change logged in `tools/CHANGES.md`;
  - an appended section in `DECISIONS.md` (next free number).
- Do not edit STORYBOARD, HANDOFFS, BRIEF, FACTS, LEAD-ANSWERS, script.json or cues.json, and
  leave `assets/lib/` to the kit builder, who works in P at the same time.
- Every heavy job (every pass, every Chromium run) goes through `$S/bin/heavy <command>`, one at a
  time; other heavy jobs share this machine.
- No voice, image, video or music service. Never production. No commits or pushes. No
  attribution, emojis or model names in any file.

## Read first
- Lesson 5's step: its brief `$S/briefs/l5-film-p2-merc.md`, `P5/merc/PASSES.md`, `P5/merc/shots/`,
  and `P5/DECISIONS.md` on the passes. Read 244 and 245 in full: the final-pass profile, proved and
  accepted, which applies at this film's final run after the final voices.
- `R/docs/plans/find-your-pitch/PRODUCTION-PIPELINE.md` § 3 and § 4 (the Merc traps, 5, 9, 14 and
  15 among them) and `MERC-BIBLE.md`.
- This film:
  - STORYBOARD § The hosts' performances, § The world (where the hosts are, sizes and entrances),
    and the host rows in the shot tables;
  - HANDOFFS' host positions and sizes;
  - `cues.json`. Board times map to it through `tools/board-clock.py`.

## What to do
1. **Shots.** Adapt `tools/merc-shots.py` to this film's performances and write
   `merc/shots/*.json`.
   - Placement and moves: both hosts in their corners from frame 0, sliding out at the hook; both
     absent through the title and the promise; Tavi's leap in from the right before the recall's
     question; Merc's leap in from the left in `q0`; the size changes in place; Merc's two hops in
     the recap's break; the end card.
   - Scoring as the board says. `sing` runs from 0.15 s before to 0.15 s after the host's own
     sound. Hosts talk on their own lines and listen while the other talks; otherwise they idle.
     A sound with no singer leaves both idle and turned to the drawing.
   - In the judging holds (`predict`, `q-jumps`, `q-slide`, `predict2`, `q-auld`, `rest`,
     `feel`, `q2`, `q3`) and on the viewer's turns, both idle with no arcs.
   - Time everything from cues, never from typed seconds.
2. **Chunks**, at scene boundaries, each rendered at the largest size it is shown at. Prove the
   chunks join at two boundaries, as Lesson 5 did (`tools/merc-joins.py`).
3. **Render** the passes at **30 fps**, longest first (trap 9), on the pinned Chromium,
   Playwright and bundle (`assets/merc-lib/BUILD.json`; say if anything differs from Lesson 5's
   pin). The final 60 fps passes, with the final profile, come after the final voices re-time the
   film. Log each pass's frames, size and time per frame.
4. **Look** at stills, on one contact sheet (`tools/merc-sheet.py`):
   - both leaps, in the air and settled;
   - the corner pair talking and listening, and the slide-out;
   - each sung line with its arcs;
   - both idle with no arcs in a judging hold;
   - Merc's hops;
   - the last frame past the end.
5. **For the scene builders**, write `merc/PASSES.md`: each pass and chunk (file, frames, size,
   first and last cue it covers), where the feet sit in a pass's frame, and how a scene places
   and scales a pass.

## Hand back
- The passes, chunks and render times.
- The join proof.
- The contact sheet's path.
- PASSES.md.
- Anything a scene builder must know.
- What in the board the passes cannot do as written, with numbers.
- Open questions, each with your recommendation.
