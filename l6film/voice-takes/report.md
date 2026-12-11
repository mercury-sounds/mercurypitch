# Lesson 6 final voices: generation report

Flow `7EY16QvGRpxvJAqAZuQ3`, model `eleven_v3`, one generation per line (`generations_count` 1).
Merc: voice `B4fBPRmasEsTgd6YlSok` ("Merc V1 Gentle Whimsical D2"). Tavi: voice `nIlUZMilnuQseg9riG4H` ("Tavi - Orange Merc (recreated)").
Exactly 72 generation calls were made, one per line, in `batch.json` order. None was retried.

## Summary

- Generated and downloaded: **66 of 72** (Merc 53 of 58, Tavi 13 of 14).
- Failed: **6**: b48, b49, b50, b51, b53, o14.
- Credits spent (sum of the ledger's `credits`): **4349** (Merc 3688, Tavi 661).
- The 6 failed lines would need 440 more credits (Merc 375, Tavi 65).

## Failures: the account ran out of credits

All six calls started and returned a session id, but the generations failed in the run status with
"This request exceeds your quota of 10000". The account had 21 credits left during b48 to b51 and 11 after b52 (10 credits) completed.
The balance did not drop for the failed ones, so they were not charged. The ledger records them with `"credits":0`,
`quoted_credits` and the error. The account has about 11 credits left, so these six lines need a top-up before any retake. Retakes are for the director to decide.

- `b48` (Merc): generation failed: account quota exhausted (not charged); no take
- `b49` (Merc): generation failed: account quota exhausted (not charged); no take
- `b50` (Merc): generation failed: account quota exhausted (not charged); no take
- `b51` (Merc): generation failed: account quota exhausted (not charged); no take
- `b53` (Merc): generation failed: account quota exhausted (not charged); no take
- `o14` (Tavi): generation failed: account quota exhausted (not charged); no take

## Every line

| # | id | host | chars | duration (s) | problem |
| --: | --- | --- | --: | --: | --- |
| 1 | b1 | Merc | 46 | 3.55 |  |
| 2 | o1 | Tavi | 49 | 3.71 |  |
| 3 | b2 | Merc | 121 | 9.40 |  |
| 4 | b3 | Merc | 21 | 1.96 |  |
| 5 | o2 | Tavi | 82 | 5.72 |  |
| 6 | b3a | Merc | 32 | 2.69 |  |
| 7 | b4 | Merc | 129 | 9.40 |  |
| 8 | b4a | Merc | 45 | 4.52 |  |
| 9 | b5 | Merc | 70 | 9.17 |  |
| 10 | b5a | Merc | 59 | 6.92 |  |
| 11 | o4 | Tavi | 21 | 1.72 |  |
| 12 | b6 | Merc | 101 | 9.80 |  |
| 13 | b7 | Merc | 42 | 3.08 |  |
| 14 | b8 | Merc | 96 | 8.75 |  |
| 15 | o5 | Tavi | 89 | 6.43 |  |
| 16 | b9 | Merc | 52 | 4.60 |  |
| 17 | o6 | Tavi | 33 | 2.27 |  |
| 18 | b10 | Merc | 89 | 7.63 |  |
| 19 | b11 | Merc | 68 | 5.33 |  |
| 20 | b12 | Merc | 87 | 7.89 |  |
| 21 | b13 | Merc | 43 | 3.55 |  |
| 22 | b14 | Merc | 36 | 3.63 |  |
| 23 | b15 | Merc | 94 | 8.36 |  |
| 24 | o7 | Tavi | 69 | 6.11 |  |
| 25 | b16 | Merc | 74 | 5.64 |  |
| 26 | b16a | Merc | 77 | 6.35 |  |
| 27 | b17 | Merc | 123 | 10.19 |  |
| 28 | b18 | Merc | 73 | 5.96 |  |
| 29 | o8 | Tavi | 68 | 5.88 |  |
| 30 | b19 | Merc | 91 | 7.63 |  |
| 31 | o9 | Tavi | 51 | 3.71 |  |
| 32 | b20 | Merc | 113 | 8.91 |  |
| 33 | b21 | Merc | 54 | 3.79 |  |
| 34 | b22 | Merc | 73 | 5.33 |  |
| 35 | b23 | Merc | 43 | 3.00 |  |
| 36 | o10 | Tavi | 101 | 8.20 |  |
| 37 | b25 | Merc | 108 | 8.44 |  |
| 38 | b26 | Merc | 79 | 5.64 |  |
| 39 | o11 | Tavi | 28 | 2.04 |  |
| 40 | b27 | Merc | 124 | 15.23 |  |
| 41 | b28 | Merc | 40 | 3.47 |  |
| 42 | o12 | Tavi | 54 | 3.32 |  |
| 43 | b29 | Merc | 61 | 5.15 |  |
| 44 | b30 | Merc | 77 | 6.35 |  |
| 45 | o12a | Tavi | 9 | 0.99 |  |
| 46 | b31 | Merc | 86 | 8.12 |  |
| 47 | b32 | Merc | 54 | 5.64 |  |
| 48 | b33 | Merc | 68 | 5.49 |  |
| 49 | b34 | Merc | 48 | 4.36 |  |
| 50 | b35 | Merc | 95 | 8.99 |  |
| 51 | b36 | Merc | 30 | 2.27 |  |
| 52 | b37 | Merc | 49 | 3.32 |  |
| 53 | b38 | Merc | 68 | 4.91 |  |
| 54 | b39 | Merc | 179 | 14.52 |  |
| 55 | b40 | Merc | 83 | 6.03 |  |
| 56 | b40a | Merc | 63 | 6.27 |  |
| 57 | b41 | Merc | 49 | 3.97 |  |
| 58 | b42 | Merc | 12 | 1.07 |  |
| 59 | b43 | Merc | 64 | 7.89 |  |
| 60 | b44 | Merc | 54 | 4.21 |  |
| 61 | b45 | Merc | 60 | 5.25 |  |
| 62 | o13a | Tavi | 7 | 0.91 |  |
| 63 | b46 | Merc | 61 | 5.07 |  |
| 64 | b46a | Merc | 26 | 2.04 |  |
| 65 | b47 | Merc | 88 | 5.96 |  |
| 66 | b48 | Merc | 97 |  | generation failed: account quota exhausted (not charged); no take |
| 67 | b49 | Merc | 48 |  | generation failed: account quota exhausted (not charged); no take |
| 68 | b50 | Merc | 134 |  | generation failed: account quota exhausted (not charged); no take |
| 69 | b51 | Merc | 54 |  | generation failed: account quota exhausted (not charged); no take |
| 70 | b52 | Merc | 10 | 0.76 |  |
| 71 | b53 | Merc | 42 |  | generation failed: account quota exhausted (not charged); no take |
| 72 | o14 | Tavi | 65 |  | generation failed: account quota exhausted (not charged); no take |

Durations are from `ffprobe` on `takes/<id>.mp3`. Every downloaded take is over 0.5 s. The shortest are b52 (0.76 s),
o13a (0.91 s) and o12a (0.99 s), all short lines. b27 runs long for its length (15.23 s for 124 characters; it spells out "C, D, E, F, G").
