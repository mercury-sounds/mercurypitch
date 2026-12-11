"""The 60 fps draft's sync against the sound step's stills, event by event (Part B; LEAD-ANSWERS 180's question).

  python3 -I lab/final-run/tools-B/sync-lag.py > review/film-01/sync/LAG.md

Reads review/film-01/sync/film-draft-01.csv (tools/sync-check.py --film on the draft) and the sound step's per-scene
tables on stills (review/sound-01/sync/<scene>.csv: s01, s05, s06, s08, s09, s11), matched by cue, kind and what.
The stills were rendered on an earlier clock, so only shown less heard is compared, never film times. A still shows the
30 fps frame floor(30 t) / 30, so a stills reading carries up to 33 ms of its own grid; the draft's grid is 16.7 ms.
"""
import csv
import statistics as st

STILLS = ['s01-cold-open', 's05-siren', 's06-sounds', 's08-middle', 's09-types', 's11-your-turn']
key = lambda r: (r['cue'], r['kind'], r['what'])
film = list(csv.DictReader(open('review/film-01/sync/film-draft-01.csv')))
still = {}
for s in STILLS:
    for r in csv.DictReader(open(f'review/sound-01/sync/{s}.csv')):
        still[key(r)] = r
print('# Picture against sound on film-draft-01 (60 fps), against the sound step\'s stills\n')
print('Shown less heard (ms) on the draft, on the stills (the timeline itself, read at 30 fps), and the draft less the stills:')
print('the lag the render adds. One 60 fps frame is 16.7 ms.\n')
print('| Cue | Kind | What | Draft (ms) | Stills (ms) | Draft less stills (ms) |')
print('| --- | --- | --- | --- | --- | --- |')
by = {}
for r in film:
    s = still.get(key(r))
    d = float(r['delta_ms']) if r['delta_ms'] else None
    e = float(s['delta_ms']) if s and s['delta_ms'] else None
    lag = None if d is None or e is None else d - e
    if lag is not None:
        by.setdefault(r['kind'], []).append(lag)
    print(f"| `{r['cue']}` | {r['kind']} | {r['what']} | {d if d is not None else '-'} | {e if e is not None else '-'} | {f'{lag:+.1f}' if lag is not None else '-'} |")
print()
allv = [v for vs in by.values() for v in vs]
for k, vs in by.items():
    print(f'- {k}: {len(vs)} events, draft less stills {min(vs):+.1f} to {max(vs):+.1f} ms, median {st.median(vs):+.1f}')
print(f'- all: {len(allv)} events, median {st.median(allv):+.1f} ms, mean {st.mean(allv):+.1f} ms')
