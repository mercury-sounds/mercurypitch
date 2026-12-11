# Component round 01: Lesson 7's film, scene group E (s12-recap, s13-next, s14-end)

Read `$S/briefs/l7-critic-common.md` first
(S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad).
It holds the round's rules, sources, standing rules and method. This brief adds your group's part.

## The artifact
The recap, the practise card, the tease and the end card, from the D-to-E matched cut at 451.36 to
the film's last frame at 549.435:
- `P/compositions/s12-recap.html`, `s13-next.html` and `s14-end.html`, loaded by the root
  `P/index.html` on the kit in `P/assets/lib/`.
- Each scene's lab folder `P/lab/<scene-id>/`:

  | Scene | Stills | 30 fps draft, with sound | 60 fps clips (film times) |
  | --- | --- | --- | --- |
  | s12 | `still-<t>.png`, `clip-still-<t>.png` | `draft-30fps.mp4` | `clip60-451.36-453.20.mp4` (the cut and the glide), `clip60-474.70-476.10.mp4` (the chart to the bar), `clip60-485.00-487.10.mp4` (the parting), `clip60-489.00-490.80.mp4` (Merc's hops) |
  | s13 | `still-<t>.png`, `clip-still-<t>.png` | `draft-30fps.mp4` | `clip60-529.80-531.50.mp4` (the carry across 530.545) |
  | s14 | `still-<t>.png` | `draft-30fps.mp4` | `clip60-542.80-544.40.mp4` (the shrink across 543.235) |

- These clips were encoded with x264 at crf 16, preset veryfast, which can shimmer at 1 px edges.
  Judge a 1 px edge on PNG frames, or on a clip you render at crf 10, preset slow.

Rows: STORYBOARD § "Recap, practise, next time, end [E]" (12a to 14).

## Judge in particular
- **The D-to-E matched cut (451.36):** S12's first frame (`lab/s12-recap/still-0.00.png`) against
  S11's last (`lab/s11-your-turn/still-110.46.png`) and HANDOFFS § The cuts.
  - Group D's last fix is still to come, so S11's side may still move. Say what you compared.
  - The clip of the cut starts at 451.36. Render S11's side yourself if you need it.
- **12a:** the guide's lines gliding into the recap's chart, and the noticing line and its answer
  leaving.
- **The three questions (12b to 12f), each over its drawing:** the hill, the slice, and the bar
  with its parting. Each answer stands under its question.
- **12e, the chart giving way to the bar (474.9 to 475.9):**
  - the field's strokes inside the bar's box go before the bar draws;
  - the bar never crosses a visible stroke;
  - the frame never dips. Count lit pixels yourself, frame by frame.
- **12g, the clean break:** it is boarded empty on purpose, and Merc's two hops carry it.
- **The rest card and the practise card (12h to 12j):**
  - the lines at ink-2, each lit as it is said;
  - the outlines, and the light runs round the cards and along their rules.
- **12k to 13a:** the address, the drift, the cards' leave, and the carry across the cut at
  530.545.
- **S13 (13a, 13b):**
  - the four dots landing on the grid's claps, and the numbers;
  - the tease line, the claps and the dashed row;
  - Lesson 8's hook, and its leave;
  - the shrink and the lockup's wipe across the cut at 543.235.
- **S14, the end card:**
  - the clear zone (x 80 to 1100, y 460 to 880) carries none of the scene's type, drawings or
    glow;
  - the type is frame-fixed, and the room and the grid ride the 3 % zoom;
  - the card stands complete for 5.0 s, the one hold the bar allows;
  - the hosts' end moves.
- **The hosts:** their placing, their passes, who looks where, and every voiced line with its
  speaker on screen.
- **HANDOFFS § Provisional values in these scenes:** the one 520 px bar of 12e and its parting,
  and the four dots' flight from S12 to S13. Confirm or reject each, with its measure.
- **Facts:** every string on screen (the address, the free line, Lesson 8's hook) against
  `P/FACTS.md`.

## Your report
`P/review/critic-scenes-E-01/REPORT.md`. If you cannot write files, return the whole report as your
final text. End with **SHIP** or **ONE MORE PASS**. Another critic may be judging another group at
the same time.
