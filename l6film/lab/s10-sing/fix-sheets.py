#!/usr/bin/env python3
"""Group D's fix round: frame-exact sheets from the 60 fps lab clips (LEAD-ANSWERS 129, the brief's Prove list).
Each tile is one 60 fps frame, labelled with its film time. Run from the film's root after fix-chain.sh:
  python3 -I lab/s10-sing/fix-sheets.py
Writes lab/s10-sing/sheet-fix-*.png and lab/s11-your-turn/sheet-fix-*.png."""
import os, subprocess
ROOT = os.getcwd()
START = {'s10-sing': 353.635, 's11-your-turn': 384.225}
def sheet(sid, name, f0, f1, step=1, cols=6, w=480, crop=None):
    clip = f'lab/{sid}/clip-60.mp4'
    a, b = round((f0 - START[sid]) * 60), round((f1 - START[sid]) * 60)
    frames = list(range(a, b + 1, step))
    sel = '+'.join(f'eq(n\\,{n})' for n in frames)
    rows = (len(frames) + cols - 1) // cols
    vf = f"select='{sel}',setpts=N/TB"
    if crop: vf += f',crop={crop}'
    vf += f",scale={w}:-2,tile={cols}x{rows}:padding=4"      # the tiles in frame order; their film times are printed
    out = f'lab/{sid}/sheet-fix-{name}.png'
    subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-i', clip, '-vf', vf, '-frames:v', '1', '-vsync', '0', out], check=True)
    times = ', '.join(f'{START[sid] + n / 60:.3f}' for n in frames)
    print(f'{out}: {len(frames)} frames, {cols} a row, film times {times}')
sheet('s10-sing', 'handover-every-frame', 356.15, 356.40, 1, 5)
sheet('s10-sing', 'handover-353.9-358.5', 353.90, 358.50, 15, 6)
sheet('s11-your-turn', '401.7-402.0', 401.70, 402.00, 1, 6, 480, '1000:700:150:100')
sheet('s11-your-turn', '416.2-416.9', 416.20, 416.90, 1, 7, 400, '1000:700:150:100')
sheet('s11-your-turn', '434.2-434.5', 434.20, 434.50, 1, 6, 480, '1000:700:150:100')
