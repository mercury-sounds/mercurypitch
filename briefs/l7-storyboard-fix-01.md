# Brief: Lesson 7's storyboard v2 (the fix round after critic 01)

S = /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P7 = $S/l7film (this film)
P6 = $S/l6film (Lesson 6's film: read only)
SERIES = $S/series-main/docs/plans/find-your-pitch (read only)
SKILL_DIR = /home/user/mercurypitch/.claude/worktrees/fix/.claude/skills/motion-designer (read only)
PY = $S/l5film/.venv/bin/python (run it with -I; install nothing)

## What this round does
Storyboard critic 01 read v1 and asked for ONE MORE PASS: `P7/review/storyboard-01/REPORT.md`,
with its list of silent gaps in `P7/review/storyboard-01/work/silent-gaps.txt`. The director's
calls on it are `P7/LEAD-ANSWERS.md` § "Calls on storyboard critic 01", calls 56 to 76. Calls 41
to 55 stand, except 53, which call 71 replaces. Make every call into storyboard v2.

The owner allows two storyboard rounds. Critic 02 is the last, and it reads v2 against critic
01's report, so v2 must leave nothing for a third round.

## Write
- `STORYBOARD.md` as v2: change the header, and add a short table at the top of what changed,
  call by call. `HANDOFFS.md` to match. DECISIONS.md from 88. NOTES.md kept current.
- **`tools/board-geom.py` and `tools/board-sweep.py` (call 46)**, from HANDOFFS and the rows.
  Read Lesson 6's two (P6/tools) first and keep their interfaces (`--dump`, `--tight`).
  - `board-geom.py`: every type box measured from the font files, every stroke, the floor and
    the margins. Every still, and **every move and pulse sampled at 60 fps** (call 58): 12 px
    clearance, a plate as its box plus 4 px, type inside x 120 to 1800, nothing under 30 px,
    essential labels at 48 px (call 72).
  - `board-sweep.py`: every landing against the 0.4 s rule; no landing inside a move of 2.2 s
    or less; at most 20 words outside the cards; and **every gap of 0.3 s or more outside the
    pauses with the event that covers it** (call 59), with the total and the longest left.
- FACTS.md: only the picture notes call 65 names. No source fact changes.
- `KIT-HYGIENE.md`, only if a call adds a kit need; `tools/CHANGES.md` for any tool you change.

## Keep
- The script's words, sounds and cues are locked, and so is the board clock
  (`tools/board-cues.json`). Key every new event to a cue or a word.
- Every rule of the first brief (`$S/briefs/l7-storyboard.md` § "The series' rules").

## Rules
- Write only in P7. No rendering beyond `check` on the root (if `assets/scenes.js` or the root
  change) and any still you need to place an object. Every heavy job goes through `$S/bin/heavy`,
  one at a time.
- No voice, music, image or video service. Never production. No attribution, emojis or model
  names in any file. Do not commit or push.
- Disk is short (about 2.6 GB free, shared): keep your new files under 100 MB.
- Keep NOTES.md current, so that a restart can resume from the files.

## Hand back
- The documents' paths.
- A table of calls 56 to 76: what changed, and in which rows.
- The checks' numbers:
  - the least clearance, in motion and still;
  - the least landing gap;
  - the holds outside pauses, as a total and the longest;
  - the most words standing outside the cards;
  - the frame fill of every feature beat.
- Anything a call asked that the board could not do, and why.
- Questions for the director, each with your recommendation.
