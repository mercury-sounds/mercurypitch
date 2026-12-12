"""LEAD-ANSWERS 185, item 1 (and 187, item 1): the blinks each NO_WINK line has where `listen` held its shut eye (the line's
start to 3 s after it, or its end + 0.12 s if sooner), and the states each pass is in while the line runs,
from a shots folder. Usage: python3 -I lab/final-run/nowink-blinks.py <shots dir>"""
import json
import sys
BA = {'idle': ((1.1, 3.9, 4.18, 6.6), 8.0), 'sing': ((2.7, 6.9), 9.0), 'listen': ((3.3,), 6.0)}
C = json.load(open('cues.json'))['cues']


def blinks(d):
    fs = d['filmStart']
    cues = sorted(d['cues'], key=lambda c: c['t'])
    end = fs + d['duration']
    out = []
    for i, c in enumerate(cues):
        s0 = c['t'] + fs
        s1 = cues[i + 1]['t'] + fs if i + 1 < len(cues) else end
        times, per = BA.get(c['state'], ((), 1.0))
        k = 0
        while times and s0 + k * per + times[0] < s1:
            out += [(round(s0 + k * per + b, 3), round(min(s1, s0 + k * per + b + 0.22) - (s0 + k * per + b), 3)) for b in times if s0 + k * per + b < s1]
            k += 1
    return out


# LEAD-ANSWERS 187, item 1: the lines are now both hosts' from b29's start to b53's end, and b51 (merc-shots.py's
# NO_WINK_SPAN); 185's (b30 to b42a, b41, o10, o11) are among them
span = lambda who: [k for k, c in C.items() if c.get('type') == 'line' and c['who'] == who and c['start'] >= C['b29']['start'] - 1e-9
                    and c['end'] <= C['b53']['end'] + 1e-9]
nw = {'m-orange': span('blue') + ['b51'], 'm-blue': ['o10', 'o11'] + span('orange')}
bad = 0
for p, ids in nw.items():
    d = json.load(open(f'{sys.argv[1]}/{p}.json'))
    B = blinks(d)
    for cid in sorted(ids, key=lambda k: C[k]['start']):
        a = C[cid]['start']
        e = min(a + 3, C[cid]['end'] + 0.12)
        inw = [b for b in B if a - 1e-6 <= b[0] < e]
        sts = sorted({c['state'] for c in d['cues'] if a <= c['t'] + d['filmStart'] < C[cid]['end'] + 0.12}
                     | {next(c['state'] for c in reversed(d['cues']) if c['t'] + d['filmStart'] <= a + 1e-9)})
        bad += len(inw) > 1 or 'listen' in sts or any(x[1] > 0.25 for x in inw)
        print(f"{p:9s} {cid:5s} {a:8.3f} to {e:8.3f}  blinks {[f'{t:.3f} ({l:.2f} s)' for t, l in inw]}  states {sts}")
print(f'{bad} lines with a listen, more than one blink, or a blink over 0.25 s')
# (LEAD-ANSWERS 187, item 1: "each speaker still talks through its line") the speaker's own pass over each line: the
# states from the line's start to its end; a line whose speaker is not in `sing` all through it is listed
mute = 0
for p, ids in nw.items():
    q = 'm-blue' if p == 'm-orange' else 'm-orange'
    d = json.load(open(f'{sys.argv[1]}/{q}.json'))
    for cid in sorted(ids, key=lambda k: C[k]['start']):
        a, e = C[cid]['start'], C[cid]['end']
        sts = sorted({c['state'] for c in d['cues'] if a < c['t'] + d['filmStart'] < e}
                     | {next(c['state'] for c in reversed(d['cues']) if c['t'] + d['filmStart'] <= a + 1e-9)})
        if sts != ['sing']:
            mute += 1
            print(f'speaker {q:9s} {cid:5s} {a:8.3f} to {e:8.3f}  states {sts}')
print(f'{mute} lines whose speaker is not in `sing` all through them')
