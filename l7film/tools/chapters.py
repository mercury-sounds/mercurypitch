#!/usr/bin/env python3
"""Write captions/chapters.json (the YouTube chapters and the web player's
chapter list) from the scene table, so chapters follow every re-time.

  python3 tools/chapters.py

Each chapter starts where its first scene starts (assets/scenes.js: the cut, 0.15 s before an act
mark), or on its cue (cues.json). Reads both; writes captions/chapters.json. Lesson 7 (tools/CHANGES.md,
the sound step): this film's twelve chapters (STORYBOARD § Scene table), by scene id or cue; the engine and the
check that YouTube will take them are Lesson 6's.
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCENES = json.loads(re.search(r'window\.SCENES\s*=\s*(\{.*\})', open(os.path.join(ROOT, 'assets/scenes.js')).read(), re.S).group(1))

CUES = json.load(open(os.path.join(ROOT, 'cues.json')))['cues']

CHAPTERS = [  # STORYBOARD § Scene table, its YouTube chapters: each over 10 s; a chapter inside a scene names its cue
    ('How much of two octaves?', 's01-cold-open'),  # the cold open, the title and the promise
    ('From Lesson 3', 's04-recall'),               # act1: chapter 1's card, then the recall
    ('What a siren does', 's05-siren'),
    ('Lip trills and "ng"', 's06-sounds'),         # act2
    ('How many notes?', 's07-range'),              # act3
    ('Why the middle?', 's08-middle'),             # act4
    ('Voice types', 's09-types'),                  # act5
    ('Sing it', 's10-sing'),                       # sing
    ('Your turn', 's11-your-turn'),
    ('Quick check', 's12-recap'),                  # recap
    ('Practise it', 'cue:b53'),                    # the rest card, then the practise card, after the recap's clean break
    ('Next time', 's13-next'),                     # next
]
MIN_LEN = 10.0                # YouTube's shortest chapter


def label(t):
    t = int(t)
    return f'{t // 60:02d}:{t % 60:02d}'


def main():
    out = []
    for title, scene in CHAPTERS:
        if scene.startswith('cue:'):
            start = round(CUES[scene[4:]]['start'], 2)
        else:
            start = 0.0 if scene == 's01-cold-open' else round(SCENES[scene]['start'], 2)
        out.append({'title': title, 'start': start, 'label': label(start)})
    total = json.load(open(os.path.join(ROOT, 'cues.json')))['total']
    ends = [c['start'] for c in out[1:]] + [total]
    short = [f"{c['title']} ({e - c['start']:.1f} s)" for c, e in zip(out, ends) if e - c['start'] < MIN_LEN]
    if short or out[0]['start'] != 0.0 or any(b['start'] <= a['start'] for a, b in zip(out, out[1:])):
        raise SystemExit('chapters.py: YouTube needs the first at 0:00, each later and each over 10 s: ' + ', '.join(short))
    os.makedirs(os.path.join(ROOT, 'captions'), exist_ok=True)
    path = os.path.join(ROOT, 'captions', 'chapters.json')
    json.dump(out, open(path, 'w'), indent=1)
    for c in out:
        print(f"{c['label']} {c['title']}")


if __name__ == '__main__':
    main()
