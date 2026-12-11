# Find Your Pitch films: Lesson 6

Not code: Lesson 6's film, "Intervals: the distance between notes", kept on this branch so it can be downloaded and put on
the lesson page. The branch holds only the film and its page files, is never merged and needs no
pull request. The MP4s are stored with Git LFS, because the master is over GitHub's 100 MB limit
for a plain file.

| File | What it is | sha256 |
| --- | --- | --- |
| `lesson-06/film-final-60.mp4` | Lesson 6, "Intervals: the distance between notes", the delivery master with the final voices: 9:22.1, 1920x1080, 60 fps, H.264 and AAC. 190 MB. | `99b51d26792d2ae4344ffa6537719d0a7dc49c2f5e34465efa44089d2378a446` |
| `lesson-06/web/lesson-06-1080p.mp4` | The master as the lesson page plays it, for Cloudflare R2: 9:22.1, 1920x1080, 30 fps, H.264 and the master's AAC, moov first so it starts before it has downloaded. 79 MB. | `a86e1c880b6501eb9d19c09f311608ffd31cee219befc79aa02f4a68d43032df` |
| `lesson-06/web/lesson-06-720p.mp4` | The same at 1280x720, for phones. 44 MB. | `56574080b77830048514cf2c69de8d3d6934da2bcc92d76c78273459ec83ea7d` |
| `lesson-06/assets/lesson-06.en.vtt` | The film's English captions, for the lesson page. | `066f0ff3787007f349fffb3328a36c8da3532648afe0ba3056fbca45513d3b20` |
| `lesson-06/assets/lesson-06.en.srt` | The same captions as SRT. | `caf1a46226a375cc6e9b62e860a8f7982fd482768b607e5a0accb1fbfe9c3aa9` |
| `lesson-06/assets/chapters.json` | The film's 12 chapters, for the lesson page. | `630f1bc19ea714fef559ad389c9cb31d7268676556453b402e2181198189af3e` |
| `lesson-06/assets/poster.jpg` | The title card at 43.84 s, 1920x1080, the page's poster. | `a85edfa814a1deb43dba80886ef7ec6a7d598faf0438ea02bcce0780a3e76f22` |

## Put it on the lesson page

1. Upload the two web copies unchanged, keeping their names, to R2 at `learn/06/v1/`, so that
   they play from `https://media.mercurypitch.com/learn/06/v1/lesson-06-1080p.mp4` and
   `https://media.mercurypitch.com/learn/06/v1/lesson-06-720p.mp4`.
2. Copy the VTT, `chapters.json` and `poster.jpg` from `lesson-06/assets/` into
   `src/features/lessons/lesson-06/assets/`.
3. In `src/features/lessons/kit/films.ts`, set Lesson 6's entry to those two URLs. In
   `kit/watch-pages.ts`, add its watch page: duration `PT9M22S` (the 1080p copy is 562.13 s) and
   the day it goes live.

## Download

On GitHub, open a file on this branch and press Download.

With git (Git LFS installed). Each file fetched counts against the organisation's monthly Git LFS
allowance, so fetch only what you need:

```bash
GIT_LFS_SKIP_SMUDGE=1 git clone --depth 1 -b feat/lesson-06-films https://github.com/mercurypitch/mercurypitch lesson-06-films
cd lesson-06-films
git lfs pull --include="lesson-06/web/*"   # or lesson-06/film-final-60.mp4 for the master
sha256sum lesson-06/web/*.mp4
```

