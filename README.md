# Find Your Pitch films: Lesson 7

Not code: Lesson 7's film, "Slides, sirens and your range", kept on this branch so it can be downloaded and put on
the lesson page. The branch holds only the film, its page files and the film's project, is never merged and needs
no pull request. The MP4s and the project's zip are stored with Git LFS, because the master is
over GitHub's 100 MB limit for a plain file.

| File | What it is | sha256 |
| --- | --- | --- |
| `lesson-07/film-final-60.mp4` | Lesson 7, "Slides, sirens and your range", the delivery master with the final voices: 9:20.9, 1920x1080, 60 fps, H.264 and AAC. 190 MB. | `1133e3f4032877631d2f06e83f0fda407cce2a591caaace13206f11b13637e4f` |
| `lesson-07/web/lesson-07-1080p.mp4` | The master as the lesson page plays it, for Cloudflare R2: 9:20.9, 1920x1080, 30 fps, H.264 and the master's AAC, moov first so it starts before it has downloaded. 86 MB. | `1c10b8d072c20fdf659b2cca16ad11d60053bc26aff6ccc8157211db5dcfcaff` |
| `lesson-07/web/lesson-07-720p.mp4` | The same at 1280x720, for phones. 47 MB. | `643421351b4300ea6ea13469cab310b72b3a127d019197fa460c9997ed41ba86` |
| `lesson-07/assets/lesson-07.en.vtt` | The film's English captions, for the lesson page. | `78984a28723fc0826cc7fb6c288b7968333e162f0b2d7f70cc9e0ce04946feb4` |
| `lesson-07/assets/lesson-07.en.srt` | The same captions as SRT. | `9ab9931ac5bae38eba1761ab5a7bc200e57057675ded786bb07edaf779a90dd4` |
| `lesson-07/assets/chapters.json` | The film's 12 chapters, for the lesson page. | `97ec2af4821ab117ea16753d0a2d5cda42f1b15db3f79cdbf680cb5d838c9717` |
| `lesson-07/assets/poster.jpg` | The title card at 50.5 s, 1920x1080, the page's poster. | `e054d524844ef68a4274e5753459d19f588a76f363492e43eb563ee58eea3c2b` |
| `lesson-07/project/lesson-07-project.zip` | The film's project, for making the next films: its documents, kit, scenes, tools, labs' and critics' notes, the 47 briefs it was made from and their helpers. `BUNDLE.md` inside says what is in it and how to start Lesson 8 or 9 from it. 6.5 MB. | `e220c85a1e0bbe177c83ddf71b531ab4579d5d6d058faeb4bbcdfbd88a4356b0` |

## Put it on the lesson page

1. Upload the two web copies unchanged, keeping their names, to R2 at `learn/07/v1/`, so that
   they play from `https://media.mercurypitch.com/learn/07/v1/lesson-07-1080p.mp4` and
   `https://media.mercurypitch.com/learn/07/v1/lesson-07-720p.mp4`.
2. Copy the VTT, `chapters.json` and `poster.jpg` from `lesson-07/assets/` into
   `src/features/lessons/lesson-07/assets/`.
3. In `src/features/lessons/kit/films.ts`, set Lesson 7's entry to those two URLs. In
   `kit/watch-pages.ts`, add its watch page: duration `PT9M21S` (the 1080p copy is 560.90 s) and
   the day it goes live.

## The film's project

`lesson-07/project/lesson-07-project.zip` holds the project folder of this film as it stood at the final,
for making the next films with the same pipeline. It leaves out what the tools make again (renders,
audio, voices, the hosts' passes and frames) and the scratch-voice model, whose source and sha256 are in
its `BUNDLE.md`. Fetch it alone with `git lfs pull --include="lesson-07/project/*"`.

## Download

On GitHub, open a file on this branch and press Download.

With git (Git LFS installed). Each file fetched counts against the organisation's monthly Git LFS
allowance, so fetch only what you need:

```bash
GIT_LFS_SKIP_SMUDGE=1 git clone --depth 1 -b feat/lesson-07-films https://github.com/mercurypitch/mercurypitch lesson-07-films
cd lesson-07-films
git lfs pull --include="lesson-07/web/*"   # or lesson-07/film-final-60.mp4 for the master
sha256sum lesson-07/web/*.mp4
```

