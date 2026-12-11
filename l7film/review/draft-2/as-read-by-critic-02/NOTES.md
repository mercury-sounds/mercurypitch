# Notes: Lesson 7 film (so a restart can resume)

Briefs: `briefs/l7-preproduction.md` in the session scratchpad, then the coordinator's message for
draft 2 (the director's calls are `LEAD-ANSWERS.md`; the critic's round is
`review/script-01/REPORT.md`). S = the scratchpad, P7 = `$S/l7film` (this project), P6 =
`$S/l6film` (the model, read only), P5 = `$S/l5film` (its `.venv` and `models/` are used by path,
read only). The series documents are read in `$S/series-main` (origin/main `d6394254e`,
2 December 2026); the lesson page's code is read with `git show d6394254e:<path>` in the
repository (read only). Nothing outside P7 was written. No voice, music, image or video service
was called; nothing was rendered; nothing was committed.

## State: script draft 2 is accepted and locked for script critic 02 (3 December 2026)

The script stands at **9:03.6** on the scratch clock (543.575 s; 75 lines, 1,008 words: Merc 56
lines, Tavi 19), under the locked script's ceiling of 9:04 (LEAD-ANSWERS 25). Draft 2 was
accepted with one line restored, b21, the voiced definition of the comfortable middle
("tessitura"). Next: the critic's round 02 reads it. Do nothing more until then. No storyboard,
no sound, no picture.

Of DECISIONS 6's reserve cuts, one stands: cut 1 (Tavi's o9 and "It can move."), and it stays
cut. Cut 2 (b21) was taken in draft 2 and undone by call 25. Cut 3 (chapter 2's predict) was
never needed. DECISIONS 6 and 53 say what is left.

## Steps

- [x] 1. Scaffold (03:01 UTC), `tools/CHANGES.md`, `FACTS.md`, `BRIEF.md`, `script.json` draft 1,
  the scratch clock (8:53.7), `DECISIONS.md` 1 to 37 and Q1 to Q9, `check` at 0 errors. Handed
  back. Draft 1 as it stood is in `review/draft-1/`.
- [x] 2. Draft 2. `review/draft-2/build-script.py` built `script.json` from the calls
  (**`script.json` is the source: edit it directly from here**). Ids are draft 1's; new lines
  take a letter; dropped ids (b9, b10, b18, b21, b23, o9) are not reused.
- [x] 3. The scratch clock again, four runs of `cues.py` through `$S/bin/heavy`
  (`review/draft-2/cues-run-*.log`): 9:11.6; 9:00.4 and 8:57.7 (a working version that took the
  reserve's third cut out of order: undone); 8:57.2. Stale takes of dropped lines removed.
- [x] 4. Tools: `gen-root.py` (s04 on `act1`, s05 on `o3`, s11 on `b34`), `script-draft.py`
  (draft 2's pictures; every time from `cues.json`; by `review/draft-2/pictures.py`),
  `script-md.py` (header), `facts-check.py` (new sounds, 79 checks, the director's rules).
- [x] 5. `SCRIPT.md` and `SCRIPT-DRAFT.md` regenerated (its footer from the clock).
- [x] 6. `FACTS.md` (draft 2: 100 to 116 reworded, § 3 marks what is new or changed),
  `BRIEF.md` (D6 in place of "the owner allows 10"), `DECISIONS.md` (draft 2 notes under 3 to
  26; decisions 38 to 52), `tools/CHANGES.md`.
- [x] 7. `facts-check.py`: all 79 pass. `clock-lint.py`: silent. `check` through the heavy
  helper: 0 errors, 0 warnings (`review/draft-2/check.log`). Handed back (8:57.2; kept in
  `review/draft-2/as-accepted/`).
- [x] 8. Call 25: b21 restored after b20 in `script.json` (edited directly; the draft 2
  builder no longer reproduces it). One run of `cues.py` through the heavy helper
  (`review/draft-2/cues-run-5.log`), then `gen-root.py`, `script-md.py`, `script-draft.py`.
  `facts-check.py`: all 80 pass. `clock-lint.py`: silent. `check` through the heavy helper: 0
  errors, 0 warnings (`review/draft-2/check-2.log`). DECISIONS 53, FACTS (32, 100, 109),
  BRIEF (length) and `tools/CHANGES.md` updated.

## The clock by scene (the locked script)

| Scene | Starts | Length |
| ----- | ------ | ------ |
| s01-cold-open | 0:00.0 | 42.0 s |
| s02-title | 0:42.0 | 3.6 s |
| s03-promise | 0:45.6 | 12.6 s |
| s04-recall (card 01, then the recall) | 0:58.1 | 14.2 s |
| s05-siren (chapter 1) | 1:12.3 | 29.3 s |
| s06-sounds (chapter 2) | 1:41.6 | 62.4 s |
| s07-range (chapter 3) | 2:44.0 | 25.7 s |
| s08-middle (chapter 4; b21 at 3:50.2) | 3:09.7 | 64.7 s |
| s09-types (chapter 5) | 4:14.4 | 47.7 s |
| s10-sing | 5:02.1 | 34.6 s |
| s11-your-turn (the viewer's 8.0 s from 6:31.3) | 5:36.8 | 106.5 s |
| s12-recap (quiz; the rest card from 8:03.8; "Practise it" from 8:14.9) | 7:23.2 | 81.3 s |
| s13-next | 8:44.5 | 12.9 s |
| s14-end | 8:57.4 | 6.2 s |

## To run again

```bash
S=<the session scratchpad>; P5=$S/l5film; cd $S/l7film
export KOKORO_MODEL=$P5/models/kokoro-v1.0.onnx KOKORO_VOICES=$P5/models/voices-v1.0.bin
$S/bin/heavy $P5/.venv/bin/python tools/cues.py   # speaks only the lines whose words changed
MIX=voice python3 -I tools/gen-root.py && python3 -I tools/script-md.py && python3 -I tools/script-draft.py
python3 -I tools/facts-check.py                   # reads the page's code with git show d6394254e
HYPERFRAMES_SKIP_SKILLS=1 HYPERFRAMES_NO_TELEMETRY=1 $S/bin/heavy npx --yes hyperframes@0.8.97 check
```

A dropped line's takes stay in `assets/voice-kokoro/` and `assets/voice/` until removed by hand
(and its entry in `assets/voice-kokoro/_lines.json`). After any change to a line's words, a
sound's length or a scene's first cue, run all of the above. Keep the clock at or under 9:04.

## Size

About 70 MB: the scratch takes (twice), `assets/audio/voice.wav`, the fonts. The limit is 300 MB.
