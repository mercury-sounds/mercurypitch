# film-draft-01 progress (brief: briefs/l6-film-draft-01.md)

- gen-root (MIX=full): dry run in a copy first; then run. Scene files unchanged (sha256 in scenes-before.sha256), scenes.js unchanged, index.html now plays assets/audio/full.wav.
- merc-tags --check: 54 tags, 0 stale, 0 problems.
- check: 0 errors, 28 warnings (lint), runtime/layout/contrast 0 errors (88/88 contrast). review/film-01/check.json
- render: started via /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6-draft01-bin/render.sh (heavy heavy, draft, 30 fps, 2 workers, --strict); log review/film-01/render.log, exit in render.exit; cache entries before/added in cache-*.txt (removed after).
- render started 15:58 UTC; extract cache grew to 2.5 GB (disk free ~1.7 GB during the render). Post steps scripted in /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6-draft01-bin/post.sh (probe, frame0, measure, cuts, sync, sheets); cuts via a copy of tools/film-cuts.py with Lesson 6's hosts/matched boxes (/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6-draft01-bin/film-cuts-l6.py).
- render done 16:16 UTC, exit 0; 27 cache entries removed (all its own); chrome's deleted temp files took disk to ~0.75 GB free near the end.
- probe: 15947 frames at 30 fps, 531.567 s (video and audio). frame 0 against snapshot at 0: not blank, matches (mean luma diff 1.44, 0.008% px > 24); frame0/f0-vs-snapshot.jpg. Next: post.sh measure, cuts, sync, sheets.
- measure done (review/film-01-measure, --every 2), film-events done; holds by scene + 0.3 s holds with words: review/film-01/holds-by-scene.md. Sheets done. Next: cuts, sync.
- cuts: review/film-01/cuts/cuts.md (13 cuts, all hold their HANDOFFS rows; notes.json gives each verdict; crops in cuts/crops/).
- sync: review/film-01/sync/film-draft-01.md: 117 lights, 4 over 33 ms (sing-d 2,9 -65.1; 4,11 -35.6; 5,12 -33.4; swapped-q 1 -156.9). Per-cell levels in sync/cells.txt: each note's own stretch or bead lights at its onset; the early pixels are other things (the hosts for swapped-q 1; other stretches of the guide for sing-d). Frame strips in sync/frames/.
- loudness: render -16.9 LUFS, LRA 5.2, -1.5 dBTP; full.wav -16.0 LUFS; the render's track is a uniform 0.85 dB below full.wav, no lag.
- extract cache: empty after (27 entries of the render removed; the snapshot added none).
- DONE; hand-back sent.
