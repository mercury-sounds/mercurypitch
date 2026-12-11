#!/usr/bin/env python3
"""Picture against sound, Lesson 7: for every note a sound plays, the moment the picture shows it against the
moment it is heard. Read-only: it reads the video (or stills), cues.json, assets/scenes.js, tools/facts-check.py's
SOUNDS and the sound file, and writes only its report.

  python3 -I tools/sync-check.py <video> --scene <scene-id>          a scene's lab clip (frame 0 = the scene's start)
        [--from <t>]                                                 a clip cut from scene time t (lab.mjs clip-<t>.mp4)
  python3 -I tools/sync-check.py <video> --film                      a film render (frame 0 = film 0)
  python3 -I tools/sync-check.py <dir> --scene <scene-id> --stills   stills named still-<scene time>.png (tools/lab.mjs)
  python3 -I tools/sync-check.py --scene <scene-id> --times          the scene times its stills are needed at, one a line
      [--audio <file>]   where the notes are heard: default assets/audio/full.wav on the film clock; a video's own
                         track with --audio=self (on the video's clock)
      [--out <dir>]      default review/sound-01/sync; writes <name>.md and <name>.csv
      [--limit 0.033]    seconds: a picture further than this from its sound is a finding

What it reads, by what SOUNDS holds:
  - light: each note's onset, and the start of each path (the four sirens, the two models, the climb). Each of
    them lights from its onset: a bead or cell's fill, a head's (amber: the tune's beads, the sirens' heads; chrome:
    the six soft notes' beads, the climbing bead). The pixels whose chroma rises by 40 or more from the 0.25 s
    before the onset to 0.22 to 0.38 s after it (or to the path's first move, if sooner), and holds steady in both,
    are its light; where too few rise in chroma (a chrome light), their grey is read the same way. Their progress,
    frame by frame (each pixel's colour less its grey carried along its own change, or its grey), is fitted with
    Lesson 6's ramp (see ramp()), whose start is the light's.
  - sets off: a head that moves on at once (a siren's, a model's) may wait before its onset, lit or as a ring, and
    the stroke it leaves may light up over a few frames; so its onset is read as the moment the head starts along its
    path: its distance from where it waited, over the frames from 0.3 s before the onset to 0.42 s after, fitted
    with a hinge that starts.
  - the head: a path's head is followed from its light, frame to frame, as the peak of the light's channel
    (chroma or grey) blurred by a 2 px Gaussian (at 640 x 360), searched within 16 px of where it was, to a tenth
    of a pixel (a parabola through the peak). So it is the head's own disc and glow, not the thin stroke or lane it
    leaves.
  - turn: where a path stops climbing into its level top, and where it leaves it (a corner between a glide of 0.2 s
    or more and a level). The head's height over the 0.45 s either side is fitted with a hinge (a line that stops,
    or one that starts: see hinge()); its corner is the picture's turn. The sound's turn is the same hinge fitted to
    its pitch track (the drawn vibrato taken off).
  - move: each of the climb's steps (a slide shorter than 0.1 s). The head jumps; its height is read where it
    crosses half-way between the level it leaves and the one it reaches, between the two frames either side. The
    k-th jump the picture makes is set against the k-th move in the sound, whose pitch is read where it crosses
    half-way between the two notes. So a picture that lags a step shows as late, not as the next note on time.
A frame k of a render shows time k / fps. Every sound time is measured in the sound file, never assumed: a light's
onset where the note's fundamental, fitted between 20 and 80 per cent of its held level, starts from zero
(tools/sound-measure.py's rule); a turn or a move on its pitch track. So the tool runs unchanged on a lab clip, on
stills and on the film. Each report also gives its source's time against its scene file's and the kit's.

Lesson 7 (tools/CHANGES.md, the sound step): rewritten from Lesson 6's, which read lights only; this film's notes
are also a head on a path and a bead that climbs.
"""
import argparse, csv, datetime, importlib.util, json, math, os, re, subprocess
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SR = 48000
W, H = 640, 360
PRE, POST = (-0.25, -0.03), (0.22, 0.38)     # seconds from the onset: the two levels a light is read between
SPAN = (-0.30, 0.42)                         # the frames read round each onset
RISE, STEADY, MIN_PX = 40.0, 8.0, 20          # a light's rise, its steadiness (std) and the smallest light, in pixels
NEAR = 10                                     # px: how far from where a light rises most its pixels are read (a bead)
CORE = 0.6                                    # a light's core: its pixels that rise this much of the most
LOW = 0.25                                    # a ramp is fitted from this far up (see ramp())
BLUR, GATE = 2.0, 16                          # the head: its blur and how far it is searched from its last place (px)
TURN_WIN, TURN_SEARCH = 0.45, 0.30            # s: the frames a turn's hinge is fitted over, and how far its corner may be
SHORT = 0.1                                   # s: a slide shorter than this is a move; a glide this long or more, a turn's
JUMP = 2.0                                    # px: a frame-to-frame jump of the head over this is a move
NAMES = ['C', 'C♯', 'D', 'D♯', 'E', 'F', 'F♯', 'G', 'G♯', 'A', 'A♯', 'B']
SNAP_FPS = 30                                 # a lab.mjs still shows the frame floor(t * 30) / 30 of the time it is asked for
                                              # (hyperframes 0.8.97's renderSeek floors to the runtime's canonical 30 fps)
HOST_CHROMA, HOST_BLOCKS, HOST_FILL = 80, 40, 0.35   # a host: a compact coloured blob (4 px blocks), masked with 16 px round it


def facts():
    spec = importlib.util.spec_from_file_location('facts_check', os.path.join(HERE, 'facts-check.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def nm(m):
    return NAMES[int(round(m)) % 12] + str(int(round(m)) // 12 - 1)


# ---------------------------------------------------------------- the picture: its frames

def probe(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=r_frame_rate:format=duration',
                        '-of', 'json', path], capture_output=True, text=True, check=True)
    j = json.loads(r.stdout)
    a, b = j['streams'][0]['r_frame_rate'].split('/')
    return float(a) / float(b), float(j['format']['duration'])


class Video:
    """A render: frame k shows time k / fps on its own clock. A lab clip cut from scene time `cut` (lab.mjs --from)
    starts on the render's first frame at or after it, so its frame k shows (k + lead) / fps after `cut`, lead the
    fraction of a frame from `cut` to that frame. frames(a, b) decodes only [a, b] (an accurate seek)."""
    def __init__(self, path, cut=0.0):
        self.path = path
        self.fps, self.dur = probe(path)
        self.lead = math.ceil(cut * self.fps - 1e-6) - cut * self.fps
        self.kind = f'{self.fps:g} fps, {self.dur:.2f} s' + (f', its first frame {self.lead / self.fps * 1000:.1f} ms after the cut' if self.lead > 1e-6 else '')

    def frames(self, a, b):
        a, b = a - self.lead / self.fps, b - self.lead / self.fps
        k0, k1 = max(0, math.ceil(a * self.fps - 1e-6)), min(math.floor(b * self.fps + 1e-6), int(self.dur * self.fps) - 1)
        if k1 < k0:
            return
        pre = ['-ss', f'{(k0 - 0.5) / self.fps:.6f}'] if k0 > 0 else []
        p = subprocess.Popen(['ffmpeg', '-v', 'error'] + pre + ['-i', self.path, '-frames:v', str(k1 - k0 + 1), '-vf', f'scale={W}:{H}:flags=area',
                              '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
        size = W * H * 3
        for k in range(k0, k1 + 1):
            buf = p.stdout.read(size)
            if len(buf) < size:
                break
            yield (k + self.lead) / self.fps, np.frombuffer(buf, np.uint8).reshape(H, W, 3)
        p.kill()
        p.wait()


def shown(t):
    """The time a lab.mjs still asked for at t shows (see SNAP_FPS)."""
    return math.floor(t * SNAP_FPS + 1e-9) / SNAP_FPS


class Stills:
    """Stills named still-<time asked>.png (tools/lab.mjs): each shows the frame shown(time), so they are read at that
    time (two that show one frame, once). frames(a, b) reads those in [a, b], in time order."""
    def __init__(self, d):
        fs = {}
        for f in sorted(os.listdir(d)):
            m = re.fullmatch(r'still-(-?[\d.]+)\.png', f)
            if m:
                fs.setdefault(round(shown(float(m.group(1))), 6), os.path.join(d, f))
        self.fs = sorted(fs.items())
        self.fps = SNAP_FPS
        self.dur = self.fs[-1][0] if self.fs else 0.0
        self.kind = f'{len(self.fs)} stills'

    def frames(self, a, b):
        for t, f in self.fs:
            if a - 1e-6 <= t <= b + 1e-6:
                raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vf', f'scale={W}:{H}:flags=area', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                                     capture_output=True, check=True).stdout
                yield t, np.frombuffer(raw, np.uint8).reshape(H, W, 3)


def chroma(x):
    return x.max(-1).astype(np.float32) - x.min(-1).astype(np.float32)


def grey(x):
    return x.astype(np.float32).mean(-1)


def channel(x, which):
    return chroma(x) if which == 'chroma' else grey(x)


def hosts(frame):
    """Where the hosts stand: the compact coloured blobs (chroma HOST_CHROMA or more over 4 px blocks, HOST_BLOCKS
    blocks or more, filling HOST_FILL or more of their box: Merc and Tavi, not a thin stroke, a lane or a bead), with
    16 px round them (a host's sound waves). A host reacts to the sound it sings; it is not the note's picture."""
    B = 4
    ch = chroma(frame)
    g = (ch[:H // B * B, :W // B * B] >= HOST_CHROMA).reshape(H // B, B, W // B, B).sum((1, 3)) >= 4
    seen = np.zeros(g.shape, bool)
    out = np.zeros(g.shape, bool)
    for i0, j0 in zip(*np.nonzero(g)):
        if seen[i0, j0]:
            continue
        comp, todo = [], [(i0, j0)]
        seen[i0, j0] = True
        while todo:
            i, j = todo.pop()
            comp.append((i, j))
            for di in (-1, 0, 1):
                for dj in (-1, 0, 1):
                    a, b = i + di, j + dj
                    if 0 <= a < g.shape[0] and 0 <= b < g.shape[1] and g[a, b] and not seen[a, b]:
                        seen[a, b] = True
                        todo.append((a, b))
        ys, xs = np.array(comp).T
        if len(comp) >= HOST_BLOCKS and len(comp) / ((np.ptp(ys) + 1) * (np.ptp(xs) + 1)) >= HOST_FILL:
            out[ys, xs] = True
    for _ in range(4):                                                   # 16 px round it
        o = out.copy()
        o[1:] |= out[:-1]; o[:-1] |= out[1:]; o[:, 1:] |= out[:, :-1]; o[:, :-1] |= out[:, 1:]
        out = o
    full = np.zeros((H, W), bool)
    full[:H // B * B, :W // B * B] = np.repeat(np.repeat(out, B, 0), B, 1)
    return full


def blur(img, s=BLUR):
    """A separable Gaussian blur (by small matrices: no scipy)."""
    r = int(3 * s)
    k = np.exp(-0.5 * (np.arange(-r, r + 1) / s) ** 2)
    k /= k.sum()

    def mat(n):
        m = np.zeros((n, n), np.float32)
        for i in range(n):
            lo, hi = max(0, i - r), min(n, i + r + 1)
            m[i, lo:hi] = k[lo - i + r:hi - i + r]
        return m
    return mat(img.shape[0]) @ img @ mat(img.shape[1]).T


def peak(img):
    """The peak of img, to a tenth of a pixel: a parabola through it in x and in y. Returns (x, y, value)."""
    i, j = np.unravel_index(int(np.argmax(img)), img.shape)

    def sub(a, b, c):
        d = a - 2 * b + c
        return 0.0 if d >= 0 else float(np.clip(0.5 * (a - c) / d, -0.5, 0.5))
    dy = sub(img[i - 1, j], img[i, j], img[i + 1, j]) if 0 < i < img.shape[0] - 1 else 0.0
    dx = sub(img[i, j - 1], img[i, j], img[i, j + 1]) if 0 < j < img.shape[1] - 1 else 0.0
    return j + dx, i + dy, float(img[i, j])


# ---------------------------------------------------------------- the picture: lights, heads, turns, moves

def ramp(ts, u, end=0.35):
    """The light's start: u fitted, over the frames from 0.15 s before the onset to 0.35 s after it, by 0 until t0,
    then ((t - t0) / r) ** p to 1 at t0 + r, p from 1 (a light alone) to 2 (a bead that fades in as it lights).
    Each p is fitted as a line through u ** (1 / p) over the frames between LOW and 97 per cent; the p whose curve
    best fits u wins. Returns (t0, r, p, frames) or None. (Lesson 6's, which fitted from 3 per cent: Lesson 7's tune
    draws a line up to each bead ahead of its note, and the line's tip lights the bead's first frame.)"""
    win = (ts > -0.15) & (ts < end)
    best = None
    for p in np.arange(1.0, 2.0001, 0.05):
        sel = win & (u > LOW) & (u < 0.97)
        if sel.sum() < 3:
            return None
        k, c = np.polyfit(ts[sel], u[sel] ** (1 / p), 1)
        if k <= 0:
            continue
        t0, r = -c / k, 1.0 / k
        pred = np.clip((ts[win] - t0) / r, 0, 1) ** p
        e = float(np.sqrt(np.mean((pred - u[win]) ** 2)))
        if best is None or e < best[0]:
            best = (e, t0, r, round(float(p), 2), int(sel.sum()))
    return best[1:] if best else None


def light(frames, v, dur=1.0, moving=False):
    """The light of the note whose onset is at time v (the source's clock): its start, rise, shape, pixels,
    channel and where it rises most (a head's first place). The hosts are not read (hosts()). A head that moves on
    at once (`moving`: a siren's) leaves its stroke where it lit; its light is where that stroke first lights: the
    first frame in which a fifth of the stroke's pixels (at least 3) are past half-way, less half a frame."""
    ts = np.array([t for t, _ in frames]) - v
    rgb = np.stack([c for _, c in frames]).astype(np.float32)
    pre, post = (ts >= PRE[0]) & (ts <= PRE[1]), (ts >= min(POST[0], dur - 0.08)) & (ts <= min(POST[1], dur))
    if pre.sum() < 1 or post.sum() < 2:
        return None
    away = ~(hosts(np.median(rgb[pre], 0).astype(np.uint8)) | hosts(np.median(rgb[post], 0).astype(np.uint8)))
    for which in ('chroma', 'grey'):
        ch = channel(rgb, which)
        a, b = np.median(ch[pre], 0), np.median(ch[post], 0)
        mask = (b - a >= RISE) & (ch[post].std(0) <= STEADY) & (ch[pre].std(0) <= STEADY) & away
        px = int(mask.sum())
        if px >= MIN_PX:
            break
    if px < MIN_PX:
        return {'px': px}
    # the light is the bead, cell or head where most of it rises: its pixels within NEAR px of the rise's blurred peak
    # (a label or a host fading in elsewhere at the same time is not the note's)
    x0, y0, _ = peak(blur(np.where(mask, b - a, 0.0).astype(np.float32)))
    yy, xx = np.mgrid[0:H, 0:W]
    mask &= (xx - x0) ** 2 + (yy - y0) ** 2 <= (NEAR * W / 640) ** 2
    if not moving:
        # its core: the pixels that rise at least CORE of the most any rises (not its halo), and are still dark in the
        # last frame before the onset (not a line drawn up to it ahead of the note, as the tune's are)
        last = int(np.nonzero(ts <= 1e-6)[0].max()) if (ts <= 1e-6).any() else None
        core = mask & ((b - a) >= CORE * float((b - a)[mask].max()))
        if last is not None:
            core &= (ch[last] - a) < 0.15 * (b - a)
        if core.sum() >= 5:
            mask = core
    px = int(mask.sum())
    out = {'px': px, 'channel': which, 'at': (x0, y0)}
    if moving:
        g = ch[:, mask]
        lit = (g - a[mask]) >= 0.5 * (b[mask] - a[mask])
        n = lit.sum(1)
        need = max(3, int(np.ceil(0.2 * px)))
        i = int(np.argmax(n >= need))
        if n[i] < need or i == 0:
            return {'px': px}
        first = lit[i] & ~lit[i - 1]                                     # where it lit first: the head's first place
        ys, xs = np.nonzero(mask)
        out.update(start=v + (ts[i] + ts[i - 1]) / 2, rise=0.0, n=1, step=float(ts[i] - ts[i - 1]), how='first lit',
                   at=(float(xs[first].mean()), float(ys[first].mean())) if first.any() else (x0, y0))
        return out
    if which == 'chroma':
        col = rgb[:, mask]
        col = col - col.mean(-1, keepdims=True)                          # the colour plane: no grey
        c0, c1 = col[pre].mean(0), col[post].mean(0)
        d = c1 - c0
        u = ((col - c0) * d).sum((1, 2)) / (d * d).sum()
    else:
        g = ch[:, mask]
        g0, g1 = g[pre].mean(0), g[post].mean(0)
        u = ((g - g0) * (g1 - g0)).sum(1) / ((g1 - g0) ** 2).sum()
    fit = ramp(ts, u, min(0.35, dur + 0.01))
    if fit:
        t0, r, p, n = fit
        out.update(start=v + t0, rise=r, shape=p, n=n)
        return out
    i = int(np.argmax(u > 0.5))                                          # a light faster than the frames: a step,
    step = float(ts[i] - ts[i - 1]) if i > 0 else 0.0                    # half-way between the frames either side
    out.update(start=v + ts[i] - step / 2, rise=0.0, n=1, step=step)
    return out


def follow(frames, at, which):
    """The head, frame by frame from `at` (x, y): the peak of the blurred channel within GATE px of its last place.
    Returns arrays (t, x, y)."""
    g = int(GATE * W / 640)
    x, y = at
    out = []
    for t, c in frames:
        i0, i1 = int(max(0, round(y) - g - 8)), int(min(H, round(y) + g + 9))
        j0, j1 = int(max(0, round(x) - g - 8)), int(min(W, round(x) + g + 9))
        img = blur(channel(c[i0:i1, j0:j1], which))
        # search only within the gate (the margin is for the blur)
        m = np.full(img.shape, -np.inf, np.float32)
        a0, a1 = max(0, int(round(y)) - g - i0), min(img.shape[0], int(round(y)) + g + 1 - i0)
        b0, b1 = max(0, int(round(x)) - g - j0), min(img.shape[1], int(round(x)) + g + 1 - j0)
        m[a0:a1, b0:b1] = img[a0:a1, b0:b1]
        px, py, _ = peak(np.where(np.isfinite(m), m, img.min()))
        x, y = j0 + px, i0 + py
        out.append((t, x, y))
    if not out:
        return np.zeros(0), np.zeros(0), np.zeros(0)
    a = np.array(out)
    return a[:, 0], a[:, 1], a[:, 2]


def mover(f0, f1, which):
    """Where something moves between two frames, the hosts aside: the peak of the blurred change of the channel."""
    d = np.abs(channel(f1, which) - channel(f0, which))
    d[hosts(f1) | hosts(f0)] = 0
    x, y, _ = peak(blur(d))
    return x, y


def hinge(t, y, kind, lo, hi):
    """The corner T of a hinge fitted to y(t) by least squares: 'stop' a line that stops (level after T), 'start' a
    line that starts (level before T); T on a 0.5 ms grid in [lo, hi]. Returns (T, slope, rms) or None."""
    if len(t) < 6:
        return None
    best = None
    for T in np.arange(lo, hi + 1e-9, 0.0005):
        x = np.minimum(t - T, 0) if kind == 'stop' else np.maximum(t - T, 0)
        if np.count_nonzero(x) < 3 or np.count_nonzero(x) > len(x) - 3:
            continue
        M = np.stack([np.ones_like(t), x], 1)
        coef, *_ = np.linalg.lstsq(M, y, rcond=None)
        e = float(np.sum((M @ coef - y) ** 2))
        if best is None or e < best[0]:
            best = (e, float(T), float(coef[1]))
    return None if best is None else (best[1], best[2], math.sqrt(best[0] / len(t)))


def jumps(t, y, jump):
    """The head's moves: where it jumps more than `jump` between frames. Each is read where its height crosses
    half-way between the level before and the level after (each the median over the frames between moves), between
    the two frames either side. Returns [(time, from, to)]."""
    if len(t) < 3:
        return []
    dy = np.abs(np.diff(y))
    big = np.nonzero(dy > jump)[0]
    runs = []                                    # frame-pair index runs: [first, last]
    for i in big:
        if runs and i <= runs[-1][1] + 2:
            runs[-1][1] = i
        else:
            runs.append([i, i])
    out = []
    for n, (i0, i1) in enumerate(runs):
        lo = runs[n - 1][1] + 2 if n else 0
        hi = runs[n + 1][0] if n + 1 < len(runs) else len(y) - 1
        before = y[max(lo, i0 - 12):i0 + 1]
        after = y[i1 + 1:min(hi, i1 + 13) + 1]
        if len(before) < 1 or len(after) < 1:
            continue
        a, b = float(np.median(before)), float(np.median(after))
        mid = (a + b) / 2
        for k in range(i0, i1 + 1):
            if (y[k] - mid) * (y[k + 1] - mid) <= 0 and y[k + 1] != y[k]:
                out.append((float(t[k] + (mid - y[k]) / (y[k + 1] - y[k]) * (t[k + 1] - t[k])), a, b))
                break
    return out


# ---------------------------------------------------------------- the sound

def audio(path, a, b):
    """Seconds a to b of a sound file (or a video's track), mono float at SR; zeros outside it."""
    lead = max(0.0, -a)
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{max(0.0, a):.6f}', '-t', f'{b - max(0.0, a):.6f}', '-i', path, '-map', 'a:0',
                        '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True)
    x = np.frombuffer(r.stdout, np.float32).astype(np.float64)
    x = np.concatenate([np.zeros(int(round(lead * SR))), x])
    n = int(round((b - a) * SR))
    return np.pad(x, (0, max(0, n - len(x))))[:n]


def sound_onset(path, t0, dur, midi):
    """The note's onset in the sound, on the file's clock (tools/sound-measure.py's rule). (Lesson 6's.)"""
    pre = 0.25
    x = audio(path, t0 - pre, t0 + dur)
    base = 440.0 * 2 ** ((midi - 69) / 12)
    X = np.fft.fft(x)
    f = np.fft.fftfreq(len(x), 1 / SR)
    with np.errstate(divide='ignore', invalid='ignore'):
        semis = np.abs(12 * np.log2(np.where(f > 0, f, 1e-9) / base))
    amp = np.abs(np.fft.ifft(2 * X * np.where(f > 0, 0.5 * (1 + np.cos(np.pi * np.clip(semis - 3, 0, 1))), 0.0)))
    t = np.arange(len(x)) / SR - pre
    held = float(np.median(amp[(t > 0.1) & (t < max(0.12, dur - 0.2))]))
    if held <= 1e-6:
        return None
    near = np.nonzero(np.abs(t) <= 0.06)[0]
    i0 = near[np.argmin(amp[near])]
    rise = np.arange(i0, len(amp))
    hi = rise[np.argmax(amp[rise] >= 0.8 * held)]
    sel = np.arange(i0, hi + 1)
    sel = sel[(amp[sel] >= 0.2 * held) & (amp[sel] <= 0.8 * held)]
    if len(sel) < 10:
        return None
    a, b = np.polyfit(t[sel], amp[sel], 1)
    return t0 + (-b / a)


def path_at(path, t):
    p = np.asarray(path, dtype=np.float64)
    return np.interp(t, p[:, 0], p[:, 1])


def sound_pitch(apath, t0, path, a, b, vib):
    """The sound's pitch (MIDI) from a to b seconds into a voice that starts at t0 on the file's clock, read along its
    drawn path (tools/sound-measure.py's demodulation: flat to 30 Hz, tapered to 55), the drawn vibrato taken off:
    (seconds into the voice, MIDI) every 2 ms."""
    x = audio(apath, t0 + a, t0 + b)
    n = len(x)
    t = a + np.arange(n) / SR
    f0 = 440.0 * 2 ** ((path_at(path, t) - 69) / 12)
    z = x * np.exp(-1j * 2 * np.pi * (np.cumsum(f0) - f0) / SR)
    Z = np.fft.fft(z)
    f = np.abs(np.fft.fftfreq(n, 1 / SR))
    Z *= 0.5 * (1 + np.cos(np.pi * np.clip((f - 30) / 25, 0, 1)))
    df = np.gradient(np.unwrap(np.angle(np.fft.ifft(Z)))) * SR / (2 * np.pi)
    cents = 1200 * np.log2(np.maximum(f0 + df, 1e-9) / f0)
    if vib:
        cents -= vib['extent'] * np.minimum(1.0, np.maximum(t, 0) / vib['growIn']) * np.sin(2 * np.pi * vib['rate'] * t)
    k = np.arange(int(0.03 * SR), n - int(0.03 * SR), int(0.002 * SR))
    return t[k], path_at(path, t[k]) + cents[k] / 100


def sound_moves(t, m, moves):
    """Each move's time in the sound: where the pitch crosses half-way between its two notes, nearest the move."""
    out = []
    for at, a, b in moves:
        mid = (a + b) / 2
        s = np.sign(m - mid)
        ks = np.nonzero(s[:-1] * s[1:] <= 0)[0]
        ks = ks[np.abs(t[ks] - at) < 0.1]
        if not len(ks):
            out.append(None)
            continue
        k = ks[np.argmin(np.abs(t[ks] - at))]
        out.append(float(t[k] + (mid - m[k]) / (m[k + 1] - m[k]) * (t[k + 1] - t[k])) if m[k + 1] != m[k] else float(t[k]))
    return out


# ---------------------------------------------------------------- what SOUNDS says to read

def plan(F, C, s0, s1):
    """The sound cues starting in [s0, s1) of the film, and for each: its lights (note onsets and path starts), and
    for each path its turns and moves (seconds into the voice)."""
    out = []
    for k, c in sorted(C.items(), key=lambda kv: kv[1]['start']):
        if c['type'] != 'sound' or not (s0 - 1e-6 <= c['start'] < s1):
            continue
        for vi, v in enumerate(F.SOUNDS[c['sound']]):
            vib = None if v['timbre'] == 'soft' else F.MERC_VIBRATO
            if v['notes']:
                for i, (m, at, d) in enumerate(v['notes']):
                    out.append({'cue': k, 'voice': vi, 'kind': 'light', 'what': f'note {i + 1} {nm(m)}', 'midi': m, 'dur': d, 'at': at,
                                'film': c['start'] + at})
                continue
            p = [tuple(q) for q in v['path']]
            lead = next((p[i][0] for i in range(1, len(p)) if abs(p[i][1] - p[0][1]) > 1e-9), p[-1][0])
            lead = p[[q[0] for q in p].index(lead) - 1][0] if lead in [q[0] for q in p] else 0.0
            turns, moves = [], []
            for i in range(1, len(p) - 1):
                (ta, ma), (tb, mb), (tc, mc) = p[i - 1], p[i], p[i + 1]
                s_in, s_out = (mb - ma) / (tb - ta), (mc - mb) / (tc - tb)
                if tb - ta >= 0.2 and tc - tb >= 0.2:
                    if s_in != 0 and s_out == 0:
                        turns.append(('stop', tb, mb, f'{nm(ma)} up to {nm(mb)}, level' if s_in > 0 else f'down to {nm(mb)}, level'))
                    elif s_in == 0 and s_out != 0:
                        turns.append(('start', tb, mb, f'leaves {nm(mb)} ' + ('up' if s_out > 0 else 'down')))
            for (ta, ma), (tb, mb) in zip(p[:-1], p[1:]):
                if mb != ma and tb - ta < SHORT:
                    moves.append(((ta + tb) / 2, ma, mb))
            out.append({'cue': k, 'voice': vi, 'kind': 'light', 'what': f'path from {nm(p[0][1])}', 'midi': p[0][1],
                        'dur': lead if lead >= 0.2 else 1.0, 'at': p[0][0], 'film': c['start'] + p[0][0],
                        'path': p, 'moving': lead < 0.2, 'turns': turns, 'moves': moves, 'vib': vib, 'start': c['start']})
    return out


def times_for(ev, off):
    """The scene times at which lab.mjs stills are needed, each a frame of the snapshot's grid (asked 2 ms after it,
    so that it is the frame shown): every frame round each light (SPAN); for a path, every third frame (0.1 s) from
    its light to its last turn or move, and every frame round each turn and over its moves."""
    ks = set()
    frame = lambda t: math.floor(t * SNAP_FPS + 1e-9)
    every = lambda a, b, n=1: set(range(frame(a), frame(b) + 1, n))
    for e in ev:
        v = e['film'] - off
        ks |= every(v + SPAN[0], v + SPAN[1])
        if 'path' not in e or not (e['turns'] or e['moves']):
            continue
        s = e['start'] - off
        dense = [(s + T - TURN_WIN, s + T + TURN_WIN) for _, T, _, _ in e['turns']]
        if e['moves']:
            dense.append((s + e['moves'][0][0] - 0.2, s + e['moves'][-1][0] + 0.25))
        ks |= every(v + SPAN[1], max(b for _, b in dense), 3)
        for a, b in dense:
            ks |= every(a, b)
    return [round(k / SNAP_FPS + 0.002, 4) for k in sorted(ks)]


# ---------------------------------------------------------------- the report

def stamp(p):
    return datetime.datetime.fromtimestamp(os.path.getmtime(p)).strftime('%m-%d %H:%M')


def ages(src, scene):
    """The source's time against its scene file's and the kit's newest file."""
    if os.path.isdir(src):
        fs = [os.path.join(src, f) for f in os.listdir(src) if f.endswith('.png')]
        made = max(os.path.getmtime(f) for f in fs) if fs else 0
        first = min(os.path.getmtime(f) for f in fs) if fs else 0
    else:
        made = first = os.path.getmtime(src)
    lib = os.path.join(ROOT, 'assets/lib')
    kit = max((os.path.join(lib, f) for f in os.listdir(lib) if f.endswith('.js')), key=os.path.getmtime)
    rows = []
    if scene:
        sf = os.path.join(ROOT, 'compositions', scene + '.html')
        rows.append(('scene file', os.path.relpath(sf, ROOT), os.path.getmtime(sf)))
    rows.append(('kit (newest)', os.path.relpath(kit, ROOT), os.path.getmtime(kit)))
    fmt = lambda x: datetime.datetime.fromtimestamp(x).strftime('%m-%d %H:%M')
    made_s = fmt(made) if made == first else f'{fmt(first)} to {fmt(made)}'
    verdict = '; '.join(f"{n} `{p}` {fmt(m)} ({'older than the source' if m <= first else 'NEWER than the source'})" for n, p, m in rows)
    return made_s, verdict


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('source', nargs='?')
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--scene')
    g.add_argument('--film', action='store_true')
    ap.add_argument('--from', dest='frm', type=float, default=0.0)
    ap.add_argument('--stills', action='store_true')
    ap.add_argument('--times', action='store_true')
    ap.add_argument('--audio', default=os.path.join(ROOT, 'assets/audio/full.wav'))
    ap.add_argument('--out', default=os.path.join(ROOT, 'review/sound-01/sync'))
    ap.add_argument('--limit', type=float, default=0.033)
    ap.add_argument('--name')
    args = ap.parse_args()
    F = facts()
    cues = json.load(open(os.path.join(ROOT, 'cues.json')))
    C = cues['cues']
    scenes = json.loads(re.search(r'window\.SCENES\s*=\s*(\{.*\})', open(os.path.join(ROOT, 'assets/scenes.js')).read(), re.S).group(1))
    if args.scene:
        s0, s1 = scenes[args.scene]['start'], scenes[args.scene]['end']
        off = s0 + args.frm                                              # the film time of the source's time 0
    else:
        off, s0, s1 = 0.0, 0.0, cues['total']
    if args.times:
        for t in times_for(plan(F, C, s0, s1), s0):
            print(f'{t:.4f}')
        return
    src = Stills(args.source) if args.stills else Video(args.source, args.frm)
    if args.stills:
        off = s0                                                         # stills are named by scene time
    lo, hi = (src.fs[0][0], src.fs[-1][0]) if args.stills else (0.0, src.dur)
    ev = [e for e in plan(F, C, s0, s1) if lo - 0.01 <= e['film'] - off + PRE[0] and e['film'] - off + POST[0] <= hi + 0.01]
    if not ev:
        raise SystemExit('sync-check: no sound cue in this source')
    self_audio = args.audio == 'self'
    apath = args.source if self_audio else args.audio
    clock = (lambda t: t - off) if self_audio else (lambda t: t)       # film time on the sound file's clock
    back = lambda t: t + off if self_audio else t                       # and back
    rows = []

    def row(e, kind, what, film, heard, shown, detail, extra=''):
        d = None if heard is None or shown is None else shown - heard
        rows.append({'scene': args.scene or 'film', 'cue': e['cue'], 'kind': kind, 'what': what, 'film': round(film, 4),
                     'heard': None if heard is None else round(heard, 4), 'shown': None if shown is None else round(shown, 4),
                     'delta_ms': None if d is None else round(d * 1000, 1), 'detail': detail,
                     'verdict': ('not found' + extra) if d is None else ('FINDING' if abs(d) > args.limit else 'ok')})

    for e in ev:
        v = e['film'] - off
        L = light(list(src.frames(v + SPAN[0], v + SPAN[1])), v, e['dur'], moving=e.get('moving', False))
        so = sound_onset(apath, clock(e['film']), e['dur'], e['midi'])
        heard = None if so is None else back(so)
        shown = None if not L or 'start' not in L else L['start'] + off
        det = 'no light' if not L else (f"{L.get('px')} px" if 'start' not in L else
                                        f"{L['channel']}, {L['px']} px, " + (f"{L.get('how', 'a step')} between frames (± {L['step'] * 500:.0f} ms)" if 'step' in L
                                                                              else f"rise {L['rise'] * 1000:.0f} ms, shape {L.get('shape')}"))
        if not e.get('moving') or not L or 'at' not in L:
            row(e, 'light', e['what'], e['film'], heard, shown, det)
        if 'path' not in e or not (e['turns'] or e['moves']) or not L or 'at' not in L:
            continue
        last = max([T + TURN_WIN for _, T, _, _ in e['turns']] + [m[0] + 0.25 for m in e['moves']])
        if e.get('moving'):
            # a head that sets off at once (it may wait, lit or as a ring, before): followed back and forth from where
            # its stroke first lit, over the onset's frames; its distance from where it waited, fitted with a hinge
            # that starts, gives the moment it sets off
            Fr = list(src.frames(v - 0.12, v + SPAN[1]))
            tt = np.array([q for q, _ in Fr])
            i0 = len(Fr) - 1                                             # found where it moves, last two frames
            at = mover(Fr[i0 - 1][1], Fr[i0][1], L['channel'])
            tb, xb, yb = follow(Fr[i0::-1], at, L['channel'])
            ta, xa, ya = tb[::-1], xb[::-1], yb[::-1]
            tf, xf, yf = ta[-1:], xa[-1:], ya[-1:]
            wait = ta < v - 0.01
            d = np.hypot(xa - np.median(xa[wait]), ya - np.median(ya[wait])) if wait.sum() >= 2 else None
            h = None if d is None else hinge(ta, d, 'start', v - 0.1, v + 0.15)
            ok = h is not None and h[2] <= 1.0
            row(e, 'sets off', e['what'], e['film'], heard, (h[0] + off) if ok else shown,
                (f"the head's distance from where it waited, {len(ta)} frames, rms {h[2]:.2f} px" if ok else
                 f"the head not followed{'' if h is None else f' (rms {h[2]:.1f} px)'}: its stroke's first light instead")
                + f"; the stroke first lit {(L['start'] - v) * 1000:+.0f} ms")
            t, x, y = follow(src.frames(tf[-1] + 0.001, e['start'] - off + last), (xf[-1], yf[-1]), L['channel'])
            t, x, y = np.r_[tf, t], np.r_[xf, x], np.r_[yf, y]
        else:
            # the head, from its light to its last turn or move
            t, x, y = follow(src.frames(L['start'] + 0.001, e['start'] - off + last), L['at'], L['channel'])
        t = t + off                                                      # film time
        span = (e['start'] + min([T - TURN_WIN for _, T, _, _ in e['turns']] + [m[0] - 0.25 for m in e['moves']]), e['start'] + last)
        st, sm = sound_pitch(apath, clock(e['start']), e['path'], max(0.0, span[0] - e['start'] - 0.1), span[1] - e['start'] + 0.1, e['vib'])
        st = st + e['start']                                             # film time
        for kind, T, mb, what in e['turns']:
            c = e['start'] + T
            sel = np.abs(t - c) <= TURN_WIN
            pic = hinge(t[sel], y[sel], kind, c - TURN_SEARCH, c + TURN_SEARCH)
            ss = np.abs(st - c) <= TURN_WIN
            snd = hinge(st[ss], sm[ss], kind, c - TURN_SEARCH, c + TURN_SEARCH)
            det = (f"{int(sel.sum())} frames, rms {pic[2]:.2f} px" if pic else f"{int(sel.sum())} frames") + (f"; sound rms {snd[2] * 100:.1f} c" if snd else '')
            row(e, 'turn', what, c, None if snd is None else snd[0], None if pic is None else pic[0], det)
        if e['moves']:
            pj = jumps(t, y, JUMP * W / 640)
            sj = sound_moves(st - e['start'], sm, e['moves'])
            for i, (at, a, b) in enumerate(e['moves']):
                pic = pj[i][0] if i < len(pj) else None
                heard = None if sj[i] is None else sj[i] + e['start']
                det = f'jump {i + 1} of {len(pj)} the picture makes' + (f', {pj[i][1] - pj[i][2]:+.1f} px' if i < len(pj) else '')
                row(e, 'move', f'{nm(a)} to {nm(b)}', e['start'] + at, heard, pic, det)
            if len(pj) != len(e['moves']):
                rows[-1]['verdict'] += f' (the picture jumps {len(pj)} times, the sound moves {len(e["moves"])})'
    name = args.name or (os.path.basename(os.path.normpath(args.source)).rsplit('.', 1)[0] if args.film else args.scene)
    os.makedirs(args.out, exist_ok=True)
    with open(os.path.join(args.out, name + '.csv'), 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    rel = os.path.relpath(os.path.abspath(args.source), ROOT)
    made, verdict = ages(os.path.abspath(args.source), args.scene)
    md = [f'# Picture against sound: {name}', '',
          f'Source: `{rel}` ({src.kind}), made {made}; its time 0 is film {off:.3f} s. Against it: {verdict}.', '',
          'Sound: `' + (rel if self_audio else os.path.relpath(apath, ROOT)) + f'`. Shown less heard over {args.limit * 1000:.0f} ms is a finding. '
          'Light: where the picture starts lighting the note against its onset. Sets off: where a head that moves at once starts '
          'along its path, against the onset. Turn: the corner of the head\'s height against '
          'the corner of the pitch. Move: the k-th jump of the head against the k-th move of the pitch, each half-way.', '',
          '| Cue | Kind | What | SOUNDS (film s) | Heard (s) | Shown (s) | Shown less heard (ms) | Detail | Verdict |',
          '| --- | ---- | ---- | --------------- | --------- | --------- | --------------------- | ------ | ------- |']
    for r in rows:
        md.append(f"| `{r['cue']}` | {r['kind']} | {r['what']} | {r['film']:.3f} | {r['heard']} | {r['shown']} | {r['delta_ms']} | {r['detail']} | {r['verdict']} |")
    ds = [r['delta_ms'] for r in rows if r['delta_ms'] is not None]
    summary = '; '.join(f"{k} {len(v)}: {min(v):+.1f} to {max(v):+.1f} ms" for k in ('light', 'sets off', 'turn', 'move')
                        for v in [[r['delta_ms'] for r in rows if r['kind'] == k and r['delta_ms'] is not None]] if v)
    nf = sum(r['verdict'].startswith('FINDING') for r in rows)
    nn = sum(r['verdict'].startswith('not found') for r in rows)
    summary = f"{len(rows)} read ({summary}); {nf} over {args.limit * 1000:.0f} ms, {nn} not found" if ds else 'nothing found'
    md += ['', summary]
    finds = [r for r in rows if r['verdict'] != 'ok']
    if finds:
        md += ['', 'Findings: ' + '; '.join(f"`{r['cue']}` {r['kind']} {r['what']} at film {r['film']:.3f} s ({r['verdict']}"
                                           + (f", {r['delta_ms']:+.1f} ms" if r['delta_ms'] is not None else '') + ')' for r in finds)]
    open(os.path.join(args.out, name + '.md'), 'w').write('\n'.join(md) + '\n')
    print(f'sync-check {name}: {summary}')


if __name__ == '__main__':
    main()
