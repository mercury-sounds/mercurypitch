# Brief: Lesson 6's film, group B's polish pass (s05-shape, s07-slide), after its last critic round

Group B's second and last critic round left three things. The lead's call 121 says which two
change now. No critic round follows: the owner looks at the film next, so make each change exact
and prove it yourself.

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P = $S/l6film

## Read, lean (the model budget is tight: read what you need, not everything)
- `P/LEAD-ANSWERS.md`: call 121, and 114 and 116 for the background.
- `P/review/critic-scenes-B-02/REPORT.md`: its problems 2 and 3.
- The last sections of `P/lab/s05-shape/BUILD-NOTES.md` and `P/lab/s07-slide/BUILD-NOTES.md`
  (group B's fix round): how the cards' levels and the arrows and "+4" are built now, and how
  they were proven (group B's lab scripts, such as `probe.mjs`, `render-b.sh` and `cut-b.sh`).

## The changes
1. **S7's card:** the measure and its ticks stand at 0 under the card, then come back as the
   other strokes do when the card leaves.
2. **S5's card:** the lit blocks drop to the rims' 10 % under the card. Nothing crosses "The" or
   any other word of the title.
3. **S7's "+4"** lands with the counted rows on "semitones" (29.78), 0.4 s or more after the
   seventh arrow. Keep its place.

## What you may change
- `P/compositions/s05-shape.html` and `s07-slide.html`, and their labs.
- Nothing in the kit.
- Do not edit `P/HANDOFFS.md`, `P/STORYBOARD.md` or the board tools. Group C's builder is editing
  them now. Instead, list every doc and board change your work needs under a heading "For the kit
  pass" at the end of `P/lab/s07-slide/BUILD-NOTES.md`. For example: the card rule's new clause in
  STORYBOARD § Type, "+4"'s new time in rows 7e and 7f, and board-sweep's landing.

## Prove what changed
- **Cards:** stills of each card at 0.4, 1.2 and 2.0, with the measured level of every stroke that
  crosses the title's ink box, against the ground: 0 now. Show the same three stills for S6
  unchanged.
- **"+4":** frame-exact stills from 29.2 to 29.9, and the gap in time to the seventh arrow.
- **Clips:** fresh 60 and 30 fps clips of S5 and S7, with measure.py on the 60 fps ones.
- **Checks:**
  - the probe, updated for the new levels;
  - `tools/clearance.mjs`: 0 failures on S5 and S7;
  - contrast;
  - the root check: 0 errors;
  - clock-lint: silent;
  - merc-tags `--check`;
  - the cuts S4 to S5, S6 to S7 and S7 to S8: unchanged within the last round's numbers.

## Rules
- Every heavy job goes through `$S/bin/heavy`.
  - Lesson 5's final render will hold both slots for an hour or more, some time after about
    05:00 UTC, so start your renders early.
  - Run long jobs in the background and wait for them, rather than polling.
  - Keep BUILD-NOTES.md current as you go, so the work can resume.
- Back up every file before you change it, into `$S/l6-pre-B-polish/`.
- Disk is shared and about 4.5 GB is free. Keep it lean, and never delete anything you did not
  make.
- No voice, image, video or music service. Never production. No commits or pushes. No
  attribution, emojis or model names in any file.

## Hand back
- Each change, with its numbers and the paths of its stills and clips.
- The "For the kit pass" list.
