# Brief: Lesson 6's film, scene group E (s12-recap, s13-next, s14-end)

Read `$S/briefs/l6-film-scenes-common.md` first (S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad).
Its rules, reading list, build, proof and hand-back hold. This brief adds only your group's part.
The kit was revised after its critic: read `P/DECISIONS.md` from 146 on and BUILD-GUIDE's kit table.

## Since this brief was written (27 November)
- **Groups A, B and C are finished; group D is built** and in its critic round, so its scenes may
  still change, though not its last frame. Their critics' calls became standing calls; the common
  brief lists them (LEAD-ANSWERS 98 to 128):
  - strokes under a chapter card at 10 %, and 0 where a stroke crosses the title's ink (114, 121);
  - every slow push or pull moves the frame's corners more than 8 px a second (115);
  - holds of 0.4 s or more inside speech get a motion tied to their word (113, 120);
  - a faded line goes out of the paint, and any frame renders the same whatever came before it
    (120).
- **After a camera scale change, re-lay SVG type out** (128). Chromium lays SVG text out for the
  scale it had when its attributes last changed, so after a push the type depends on seek history.
  S10 forces a fresh layout each frame with a `dx` under 0.01 px that encodes the camera's scale.
  Do the same in any scene of yours with a push (the end card's 3 % push), and check seek order.
- **Your first frame** is S11's last, as built: only the guide's rows remain, at `L.RECAP.FROM`.
  It matches HANDOFFS § The cuts, "S11 to S12, a matched cut".
- **Save time** with the earlier groups' lab tools: `P/lab/s01-cold-open/` (`probe.mjs`,
  `probe-lib.js`) and `P/lab/s08-swap/` and `P/lab/s10-sing/` (`prove.sh`, `cuts.py`,
  `contrast.sh`). Read any script before you run it, and copy what you use into your own lab.
- **HANDOFFS and STORYBOARD:** edit them only in your rows and the sections they touch, and only by
  exact replacement, never by rewriting them whole. Group D's fix round may edit its own rows at
  the same time.
- **Heavy jobs** go through `$S/bin/heavy`. Run long jobs in the background, and keep
  BUILD-NOTES.md current so the work can resume.
- **The model budget is tight:** read what you need, not everything.

- **Your scenes**: from the matched cut on `recap` to the film's last frame. Rows: STORYBOARD
  § "Recap, practise, next time, end [E]".
- **Your first frame** is group D's last (the matched cut on `recap`, HANDOFFS).
- **The recap's three questions**, each answered by the object that taught it:
  - the chart at 1.12x;
  - "2 intervals changed" lands on "No:";
  - the traded numbers keep chapter 4's stacking.
- **Merc's two hops** in the silent `break`. S12 cancels the pass's root
  (`MERC_ROOTS['m-blue-s12']`, PASSES.md).
- **The practise cards**:
  - beat one is Interval Trainer alone, with the address large, the range note above "then tap
    Interval Trainer", and the care line small;
  - beat two adds the rest card and Ear Lab's Leap, with "then tap Shape, then Leap" and "two
    notes: name the interval";
  - there is no first-visit line anywhere.
- **The tease (S13)**: `L.column` on the left third with the words beside it, and the hook held
  to the cut.
- **The end card (S14)**: the hosts at 400, and the 3 % push to the last frame.
- **The last frame** is the film's.
