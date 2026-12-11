"""The final run's holds table (Part A, item 9): per scene, measure.py's holds on the 60 fps clip (hosts in) and the
masked holds (mholds.py, hosts masked), against the scene drafts' measure.py numbers (lab/<id>/BUILD-NOTES.md).
Reads lab/final-run/checks-A/<id>/measure/summary.md and holds.txt; prints a Markdown table. Writes nothing.

  python3 -I lab/final-run/holds-table.py
"""
import os
import re

DRAFT = {'s01-cold-open': '1.0', 's02-title': '-', 's03-promise': '0.6', 's04-recall': '0.4', 's05-siren': '0.6',
         's06-sounds': '0.3', 's07-range': '0.1', 's08-middle': '0.3 (critic 2.5; 0.5 on the 60 fps climb)',
         's09-types': '0.6 (critic 2.8)', 's10-sing': '0.8', 's11-your-turn': '0.7', 's12-recap': '0.6',
         's13-next': '0.5', 's14-end': '0.0'}
C = 'lab/final-run/checks-A'
print('| Scene | Draft (measure.py, per 30 s) | measure.py now: total, per 30 s, longest | masked: total of the scene, per 30 s | masked runs of 0.4 s or more inside a line |')
print('| - | - | - | - | - |')
for s in DRAFT:
    m = h = r = '-'
    p = os.path.join(C, s, 'measure', 'summary.md')
    if os.path.exists(p):
        x = re.search(r'\*\*Inside the film:\*\* ([\d.]+) s \(([\d.]+) s per 30 s\), longest ([\d.]+) s', open(p).read())
        m = f'{x[1]} s, {x[2]}, {x[3]} s' if x else '?'
    p = os.path.join(C, s, 'holds.txt')
    if os.path.exists(p):
        t = open(p).read()
        x = re.search(r'masked holds ([\d.]+) s of ([\d.]+) s \(([\d.]+) s per 30 s\)', t)
        h = f'{x[1]} of {x[2]} s, {x[3]}' if x else '?'
        y = re.search(r'runs of 0.4 s or more inside a line: ([\d.]+) s', t)
        r = f'{y[1]} s' if y else '?'
    print(f'| {s} | {DRAFT[s]} | {m} | {h} | {r} |')
