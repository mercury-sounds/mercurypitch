# Probe: s02-title

Written by `lab/s01-cold-open/probe.mjs` from `lab/s02-title/probe-checks.js` (Chromium with the film's fonts; scenes loaded: s02-title). Each row is a scene seeked to a scene time, a value read from the DOM in screen px after every layer's transform, and the HANDOFFS or board value it must match within the tolerance (2 px unless given).

**23 of 23 pass.**

| At | Check | Measured | Wanted | Tol | Pass |
| - | - | - | - | - | - |
| 0 | the first frame: the pass's sphere full over the frame (its layer's and its body's alpha, centre, radius); the kit's flat field off, the title bead and the type not yet shown | 1 1 960.0, 540.0, 1200.0 | 0 none 0 | 1 1 960.0, 540.0, 1200.0 | 0 none 0 | 2 | yes |
| 0 | the room stands at F-start under the title (s, ox, oy) | 1.5, -300.0, -215.0 | 1.5, -300.0, -215.0 | 2 | yes |
| 0 | the sphere every 1/60 s of its 0.46 s (28 frames): its radius falls on every frame (first, last; the largest step up); its alpha (least); frames with the flat field drawn | 1200, 22.7; -0.22; 1.000; 0 | 1200, about 23; < 0; 1.000; 0 | 2 | yes |
| 0.44 | its last frame: the chart's own bead alone (the shaded ball handed back below r 30), on the title bead's rest: distance (px), radius against 22 x the zoom | none 0.01 22.73 / 22.68 | none, < 1, within 0.5 | 2 | yes |
| 0.46 | ... the next frame the title's own bead stands on that rest (the same L.bead, r 22): its distance from the rest (px), the radius step, the sphere off; the rest's own ride on the staff over that frame (px) | 0.00 -0.06 0; 1.05 | < 0.05, within 0.5, 0 | 2 | yes |
| 0 | the notes' hops start (scene s) against the sphere's end; the sphere's layer is over the staff's and the notes' | -0.25 -0.16 -0.07 0.02 0.11 / 0.46; true | the sphere painted after them | 2 | yes |
| 0.5 | title + 0.50: the field closed into the title bead on its rest, (1060, 640) under the 4 % zoom: distance (px) | 0 | 0 | 1 | yes |
| 0.5 | ... its radius (22 x the zoom) | 22.65 | 22.65 | 0.5 | yes |
| 1.6 | "Intervals" serif italic 170, centred, baseline 330; "the distance between notes" 84, baseline 440 | 960.0, 330.0, 170.0, 960.0, 440.0, 84.0 | 960, 330, 170, 960, 440, 84 | 2 | yes |
| 1.6 | "LESSON 06" mono 30, baseline 150; "Find Your Pitch" Outfit 48, baseline 510; the subtitle's width | LESSON 06 150.0, 30.0 | Find Your Pitch 510.0, 48.0 | 787 | LESSON 06 150.0, 30.0 | Find Your Pitch 510.0, 48.0 | 787 by the font (HANDOFFS says "about 870") | 2 | yes |
| 1.6 | the five notes in (their groups at 1) | 1.000 1.000 1.000 1.000 1.000 | 1.000 1.000 1.000 1.000 1.000 | 2 | yes |
| 1.8 | note 3 bobs 8 px on a 1.2 s cycle: least and most | -4.00 to 4.00 | -4 to 4 | 2 | yes |
| 2.42 | the rows under the title: 0 at title + 2.42, half at + 2.57, full at + 2.72, + 2.75 and the cut | 0.00 0.50 1.00 1.00 1.00 | 0.00 0.50 1.00 1.00 1.00 | 2 | yes |
| 2.59 | the type leaving: alpha linear (half at half its 0.34 s), in its own composited layer | 0.50 css | 0.50 css | 2 | yes |
| 2.42 | from the type's exit to the cut, every 1/60 s: each note keeps its bob on the staff (worst distance from the bob alone, px: the type's 60 px rise is not theirs) | 0 | 0 | 0.02 | yes |
| 2.72 | the notes' alpha, the staff's, the type's at title + 2.59, 2.72, 3.02, 3.32: the notes stand while the type leaves and fade with the staff (film 44.95 to 45.55) | 1.000 1.000 0.50 | 1.000 1.000 0.12 | 0.500 0.500 0.00 | 0.000 0.000 0.00 | 1.000 1.000 0.50 | 1.000 1.000 0.12 | 0.500 0.500 0.00 | 0.000 0.000 0.00 | 2 | yes |
| 2.72 | the rows' left edge at F-start: masked from alpha 0 at the panel's edge to 1 (screen x, the feather's width, its two stops' alpha) | 210.0, 330.0, 120.0 0 1 | 210.0, 330.0, 120.0 0 1 | 2 | yes |
| 2.72 | the flight lifts out of the staff through its upper lines (frames on a line while rising, the staff's alpha at the last) | 4 frames, 0.99 | leaves upward from its own line | 2 | yes |
| 2.72 | the flight's way down to (330, 700): the staff's alpha wherever the bead crosses a staff line (largest) | 0.006 at title + 3.29 | <= 0.25 | 2 | yes |
| 2.72 | ... and the type's alpha wherever the bead crosses a line of the title's type (largest) | 0.000 | <= 0.25 | 2 | yes |
| 2.72 | ... and the notes' alpha wherever the bead overlaps a note's box (largest), and its least clearance from a note above 25 % alpha (px) | 0.000; 40.9 | <= 0.25 | 2 | yes |
| 3.6 | S2's end: the bead on its flight (L.TITLE.flight at the cut): distance (px), and its radius | 0.00 23.8 | 0.00 23.8 | 2 | yes |
| 3.6 | ... the type, the notes and the staff gone (their alpha): the bead and the rows alone cross the cut | 0 0.000 0.00 | 0 0.000 0.00 | 2 | yes |
