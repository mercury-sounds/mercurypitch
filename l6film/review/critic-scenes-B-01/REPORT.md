# Critic report: scene group B (s05-shape, s06-far, s07-slide), component round 01

**Verdict: REVISE (ONE MORE PASS).** The build is exact: every position, landing and cut I tested on pixels matches the board. What fails is what a viewer sees: an 18 s empty right panel in chapter 2, a signature whose payoff is at full gold for a quarter of a second, and chapter 3 frozen at three times the budget.

Inputs and limits:
- I judged the three 60 fps lab clips (voice only), my own frames from them, and 40 stills I rendered from the current source.
- Those renders went through a copy of `tools/lab.mjs` rooted in my work folder, so nothing else in P was written.
- The coordinator's two mid-task spec facts were used as facts; no opinion about fixes reached me.
- I did not write `REPORT.md` (my harness bars report files): save this text verbatim.
- This runs past the 450-word component limit because the brief asks for everything in one round, over 2 min 33 s of film.

## Shots as read (scene time)

- **S5**
  - 0–2.3: full-frame type over the dimmed staircase.
  - 2.3–4.4: static wide shot; stairs sink, line draws.
  - 4.4–5.6: object grow to 1.2x (a flat scale, no parallax, as boarded).
  - 5.6–39.2: one static wide shot; legends, six marks, "contour", the trace, "how far?" accumulate.
- **S6**
  - 0–2.3: card.
  - 2.4–3.6: object shrink to upper left; hosts shrink in place.
  - 3.6–17.4: static.
  - 17.4–25.4: slow 6 % push, reads as near-static.
  - 25.6–27.1: hold with ring timer.
  - 27.5–28.7: pull out, bokeh brightens (reads as a pull).
  - 28.7–54.4: static; three measured pairs, numbers travel, ladder.
- **S7**
  - 0–2.3: card.
  - 2.4–3.4: object grow to the tall chart.
  - 3.4–15.9: static; letters, what-if arrows, predict.
  - 15.9–20.1: lift, 2 s hover, slide +4.
  - 26–33.4: answer, arrows, "+4".
  - 33.8–36.2: slide −7.
  - 40.9–52: "transpose", the switch.
  - 52.5–54.7: two quick visits.
  - To 59.7: names light, last label.
- All four cuts are continuous holds of the same picture.

## Problems, ranked

1. **S6 12.4–30.3, right 38 % of the frame: empty for 18 s, through the listen.**
   - The specimen's "dim" rows measure 0–4 levels (of 255) above the ground, so the third place the board promises is invisible.
   - The subject (two bands) is 870 px, 45 % of the width; only "How many big jumps?" stands over a blank panel.
   - Fix: keep the empty specimen rows at 100 % (band 2's empty rows are visible at that level). Set the question large in the panel's middle (serif italic about 72 px, two lines, ring under it), and switch it in place on "One."

2. **S7 signature 2, 19.5–20.1 and 35.6–36.3: the numbers' gold is a blink under a letter wave.**
   - Up four: gold visible 19.55–20.05, at 90 % or more for 0.25 s; the letters flip 19.55–19.90 in the same window.
   - Down seven: gold 35.65–36.17. The first letter's 1.2 pulse runs 35.83–36.27 while letters 4–7 are still flipping (the seventh at 35.97–36.02), so three events share 0.5 s.
   - "Every interval" (31.4–32.2): all six are gold together for 0.15 s.
   - On mute a viewer sees letters change and a yellow flicker.
   - Fix: gold up as the line settles, hold through the wave plus 0.8 s (1.3 s or more in all), then 0.3 s back. In 7h start the "A" pulse after the seventh letter opens (36.1 or later), or turn all seven together as the visits do. Hold the "every interval" gold to the end of "same." (32.9).

3. **Frozen time: S7 6.0 s in 59.7 s (3.0 s per 30 s), S6 3.4 s (1.9), S5 1.6 s (1.2); longest 0.4 s.**
   - None of it falls in a scripted pause; in S7, 3.2 s falls while Merc is speaking. A host talking at 240 px does not register as motion.
   - Worst stretch: S7 28.5–33.0, the explanation itself, with 1.3 s frozen.
   - Fix for S7: raise the seven arrows one per 0.28 s across "Every note moved by the same" (27.35–29.3); light four rows up the last arrow on "semitones"; stretch the gold run as in item 2.
   - Fix for S5: on "chart" (5.84) sweep the rows bottom to top (5.6–8.4 is 2.8 s of talk only); on "from each note to the next" (25.4–26.6) brighten the six stretches in turn.

4. **Chapter cards 02 and 03, 0.4–2.2: dimmed strokes read through the title.**
   - S6: the 25 % tune line strikes through "How far" at x-height, and a bead sits behind the "i".
   - S7: the specimen's measure stands as a vertical bar between "whole" and "tune".
   - The clearance tool now skips the card layer, so no check sees this.
   - Fix: under a card take strokes (line, beads, measure) to about 10 % and keep the rows at 25 %.

5. **S6 17.4–25.4: the push is subliminal.**
   - The bands' corners travel 26–35 px in 8 s (3–4 px/s), under the board's own 8 px/s floor.
   - Parallax is real (bokeh about 2.4 times the chart) but the bokeh is 2–6 levels over ground.
   - The frame-fixed question ends 28 px off the specimen's left edge.
   - Fix: push to about 1.12 about the bands' centre, or accept it as a still and say so.

## Small ones

- **Seek-order pixels.**
  - S7 59.0 rendered after 19.6 and 35.92, against rendered first: 3,957 px differ, 198 by 16 or more, max 68, all on the line's and beads' edges; centroids identical.
  - S6 54.2 against the builder's still: 581 px, max 15.
  - The same edge flicker shows against S8's first still as it stood at 13:35: 151 px.
  - S5 is identical. Values are deterministic; rasterisation is not.
- **S5 "how far?"**
  - Left edge 354 against 361 and 361 for the two labels above.
  - Its gap to the measure's ticks is 13 px, not the 24 HANDOFFS states.
- **S7 41.2: definition before it is said.** "every note moved / by the same interval" lands at full ink 3 s before the voice reaches it; stand it at ink-2 and light it on "every" and "by".
- **Card title fade.** It reaches 95 % in 0.28 s on an eased curve (level 0.79 at the midpoint); this is the kit's.
- **S6 45.27–45.87: "−1" route.** It covers about 1,200 px in 0.6 s and strobes at peak; give it 0.8 s.
- **S6 42.0–42.2: bead copy.** The E copy passes over bead 4.
- **Beads at the band edges.** They ride the top row of band 1 (4 px over) and of the chart on E (5 px over).
- **S7 switch.** After the flip "Letters" is unlit but the letters still show, so it reads as a legend, not a switch.

## Measured, and passing

- **Cuts** (last frame against first):
  - S4→S5: 39 px differ by 24 or more (0.0019 %).
  - S5→S6: 132 px.
  - S6→S7: 133 px, hosts and encoder only.
  - S7's last frame holds everything HANDOFFS lists for the B-to-C cut; beads within 1 px.
- **Landings:** 49 timed from the clips, all within 0.03 s of their word; the 0.2 s fades are linear (0.47–0.61 at midpoint); no pair under 0.4 s.
- **Rendered clearances:** all 12 px or more. Tightest: 12 px ("A" at its pulse over bead 1; names over numbers; "you" over strip 2; the check to its pill).
- **Contrast:** 7.0:1 or more everywhere ("higher" is the lowest).
- **Hosts:** feet at x 110/1800 at 300 and 100/1818 at 240; arcs only on the speaker.
- **Tools:** clock-lint, board-geom and board-sweep report 0 failures on the current text.

## Needs a person

- **Sound.** The clips carry no sung tune (4–8 s of silence under `shape`, `lines-c`, `line-e`, `line-a`), so bead-to-note sync is judged against the cue clock only.
- **Phone legibility.** 30 px ink-2 syllables and chips, and hosts 108 px wide for four minutes.
- **Host listen pose.** It holds one eye shut for about a second or more (S5 2.7–3.5), which reads as a wink on every line; this is the hosts' pass, not group B's.
- **Gold against chrome** for colour-vision deficiency.
- **One visual grammar.** Whether 2.5 minutes of one static chart holds attention; that is a board call.

Scratch work: `/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6film/review/critic-scenes-B-01/work/` (measure runs in `m05`, `m06`, `m07`; frame-exact sheets in `d/`; seek-order renders in `det/`).

**ONE MORE PASS**
