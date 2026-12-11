# Ledger: Lesson 6's film

One row per critic round or run (the motion-designer skill, § 9). The critic rounds' reports are
under `review/` (storyboard-01 and -02, critic-kit-01 and -02, critic-scenes-A to -E, rounds 01
and 02, critic-F-01 and -02, film-01 to film-03), with the director's calls in `DECISIONS.md` and
`LEAD-ANSWERS.md`. This ledger starts at the final run.

| Round | Artifact | The findings | What changed | Numbers before and after |
| --- | --- | --- | --- | --- |
| final-run (3 and 4 December) | `renders/film-final-60.mp4`, 1080p60, measured, not reviewed by a critic | Call 148's six fixes (Part A). The six takes made on 3 December (b48 to o14) moved the clock after 469.24 s. S12's "+7" came 10.4 px from the upper line's leap; two S12 probe rows held scratch-clock times; verify found Tavi's 4 identical frames at 548.383 s (a real still in her `listen` pass, no fix). Every join carries a one-frame key-frame step, largest at 450.0 s. | The six imported and the film re-timed; the hosts' passes for S3 to S5 and S12 to S14 re-rendered on the final clock; S13's stopgap retired; S14's `-0.9` lead removed and Tavi's end a hop; the "+7" drifts 4 px as it leaves; the probe rows re-keyed. Rendered in 19 pieces and joined. Details in `tools/CHANGES.md`, `DELIVERY.md`. | Clock 562.105 s (562.117 s in the film), 33,727 frames. S12 clearance 1 failure to 0; S12 probe 63 to 65 of 65. Holds 0.7 per 30 s, longest 0.4 s, no final hold. -16.0 LUFS, -2.7 dBTP. Sync 117 of 117, -32.0 to +6.3 ms. Cuts 13 in place. |
