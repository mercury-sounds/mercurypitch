# Brief: Lesson 7's film, the kit step (the build's first step)

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P7 = $S/l7film (this film)
P6 = $S/l6film (Lesson 6's film: the model for the kit and the guide; read only)
P5 = $S/l5film (Lesson 5's film: `assets/lib/folds.js` for KIT-HYGIENE 14; read only)
SKILL_DIR = /home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer (read only)
Python: the board tools (`tools/board-geom.py`, `board-sweep.py`, `board_lib.py`) run with the
system `python3 -I` (PIL is there). Other tools run as P6's BUILD-GUIDE says.

"Find Your Pitch" is MercuryPitch's music theory and singing series; Merc (blue) teaches and Tavi
(orange) asks. Lesson 7's film, "Slides, sirens and your range", has a locked script and a final
storyboard (v2.1, after two critic rounds; LEAD-ANSWERS 97). This step builds the shared pieces
every scene stands on, before any scene is built.

## Read, lean
- P7/STORYBOARD.md: § The world, § Camera plan, § Codes, § Type, § For the kit step and § Build
  checks. Read the shot rows only where a module needs them.
- P7/HANDOFFS.md: § World, § Framings, § Camera moves, § Shared formulas, and each module's own
  section.
- P7/KIT-HYGIENE.md, items 1 to 14.
- P6/BUILD-GUIDE.md (the model for this film's guide) and P6/KIT-PASS.md (how Lesson 6 proved
  its kit). Follow P6's BUILD-GUIDE § "Proving a scene" for the tools that prove a lab page.
- SKILL_DIR/SKILL.md § 5, and the kit's component-lab template
  (SKILL_DIR/kit/business-motion-film/templates/component-lab.html).
- Do not read P7/DECISIONS.md or the review folders unless a module's numbers are unclear.

## Do, in this order
1. **KIT-HYGIENE 1 to 14**, each moved into P7/assets/lib and proved as its item says. Lesson 6's
   files stay as they are.
2. **`L.FRAMES` and `L.MOVES`** are replaced by this film's (HANDOFFS § Framings and § Camera
   moves). Every push and pull parts the room's layers at the turn's rates (item 6).
3. **The new modules** in STORYBOARD § For the kit step:
   - `L.column` (extended), `L.rangeChart`, `L.slice`;
   - `L.key`, `L.workbench`, `L.lips`, `L.sideView`;
   - `L.rangeBracket`;
   - `L.pushGauge`, with its bar stroked inside y 120 to 144;
   - `L.bands` and `L.singers`, with the 520 px bar that parts;
   - `L.guide`, re-made: the "ng" pair, and the head with its exits between hills;
   - `L.TURN`, re-made;
   - `L.MIXUP`, `L.RECAP`, the two cards and `L.grid`;
   - `L.folds` (item 14), and the hosts' slide out to the right.

   Each module gets a lab page under P7/lab/kit-<name>/ (the component-lab pattern) with the
   board's checkpoints as stills. A module that moves also gets one 3 to 4 s clip at 60 fps of
   its signature move: the slice's lift and slide, the siren's sweep, the climb, the outlines
   stepping out, the bar parting, the head between hills.
4. **This film's `P7/BUILD-GUIDE.md`**, made from Lesson 6's. It covers the clock, the files,
   the scene skeleton, the rules that cost a render, the kit's API, proving a scene, and the
   builder splits (groups A to E, from the board's scene table).

## Prove
- Each module's stills against `board-geom.py`'s numbers: the same boxes and places, within a
  pixel.
- On each lab page:
  - 12 px clearance on every 60 fps frame of its moves;
  - contrast;
  - seek order: a late frame rendered directly and after earlier frames, 0 px apart;
  - `check`, 0 errors.
- The clips through SKILL_DIR's `scripts/measure.py`: no hold where the board has motion.

## Rules
- Every heavy job goes through `$S/bin/heavy`, one at a time. Render at 60 fps, with the frames
  cache in /dev/shm. Clear the HyperFrames extract-cache entries your renders add, as Lesson 6's
  clip scripts learned to.
- **Disk:** about 2.6 GB free, shared, and the scene builds will need most of it.
  - Keep this step under 400 MB. Keep PNG stills only where you measure them; otherwise use JPEG.
  - Keep clips short, and delete your own intermediates once they are measured.
  - Never delete anything you did not make. If space runs short, stop and report.
- The account's weekly usage is near its limit. Work lean: one render at a time, and no
  repeated sweeps.
- No voice, music, image or video service. Never production. No attribution, emojis or model
  names in any file. Do not commit or push. Write only in P7.
- Keep `P7/lab/KIT-NOTES.md` current (what is done, what is next), so that a restart can resume
  from the files.

## Hand back
- Each hygiene item and module: what it is, its lab page, its stills and clips, and its proof
  numbers.
- The path of BUILD-GUIDE.md.
- Anything the board asks for that the kit cannot draw as written, with the nearest it can draw
  and your recommendation.
- The disk this step used.
