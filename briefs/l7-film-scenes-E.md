# Brief: Lesson 7's film, scene group E (s12-recap, s13-next, s14-end)

Read `$S/briefs/l7-film-scenes-common.md` first
(S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad).
Its rules, reading list, build, proof and hand-back hold. This brief adds only your group's part.

Also read:
- `P/DECISIONS.md`, from its section "The hosts' passes on the scratch clock" on;
- BUILD-GUIDE's kit table and § Builder splits;
- `P/LEAD-ANSWERS.md` 146 to 162: the lead's calls on the other groups' hand-backs and critic
  rounds. Calls 148, 150, 151, 157, 158, 159, 161 and 162 hold for you too.

Where the other groups stand: A to C are built and have been through their critic rounds and fix
passes. Group D (s10, s11) is building now, beside you.

- **Your scenes:** from the D-to-E matched cut at 451.36 (`recap` - 0.15) to the film's last
  frame at 549.435.
  - The rows are in STORYBOARD § Shots, "Recap, practise, next time, end [E]" (12a to 14), under
    the block that opens that section.
  - The places are in:
    - HANDOFFS § World: "The recap and the cards (S12)" and "The tease and the end card (S13,
      S14; `L.grid`)";
    - § Framings (F-end);
    - § Camera moves (the end card's zoom);
    - § The cuts (S11 to S12, S12 to S13, S13 to S14).
  - `compositions/s12-recap.html`, `s13-next.html` and `s14-end.html` are stubs: you build them.
  - Your weight is 11 points (s12 XL, s13 M, s14 S).
- **Your first frame** is the matched cut at 451.36 (HANDOFFS § The cuts):
  - the guide's 25 lines on whole pixel rows (`L.RECAP.CUT_ROWS`) at ink 24 %;
  - the noticing line and its answer, frame-fixed at full alpha on S11's pixels;
  - the hosts at Corners.
  - Group D is building S11 now. If `P/lab/s11-your-turn/` holds a still of S11's last frame by
    the time you prove your first, compare the two: 0 px differ on the lines and the two texts,
    and only the room crossfades. If not, build to HANDOFFS and say so in your hand-back.
  - `assets/lib/recap.js` is the one definition for both sides of this cut, and D draws its side
    from it. Do not change it. If it needs a change, ask the lead in your hand-back, as group B
    did for `R.WORDS` (LEAD-ANSWERS 160).
- **The cuts inside your group:**
  - S12 to S13 (530.545): the four dots in flight on `L.GRID.carry`.
  - S13 to S14 (543.235): the grid in flight on its shrink, keeping its speed across the cut.
  - Both sides compute these from film time. Prove each on stills either side (0 px differ on
    the carried objects) and in a 60 fps clip across it.
- **12e, the chart giving way to the bar: the lead's call (LEAD-ANSWERS 162).** Two calls must
  hold together: the bar is never drawn over the chart's strokes (58d), and the frame never dips
  to an empty room (157, item 1).
  - The field's strokes inside the bar's box (x 700 to 1220, y 150 to 636, plus 12 px) go first,
    linearly, from 474.98 to 475.13.
  - The bar draws up from 475.15, for 0.6 s.
  - The rest of the chart fades from 474.98, more slowly than 0.4 s if it must.
  - Count lit pixels in the chart's box on every frame from 474.9 to 475.9. The count never falls
    below about 40 % of the lower of its two levels (the chart's before, the bar's after).
  - Re-time row 12e and HANDOFFS § The recap (card 3) to match, and board-sweep and board-geom
    with them.
- **The end card (14):**
  - The clear zone (x 80 to 1100, y 460 to 880) carries no type, no drawing and no glow. Only the
    room's floor line runs through it.
  - The room and the grid ride the 3 % zoom. The type is frame-fixed.
  - It stands complete for 5.0 s. That is the film's call to action, the one hold the bar allows.
  - If any world type does ride the zoom, position it with a fractional transform while it moves
    and on whole pixels at rest, as S6 does in its local code. A whole-pixel snap under a slow
    zoom was group C's problem 7.
- **The hosts:**
  - They stand at 300 in the corners, as § The hosts' performances places them.
  - Merc's two hops in 12g are as LEAD-ANSWERS 129 sets them.
  - Both hosts' end moves in 14: Merc grows in place to 400; Tavi hops 190 px left, growing to
    400.
  - Place every pass as `merc/PASSES.md` says.
  - Whether the `listen` pose reads as a wink is on the owner's list. Do not change the hosts'
    faces for it.
- **What the critic rounds found in groups A, B and C.** Do not repeat any of it.
  - **Cuts and arrivals:**
    - nothing appears at full alpha on a cut, or before what it belongs to exists;
    - a panel never stands complete and empty: the practise card's panel finishes drawing as its
      type lands (501.85).
  - **No dips** (157, item 1). When one figure gives way to another, overlap them so neither
    falls below about 40 % at the midpoint, and prove it by counting lit pixels on every frame.
    - Your places: 12e (above), 12k to 13a, and 13b to 14.
    - 12g's break is boarded empty on purpose: Merc's hops carry it.
  - **Type handing over to type.** When type leaves and other type or a drawing lands in its place
    (12a, 12c, 12e, 13b), the leaving type is gone before the new one crosses its ink. Nothing
    runs through text. Prove each with stills at the leave's midpoint and at its end.
  - **Lights must be seen on a phone** (157, item 6; 158, item 2).
    - Light a fill, take a stroke well past its rest, or take type from ink-2 to ink.
    - As a guide, the lit pixels rise 20 levels or more at the peak, against the frame before.
      Groups B and C were sent back for lights of 8 levels or less.
    - Report each light's measured rise, as group B's fix did.
    - Type lights on its own word as it is said, never with a neighbour's (159).
  - **Drawing:**
    - a drawn flicker or shimmer samples cleanly at 30 and at 60 fps, at most 9 a second (150);
    - no hard-edged plate: use `L.plate` (now the ground at 80 % with a 12 px feather; 158,
      item 4), never a local dark rectangle;
    - no edge runs within 5 px of another, tangent to it.
  - **Holds inside speech** get a motion tied to the word being said.
    - Measure with the critic's own tool, `P/review/critic-scenes-B-02/work/holds.py`, with the
      hosts masked: no still run of 0.4 s or more inside a line.
    - The long stretches to watch: the empty chart waiting in 12a, the rest card (12h, 10.5 s),
      the practise card (12i to 12k, 29 s) and the tease (13a).
  - **Type rules:**
    - at most 20 words stand outside the cards (STORYBOARD § Type; board-sweep fails at 21). The
      rest, practise and end cards are exempt;
    - large type in the world is shown and hidden through `L.show`, with `L.typeLayer` re-laid
      when it shows.
  - **Seek order:** prove it at mid-move times as well as at still ones: the glide, the parting,
    the hops, the carry, the shrink and the zoom.
- **Hand the director:**
  - a 30 fps draft of each scene **with sound**: the voice, `MIX=voice`, aac 48 kHz
    (LEAD-ANSWERS 158);
  - 60 fps clips of:
    - the matched cut and the glide (451.20 to 453.20);
    - the chart giving way to the bar (474.70 to 476.10);
    - the parting (485.00 to 487.10);
    - Merc's hops (489.00 to 490.80);
    - the carry across 530.545 (529.80 to 531.50);
    - the shrink across 543.235 (542.80 to 544.40).
- **The kit** may change under you: group C's fix pass may change `bands.js`, group D may add to
  the kit, and a kit pass follows the groups. Use the kit's calls as they are; their changes reach
  you through the kit. What the kit lacks, you build locally and report, as the common brief says.
- **`tools/merc-tags.py`** writes into every scene file when it is run without `--check` and
  without a scene id. Run it only with your scene ids, one at a time:
  `python3 -I tools/merc-tags.py s12-recap` (and with `--check`), and the same for `s13-next` and
  `s14-end`.
