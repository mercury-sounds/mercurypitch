# Brief: Lesson 6's film, the kit (the shared pieces every scene builds on)

You build the kit for the film of Find Your Pitch, Lesson 6, "Intervals: the distance between
notes". That means the series kit carried from Lesson 5, this film's camera and hosts layer, and
the seven new drawings the board needs. Each piece is proven in a lab page against HANDOFFS, and
you write the build guide the scene builders work from. No scene is built here.

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
R = /home/user/mercurypitch/.claude/worktrees/fix (read-only checkout of main: change nothing in it,
never run pnpm there)
P = $S/l6film (this film's HyperFrames project: Lesson 5's kit is already copied into
`assets/lib/`, Lesson 5's tools into `tools/`, the scratch clock and placeholder scenes in place)
P5 = $S/l5film (Lesson 5's film: read only, the model for every file you write)
SKILL_DIR = R/.claude/skills/motion-designer

## Rules
- Write only in P:
  - `assets/lib/`, `lab/kit-src/`, `lab/kit-*/` and `BUILD-GUIDE.md`;
  - an appended section in `DECISIONS.md` (next free number);
  - `tools/CHANGES.md`, if you touch a tool.
- Do not edit STORYBOARD, HANDOFFS, BRIEF, FACTS, LEAD-ANSWERS or script.json. Where the board is
  wrong or cannot be built as written, say so in your hand-back with the numbers; do not redesign.
- The hosts' passes are done (`merc/`, `assets/merc/`, `tools/merc-*`): read `merc/PASSES.md`,
  never write there.
- Every heavy job (a render, a lab clip, a Chromium pass) goes through `$S/bin/heavy <command>`,
  one at a time; other heavy jobs share this machine.
- No voice, image, video or music service. Never production. No commits or pushes. No
  attribution, emojis or model names in any file.
- Every animated value is a function of timeline time only: no timers, no unseeded randomness, no
  `repeat: -1`. Any frame renders the same every time.

## Read first
1. The skill: `SKILL_DIR/SKILL.md` (§ 3, § 5, § 9, § 10), `references/hyperframes-bridge.md`,
   `references/shot-grammar.md` (§ 4), `references/house-rules.md`.
2. `R/docs/plans/find-your-pitch/PRODUCTION-PIPELINE.md` § 2 to § 4 (the traps bind you), and
   `R/docs/plans/find-your-pitch/MERC-BIBLE.md`.
3. The film:
   - `P/BRIEF.md`.
   - `P/STORYBOARD.md`, all of it: the world, camera plan, persistent actors, signature moments,
     codes, type, build checks, "For the kit step", and the shot tables for what the kit must offer.
   - `P/HANDOFFS.md`, all of it.
   - The board's geometry in code: `P/tools/board_lib.py`, `board-geom.py` and `board-sweep.py`.
     Your defaults come from the same numbers.
   - `P/DECISIONS.md` from 64 on, and `P/LEAD-ANSWERS.md` from call 25 on: the director's calls.
4. Lesson 5's kit as it ended after its critic rounds:
   - `P5/BUILD-GUIDE.md`, the model for yours.
   - `P5/assets/lib/` (the copies in `P/assets/lib/` are the same files).
   - `P5/compositions/` shows every kit call the series makes in use.
   - Lesson 5's kit brief, `$S/briefs/l5-film-k-kit.md`, for how that step was asked and proven.

## What to build
1. **The series kit, carried**, with the same names and signatures, so the series reads one way:
   - Keep the room (far, mid, under, near, top and hud), `L.frameRig`, the type and marks, and
     what the board carries over: `L.tease`, `L.TURN.CARE` and `.FEEL`, `L.panel`, `L.pill`,
     `L.chip`, `L.ringTimer`, `L.guess`, `L.bracket`, `L.arrow`, `L.check`, `L.lockup`.
   - Take Lesson 5's own drawings out of the load order (`scripts.txt`): the band chart, the
     breath figure, the gauge, the folds and the ring. Delete the copies nothing loads (Lesson 5's
     originals stay in P5).
   - Every file's header documents every option.
2. **The camera**: `frames.js` with this film's framings and moves (HANDOFFS § Framings and the
   camera plan). That means F0, F-lift, F-bead (the pass into the first bead), F-start, F-two,
   chapter 4's push at `compare`, F-turn and F-end:
   - the layers part on a push or a pull;
   - the floor and the hosts stay in screen space;
   - world labels ride the camera and are rasterised at their largest size; frame-fixed type
     never scales.
3. **The hosts layer**: `hosts.js` adapted to this film's performances (STORYBOARD § The hosts'
   performances; `merc/PASSES.md`, written: the passes are rendered at 30 fps in `assets/merc/`).
   Uncomment the `roots.js` line in `assets/lib/scripts.txt` (`assets/merc/roots.js` exists), and
   follow PASSES.md's placement (`top = 840 - 0.836 S`, Tavi mirrored) and its S12 root
   cancelling. That covers:
   - placing and scaling a pass so the feet stand on the floor line;
   - the corner places and the size changes in place (300, 240, 300, 400);
   - the slide-out at the hook, the two leaps in from opposite edges, Merc's two hops in the
     recap's break.
4. **The seven new drawings**, one module each, with HANDOFFS' pixels as their defaults, so a
   builder who passes nothing gets the handoff geometry:
   1. `L.tuneChart`: the chart by `place`, its rows, bead states, lines and strips. It includes
      **the lift**: one rigid group with its shadow, ghost and settle.
   2. `L.gapMeasure`: the measure up a gap, with its ticks and counted rows.
   3. `L.stairs`: Lesson 4's staircase on this chart's rows, with the home mark.
   4. `L.specimen`: two notes on large rows, the pair growing out of a band, the letter ladder.
   5. `L.board` and the mix-up card's rows: frame-fixed cards on `L.panel`, growing a row at a
      time. Reuse Lesson 5's `mixup.js` where it fits.
   6. `L.guide`: thirteen rows, the path (amber, plain, ghost), the names that ride it, the sweep
      and its counter.
   7. `L.column`: two octaves of rows, its beads and brackets.

   Name them in `scripts.txt` in load order.
5. **`lesson.css`**: the palette and type tokens from STORYBOARD § Codes and § Type (gold, amber,
   ink, ink-2, chrome and the rest), local fonts only, pinned local GSAP.
6. **Proof**: lab pages in `P/lab/kit-src/`, stills in `P/lab/kit-<module>/`, rendered through
   `tools/lab.mjs`. Prove:
   - each module at its HANDOFFS pixels, within 2 px, measured;
   - each framing landed;
   - each camera move's parallax visible on a short clip;
   - **the lift** (signature 1) as a clip: rigid, with its shadow, and settled exactly into the
     dashed copy;
   - frame 0 against Lesson 5's tease frame, from `P5/renders/film-draft-02.mp4` at 542.0 s: the
     beads on the same pixels, and the five differences HANDOFFS lists;
   - contrast of every settled label;
   - every label HANDOFFS places, measured as rendered. The board's checks already use the
     fonts' own metrics (PIL advances and ink heights in `tools/board_lib.py`); confirm them in
     rendered pixels. Write the rendered widths into `P/lab/kit-type/WIDTHS.md`, re-check every
     clearance the board lists as tight (12.0 to 13 px, `python3 -I tools/board-geom.py --tight`)
     on rendered stills, and list each one that falls under 12 px with the shot row it breaks.
7. **`P/BUILD-GUIDE.md`**, in Lesson 5's shape, for this film:
   - the clock (`L.at`, `L.word`, never a typed second), your files, the scene skeleton, the rules
     that cost a render;
   - the kit table, with every call;
   - proving a scene: the commands as they run in P now, including the board's check scripts;
   - builder splits: effort per scene and groups A to E from STORYBOARD's scene table, two
     builders at a time.

   Then run `npx hyperframes@0.8.97 check` on the root: 0 errors.

## After you hand back
The lead sends the kit lab to a fresh critic (component round, at most two rounds), and you get
its report to fix. Keep the lab pages and stills where the critic can find them.

## Hand back
- Each kit file and what it offers.
- Every value you had to choose, and why.
- The lab stills and clips, by path.
- WIDTHS.md's clearances under 12 px, with the rows they break.
- What in the board or HANDOFFS cannot be built as written, with numbers.
- `check`'s result.
- Open questions, each with your recommendation.
