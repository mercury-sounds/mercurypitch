# Brief: Lesson 6's film, group A's polish pass (s01 to s03), after its last critic round

Group A's second and last critic round said SHIP and listed five small problems. The lead's
call 118 says what changes. No critic round follows: the owner looks at the film next, so make
each change exact and prove it yourself.

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l6film

## Read, lean (the model budget is tight: read what you need, not everything)
- `P/LEAD-ANSWERS.md` call 118 (and 104, 110 and 117 for the background).
- `P/review/critic-scenes-A-02/REPORT.md`, with its crops in that folder's `work/crops/`.
- The last sections of `P/lab/s01-cold-open/BUILD-NOTES.md`, `s02-title/` and `s03-promise/`
  (group A's fix round): how each scene and `L.approach` stand now, and how they were proven.
- `$S/briefs/l6-film-scenes-common.md`: the rules and the Prove section.

## What you may change
- `P/compositions/s01-cold-open.html`, `s02-title.html` and `s03-promise.html`, and their labs.
- `L.approach` in `P/assets/lib/frames.js`, for the sphere only. Check which scenes call it, and
  show that S2's opening still meets the sphere it inherits.
- Nothing else in the kit. If the ghost line cannot be clipped in S1 alone, leave it for the kit
  pass and say so.
- Do not edit `P/HANDOFFS.md`, `P/STORYBOARD.md` or the board tools: group B's fix round is
  editing them now. Instead, list every doc and board change your work needs, under a heading
  "For the kit pass" at the end of `P/lab/s01-cold-open/BUILD-NOTES.md`: the kicker's row text
  and place, its landing, and the new times. Also log your kit change in `P/tools/CHANGES.md`.

## Prove what changed
- **The pass:**
  - stills at 40.28, 40.33, 40.40 and 40.50, showing the specular crisp to r 900;
  - the frame's mean luma through the pass, which still rises on every frame (round 02 measured
    27.1 at 39.933 to 42.9 at 40.683), and the first frame's change;
  - a fresh 60 fps clip of the pass, with measure.py on it.
- **The kicker:**
  - stills at 14.75, 17.70, 22.72 and its exit;
  - `tools/clearance.mjs` on S1, with 0 failures;
  - its contrast at its settled time.
- **S2:** frame-exact stills from 40.95 to 41.05, with the notes clear of the sphere.
- **S3:** crops at 51.96 and 52.60, with the arrow's measured gap to each bead.
- **The ghost line:** a crop at 37.4 of rings 1 and 7, if it was done here.
- **Clips and checks:**
  - fresh 30 and 60 fps clips of S1, S2 and S3;
  - clearance 0 on all three;
  - the root check: 0 errors;
  - clock-lint: silent;
  - merc-tags `--check`: current;
  - `CUTS.md` S1 to S2 and S3 to S4, unchanged within the last round's numbers.

## Rules
- Every heavy job goes through `$S/bin/heavy`.
  - Lesson 5's final render will hold both slots for an hour or more, some time after about
    04:00 UTC, so start your renders early.
  - Run long jobs in the background and wait for them, rather than polling.
  - Keep BUILD-NOTES.md current as you go, so the work can resume.
- Disk is shared and about 5 GB is free. Never delete anything you did not make.
- No voice, image, video or music service. Never production. No commits or pushes. No
  attribution, emojis or model names in any file.

## Hand back
- Each item of 118 with its numbers and the paths of its stills and clips.
- The "For the kit pass" list.
