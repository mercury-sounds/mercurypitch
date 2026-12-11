# Hard holds per 30 s

measure.py's rule: a 0.1 s sample with mean change under 0.1 and no pixel changing by 16 or more. The final hold is left out, as measure.py does.

| Window | Held | Runs in it |
| --- | --- | --- |
| 0-30 s | 0.4 s | 0.00 +0.1 (s01-cold-open), 0.30 +0.1 (s01-cold-open), 7.30 +0.1 (s01-cold-open), 15.00 +0.1 (s01-cold-open) |
| 30-60 s | 0.3 s | 33.00 +0.1 (s01-cold-open), 39.50 +0.1 (s01-cold-open), 39.90 +0.1 (s01-cold-open) |
| 60-90 s | 0.6 s | 63.30 +0.2 (s04-recall), 68.90 +0.2 (s04-recall), 73.80 +0.1 (s04-recall), 75.70 +0.1 (s04-recall) |
| 90-120 s | 0.3 s | 90.30 +0.1 (s05-shape), 119.30 +0.2 (s05-shape) |
| 120-150 s | 0.7 s | 121.30 +0.1 (s06-far), 125.30 +0.1 (s06-far), 126.70 +0.1 (s06-far), 129.10 +0.1 (s06-far), 129.90 +0.1 (s06-far), 133.10 +0.1 (s06-far), 133.30 +0.1 (s06-far) |
| 150-180 s | 1.1 s | 150.10 +0.2 (s06-far), 156.10 +0.1 (s06-far), 156.70 +0.1 (s06-far), 157.00 +0.1 (s06-far), 162.30 +0.1 (s06-far), 162.70 +0.1 (s06-far), 165.60 +0.1 (s06-far), 170.60 +0.1 (s06-far), 171.60 +0.2 (s06-far) |
| 180-210 s | 0.8 s | 182.30 +0.1 (s07-slide), 187.50 +0.1 (s07-slide), 190.10 +0.1 (s07-slide), 198.70 +0.1 (s07-slide), 204.00 +0.1 (s07-slide), 204.40 +0.1 (s07-slide), 209.30 +0.2 (s07-slide) |
| 210-240 s | 1.0 s | 210.50 +0.1 (s07-slide), 210.90 +0.1 (s07-slide), 220.50 +0.1 (s07-slide), 222.50 +0.1 (s07-slide), 227.50 +0.3 (s07-slide), 229.50 +0.2 (s07-slide), 230.70 +0.1 (s07-slide) |
| 240-270 s | 0.5 s | 240.00 +0.2 (s07-slide), 243.60 +0.1 (s08-swap), 254.40 +0.1 (s08-swap), 258.20 +0.1 (s08-swap) |
| 270-300 s | 0.6 s | 272.70 +0.1 (s08-swap), 274.40 +0.1 (s08-swap), 276.20 +0.1 (s08-swap), 277.10 +0.1 (s08-swap), 283.10 +0.1 (s08-swap), 296.20 +0.1 (s08-swap) |
| 300-330 s | 0.6 s | 306.20 +0.2 (s08-swap), 306.80 +0.1 (s08-swap), 307.00 +0.2 (s08-swap), 313.30 +0.1 (s09-names) |
| 330-360 s | 0.8 s | 336.70 +0.3 (s09-names), 338.20 +0.1 (s09-names), 340.90 +0.1 (s09-names), 345.40 +0.1 (s09-names), 346.30 +0.1 (s09-names), 347.00 +0.1 (s09-names) |
| 360-390 s | 0.4 s | 361.60 +0.1 (s09-names), 365.20 +0.1 (s09-names), 374.40 +0.1 (s09-names), 388.60 +0.1 (s10-sing) |
| 390-420 s | 0.1 s | 392.10 +0.1 (s10-sing) |
| 420-450 s | 0.9 s | 420.60 +0.2 (s11-your-turn), 421.80 +0.1 (s11-your-turn), 422.20 +0.2 (s11-your-turn), 425.60 +0.1 (s11-your-turn), 437.10 +0.1 (s11-your-turn), 437.30 +0.1 (s11-your-turn), 444.50 +0.1 (s11-your-turn) |
| 450-480 s | 1.4 s | 457.60 +0.1 (s11-your-turn), 458.30 +0.1 (s11-your-turn), 460.70 +0.4 (s11-your-turn), 462.60 +0.1 (s11-your-turn), 463.30 +0.2 (s11-your-turn), 468.30 +0.2 (s11-your-turn), 470.70 +0.1 (s12-recap), 472.40 +0.1 (s12-recap), 474.80 +0.1 (s12-recap) |
| 480-510 s | 0.4 s | 480.90 +0.1 (s12-recap), 485.70 +0.1 (s12-recap), 488.40 +0.1 (s12-recap), 509.20 +0.1 (s12-recap) |
| 510-540 s | 0.9 s | 516.60 +0.4 (s12-recap), 517.10 +0.2 (s12-recap), 528.30 +0.2 (s12-recap), 529.80 +0.1 (s12-recap) |
| 540-562 s | 0.6 s | 541.00 +0.1 (s12-recap), 555.40 +0.1 (s13-next), 559.90 +0.1 (s14-end), 561.30 +0.3 (s14-end) |

Longest inside the film: 0.4 s from 460.70 s (s11-your-turn, 52.78 s in).
Final hold: none.

