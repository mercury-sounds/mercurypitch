# Kit labs: every proof, one row a page

Written by `lab/kit-src/summary.py` from the files each proof wrote. The pages are `lab/kit-src/<name>.html`; a
page's stills (`still-<t>.jpg`, one a checkpoint), clips and logs are in `lab/kit-<name>/`. Probe: boxes read from
the DOM against `tools/board-geom.py`'s, and the page's own checks (`RESULTS.md`). Seek: a late frame direct and
after earlier frames (`SEEK.md`). Clearance: `tools/clearance.mjs`, every 1/60 s of the page. Clips: 60 fps,
through measure.py (the hold inside the clip; the longest). Check: `hyperframes check` on the lab project.

The newest kit file is `assets/lib/frames.js` (22:00). A time in brackets is when that proof ran.

| Page | Probe | Seek | Clearance | Clips | Check |
| - | - | - | - | - | - |
| `column` | 39/39, largest 0.45 px from a board box, 9 stills (14:46) | 3 cases, 0 with a difference (14:46) | 842 frames over 14 s, 0 failures (22:03) | `clip-1.00.mp4` (697 KB; 4.000 s, hold 0.1 s, longest 0.1 s; 14:31) | lint 0 errors, layout 0 errors, contrast 16/16 (14:31) |
| `slice` | 113/113, largest 0.45 px from a board box, 10 stills (14:31) | 3 cases, 0 with a difference (14:31) | 1053 frames over 17.5 s, 0 failures; nearest: "middle" 13.0 px (22:03) | `clip-8.60.mp4` (1338 KB; 3.400 s, hold 0.0 s, longest 0.0 s; 14:33) | lint 0 errors, layout 0 errors, contrast 20/20 (14:33) |
| `chart` | 75/75, largest 0.45 px from a board box, 13 stills (22:03) | 3 cases, 0 with a difference (22:03) | 1382 frames over 23 s, 0 failures (22:03) | `clip-3.20.mp4` (2654 KB; 4.000 s, hold 0.0 s, longest 0.0 s; 14:35) | lint 0 errors, layout 0 errors, contrast 22/22 (22:03) |
| `bench` | 94/94, largest 0.45 px from a board box, 10 stills (21:52) | 4 cases, 0 with a difference (21:52) | 811 frames over 13.5 s, 0 failures (21:53) | `clip-1.60.mp4` (352 KB; 2.800 s, hold 0.0 s, longest 0.0 s; 21:53)<br>`clip-1.80.mp4` (447 KB; 3.400 s, hold 0.0 s, longest 0.0 s; 20:11)<br>`clip-5.30.mp4` (782 KB; 3.700 s, hold 0.0 s, longest 0.0 s; 21:54) | lint 0 errors, layout 0 errors, contrast 36/36 (21:54) |
| `range` | 47/47, largest 0.45 px from a board box, 7 stills (14:37) | 3 cases, 0 with a difference (14:37) | 973 frames over 16.2 s, 0 failures (22:03) | `clip-5.20.mp4` (172 KB; 3.600 s, hold 0.1 s, longest 0.1 s; 14:38) | lint 0 errors, layout 0 errors, contrast 20/20 (14:38) |
| `gauge` | 191/191, largest 1.00 px from a board box, 8 stills (14:38) | 3 cases, 0 with a difference (14:38) | 1201 frames over 20 s, 0 failures; nearest: "push" 12.7 px (22:04) | `clip-6.00.mp4` (2074 KB; 4.000 s, hold 0.0 s, longest 0.0 s; 14:40) | lint 0 errors, layout 0 errors, contrast 34/34 (14:40) |
| `bands` | 70/70, largest 0.45 px from a board box, 12 stills (21:57) | 3 cases, 0 with a difference (21:57) | 1381 frames over 23 s, 0 failures (21:57) | `clip-13.80.mp4` (233 KB; 3.200 s, hold 0.1 s, longest 0.1 s; 21:58)<br>`clip.mp4` (174 KB; 3.600 s, hold 0.2 s, longest 0.1 s; 21:57) | lint 0 errors, layout 0 errors, contrast 28/28 (21:59) |
| `guide` | 61/61, largest 0.54 px from a board box, 19 stills (20:19) | 5 cases, 0 with a difference (14:41) | 2979 frames over 49.6 s, 0 failures (14:41) | `clip-24.60.mp4` (179 KB; 3.400 s, hold 0.0 s, longest 0.0 s; 13:56)<br>`clip-34.00.mp4` (116 KB; 3.200 s, hold 0.0 s, longest 0.0 s; 14:00) | lint 0 errors, layout 0 errors, contrast 20/20 (14:42) |
| `turn` | 89/89, largest 0.84 px from a board box, 12 stills (14:42) | 4 cases, 0 with a difference (14:42) | 1981 frames over 33 s, 0 failures (22:04) | `clip-1.30.mp4` (149 KB; 3.600 s, hold 0.0 s, longest 0.0 s; 14:04)<br>`clip-16.40.mp4` (275 KB; 3.600 s, hold 0.0 s, longest 0.0 s; 14:06) | lint 0 errors, layout 0 errors, contrast 38/38 (14:42) |
| `cards` | 185/185, largest 2.00 px from a board box, 14 stills (22:04) | 5 cases, 0 with a difference (22:04) | 2376 frames over 39.5 s, 0 failures; nearest: "middle" 13.0 px (22:04) | `clip-28.90.mp4` (526 KB; 3.600 s, hold 0.1 s, longest 0.1 s; 14:11)<br>`clip-35.80.mp4` (448 KB; 3.200 s, hold 0.1 s, longest 0.1 s; 14:15) | lint 0 errors, layout 0 errors, contrast 53/53 (22:05) |
| `folds` | 22/22, largest 0.02 px from a board box, 6 stills (20:17) | 4 cases, 0 with a difference (20:17) | 662 frames over 11 s, 0 failures (20:17) | `clip-2.20.mp4` (193 KB; 3.200 s, hold 0.0 s, longest 0.0 s; 14:16)<br>`clip.mp4` (103 KB; 1.400 s, hold 0.0 s, longest 0.0 s; 20:18) | lint 0 errors, layout 0 errors, contrast 8/8 (20:17) |
| `room` | 62/62, largest 0.00 px from a board box, 13 stills (22:05) | 7 cases, 0 with a difference (14:44) | 2490 frames over 41.4 s, 0 failures; nearest: "push" 12.7 px (22:05) | `clip.mp4` (15224 KB; 41.400 s, hold 0.4 s, longest 0.1 s; 14:28) | lint 0 errors, layout 0 errors, contrast 15/15 (14:30) |
| `hops` | 21/21, largest 0.00 px from a board box, 10 stills (21:47) | 2 cases, 0 with a difference (21:47) | 121 frames over 2 s, 0 failures (21:47) | `clip.mp4` (206 KB; 2.000 s, hold 0.0 s, longest 0.0 s; 21:47) | lint 0 errors, layout 0 errors, contrast 5/5 (21:47) |
| `leaps` | 19/19, largest 0.00 px from a board box, 6 stills (21:47) | 2 cases, 0 with a difference (21:47) | 61 frames over 1 s, 0 failures (21:47) | `clip.mp4` (108 KB; 1.000 s, hold 0.0 s, longest 0.0 s; 21:47) | lint 0 errors, layout 0 errors, contrast 5/5 (21:48) |
| `legacy` | 11/11, largest 0.00 px from a board box, 3 stills (14:45) | 2 cases, 0 with a difference (14:45) | 242 frames over 4 s, 0 failures (22:04) | - | lint 0 errors, layout 0 errors, contrast 2/2 (14:45) |

Probe, all pages: 1099 of 1099 rows pass.

## Proofs older than what they prove

- `column`, probe (14:46): older than `folds.js` (20:11), `chart.js` (20:12), `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00)
- `column`, seek (14:46): older than `folds.js` (20:11), `chart.js` (20:12), `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00)
- `column`, check (14:31): older than `folds.js` (20:11), `chart.js` (20:12), `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00)
- `column`, clip clip-1.00.mp4 (14:31): older than `folds.js` (20:11), `chart.js` (20:12), `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00)
- `slice`, probe (14:31): older than `folds.js` (20:11), `chart.js` (20:12), `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00)
- `slice`, seek (14:31): older than `folds.js` (20:11), `chart.js` (20:12), `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00)
- `slice`, check (14:33): older than `folds.js` (20:11), `chart.js` (20:12), `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00)
- `slice`, clip clip-8.60.mp4 (14:33): older than `folds.js` (20:11), `chart.js` (20:12), `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00)
- `chart`, clip clip-3.20.mp4 (14:35): older than `folds.js` (20:11), `chart.js` (20:12), `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00), `chart.html` (22:01)
- `bench`, probe (21:52): older than `bands.js` (21:56), `frames.js` (22:00)
- `bench`, seek (21:52): older than `bands.js` (21:56), `frames.js` (22:00)
- `bench`, clearance (21:53): older than `bands.js` (21:56), `frames.js` (22:00)
- `bench`, check (21:54): older than `bands.js` (21:56), `frames.js` (22:00)
- `bench`, clip clip-1.60.mp4 (21:53): older than `bands.js` (21:56), `frames.js` (22:00)
- `bench`, clip clip-1.80.mp4 (20:11): older than `folds.js` (20:11), `chart.js` (20:12), `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00), `bench.html` (21:51)
- `bench`, clip clip-5.30.mp4 (21:54): older than `bands.js` (21:56), `frames.js` (22:00)
- `range`, probe (14:37): older than `folds.js` (20:11), `chart.js` (20:12), `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00)
- `range`, seek (14:37): older than `folds.js` (20:11), `chart.js` (20:12), `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00)
- `range`, check (14:38): older than `folds.js` (20:11), `chart.js` (20:12), `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00)
- `range`, clip clip-5.20.mp4 (14:38): older than `folds.js` (20:11), `chart.js` (20:12), `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00)
- `gauge`, probe (14:38): older than `folds.js` (20:11), `chart.js` (20:12), `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00), `gauge.html` (22:00)
- `gauge`, seek (14:38): older than `folds.js` (20:11), `chart.js` (20:12), `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00), `gauge.html` (22:00)
- `gauge`, check (14:40): older than `folds.js` (20:11), `chart.js` (20:12), `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00), `gauge.html` (22:00)
- `gauge`, clip clip-6.00.mp4 (14:40): older than `folds.js` (20:11), `chart.js` (20:12), `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00), `gauge.html` (22:00)
- `bands`, probe (21:57): older than `frames.js` (22:00)
- `bands`, seek (21:57): older than `frames.js` (22:00)
- `bands`, clearance (21:57): older than `frames.js` (22:00)
- `bands`, check (21:59): older than `frames.js` (22:00)
- `bands`, clip clip-13.80.mp4 (21:58): older than `frames.js` (22:00)
- `bands`, clip clip.mp4 (21:57): older than `frames.js` (22:00)
- `guide`, probe (20:19): older than `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00)
- `guide`, seek (14:41): older than `folds.js` (20:11), `chart.js` (20:12), `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00), `guide.html` (20:14)
- `guide`, clearance (14:41): older than `folds.js` (20:11), `chart.js` (20:12), `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00), `guide.html` (20:14)
- `guide`, check (14:42): older than `folds.js` (20:11), `chart.js` (20:12), `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00), `guide.html` (20:14)
- `guide`, clip clip-24.60.mp4 (13:56): older than `lesson.js` (14:01), `turn.js` (14:06), `mixup.js` (14:06), `column.js` (14:12), `recap.js` (14:24), `folds.js` (20:11), `chart.js` (20:12), `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00), `guide.html` (20:14)
- `guide`, clip clip-34.00.mp4 (14:00): older than `lesson.js` (14:01), `turn.js` (14:06), `mixup.js` (14:06), `column.js` (14:12), `recap.js` (14:24), `folds.js` (20:11), `chart.js` (20:12), `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00), `guide.html` (20:14)
- `turn`, probe (14:42): older than `folds.js` (20:11), `chart.js` (20:12), `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00)
- `turn`, seek (14:42): older than `folds.js` (20:11), `chart.js` (20:12), `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00)
- `turn`, check (14:42): older than `folds.js` (20:11), `chart.js` (20:12), `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00)
- `turn`, clip clip-1.30.mp4 (14:04): older than `turn.js` (14:06), `mixup.js` (14:06), `column.js` (14:12), `recap.js` (14:24), `folds.js` (20:11), `chart.js` (20:12), `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00)
- `turn`, clip clip-16.40.mp4 (14:06): older than `turn.js` (14:06), `mixup.js` (14:06), `column.js` (14:12), `recap.js` (14:24), `folds.js` (20:11), `chart.js` (20:12), `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00)
- `cards`, clip clip-28.90.mp4 (14:11): older than `column.js` (14:12), `recap.js` (14:24), `folds.js` (20:11), `chart.js` (20:12), `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00)
- `cards`, clip clip-35.80.mp4 (14:15): older than `recap.js` (14:24), `folds.js` (20:11), `chart.js` (20:12), `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00)
- `folds`, probe (20:17): older than `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00)
- `folds`, seek (20:17): older than `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00)
- `folds`, clearance (20:17): older than `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00)
- `folds`, check (20:17): older than `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00)
- `folds`, clip clip-2.20.mp4 (14:16): older than `recap.js` (14:24), `folds.js` (20:11), `chart.js` (20:12), `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00), `folds.html` (20:16)
- `folds`, clip clip.mp4 (20:18): older than `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00)
- `room`, seek (14:44): older than `folds.js` (20:11), `chart.js` (20:12), `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00), `room.html` (22:00)
- `room`, check (14:30): older than `folds.js` (20:11), `chart.js` (20:12), `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00), `room.html` (22:00)
- `room`, clip clip.mp4 (14:28): older than `folds.js` (20:11), `chart.js` (20:12), `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00), `room.html` (22:00)
- `hops`, probe (21:47): older than `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00)
- `hops`, seek (21:47): older than `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00)
- `hops`, clearance (21:47): older than `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00)
- `hops`, check (21:47): older than `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00)
- `hops`, clip clip.mp4 (21:47): older than `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00)
- `leaps`, probe (21:47): older than `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00)
- `leaps`, seek (21:47): older than `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00)
- `leaps`, clearance (21:47): older than `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00)
- `leaps`, check (21:48): older than `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00)
- `leaps`, clip clip.mp4 (21:47): older than `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00)
- `legacy`, probe (14:45): older than `folds.js` (20:11), `chart.js` (20:12), `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00)
- `legacy`, seek (14:45): older than `folds.js` (20:11), `chart.js` (20:12), `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00)
- `legacy`, check (14:45): older than `folds.js` (20:11), `chart.js` (20:12), `hosts.js` (21:46), `bench.js` (21:51), `bands.js` (21:56), `frames.js` (22:00)
