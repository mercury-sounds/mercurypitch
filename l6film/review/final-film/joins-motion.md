| join | film frame k | mean change k-3 to k-2, k-2 to k-1, k-1 to k (across the join), k to k+1, k+1 to k+2 | across the join / median of the others |
| --- | --- | --- | --- |
| 1 | 1800 | 0.041, 0.042, 0.257, 0.061, 0.064 | 5.00 |
| 2 | 3600 | 0.016, 0.015, 0.282, 0.077, 0.078 | 6.03 |
| 3 | 5400 | 0.010, 0.017, 0.234, 0.028, 0.022 | 12.08 |
| 4 | 7200 | 0.246, 0.287, 0.480, 0.335, 0.360 | 1.54 |
| 5 | 9000 | 0.025, 0.019, 0.284, 0.016, 0.017 | 15.45 |
| 6 | 10800 | 0.337, 0.049, 0.207, 0.092, 0.129 | 1.87 |
| 7 | 12600 | 0.018, 0.007, 0.222, 0.028, 0.028 | 9.55 |
| 8 | 14400 | 0.011, 0.003, 0.231, 0.010, 0.011 | 21.43 |
| 9 | 16200 | 0.204, 0.165, 0.479, 0.197, 0.207 | 2.39 |
| 10 | 18000 | 0.027, 0.026, 0.247, 0.038, 0.021 | 9.28 |
| 11 | 19800 | 0.297, 0.284, 0.520, 0.349, 0.350 | 1.61 |
| 12 | 21600 | 0.017, 0.017, 0.252, 0.026, 0.021 | 13.24 |
| 13 | 23400 | 0.054, 0.057, 0.338, 0.088, 0.074 | 5.13 |
| 14 | 25200 | 0.114, 0.107, 0.451, 0.128, 0.127 | 3.75 |
| 15 | 27000 | 0.166, 0.147, 0.828, 0.183, 0.166 | 4.99 |
| 16 | 28800 | 0.016, 0.021, 0.304, 0.042, 0.044 | 9.64 |
| 17 | 30600 | 0.033, 0.040, 0.286, 0.045, 0.052 | 6.75 |
| 18 | 32400 | 0.028, 0.007, 0.323, 0.024, 0.025 | 13.13 |

The most a join's step exceeds the median step around it: 21.43x (a repeated frame would show 0 across the join; a skipped one, about 2x on a steady move).

## Reading

- No join repeats or skips a frame: no step across a join is near 0, and none has the pattern of a skipped frame.
- Every join carries a small one-frame step (mean 0.21 to 0.52 where the frames either side move 0.003 to 0.35). Each piece is encoded as one group of pictures, so the film's only key frames are at the 18 joins (ffprobe finds one key frame between 240 and 270 s, at 240.000). The key frame re-codes the picture fresh; the frames before it are 1,799 frames into their group.
  - Join 8 (240.000 s), the largest ratio (21x): only 531 pixels change by more than 8 and 26 by more than 16, largest 45. A shift of a level or two over the whole frame.
  - Join 15 (450.000 s, S11), the largest step (mean 0.83): 36,044 pixels over 8 and 16,386 over 16, all on the edges of the static safety text in the left column ("Stop immediately..." and the paragraph under it). Frame 26,999 is the softer one: against the root snapshot it differs on 17,626 pixels, frame 27,000 on 8,147. The text sharpens by a hair on the key frame. Side by side and at 3x, the two frames read the same.
  - The joins the snapshot check marked one-sided (4, 5, 11, 17) have the same shape: the last frame of a piece differs from the snapshot more than the first frame of the next.
- This is the encoder, not the render. Nothing in the pictures changes at a join. A person should still watch 450.0 s (join 15) at full size.
