# film-draft-01: hard holds by scene

measure.py's rule (a 0.1 s sample, mean change under 0.1, no pixel changing by 16 or more), from review/film-01-measure/motion.csv; a run is given to the scene its first held sample is in. Final hold: none.

| Scene | Span (s) | Length | Held | Per 30 s | Longest (starts) |
| --- | --- | --- | --- | --- | --- |
| film | 0.00-531.54 | 531.54 | 30.5 s | 1.72 | 0.4 s (14.30) |
| s01-cold-open | 0.00-40.70 | 40.70 | 2.1 s | 1.55 | 0.4 s at 14.30 |
| s02-title | 40.70-44.30 | 3.60 | 0.0 s | 0.00 | - |
| s03-promise | 44.30-53.77 | 9.47 | 0.0 s | 0.00 | - |
| s04-recall | 53.77-70.98 | 17.21 | 1.2 s | 2.09 | 0.4 s at 55.90 |
| s05-shape | 70.98-110.13 | 39.15 | 1.5 s | 1.15 | 0.2 s at 79.10 |
| s06-far | 110.13-164.50 | 54.37 | 3.2 s | 1.77 | 0.4 s at 143.60 |
| s07-slide | 164.50-224.21 | 59.72 | 5.3 s | 2.66 | 0.4 s at 168.70, 206.80 |
| s08-swap | 224.21-292.82 | 68.61 | 4.1 s | 1.79 | 0.4 s at 290.00 |
| s09-names | 292.82-353.63 | 60.81 | 4.3 s | 2.12 | 0.3 s at 303.40, 306.10 |
| s10-sing | 353.63-384.23 | 30.59 | 1.9 s | 1.86 | 0.2 s at 363.30, 366.10, 370.90, 378.60 |
| s11-your-turn | 384.23-442.65 | 58.43 | 3.0 s | 1.54 | 0.3 s at 400.30, 437.60 |
| s12-recap | 442.65-515.13 | 72.48 | 3.0 s | 1.24 | 0.3 s at 503.00 |
| s13-next | 515.13-525.34 | 10.21 | 0.9 s | 2.65 | 0.2 s at 516.70, 521.50, 522.30, 524.50 |
| s14-end | 525.34-531.54 | 6.20 | 0.0 s | 0.00 | - |

## Every hold of 0.3 s or more

| Starts | Length | Scene (+ s) | Words before | Words after |
| --- | --- | --- | --- | --- |
| 14.30 | 0.4 s | s01-cold-open (+14.30) | "every" 12.98 "one" 13.26 "and" 13.48 "listen." 13.63 (b2) | "What" 14.75 "will" 14.90 "still" 15.11 "match" 15.24 (b2) |
| 55.90 | 0.4 s | s04-recall (+2.13) | "4:" 54.49 "in" 55.37 "D" 55.52 "major," 55.77 (b4a) | "which" 56.32 "note" 56.59 "is" 56.89 "mee?" 57.09 (b4a) |
| 67.50 | 0.3 s | s04-recall (+13.73) | "Four" 66.10 "words" 66.42 "you'll" 66.72 "meet:" 66.92 (b5a) | "interval," 67.84 "step," 68.38 "leap" 68.84 "and" 69.15 (b5a) |
| 143.60 | 0.4 s | s06-far (+33.47) | "seven" 141.66 "semitones," 142.06 "C" 143.26 "to" 143.51 (b12) | "G." 143.66 "On" 146.41 ""little" 146.61 "star"" 146.91 (b13) |
| 168.70 | 0.4 s | s07-slide (+4.20) | "the" 167.32 "tune" 167.45 "six" 167.90 "up." 168.25 (o7) | "Does" 169.12 "that" 169.27 "work" 169.50 "anywhere:" 169.80 (o7) |
| 196.40 | 0.3 s | s07-slide (+31.91) | "semitones," 194.28 "so" 195.24 "every" 195.77 "interval" 196.11 (b17) | "stayed" 196.61 "the" 196.99 "same." 197.16 "Now" 198.28 (b17) |
| 206.80 | 0.4 s | s07-slide (+42.31) | "on" 200.01 "A." 200.26 "That's" 205.38 "transposing:" 205.69 (b18) | "moving" 207.25 "a" 207.59 "whole" 207.72 "tune," 208.13 (b18) |
| 210.40 | 0.3 s | s07-slide (+45.91) | "by" 209.64 "the" 209.79 "same" 209.97 "interval." 210.26 (b18) | "The" 211.12 "letters" 211.29 "changed" 211.84 "every" 212.50 (o8) |
| 221.70 | 0.3 s | s07-slide (+57.20) | "soh" 220.35 "lah" 220.60 "lah" 220.82 "soh." 221.12 (b19) | "Only" 222.03 "the" 222.37 "letters" 222.50 "change." 222.97 (b19) |
| 236.80 | 0.3 s | s08-swap (+12.59) | "of" 235.45 "the" 235.54 "seven" 235.72 "notes." 236.07 (b20) | "But" 237.07 "its" 237.22 "two" 237.47 "rises" 237.75 (b20) |
| 256.50 | 0.3 s | s08-swap (+32.29) | "still" 242.64 ""Twinkle"?" 243.07 "It" 255.47 "changes:" 255.61 (b22) | "the" 256.81 "first" 256.96 "rise" 257.33 "is" 257.81 (b22) |
| 274.60 | 0.3 s | s08-swap (+50.39) | "of" 273.20 "them" 273.30 "lost" 273.52 "it." 274.05 (o10) | "A" 274.90 "tune" 275.06 "isn't" 275.67 "a" 275.90 (o10) |
| 290.00 | 0.4 s | s08-swap (+65.79) | "a" 288.93 "pattern" 289.06 "of" 289.50 "intervals," 289.70 (b26) | "so" 290.50 "it" 290.65 "can" 290.75 "start" 290.95 (b26) |
| 303.40 | 0.3 s | s09-names (+10.57) | "C" 302.24 "up" 302.45 "to" 302.62 "G:" 302.80 (b27) | "C," 303.69 "D," 304.25 "E," 304.78 "F," 305.18 (b27) |
| 306.10 | 0.3 s | s09-names (+13.28) | "D," 304.25 "E," 304.78 "F," 305.18 "G." 305.48 (b27) | "Five" 306.38 "letters," 306.82 "so" 307.30 "it's" 307.48 (b27) |
| 400.30 | 0.3 s | s11-your-turn (+16.07) | "rest" 399.27 "before" 399.61 "you" 399.98 "sing" 400.18 (b39) | "again." 400.43 "Uncomfortable?" 401.42 "That's" 402.49 "enough" 402.90 (b39) |
| 437.60 | 0.3 s | s11-your-turn (+53.38) | "uncomfortable?" 433.55 "Rest" 434.68 "your" 435.00 "voice." 435.20 (b40a) | "One" 437.98 "tune," 438.32 "two" 438.82 "starting" 439.07 (b41) |
| 503.00 | 0.3 s | s12-recap (+60.35) | "or" 501.06 "listened" 501.39 "along" 501.84 "today?" 502.26 (b50) | "Rest" 503.36 "today." 503.77 "Interval" 504.86 "Trainer" 505.31 (b50) |
