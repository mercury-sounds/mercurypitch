#!/usr/bin/env python3
"""Picture against sound: for every sung note, the frame where the picture lights it (its bead, its
cell, its stretch of the guide's path) against the note's onset in the sound. Read-only: it reads the
video (or stills), the cue sheet, assets/scenes.js, tools/facts-check.py's SOUNDS and the sound file,
and writes only its report.

  python3 -I tools/sync-check.py <video> --scene <scene-id>        a scene's lab clip (frame 0 = the scene's start)
  python3 -I tools/sync-check.py <video> --film                    a film render (frame 0 = film 0)
  python3 -I tools/sync-check.py <dir> --scene <scene-id> --stills stills named still-<scene time>.png (tools/lab.mjs)
      [--audio <file>]   where the onsets are heard: default assets/audio/full.wav on the film clock; a video's
                         own track with --audio=self (on the video's clock)
      [--out <dir>]      default review/sound-01/sync; writes <name>.md and <name>.csv
      [--limit 0.033]    seconds: a light further than this from its note's onset is a finding

How it finds a light. Every light in this film rises linearly over 0.2 s from its note's onset
(L.TUNE.litAt: a bead's fill turns to the singer's colour, the guide's path to amber), from chrome,
ink or ground, which carry almost no colour. So each frame is read as its chroma (the largest of R, G
and B less the smallest) at 640 x 360. For each note, the pixels whose chroma rises by 40 or more from
the 0.25 s before the onset to 0.22 to 0.38 s after it, and holds steady in both (so a host moving, or
a light already fading, is not counted), are the note's light; their mean chroma, frame by frame, is
scaled 0 to 1 between those two levels (each pixel's colour, less its grey, carried along its own
change: see light()), and a ramp fitted to it gives the moment the light starts and its rise time
(see ramp(): a straight ramp, or a curved one where a bead fades in as it lights). A frame k of a render shows
time k / fps. The sound's onset is measured, not assumed: the note's fundamental in the sound file,
band-passed round it, its amplitude fitted between 20 and 80 per cent of its held level and taken
back to zero (tools/sound-measure.py's rule), so the tool runs unchanged on a lab clip and on the film.

New for Lesson 6 (tools/CHANGES.md, the sound step).
"""
import argparse, csv, importlib.util, json, os, re, subprocess, sys
from collections import deque
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SR = 48000
W, H = 640, 360
PRE, POST = (-0.25, -0.03), (0.22, 0.38)     # seconds from the onset: the two levels the light is read between
SPAN = (-0.30, 0.42)                         # the frames kept round each onset
RISE, STEADY, MIN_PX = 40.0, 8.0, 20          # chroma rise, its steadiness (std) and the smallest light, in pixels
NAMES = ['C', 'C♯', 'D', 'D♯', 'E', 'F', 'F♯', 'G', 'G♯', 'A', 'A♯', 'B']


def facts():
    spec = importlib.util.spec_from_file_location('facts_check', os.path.join(HERE, 'facts-check.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def probe(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=r_frame_rate,nb_frames:format=duration',
                        '-of', 'json', path], capture_output=True, text=True, check=True)
    j = json.loads(r.stdout)
    a, b = j['streams'][0]['r_frame_rate'].split('/')
    return float(a) / float(b), float(j['format']['duration'])


def chroma(x):
    return x.max(-1).astype(np.float32) - x.min(-1).astype(np.float32)


def frames_video(path, wanted, fps):
    """Yield (time, chroma) for the frames whose index is in `wanted`, decoding the video once."""
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', path, '-vf', f'scale={W}:{H}:flags=area', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                         stdout=subprocess.PIPE)
    size, k, last = W * H * 3, 0, max(wanted) if wanted else -1
    while k <= last:
        buf = p.stdout.read(size)
        if len(buf) < size:
            break
        if k in wanted:
            yield k / fps, np.frombuffer(buf, np.uint8).reshape(H, W, 3)
        k += 1
    p.kill()
    p.wait()


def frames_stills(d):
    out = []
    for f in os.listdir(d):
        m = re.fullmatch(r'still-(-?[\d.]+)\.png', f)
        if m:
            raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', os.path.join(d, f), '-vf', f'scale={W}:{H}:flags=area', '-f', 'rawvideo',
                                  '-pix_fmt', 'rgb24', '-'], capture_output=True, check=True).stdout
            out.append((float(m.group(1)), np.frombuffer(raw, np.uint8).reshape(H, W, 3)))
    return sorted(out, key=lambda x: x[0])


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
    """The note's onset in the sound, on the file's clock (tools/sound-measure.py's rule)."""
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


def ramp(ts, u, end=0.35):
    """The light's start: u fitted, over the frames from 0.15 s before the onset to 0.35 s after it, by
    0 until t0, then ((t - t0) / r) ** p to 1 at t0 + r, p from 1 (a light alone, L.TUNE.litAt) to 2 (a
    bead that fades in as it lights, its alpha and its light both ramps from the onset: s12's). Each p
    is fitted as a line through u ** (1 / p) over the frames between 3 and 97 per cent; the p whose
    curve best fits u wins. Returns (t0, r, p, frames) or None."""
    win = (ts > -0.15) & (ts < end)
    best = None
    for p in np.arange(1.0, 2.0001, 0.05):
        sel = win & (u > 0.03) & (u < 0.97)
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


def light(frames, v, dur=1.0):
    """The light of the note whose onset is at video time v: (start, rise seconds, pixels, frames used).
    Its pixels are found by their chroma; its progress, frame by frame, is each pixel's colour, less its
    grey (the mean of R, G and B), carried along its own change from before to lit (a projection). A
    blend moves that at an even pace whatever the colour (chroma alone dips first on a cool chrome turning
    orange, and read Tavi's light 50 ms late), and a chrome bead fading in on the ground, a change of grey
    alone, does not move it (a full-colour projection read `auld`'s lights 120 ms early)."""
    ts = np.array([t for t, _ in frames]) - v
    rgb = np.stack([c for _, c in frames]).astype(np.float32)
    # the lit level is read inside the note: a quaver's light starts down 0.25 s after its onset
    pre, post = (ts >= PRE[0]) & (ts <= PRE[1]), (ts >= min(POST[0], dur - 0.05)) & (ts <= min(POST[1], dur))
    first = False
    if pre.sum() < 2 and post.sum() >= 2 and ts.min() >= -1e-6 and ts.min() <= 0.001:
        pre, first = ts <= 0.001, True       # the onset is the source's first frame (a scene that opens on its sound)
    if pre.sum() < 1 or post.sum() < 2:
        return None
    ch = chroma(rgb)
    a, b = np.median(ch[pre], 0), np.median(ch[post], 0)
    mask = (b - a >= RISE) & (ch[post].std(0) <= STEADY)
    if not first:
        mask &= ch[pre].std(0) <= STEADY
    px = int(mask.sum())
    if px < MIN_PX:
        return {'px': px}
    col = rgb[:, mask]
    col = col - col.mean(-1, keepdims=True)                              # the colour plane: no grey
    c0, c1 = col[pre].mean(0), col[post].mean(0)                         # (px, 3) each
    d = c1 - c0
    u = ((col - c0) * d).sum((1, 2)) / (d * d).sum()
    fit = ramp(ts, u, min(0.35, dur + 0.01))
    if fit:
        t0, r, p, n = fit
        return {'px': px, 'start': v + t0, 'rise': r, 'shape': p, 'n': n}
    # a light faster than the frames: the first frame over half, less half a frame
    i = np.argmax(u > 0.5)
    step = float(np.median(np.diff(ts))) if len(ts) > 1 else 0.0
    return {'px': px, 'start': v + ts[i] - step / 2, 'rise': 0.0, 'n': int(sel.sum())}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('source')
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--scene')
    g.add_argument('--film', action='store_true')
    ap.add_argument('--stills', action='store_true')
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
        off, s0, s1 = scenes[args.scene]['start'], scenes[args.scene]['start'], scenes[args.scene]['end']
    else:
        off, s0, s1 = 0.0, 0.0, cues['total']
    if args.stills:
        stills = frames_stills(args.source)
        fps, dur = None, (stills[-1][0] if stills else 0.0)
    else:
        fps, dur = probe(args.source)
    s1 = min(s1, off + dur)
    self_audio = args.audio == 'self'
    apath = args.source if self_audio else args.audio
    clock = (lambda t: t - off) if self_audio else (lambda t: t)       # film time on the sound file's clock
    # one event per onset of every sound cue in the span (two voices on one onset light one thing)
    events = []
    for k, c in sorted(C.items(), key=lambda kv: kv[1]['start']):
        if c['type'] != 'sound' or not (s0 - 1e-6 <= c['start'] < s1):
            continue
        byon = {}
        for i, (vc, m, at, d) in enumerate(F.SOUNDS[c['sound']]):
            byon.setdefault(round(at, 6), []).append((i + 1, vc, m, d))
        for at, ns in sorted(byon.items()):
            low = min(ns, key=lambda n: n[2])
            events.append({'cue': k, 'notes': [n[0] for n in ns], 'voices': '+'.join(n[1] for n in ns),
                           'name': ' '.join(NAMES[n[2] % 12] + str(n[2] // 12 - 1) for n in ns), 'midi': low[2], 'dur': low[3],
                           'film': round(c['start'] + at, 4), 'v': c['start'] + at - off})
    if not events:
        raise SystemExit('sync-check: no sound cue in this span')
    # the frames: round each onset, streamed so only a few are held at once
    rows = []
    if args.stills:
        for e in events:
            fr = [(t, c) for t, c in stills if SPAN[0] <= t - e['v'] <= SPAN[1]]
            e['light'] = light(fr, e['v'], e['dur']) if len(fr) >= 4 else None
    else:
        idx = {}
        for j, e in enumerate(events):
            for k in range(int(np.ceil((e['v'] + SPAN[0]) * fps)), int(np.floor((e['v'] + SPAN[1]) * fps)) + 1):
                if k >= 0:
                    idx.setdefault(k, []).append(j)
        last_of = {}
        for k, js in idx.items():
            for j in js:
                last_of[j] = max(last_of.get(j, -1), k)
        buf = deque()
        done = set()
        for t, c in frames_video(args.source, set(idx), fps):
            buf.append((t, c))
            k = int(round(t * fps))
            for j in idx.get(k, []):
                if last_of[j] == k and j not in done:
                    e = events[j]
                    fr = [(tt, cc) for tt, cc in buf if SPAN[0] - 1e-9 <= tt - e['v'] <= SPAN[1] + 1e-9]
                    e['light'] = light(fr, e['v'], e['dur'])
                    done.add(j)
            while buf and buf[0][0] < t - (SPAN[1] - SPAN[0]) - 0.05:
                buf.popleft()
    for e in events:
        so = sound_onset(apath, clock(e['film']), e['dur'], e['midi'])
        heard = None if so is None else so - clock(0.0)
        L = e.get('light')
        start = None if not L or 'start' not in L else L['start'] + off
        ref = heard if heard is not None else e['film']
        d = None if start is None else start - ref
        rows.append({'scene': args.scene or 'film', 'cue': e['cue'], 'notes': ','.join(map(str, e['notes'])), 'voices': e['voices'], 'name': e['name'],
                     'film': e['film'], 'sound_onset': None if heard is None else round(heard, 4), 'light_start': None if start is None else round(start, 4),
                     'delta_ms': None if d is None else round(d * 1000, 1), 'rise_ms': None if not L or 'rise' not in L else round(L['rise'] * 1000),
                     'shape': None if not L else L.get('shape'),
                     'px': None if not L else L.get('px'), 'frames': None if not L else L.get('n'),
                     'verdict': 'no light found' if d is None else ('FINDING' if abs(d) > args.limit else 'ok')})
    name = args.name or (os.path.basename(os.path.normpath(args.source)).rsplit('.', 1)[0] if args.film else f'{args.scene}')
    os.makedirs(args.out, exist_ok=True)
    with open(os.path.join(args.out, name + '.csv'), 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    src = os.path.relpath(os.path.abspath(args.source), ROOT)
    md = [f'# Picture against sound: {name}', '',
          f'Source: `{src}`' + (f' ({fps:g} fps, {dur:.2f} s)' if fps else ' (stills)') + f'; its frame 0 is film {off:.3f} s. Sound: `'
          + (src if self_audio else os.path.relpath(apath, ROOT)) + f'`. A light more than {args.limit * 1000:.0f} ms from its onset is a finding.', '',
          '| Cue | Notes | Voices | Note | Film onset (s) | Heard (s) | Light starts (s) | Light less sound (ms) | Rise (ms) | Shape | Pixels | Verdict |',
          '| --- | ----- | ------ | ---- | -------------- | --------- | ---------------- | --------------------- | --------- | ----- | ------ | ------- |']
    for r in rows:
        md.append(f"| `{r['cue']}` | {r['notes']} | {r['voices']} | {r['name']} | {r['film']:.3f} | {r['sound_onset']} | {r['light_start']} | "
                  f"{r['delta_ms']} | {r['rise_ms']} | {r['shape']} | {r['px']} | {r['verdict']} |")
    ds = [r['delta_ms'] for r in rows if r['delta_ms'] is not None]
    finds = [r for r in rows if r['verdict'] != 'ok']
    summary = (f"{len(rows)} lights, {len(ds)} found: light less sound {min(ds):+.1f} to {max(ds):+.1f} ms (median {np.median(ds):+.1f}); "
               f"{sum(r['verdict'] == 'FINDING' for r in rows)} over {args.limit * 1000:.0f} ms, {sum(r['verdict'] == 'no light found' for r in rows)} not found") if ds else 'no light found'
    md += ['', summary]
    if finds:
        md += ['', 'Findings: ' + '; '.join(f"`{r['cue']}` note {r['notes']} at film {r['film']:.3f} s ({r['verdict']}"
                                           + (f", {r['delta_ms']:+.1f} ms" if r['delta_ms'] is not None else '') + ')' for r in finds)]
    open(os.path.join(args.out, name + '.md'), 'w').write('\n'.join(md) + '\n')
    print(f'sync-check {name}: {summary}')


if __name__ == '__main__':
    main()
