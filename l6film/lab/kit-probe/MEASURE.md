# measure.py on every kit clip

Written by `lab/kit-src/measure.sh` (LEAD-ANSWERS 71): the motion-designer skill's `measure.py render` on each clip; its full summary is in the clip's `measure-<clip>/summary.md`. A lab page is not a scene: its static stretches (a module standing finished while nothing else is drawn) are not the film's holds, so each row says what the clip shows and its holds are read against that.

| Clip | fps | Length | Holds inside (longest) | Low-motion runs (largest change) | Single-frame events |
| - | - | - | - | - | - |
| `lab/kit-lift/clip.mp4` | 60.00 | 8.000 s | 1.8 s (6.8 s per 30 s), longest 1.1 s. | 0.00 s +0.6 s (8); 1.90 s +1.2 s (13); 4.40 s +0.3 s (54); 5.00 s +0.3 s (54); 6.80 s +1.1 s (240) | 1.900 s jump; 3.200 s pop; 3.600 s jump |
| `lab/kit-open/clip.mp4` | 60.00 | 5.800 s | 0.5 s (2.6 s per 30 s), longest 0.5 s. | 0.00 s +0.5 s (9); 2.30 s +1.4 s (70); 4.60 s +0.3 s (202); 5.00 s +0.5 s (198) | 1.317 s jump; 4.917 s jump |
| `lab/kit-coldopen/clip-0.70.mp4` | 60.00 | 3.200 s | 0.1 s (0.9 s per 30 s), longest 0.1 s. | 0.10 s +1.9 s (159) | 1.767 s jump; 1.800 s jump; 1.833 s jump; 1.867 s jump; 1.900 s jump; 1.933 s jump; 1.967 s jump; 2.000 s jump |
| `lab/kit-hosts/clip.mp4` | 60.00 | 11.500 s | 1.3 s (3.4 s per 30 s), longest 0.3 s. | 0.00 s +0.6 s (159); 1.00 s +0.7 s (87); 2.10 s +0.7 s (176); 2.90 s +0.5 s (197); 3.70 s +0.7 s (149); 4.60 s +0.6 s (130); 5.50 s +0.6 s (100); 6.40 s +0.6 s (144); 7.30 s +0.5 s (79); 8.00 s +0.3 s (169) | 1.300 s jump; 2.850 s jump; 4.500 s jump; 4.550 s jump; 4.600 s jump; 6.200 s jump; 6.300 s jump; 6.400 s jump; 7.900 s jump; 7.950 s jump; 8.000 s jump; 8.367 s jump; 8.967 s jump; 9.000 s jump; 9.033 s jump; 10.000 s jump; 10.150 s jump; 10.200 s jump; 11.000 s jump; 11.033 s jump |
| `lab/kit-specimen/clip.mp4` | 60.00 | 9.600 s | 1.0 s (3.1 s per 30 s), longest 0.2 s. | 0.20 s +0.3 s (224); 1.80 s +0.3 s (224); 3.60 s +0.3 s (220); 4.40 s +0.5 s (223); 5.90 s +1.3 s (220); 7.30 s +0.7 s (201); 8.10 s +0.6 s (224); 9.00 s +0.5 s (208) | 1.000 s jump; 1.233 s jump; 1.400 s jump; 1.700 s jump; 2.500 s jump; 2.600 s jump; 3.400 s jump; 4.600 s jump; 4.700 s jump; 4.900 s jump; 6.000 s jump; 6.100 s jump; 6.400 s jump; 7.600 s jump; 7.700 s jump; 7.800 s jump; 8.000 s jump; 8.100 s jump; 9.050 s jump; 9.250 s jump |
| `lab/kit-stairs/clip.mp4` | 60.00 | 3.500 s | 0.8 s (6.9 s per 30 s), longest 0.6 s. | 0.00 s +0.4 s (67); 0.90 s +1.0 s (127); 2.00 s +1.4 s (111) | 2.000 s jump |
| `lab/kit-gap/clip.mp4` | 60.00 | 3.500 s | 1.0 s (8.6 s per 30 s), longest 0.6 s. | 0.00 s +2.4 s (81); 2.50 s +0.9 s (5) | 1.000 s jump; 2.500 s jump |
| `lab/kit-guide/clip-5.50.mp4` | 60.00 | 4.000 s | 0.2 s (1.5 s per 30 s), longest 0.2 s. | 0.00 s +2.8 s (222); 2.90 s +1.0 s (197) | none |
| `lab/kit-turn/clip-4.00.mp4` | 60.00 | 4.000 s | 0.1 s (0.8 s per 30 s), longest 0.1 s. | 0.00 s +3.9 s (130) | none |
| `lab/kit-mixup/clip-5.40.mp4` | 60.00 | 3.200 s | 1.2 s (11.3 s per 30 s), longest 0.4 s. | 0.00 s +0.4 s (95); 1.10 s +0.5 s (40); 2.00 s +0.9 s (192) | 1.633 s jump |
| `lab/kit-recap/clip.mp4` | 60.00 | 3.000 s | 0.7 s (7.0 s per 30 s), longest 0.4 s. | 0.00 s +0.6 s (11); 1.20 s +0.7 s (78); 2.00 s +0.9 s (153) | 1.200 s jump; 2.000 s jump |
| `lab/kit-recap/clip-4.00.mp4` | 60.00 | 3.000 s | 0.4 s (4.0 s per 30 s), longest 0.4 s. | 0.00 s +0.7 s (13); 1.80 s +1.1 s (5) | 0.800 s jump; 0.917 s pop; 1.400 s jump |
| `lab/kit-board/clip-4.00.mp4` | 60.00 | 3.500 s | 0.4 s (3.4 s per 30 s), longest 0.4 s. | 1.20 s +2.2 s (104) | 0.233 s jump |
| `lab/kit-room/clip.mp4` | 60.00 | 36.800 s | 5.4 s (4.4 s per 30 s), longest 0.8 s. | 0.00 s +0.7 s (113); 2.40 s +0.6 s (113); 3.10 s +0.3 s (93); 3.50 s +0.4 s (114); 7.80 s +9.0 s (109); 17.60 s +9.3 s (103); 27.60 s +0.5 s (95); 29.20 s +0.4 s (113); 29.80 s +6.9 s (98) | 0.400 s jump; 0.767 s jump; 2.250 s jump; 2.350 s jump; 3.017 s jump; 3.417 s jump; 3.800 s jump; 8.200 s jump; 13.200 s jump; 13.767 s jump; 14.033 s jump; 15.700 s jump; 16.200 s jump; 16.783 s jump; 18.200 s jump; 26.800 s jump; 29.083 s jump; 29.617 s jump; 30.000 s jump; 33.950 s jump |
| `lab/kit-coldopen/clip.mp4` | 60.00 | 0.700 s | 0.0 s (0.0 s per 30 s), longest 0.0 s. | 0.00 s +0.3 s (160) | 0.300 s jump; 0.333 s jump; 0.367 s jump; 0.400 s jump; 0.433 s jump; 0.600 s jump; 0.633 s jump; 0.667 s jump |
| `lab/kit-column/clip.mp4` | 60.00 | 2.000 s | 0.0 s (0.0 s per 30 s), longest 0.0 s. | 0.00 s +1.9 s (220) | none |
| `lab/kit-column/clip-4.50.mp4` | 60.00 | 2.000 s | 0.0 s (0.0 s per 30 s), longest 0.0 s. | 1.30 s +0.6 s (69) | 0.250 s jump |
| `lab/kit-swap/clip.mp4` | 60.00 | 1.500 s | 0.5 s (10.0 s per 30 s), longest 0.5 s. | 0.00 s +0.5 s (2); 0.70 s +0.7 s (68) | none |

## Reading each clip

- `lab/kit-lift/clip.mp4`: S1 at F-lift (0 to 3.2) and S7 at P7 (3.2 to 8.0). The rest before the lift (0 to 0.6) and after the settle (2.0 to 3.2) are the lab's: in the film 1e's ring runs before it and 1g's singing starts 0.1 s after. The pop at 3.2 is the lab's cut between its two slides. The hover (3.65 to 5.62) is in `lab/kit-lift/LIGHT.md`.
- `lab/kit-open/clip.mp4`: S1's end into the bead (0 to 1.3), the title (1.3 to 4.9), S3's landing and its line drawn (4.9 on). The first 0.5 s is the lab's start (the film is mid-hook there).
- `lab/kit-coldopen/clip-0.70.mp4`: 1j and 1k. The jumps every 1/30 s are the hosts' passes (30 fps video) stepping in a 60 fps render.
- `lab/kit-hosts/clip.mp4`: Every host move. The jumps are the passes' 30 fps frames; the short holds are the passes' own still frames between moves (merc/PASSES.md), which the scenes do not change.
- `lab/kit-specimen/clip.mp4`: Chapter 2 in the film's order. Each jump is a label landing (0.2 s, linear).
- `lab/kit-stairs/clip.mp4`: The rise (0.6 to 1.9) and the letters after it. The hold at 2.1 is the lab standing finished (the film's 4b has the question and Merc's leap next).
- `lab/kit-gap/clip.mp4`: The measure drawn and its rows counted (0.1 to 2.4); after the count the lab stands finished.
- `lab/kit-guide/clip-5.50.mp4`: 11c: the sweep and its counter on each onset on the plain dashed path, nothing filling (LEAD-ANSWERS 87), at F0 (133.3 px a second; 160 on screen at F-turn, as the board has it).
- `lab/kit-turn/clip-4.00.mp4`: 11e: the reading mark down the doctor lines at 88 px a second and the underlines: no hold.
- `lab/kit-mixup/clip-5.40.mp4`: The miniatures' shrink and drop and the copy drawn; the lab has no dust and no hosts, so its short holds between steps are the lab's (in the film the hosts idle through them).
- `lab/kit-recap/clip.mp4`: The matched cut's glide and card 1.
- `lab/kit-recap/clip-4.00.mp4`: 12k: the practise cards' drift (4.6 to 5.8, 14 px, sine.inOut, one composited layer). The lab has no dust and no hosts: the stand before and after the drift is the lab's. The pop at 0.917 is the drift's ease-in crossing measure.py's threshold (`frames.csv`: the changed share climbs steadily from 0.0003 to 0.008), not a glitch.
- `lab/kit-board/clip-4.00.mp4`: The board's opening; it then stands finished in the lab (in the film the hosts and the next line follow).
- `lab/kit-room/clip.mp4`: Every framing and move, 60 fps (36.8 s: it measures the camera; LEAD-ANSWERS 89), the slow pushes at far 0 and near 2.5 (LEAD-ANSWERS 88). The lab has no hosts and no type that moves: its holds are its rests between moves and the slow ends of the slow pushes, where a 3 or 6 % push moves less than measure.py's threshold in 0.1 s at 320 px (the longest, 0.8 s at 30.0, the end push's sine.inOut start just after the matched cut); in the film the hosts, the type and the end card move through those spans (`lab/kit-room/MOVES.md`).
- `lab/kit-coldopen/clip.mp4`: 1h's end into 1i (0 to 0.7): the seven "≠" on their plates, "+6 semitones" leaving up fast, the hook landing.
- `lab/kit-column/clip.mp4`: S12 to S13, the carry (film 514.00 to 516.00): the Leap card's glyph beads carried into the column, its first octave's rows in. 60 fps (LEAD-ANSWERS 89).
- `lab/kit-column/clip-4.50.mp4`: S13 to S14, the shrink (film 524.00 to 526.00): the hook leaving up fast, the column flying to the end card's box, the lockup's wipe. 60 fps (LEAD-ANSWERS 89).
- `lab/kit-swap/clip.mp4`: L.swap on 11d's switch (0.5): the old label out over 0.12 s, then the new in over 0.13 s, never both (LEAD-ANSWERS 85); before and after it the lab stands, the label alone.
