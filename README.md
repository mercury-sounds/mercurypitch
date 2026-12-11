# Find Your Pitch films: Lesson 5

Not code: Lesson 5's film, "Breath and a steady note", kept on this branch so it can be downloaded and put on
the lesson page. The branch holds only the film and its page files, is never merged and needs no
pull request. The MP4s are stored with Git LFS, because the master is over GitHub's 100 MB limit
for a plain file.

| File | What it is | sha256 |
| --- | --- | --- |
| `lesson-05/film-final-60.mp4` | Lesson 5, "Breath and a steady note", the delivery master with the final voices: 9:29.8, 1920x1080, 60 fps, H.264 and AAC. 164 MB. | `be5ffbb93646e1b63838bdb8e4d07779a025d5157696c43dd5757023c5d0dba1` |
| `lesson-05/web/lesson-05-1080p.mp4` | The master as the lesson page plays it, for Cloudflare R2: 9:29.8, 1920x1080, 30 fps, H.264 and the master's AAC, moov first so it starts before it has downloaded. 75 MB. | `006e15fee0b4bd94137b7c05d8b8b86366e68c66ee63bbe7108930931472fabc` |
| `lesson-05/web/lesson-05-720p.mp4` | The same at 1280x720, for phones. 44 MB. | `40b4aa13b8d1fd47e46e28311a04f4819678a418a6951f3253cc534ad711df6e` |
| `lesson-05/assets/lesson-05.en.vtt` | The film's English captions, for the lesson page. | `b7f9c56f8f8a717923e29dd181b84d1a7f282042d09f5d2a747cae1d1c9923a7` |
| `lesson-05/assets/lesson-05.en.srt` | The same captions as SRT. | `c23ffd520e2c4aeb85019dff854abaa60cd02930040381ecfdb05b86290e1939` |
| `lesson-05/assets/chapters.json` | The film's 13 chapters, for the lesson page. | `e1eaf3119bd80d7223da817f0ab26e75d0492ae76eda741dbfb2bb4db16fb89b` |
| `lesson-05/assets/poster.jpg` | The title card at 44.22 s, 1920x1080, the page's poster. | `3766b3becae96f7b1d5664839db52170b17f365104dcc19df9b3a8254536411f` |

## Put it on the lesson page

1. Upload the two web copies unchanged, keeping their names, to R2 at `learn/05/v1/`, so that
   they play from `https://media.mercurypitch.com/learn/05/v1/lesson-05-1080p.mp4` and
   `https://media.mercurypitch.com/learn/05/v1/lesson-05-720p.mp4`.
2. Copy the VTT, `chapters.json` and `poster.jpg` from `lesson-05/assets/` into
   `src/features/lessons/lesson-05/assets/`.
3. In `src/features/lessons/kit/films.ts`, set Lesson 5's entry to those two URLs. In
   `kit/watch-pages.ts`, add its watch page: duration `PT9M30S` (the 1080p copy is 569.77 s) and
   the day it goes live.

## Download

On GitHub, open a file on this branch and press Download.

With git (Git LFS installed). Each file fetched counts against the organisation's monthly Git LFS
allowance, so fetch only what you need:

```bash
GIT_LFS_SKIP_SMUDGE=1 git clone --depth 1 -b feat/lesson-05-films https://github.com/mercurypitch/mercurypitch lesson-05-films
cd lesson-05-films
git lfs pull --include="lesson-05/web/*"   # or lesson-05/film-final-60.mp4 for the master
sha256sum lesson-05/web/*.mp4
```

