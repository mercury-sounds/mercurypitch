# Brief: Lesson 7's film, scene group D (s10-sing, s11-your-turn)

Read `$S/briefs/l7-film-scenes-common.md` first
(S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad).
Its rules, reading list, build, proof and hand-back hold. This brief adds only your group's part.

Read `P/DECISIONS.md` from its section "The hosts' passes on the scratch clock" on, and BUILD-GUIDE's
kit table. Groups A (s01 to s04) and B (s05 to s07) are built and have been through a critic round
and a fix pass; group C (s08, s09) is building now. Read `P/LEAD-ANSWERS.md` 146 to 153: the lead's
calls on their hand-backs and critic rounds. Calls 148, 150 and 151 hold for you too.

- **Your scenes:** from the C-to-D cut at 308.03 (`sing` - 0.15) to the D-to-E matched cut at
  451.36 (`recap` - 0.15).
  - The rows are in STORYBOARD § Shots, "Sing it and your turn [D]" (10a to 11n), under the
    block that opens that section.
  - The places are in HANDOFFS § World, "The guide and the turn (S10, S11; `L.guide`, `L.TURN`)",
    and § Framings (F-turn, F-sing) and § Camera moves.
  - Your weight is 10 points.
- **Your first frame** is the S9-to-S10 cut, fixed in HANDOFFS § The cuts: F0, the six bands with
  their names, the shelf's three texts, the hosts at Small.
  - Group C is building S9 now. If `P/lab/s09-types/` holds a still of S9's last frame by the time
    you prove your first, compare the two. If not, build to HANDOFFS and say so in your hand-back.
- **S10 to S11 (340.89)** is a plain cut at F0 on both sides, and nothing changes at it but the
  scene: the hosts' frames included, so no face changes across it.
  - Raster S11's world type as S10 does on its first frames, so no word twitches at the cut.
  - Where the pushes need a sharper raster, change it only where the change cannot be seen, and
    prove it on stills either side of the change (LEAD-ANSWERS 147).
- **Your last frame** is the matched cut at 451.36 (HANDOFFS § The cuts):
  - the guide's 25 lines on whole pixel rows (`L.RECAP.CUT_ROWS`), rising from ink 10 % to 24 %
    as the hill fades (450.70 to 451.20);
  - the kicker leaving with them.
  Group E starts from it.
- **The chapter card "Sing it" (10a):** what crosses its ink is hidden as S4 hides it
  (LEAD-ANSWERS 148). Read S4's local code in `P/compositions/s04-recall.html` and copy it.
- **The viewer's turn (11g to 11j)** is what the lesson is for:
  - F-sing static for all 8.0 s of `turn`;
  - both hosts still, turned to the guide, idle with no arcs and never `listen`;
  - the head sweeping the chrome pair at the siren's own 6.0 s, then resting and fading
    (403.025 to 405.025);
  - nothing counting, timing, listening or rewarding.
  Build it exactly as boarded. Hand the director a 60 fps clip from 391.225 to 406.5: the pair
  becoming one, the push, `breathe`, the turn and the pull out.
- **The camera:** two pushes and one pull, each a dolly with the room's layers parting (HANDOFFS
  § Camera moves): 340.91, 391.85 and 405.025. Nothing lands inside any of them. Hand a 60 fps
  clip of each.
- **What the first two critic rounds found** in groups A and B. Do not repeat it:
  - nothing appears at full alpha on a cut, or before what it belongs to exists;
  - a panel never stands empty: the care card lands with its content as it lands (10c);
  - a drawn flicker or shimmer samples cleanly at 30 and at 60 fps, at most 9 a second
    (LEAD-ANSWERS 150);
  - no hard-edged plate: use `L.plate`, never a local dark rectangle;
  - no edge runs within 5 px of another, tangent to it;
  - holds inside speech get a motion tied to the word being said. The long stretches are yours to
    watch: the six rings (10d, "a ring is always drawing"), the doctor lines with their reading
    lines (11k) and the branches (11l, 11m);
  - large type in the world is shown and hidden through `L.show`, with `L.typeLayer` re-laid when
    it shows. Prove seek order at a mid-push time as well as at a still one.
- **The hosts:** at 300 in the corners from 308.90, as § The hosts' performances places them.
  Place every pass as PASSES.md says. Tavi rests her look on the guide in 10d and turns to the
  card each time a ring fills (LEAD-ANSWERS 92).
- **The kit** may change under you: group B's fix pass is changing `marks.js` (`L.plate`'s
  feathered edge) and `range.js`. Use the kit's calls as they are; their changes reach you through
  the kit. What the kit lacks, you build locally and report, as the common brief says.
- **`tools/merc-tags.py`** writes into every scene file when it is run without `--check` and
  without a scene id. Run it only with your scene ids: `python3 -I tools/merc-tags.py s10-sing`
  (and `--check`).
