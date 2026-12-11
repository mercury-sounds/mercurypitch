#!/usr/bin/env python3
"""Listening copies: for each scene that plays a sound or a sting (from assets/audio/mix-report.json, placed in
its scene by assets/scenes.js), the newest 30 fps lab clip that covers the whole scene, its video stream copied (no
re-render), with the scene's span of assets/audio/full.wav as AAC 128k, into renders/listen/<scene>-listen.mp4.

A clip covers the scene when it runs at 30 fps and lasts at least the scene's length less one frame (a cut clip
or a part does not). A scene with no such clip is named and skipped: render it first (tools/lab.mjs --clip).
ffmpeg goes through the scratch folder's bin/heavy when it is there ($HEAVY overrides).
  python3 tools/listen.py
"""
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_heavy = os.environ.get('HEAVY') or os.path.join(os.path.dirname(ROOT), 'bin', 'heavy')
HEAVY = [_heavy] if os.access(_heavy, os.X_OK) else []
FPS = 30


def probe(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                        'stream=r_frame_rate:format=duration', '-of', 'json', path],
                       capture_output=True, text=True, check=True)
    j = json.loads(r.stdout)
    num, den = j['streams'][0]['r_frame_rate'].split('/')
    return float(num) / float(den), float(j['format']['duration'])


def main():
    js = open(os.path.join(ROOT, 'assets/scenes.js')).read()
    scenes = json.loads(re.search(r'window\.SCENES\s*=\s*(\{.*\})', js, re.S).group(1))
    report = json.load(open(os.path.join(ROOT, 'assets/audio/mix-report.json')))
    total = report['total']
    order = sorted(scenes, key=lambda k: scenes[k]['start'])
    span = {k: (scenes[k]['start'], scenes[order[i + 1]]['start'] if i + 1 < len(order) else total)
            for i, k in enumerate(order)}
    at = [v['start'] for v in report['sounds'].values()] + [v['first'] for v in report['stings'].values()]
    playing = [k for k in order if any(span[k][0] <= t < span[k][1] for t in at)]
    out = os.path.join(ROOT, 'renders/listen')
    os.makedirs(out, exist_ok=True)
    missing = []
    for k in playing:
        t0, t1 = span[k]
        lab = os.path.join(ROOT, 'lab', k)
        clips = []
        for f in (os.listdir(lab) if os.path.isdir(lab) else []):
            if f.endswith('.mp4'):
                p = os.path.join(lab, f)
                fps, dur = probe(p)
                if abs(fps - FPS) < 0.01 and dur >= t1 - t0 - 1.0 / FPS:
                    clips.append((os.path.getmtime(p), f, dur))
        if not clips:
            missing.append(k)
            print(f'{k}: no 30 fps clip covers the scene ({t1 - t0:.3f} s); skipped')
            continue
        _, f, dur = max(clips)
        dst = os.path.join(out, f'{k}-listen.mp4')
        subprocess.run(HEAVY + ['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(lab, f), '-ss', f'{t0:.3f}',
                                '-t', f'{dur:.3f}', '-i', os.path.join(ROOT, 'assets/audio/full.wav'),
                                '-map', '0:v:0', '-map', '1:a:0', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '128k',
                                '-shortest', '-movflags', '+faststart', dst],
                       check=True, stdin=subprocess.DEVNULL)
        print(f'{k}: lab/{k}/{f} ({dur:.3f} s) + full.wav from {t0:.3f} s -> renders/listen/{k}-listen.mp4 '
              f'{os.path.getsize(dst) / 1e6:.1f} MB')
    sys.exit(1 if missing else 0)


if __name__ == '__main__':
    main()
