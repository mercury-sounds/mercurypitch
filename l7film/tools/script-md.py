"""Write SCRIPT.md: the narration as a readable script with its timings, from cues.json.

  python3 tools/script-md.py

Reads cues.json and assets/scenes.js; writes SCRIPT.md (the voiced clock).
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
cues = json.load(open(os.path.join(ROOT, 'cues.json')))
C, total = cues['cues'], cues['total']
s = open(os.path.join(ROOT, 'assets/scenes.js')).read()
S = json.loads(s[s.index('=') + 1:].strip().rstrip(';'))
WHO = {'blue': 'MERC', 'orange': 'TAVI'}
# every line an imported take (assets/voice/_elevenlabs.json): the voiced clock; otherwise the scratch clock
_ep = os.path.join(ROOT, 'assets', 'voice', '_elevenlabs.json')
_listed = json.load(open(_ep)) if os.path.exists(_ep) else {}
_lines = [k for k, c in sorted(C.items(), key=lambda kv: kv[1]['start']) if c['type'] == 'line']
STAND_INS = [k for k in _lines if k not in _listed]   # lines still on their scratch take
VOICED = bool(_lines) and not STAND_INS
PARTLY = len(STAND_INS) < len(_lines) and not VOICED
lines = ['# Script (' + ('voiced' if VOICED else f'voiced but for {len(STAND_INS)} lines' if PARTLY else 'scratch clock') + '): Find Your Pitch, Lesson 7, "Slides, sirens and your range"', '',
         f'Generated from `script.json` and `cues.json` by `tools/script-md.py`. Running time {int(total // 60)}:{int(total % 60):02d}.',
         'Times are film time (m:ss.s). Scene headings follow `assets/scenes.js`. The script with its picture notes and facts is SCRIPT-DRAFT.md; this file is its clock, ' + ('on the owner\'s final voices (`assets/voice/_elevenlabs.json`). ' if VOICED else 'on the owner\'s final voices (`assets/voice/_elevenlabs.json`) but for ' + ', '.join(STAND_INS) + ', which are still the scratch voices (local Kokoro). ' if PARTLY else 'on the scratch voices (local Kokoro) until the final voices are imported. ') + 'When the film documents move to docs/plans/find-your-pitch/lessons/07-slides-sirens-range/, this file moves with them. Words are spelled for the voice ("tessitoora", "metso-soprano", "mercurypitch dot com slash vocal range test");',
         'captions and the picture write them as on screen ("tessitura", "mezzo-soprano", "mercurypitch.com/vocal-range-test").', '']
scene_starts = sorted((v['start'], k, v['title']) for k, v in S.items())
si = 0
def mmss(t):
    t = round(t, 1)  # round first, so 299.99 prints 5:00.0, never 4:60.0
    return f'{int(t // 60)}:{t % 60:04.1f}'
def secs(d):
    return f'{d:.1f}' if abs(d * 10 - round(d * 10)) < 1e-6 else f'{d:.2f}'
for k, c in sorted(C.items(), key=lambda kv: kv[1]['start']):
    while si < len(scene_starts) and scene_starts[si][0] <= c['start'] + 1e-6:
        lines += ['', f'## {scene_starts[si][1]}: {scene_starts[si][2]} ({mmss(scene_starts[si][0])})', '']
        si += 1
    t = mmss(c['start'])
    if c['type'] == 'line':
        lines.append(f"- `{t}` **{WHO[c['who']]}:** {c['text']}")
    elif c['type'] == 'sing':
        lines.append(f"- `{t}` *{WHO[c['who']].title()} sings {c['note']} ({c['dur']:.1f} s).*")
    elif c['type'] == 'sound':
        lines.append(f"- `{t}` *Sound: {c['sound']} ({secs(c['dur'])} s).*")
    elif c['type'] == 'pause':
        lines.append(f"- `{t}` *Pause: {k} ({secs(c['dur'])} s).*")
    elif c['type'] == 'sting':
        lines.append(f"- `{t}` *Sting: {k}.*")
open(os.path.join(ROOT, 'SCRIPT.md'), 'w').write('\n'.join(lines) + '\n')
print('SCRIPT.md written')
