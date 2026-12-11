#!/usr/bin/env python3
"""The board's stills as data for the kit's probe: every still of tools/board-geom.py with each of its type boxes
and strokes, in screen px, as lab/kit-probe/board.json. Nothing in board-geom.py is changed or re-timed; this only
reads its list. Run from the film's root:  python3 -I lab/kit-src/board-export.py"""
import importlib.util, json, os, sys
sys.dont_write_bytecode = True                     # leave no __pycache__ in tools/ (board-geom.py is imported)
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
sys.path.insert(0, os.path.join(ROOT, 'tools'))
spec = importlib.util.spec_from_file_location('board_geom', os.path.join(ROOT, 'tools', 'board-geom.py'))
bg = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bg)
out = {}
for name, items, hosts in bg.M:
    rows = []
    for it in items:
        b = it.box() if it.kind == 'type' else it.bbox()
        r = {'kind': it.kind, 'cls': type(it).__name__, 'name': it.name, 'box': [round(v, 2) for v in b]}
        if it.kind == 'type':
            r.update(size=round(it.size, 2), base=round(it.base, 2), text=getattr(it, 'text', ''))
        else:
            for k in ('w', 'out'):
                if hasattr(it, k):
                    r[k] = round(getattr(it, k), 3)
        rows.append(r)
    out[name] = {'hosts': hosts, 'items': rows}
p = os.path.join(ROOT, 'lab', 'kit-probe', 'board.json')
os.makedirs(os.path.dirname(p), exist_ok=True)
json.dump({'stills': out}, open(p, 'w'), indent=0, ensure_ascii=False)
print(f'{len(out)} stills, {sum(len(v["items"]) for v in out.values())} boxes -> lab/kit-probe/board.json')
