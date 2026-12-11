# film-draft-02 progress (brief: briefs/l6-film-draft-02.md)

Scripts for this run: $S/l6-draft02-bin/ (copies of l6-draft01-bin with new paths).
- start: disk 4.1 GB free. Reading tools for step 0.
- step 0: facts-check 35 ok. mix.py STOPPED in sound-kit.mjs: "compositions/s06-far.html:104 no longer evaluates in node (moves is not defined)". Nothing written (assets/audio still 13:14 sound step mix, examples -21). Cause: fix round's layerRig (s06 l.101-104, 13:58) has nested `const t0`; resolver takes it for pairOn's (l.39) parameter t0. Not fixed (brief). Plan: continue with old full.wav; diagnose with a temp-root copy later.
- step 1: gen-root MIX=full ok, scenes+scenes.js unchanged (scenes-before.sha256); merc-tags 62 tags 0 stale 0 problems; check 0 errors, 34 warnings (lint), contrast 93 passed.
- step 2: render via /tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad/l6-draft02-bin/render.sh (extract cache on /dev/shm/hf-extract-l6-draft02 for disk; removed after). Logs review/film-02/render.log, render.exit, disk.log.
- step 0 diagnosis (throwaway copy, --print, removed): the same nested `const t0 = moves[0].at` in the per-layer rig in s05 l.84, s06 l.104, s07 l.139, s08 l.187, s09 l.100. With only those renamed in a copy, sound-kit reads all 21 sounds + title chime IDENTICAL to the 13:12 kit-sound.json (kit-before/after.txt in l6-draft02-bin). Tool-read limit, not a sound/picture difference. captions 139 (34 sound), chapters 12: ok. sound-measure not run (audio unchanged).
- render started (background) ~ see render.start.
- prepared (render running): $B/post.sh steps probe|mux|frame0|measure|cuts|sync|sheets; film-cuts-l6.py (s04 hosts now Merc+Tavi Corners); film-compare-l6.py (L6 hosts; no L5 type steps/collisions/hops).
- render done: EXIT=0
- probe 15947 fr 531.567 s; mux -> film-draft-02-full.mp4 (aac 192k, 531.54 s): -16.1 LUFS, LRA 5.1, -1.5 dBTP; HF track -16.9. frame0 not blank: mean |dluma| 1.40, 0.007% px>24 (frame0/f0-vs-snapshot.jpg), snapshot added 0 cache entries. Next: measure.
- measure done (film-02-measure, --every 2, on -full.mp4): holds 27.8 s (1.6/30 s), longest 0.4; 78 events (20 in summary); -16.1 LUFS, 5.1 LU, -1.5 dBTP. film-events done. Next: cuts.
- cuts done: all 13 hold (notes.json; cut 3 now Merc+Tavi landed, top-bead shading step gone).
- sync: 117 lights found, -156.1..+12.1 ms (median +3.1), 1 flag: swapped-q 1 471.795 -156.1. By region (sync/hosts-masked.txt, cells.txt): bead x 288-480 y 576-700 lights on a square ramp from +11..+16 ms over ~185 ms; the early pixels are the hosts' boxes (Merc x96 jumps at -28 ms, Tavi x1728-1919 from -95 ms). Not a fault. Draft-01's three sing-d flags gone.
- sheets done (contact-sheet.jpg 4480x3420 every 2 s; small 2000x1008 every 6 s). Next: COMPARE.
- COMPARE.md done (film-compare-l6.py, compare/notes.json). Remaining: cleanup, hand-back.
- cleanup: frame0/snap and look images removed; shm cache gone; default cache 0 added; scenes unchanged. DONE; hand-back sent.
