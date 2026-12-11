#!/usr/bin/env bash
# film-branch.sh <lesson> <poster time> <title>
# Lesson N's film on its own films-only branch, feat/lesson-0N-films, made as feat/lesson-04-films
# was (l4entr/push-film06.sh, push-web06.sh): the delivery master, the two web copies the lesson page
# plays from R2, and the page's assets (captions, chapters, poster). MP4s go in through Git LFS. The
# branch holds only these files, is never merged and needs no pull request. Commits as the owner, as
# the Lesson 4 branch does. Stops before committing if anything does not match.
# Work folders live in /dev/shm and are made fresh: the script stops if one is already there.
set -euo pipefail
N=$1; POSTER_T=$2; TITLE=$3
NN=$(printf '%02d' "$N")
S=/tmp/claude-0/-home-user-mercurypitch/12ae313e-03fe-590a-b304-88d38ce9e159/scratchpad
P=$S/l${N}film
M=$P/renders/film-final-60.mp4
C=$P/captions
W=/dev/shm/films-w$NN
R=/dev/shm/films-r$NN
B=feat/lesson-$NN-films
URL=https://github.com/mercurypitch/mercurypitch
HEAVY=$S/bin/heavy
say() { printf '%s %s\n' "$(date -u +%H:%M:%S)" "$*"; }

[ -s "$M" ] || { say "STOP: no master $M"; exit 1; }
for f in "lesson-$NN.en.vtt" "lesson-$NN.en.srt" chapters.json; do
  [ -s "$C/$f" ] || { say "STOP: no $C/$f"; exit 1; }
done
[ ! -e "$W" ] && [ ! -e "$R" ] || { say "STOP: $W or $R already exists"; exit 1; }
if git ls-remote --exit-code --heads "$URL" "$B" >/dev/null 2>&1; then
  say "STOP: $B already exists on origin"; exit 1
fi

probe() { ffprobe -v error -select_streams "$2" -show_entries "$3" -of csv=p=0 "$1"; }
dur() { ffprobe -v error -show_entries format=duration -of csv=p=0 "$1"; }
VS=$(probe "$M" v:0 stream=codec_name,width,height,r_frame_rate)
AS=$(probe "$M" a:0 stream=codec_name)
MD=$(dur "$M")
say "master: video $VS, audio $AS, $MD s"
[ "$VS" = "h264,1920,1080,60/1" ] && [ "$AS" = "aac" ] || { say "STOP: unexpected master streams"; exit 1; }

mkdir -p "$W/assets"
# The web copies: 30 fps, H.264 High, a keyframe every 2 s for seeking, the master's AAC copied
# unchanged, moov at the front so the page starts playing before the file has downloaded.
"$HEAVY" ffmpeg -nostdin -v error -y -i "$M" -map 0:v:0 -map 0:a:0 -vf fps=30 \
  -c:v libx264 -preset slow -crf 20 -profile:v high -pix_fmt yuv420p -g 60 \
  -c:a copy -movflags +faststart "$W/lesson-$NN-1080p.mp4"
say "1080p made"
"$HEAVY" ffmpeg -nostdin -v error -y -i "$M" -map 0:v:0 -map 0:a:0 -vf "fps=30,scale=1280:720:flags=lanczos" \
  -c:v libx264 -preset slow -crf 21 -profile:v high -pix_fmt yuv420p -g 60 \
  -c:a copy -movflags +faststart "$W/lesson-$NN-720p.mp4"
say "720p made"
ffmpeg -nostdin -v error -y -ss "$POSTER_T" -i "$M" -frames:v 1 -q:v 3 "$W/assets/poster.jpg"
cp "$C/lesson-$NN.en.vtt" "$C/lesson-$NN.en.srt" "$C/chapters.json" "$W/assets/"

# Check the web copies: streams, length against the master, moov before mdat.
for q in 1080p 720p; do
  f="$W/lesson-$NN-$q.mp4"
  v=$(probe "$f" v:0 stream=codec_name,width,height,r_frame_rate); a=$(probe "$f" a:0 stream=codec_name)
  d=$(dur "$f")
  python3 -I - "$f" "$d" "$MD" "$v" "$a" "$q" <<'PY'
import struct, sys
f, d, md, v, a, q = sys.argv[1:]
want = {"1080p": "h264,1920,1080,30/1", "720p": "h264,1280,720,30/1"}[q]
assert v == want and a == "aac", (v, a)
assert abs(float(d) - float(md)) < 0.1, (d, md)
order = []
with open(f, "rb") as fh:
    while True:
        h = fh.read(8)
        if len(h) < 8:
            break
        size, kind = struct.unpack(">I4s", h)
        if size == 1:
            size = struct.unpack(">Q", fh.read(8))[0]; fh.seek(size - 16, 1)
        else:
            fh.seek(size - 8, 1)
        order.append(kind.decode("latin-1"))
assert order.index("moov") < order.index("mdat"), order
print(f"{q}: {v}, {a}, {float(d):.3f} s, boxes {' '.join(order)}")
PY
done
# Picture check on 100 to 120 s against the master at 30 fps.
for q in 1080p 720p; do
  s=$("$HEAVY" ffmpeg -nostdin -v info -ss 100 -t 20 -i "$W/lesson-$NN-$q.mp4" -ss 100 -t 20 -i "$M" \
    -lavfi "[0:v]scale=1920:1080:flags=bicubic,setpts=PTS-STARTPTS[a];[1:v]fps=30,setpts=PTS-STARTPTS[b];[a][b]ssim" \
    -f null - 2>&1 | sed -n 's/.*All:\([0-9.]*\).*/\1/p' | tail -n 1)
  say "SSIM $q against the master, 100-120 s: $s"
done
python3 -I - "$W/assets/chapters.json" "$W/assets/lesson-$NN.en.vtt" "$MD" <<'PY'
import json, re, sys
ch = json.load(open(sys.argv[1])); md = float(sys.argv[3])
assert ch and ch[0]["start"] == 0 and all(c["start"] < md for c in ch), "chapters"
ends = re.findall(r"--> (\d+):(\d+):(\d+)\.(\d+)", open(sys.argv[2]).read())
last = max(int(h) * 3600 + int(m) * 60 + int(s) + int(ms) / 1000 for h, m, s, ms in ends)
assert last <= md + 0.05, (last, md)
print(f"assets: {len(ch)} chapters, {len(ends)} caption cues, the last ending at {last:.2f} s")
PY
ffprobe -v error -show_entries stream=width,height -of csv=p=0 "$W/assets/poster.jpg" | grep -qx '1920,1080' \
  || { say "STOP: poster is not 1920x1080"; exit 1; }
say "poster $(stat -c %s "$W/assets/poster.jpg") bytes at $POSTER_T s"

# The branch: a fresh repository with one root commit.
mkdir "$R"
cd "$R"
git init -q -b "$B"
git lfs install --local >/dev/null
git remote add origin "$URL"
printf '*.mp4 filter=lfs diff=lfs merge=lfs -text\n' > .gitattributes
mkdir -p "lesson-$NN/web" "lesson-$NN/assets"
cp "$M" "lesson-$NN/film-final-60.mp4"
cp "$W/lesson-$NN-1080p.mp4" "$W/lesson-$NN-720p.mp4" "lesson-$NN/web/"
cp "$W/assets/"* "lesson-$NN/assets/"
for f in "lesson-$NN/film-final-60.mp4" "lesson-$NN/web/lesson-$NN-1080p.mp4" "lesson-$NN/web/lesson-$NN-720p.mp4"; do
  cmp "$f" "$( [ "${f##*/}" = film-final-60.mp4 ] && echo "$M" || echo "$W/${f##*/}" )"
done

WD=$(dur "lesson-$NN/web/lesson-$NN-1080p.mp4")
python3 -I - "$NN" "$TITLE" "$MD" "$WD" "$POSTER_T" <<'PY' > README.md
import hashlib, json, os, sys
nn, title, md, wd, pt = sys.argv[1:]
n = int(nn)
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()
def mb(p):
    return f"{os.path.getsize(p) / 1e6:.0f} MB"
def clock(s):
    s = float(s); return f"{int(s // 60)}:{s % 60:04.1f}"
d = f"lesson-{nn}"
iso = round(float(wd)); iso = f"PT{iso // 60}M{iso % 60}S"
chapters = json.load(open(f"{d}/assets/chapters.json"))
rows = [
    (f"{d}/film-final-60.mp4", f"Lesson {n}, \"{title}\", the delivery master with the final voices: {clock(md)}, 1920x1080, 60 fps, H.264 and AAC. {mb(f'{d}/film-final-60.mp4')}."),
    (f"{d}/web/lesson-{nn}-1080p.mp4", f"The master as the lesson page plays it, for Cloudflare R2: {clock(wd)}, 1920x1080, 30 fps, H.264 and the master's AAC, moov first so it starts before it has downloaded. {mb(f'{d}/web/lesson-{nn}-1080p.mp4')}."),
    (f"{d}/web/lesson-{nn}-720p.mp4", f"The same at 1280x720, for phones. {mb(f'{d}/web/lesson-{nn}-720p.mp4')}."),
    (f"{d}/assets/lesson-{nn}.en.vtt", "The film's English captions, for the lesson page."),
    (f"{d}/assets/lesson-{nn}.en.srt", "The same captions as SRT."),
    (f"{d}/assets/chapters.json", f"The film's {len(chapters)} chapters, for the lesson page."),
    (f"{d}/assets/poster.jpg", f"The title card at {pt} s, 1920x1080, the page's poster."),
]
out = [f"# Find Your Pitch films: Lesson {n}", "",
       f"Not code: Lesson {n}'s film, \"{title}\", kept on this branch so it can be downloaded and put on",
       "the lesson page. The branch holds only the film and its page files, is never merged and needs no",
       "pull request. The MP4s are stored with Git LFS, because the master is over GitHub's 100 MB limit",
       "for a plain file.", "",
       "| File | What it is | sha256 |", "| --- | --- | --- |"]
for p, what in rows:
    out.append(f"| `{p}` | {what} | `{sha(p)}` |")
out += ["", "## Put it on the lesson page", "",
        f"1. Upload the two web copies unchanged, keeping their names, to R2 at `learn/{nn}/v1/`, so that",
        f"   they play from `https://media.mercurypitch.com/learn/{nn}/v1/lesson-{nn}-1080p.mp4` and",
        f"   `https://media.mercurypitch.com/learn/{nn}/v1/lesson-{nn}-720p.mp4`.",
        f"2. Copy the VTT, `chapters.json` and `poster.jpg` from `{d}/assets/` into",
        f"   `src/features/lessons/lesson-{nn}/assets/`.",
        f"3. In `src/features/lessons/kit/films.ts`, set Lesson {n}'s entry to those two URLs. In",
        f"   `kit/watch-pages.ts`, add its watch page: duration `{iso}` (the 1080p copy is {float(wd):.2f} s) and",
        "   the day it goes live.", "",
        "## Download", "",
        "On GitHub, open a file on this branch and press Download.", "",
        "With git (Git LFS installed). Each file fetched counts against the organisation's monthly Git LFS",
        "allowance, so fetch only what you need:", "",
        "```bash",
        f"GIT_LFS_SKIP_SMUDGE=1 git clone --depth 1 -b feat/lesson-{nn}-films https://github.com/mercurypitch/mercurypitch lesson-{nn}-films",
        f"cd lesson-{nn}-films",
        f"git lfs pull --include=\"{d}/web/*\"   # or {d}/film-final-60.mp4 for the master",
        f"sha256sum {d}/web/*.mp4",
        "```", ""]
print("\n".join(out))
PY
git add -A
for f in "lesson-$NN/film-final-60.mp4" "lesson-$NN/web/lesson-$NN-1080p.mp4" "lesson-$NN/web/lesson-$NN-720p.mp4"; do
  PTR=$(git cat-file -p ":$f")
  OID=$(sha256sum "$f" | cut -d' ' -f1)
  grep -qx "oid sha256:$OID" <<<"$PTR" && grep -qx "version https://git-lfs.github.com/spec/v1" <<<"$PTR" \
    || { say "STOP: $f is not staged as an LFS pointer"; exit 1; }
done
say "staged: $(git diff --cached --name-only | tr '\n' ' ')"
git -c user.name=Komediruzecki -c user.email=komediruzecki.2015@gmail.com commit -q -F - <<MSG
chore(films): Lesson $N's final film and its page files, to download

Lesson $N, "$TITLE", with the final voices: the delivery master, the 1080p and 720p web copies the lesson page plays from R2, and the page's captions, chapters and poster. Stored with Git LFS on a branch that holds only this film and is never merged.
MSG
git log -1 --format='%h %an <%ae> %s'

ok=0
for wait in 0 2 4 8 16; do
  sleep "$wait"
  if git lfs push origin "$B" && git push -q -u origin "$B"; then ok=1; break; fi
  say "push failed; retrying after a pause"
done
[ $ok = 1 ] || { say "STOP: push failed 5 times; the commit is local in $R"; exit 1; }
REMOTE=$(git ls-remote origin "refs/heads/$B" | cut -f1)
[ "$REMOTE" = "$(git rev-parse HEAD)" ] || { say "STOP: origin $B is $REMOTE, not HEAD"; exit 1; }
say "origin $B at $(git rev-parse --short HEAD)"

for f in "lesson-$NN/film-final-60.mp4" "lesson-$NN/web/lesson-$NN-1080p.mp4" "lesson-$NN/web/lesson-$NN-720p.mp4"; do
  OID=$(sha256sum "$f" | cut -d' ' -f1); SIZE=$(stat -c %s "$f")
  ANS=$(curl -sS -X POST -H "Accept: application/vnd.git-lfs+json" -H "Content-Type: application/vnd.git-lfs+json" \
    --data "{\"operation\":\"upload\",\"transfers\":[\"basic\"],\"objects\":[{\"oid\":\"$OID\",\"size\":$SIZE}]}" \
    "$URL.git/info/lfs/objects/batch")
  python3 -I - "$ANS" "$OID" "$f" <<'PY'
import json, sys
d = json.loads(sys.argv[1]); oid, f = sys.argv[2], sys.argv[3]
o = [x for x in d.get("objects", []) if x.get("oid") == oid]
assert o, f"no answer for {f}: {d}"
o = o[0]
if o.get("actions") or o.get("error"):
    print(f"STOP: GitHub does not hold {f}:", o); sys.exit(1)
print(f"VERIFIED: GitHub holds {f} ({oid[:12]}...)")
PY
done
echo "$URL/tree/$B"
say "done"
