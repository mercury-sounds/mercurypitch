# Hard holds per 30 s

measure.py's rule: a 0.1 s sample with mean change under 0.1 and no pixel changing by 16 or more. The final hold is left out, as measure.py does.

| Window | Held | Runs in it |
| --- | --- | --- |
| 0-30 s | 0.4 s | 0.00 +0.1 (s01-cold-open), 13.80 +0.1 (s01-cold-open), 16.70 +0.1 (s01-cold-open), 27.60 +0.1 (s01-cold-open) |
| 30-60 s | 0.2 s | 35.70 +0.1 (s01-cold-open), 54.50 +0.1 (s03-promise) |
| 60-90 s | 0.3 s | 63.90 +0.1 (s04-recall), 66.50 +0.1 (s04-recall), 82.90 +0.1 (s05-siren) |
| 90-120 s | 0.1 s | 113.50 +0.1 (s06-sounds) |
| 120-150 s | 0.0 s |  |
| 150-180 s | 0.5 s | 153.50 +0.1 (s06-sounds), 155.60 +0.1 (s06-sounds), 166.00 +0.1 (s06-sounds), 170.70 +0.1 (s06-sounds), 171.00 +0.1 (s06-sounds) |
| 180-210 s | 0.0 s |  |
| 210-240 s | 0.2 s | 215.70 +0.1 (s08-middle), 236.00 +0.1 (s08-middle) |
| 240-270 s | 0.2 s | 242.70 +0.1 (s08-middle), 264.20 +0.1 (s09-types) |
| 270-300 s | 0.9 s | 273.10 +0.1 (s09-types), 275.20 +0.1 (s09-types), 278.30 +0.1 (s09-types), 279.80 +0.1 (s09-types), 280.20 +0.2 (s09-types), 280.70 +0.2 (s09-types), 281.00 +0.1 (s09-types) |
| 300-330 s | 0.2 s | 314.80 +0.1 (s09-types), 321.10 +0.1 (s10-sing) |
| 330-360 s | 0.0 s |  |
| 360-390 s | 0.1 s | 376.90 +0.1 (s11-your-turn) |
| 390-420 s | 1.2 s | 403.00 +0.1 (s11-your-turn), 404.60 +0.1 (s11-your-turn), 405.20 +0.1 (s11-your-turn), 413.10 +0.3 (s11-your-turn), 413.80 +0.1 (s11-your-turn), 414.10 +0.3 (s11-your-turn), 414.50 +0.1 (s11-your-turn), 419.10 +0.1 (s11-your-turn) |
| 420-450 s | 0.6 s | 443.10 +0.1 (s11-your-turn), 443.30 +0.5 (s11-your-turn) |
| 450-480 s | 0.2 s | 452.10 +0.1 (s11-your-turn), 459.00 +0.1 (s11-your-turn) |
| 480-510 s | 0.2 s | 507.30 +0.2 (s12-recap) |
| 510-540 s | 0.2 s | 510.10 +0.1 (s12-recap), 515.10 +0.1 (s12-recap) |
| 540-561 s | 0.5 s | 540.40 +0.1 (s12-recap), 540.70 +0.2 (s12-recap), 541.30 +0.1 (s12-recap), 553.80 +0.1 (s13-next) |

Longest inside the film: 0.5 s from 443.30 s (s11-your-turn, 92.60 s in).
Final hold: none.

