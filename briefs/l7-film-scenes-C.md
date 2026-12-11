# Brief: Lesson 7's film, scene group C (s08-middle, s09-types)

Read `$S/briefs/l7-film-scenes-common.md` first
(S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad).
Its rules, reading list, build, proof and hand-back hold. This brief adds only your group's part.

The kit and the passes went through two critic rounds and two fix passes. Read `P/DECISIONS.md`
from its section "The hosts' passes on the scratch clock" on, and BUILD-GUIDE's kit table.
Groups A (s01 to s04) and B (s05 to s07) are built. Their scenes are good working examples of the
skeleton, the passes' placing and the proofs. Read `P/LEAD-ANSWERS.md` 146 to 149: the lead's
calls on their hand-backs, two of which are yours.

- **Your scenes:** from the B-to-C cut at 192.025 (`act4` - 0.15) to the C-to-D cut at 308.03
  (`sing` - 0.15).
  - The rows are in STORYBOARD § Shots, "Chapters 4 and 5 [C]" (8a to 9j).
  - The places are in HANDOFFS § World, "Chapter 4" and "Chapter 5".
  - Your weight is 11 points.
- **Your first frame** is the S7-to-S8 cut, fixed in HANDOFFS § The cuts: a plain cut, F0 on both
  sides. Group B ends on it (`P/lab/s07-range/still-24.81.png`).
  - S7 rasters its world type at scale 1. Match it on S8's first frames, so the column's words land
    on the same pixels across the cut.
  - If the push to P4 or the zoom needs a larger raster, change it only where the change cannot be
    seen. Prove it on stills either side of the change (LEAD-ANSWERS 147).
- **Signature 3, the climb (8f, 218.105 to 225.105):** STORYBOARD § Signature moments.
  - It runs under its slow zoom (`L.steady(7)`, F0 to F-climb): a zoom, not a push.
  - Its slowest frame corner moves more than 8 px a second.
  - Neither host sings: both watch, turned to the chart, with no sound arcs.
  - Hand the director a 60 fps clip of 8e to 8g, the pull out included (226.54 to 227.74).
- **Chapter cards 04 and 05:** what crosses a card's ink is hidden as S4 hides it (LEAD-ANSWERS 148).
  - Only the crossing part is hidden, with a 6 px soft edge, and the hidden part moves with the
    card's own transform.
  - Read S4's local code in `P/compositions/s04-recall.html` and copy it. Do not invent a third way.
- **The six outlines (9b):** they step out of the card's column. Copy S3's local maker from
  `P/compositions/s03-promise.html`, so the two scenes draw the same outlines (LEAD-ANSWERS 148).
- **Chapter 4:**
  - the column to P4, and its lines running out to the right;
  - the study's label, and the gauge with its demo;
  - the predict, and her tempting guess;
  - the climb, the pull, the kind line;
  - the term's chip and its tie, "least" and the slice's return;
  - the shrink into the mix-up card, one change after another, never together (8j).
- **Chapter 5:**
  - the six bands and their names;
  - the band notes: six beads, each lit as its note sounds, with no host singing (9d);
  - the one bar, its predict, and the parting down its middle (the split is the motion);
  - her summary, lit part by part;
  - the swap back to the six bands (9j).
- **The hosts:** at 240 at the edges throughout, as § The hosts' performances places them. Place
  every pass as PASSES.md says.
- **Your last frame** is the C-to-D cut at 308.03, fixed in HANDOFFS § The cuts. Group D starts
  from it.
- **`tools/merc-tags.py`** writes into every scene file when it is run without `--check` and
  without a scene id. Run it only with your scene ids: `python3 -I tools/merc-tags.py s08-middle`
  (and `--check`).
