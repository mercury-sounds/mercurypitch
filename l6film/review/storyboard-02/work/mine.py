"""My own arithmetic for the findings (no board_lib): chart places, transitions, pulses."""
import math
X = lambda i: 420 + 160 * i
Y = lambda k: 745 - 30 * k
p2 = lambda u: 2 * u * u if u < 0.5 else 1 - 2 * (1 - u) ** 2
def place(s, dx, dy): return lambda x, y: (s * x + dx, s * y + dy)

print('== 9f: the board opens (315.92-316.40, y 535-787) while the chart rises 80 px (315.92-316.72)')
PA = place(1.15, -133, -299)
yC = PA(0, Y(0))[1]
for t in (315.92, 316.00, 316.10, 316.20, 316.30, 316.35, 316.40):
    rise = 80 * p2((t - 315.92) / 0.8)
    print(f'  t {t:.2f}: rise {rise:5.1f}; C-row beads y {yC - 23 - rise:6.1f} to {yC + 23 - rise:6.1f}; ladder "C" y {yC + 16.8 - 34.3 - rise:6.1f} to {yC + 16.8 + 0.5 - rise:6.1f}; board top 535')
print('  with the rise started at 315.56:')
for t in (315.92, 316.00, 316.05):
    rise = 80 * p2((t - 315.56) / 0.8)
    print(f'  t {t:.2f}: rise {rise:5.1f}; beads bottom {yC + 23 - rise:6.1f}; "C" bottom {yC + 17.3 - rise:6.1f}')

print('== 6b: the chart shrinks P1 -> band 1 (112.50-113.70) while band 2 rows (y 494-719) and the specimen rows (x 1180-1680, y 150-630) fade in 112.50-113.10')
P1, B1 = (1.2, -144, -186), (0.75, -25, -205)
for t in (112.5, 112.8, 113.1, 113.3, 113.5, 113.7):
    u = p2((t - 112.5) / 1.2)
    s, dx, dy = [a + (b - a) * u for a, b in zip(P1, B1)]
    f = place(s, dx, dy)
    x0, y0 = f(340, 280); x1, y1 = f(1500, 760)
    print(f'  t {t:.1f}: chart rows x {x0:6.0f} to {x1:6.0f}, y {y0:5.0f} to {y1:5.0f} (16 rows; rows 10-15 fading), row {30 * s:4.1f} px')

print('== pulses (1.2 about the left baseline; a bead 1.2 about its centre)')
# 7h/7j: line on A at P7; letters baseline 706, 48 px (real cap 33.8)
bead_bottom = 640 + 20 * 1.2
print(f'  7h 200.26: bead 1 bottom {bead_bottom:.1f}; letter "A" top at rest {706 - 33.8:.1f}, pulsed {706 - 33.8 * 1.2:.1f}; gap {706 - 33.8 * 1.2 - bead_bottom:.1f} px')
print(f'  7j 207.25 (beads only): gap {706 - 33.8 - bead_bottom:.1f} px')
# 10d: guide names at F0, 44 px; mi right-aligned 986 (49.1 wide), fa right-aligned 930 (43.3 wide)
mi_l = 986 - 49.1; fa_l = 930 - 43.3
print(f'  10d 370.37: "fa" x {fa_l:.1f} to {930:.1f}, pulsed to {fa_l + 43.3 * 1.2:.1f}; "mi" starts {mi_l:.1f}: overlap {fa_l + 43.3 * 1.2 - mi_l:.1f} px in x; rows 24 px apart, heights 32.6 and 31.2')
print(f'       "do" right edge pulsed {986 - 50.9 + 50.9 * 1.2:.1f}; its bar starts x 1004')
# 4c: "D" right-aligned 456, 35.9 wide; house x 472
print(f'  4c 61.14: "D" right edge pulsed {456 - 35.9 + 35.9 * 1.2:.1f}; the house starts x 472: {472 - (456 - 35.9 + 35.9 * 1.2):.1f} px')
# 8c: rings r 30 -> 36 at (360,640),(520,640); mark 1 "same" centred 440, baseline 700, with a glyph: est box x 386-494, top 674.8
for lab, bx, top in (('estimate', 386, 674.8), ('real "same" with a 24 px glyph and 8 px gap', 440 - (24 + 8 + 87.8) / 2, 700 - 17.8)):
    d = math.hypot(bx - 360, top - 640)
    print(f'  8c 235.05: mark 1 to ring 1, {lab}: at rest {d - 30:.1f}, ring pulsed {d - 36:.1f} px')

print('== 6g/6h: the travelling numbers')
for nm, b0, base, gapx in (('+7', 460, 466, 470), ('-2', 244, 466, 950), ('-1', 412, 820, 470)):
    L = 150 + abs(base - b0) + (1116 - (gapx - 24))
    print(f'  "{nm}": route {L} px in 0.6 s: mean {L / 36:.0f} px a frame, peak about {2 * L / 36:.0f}; in 0.8 s: {L / 48:.0f} and {2 * L / 48:.0f}')

print('== 11e: the reading mark (y 472 at 408.79, 78.75 px/s) against the underlines')
for nm, base in (('line 3, "see a doctor"', 590), ('line 7, "get help"', 770), ('line 8, "straight away."', 815)):
    t = 408.79 + (base - 28 - 472) / 78.75
    print(f'  {nm}: the mark\'s top reaches the line at {t:.2f}, its foot leaves it at {408.79 + (base + 12 - 472 - 40) / 78.75 + 40 / 78.75:.2f}')

print('== 9n: A3 at P5c')
print(f'  A3 bead y {Y(-3) - 330 - 20} to {Y(-3) - 330 + 20}; lit halo to {Y(-3) - 330 + 32}; board top 535; rows foot {Y(-3) + 15 - 330}')
print('== 9c: the ladder against the rows\' left edge (x 258 at P5a)')
for l, cx, w in (('C', 262, 32.9), ('E', 262, 28.9), ('G', 262, 37.3), ('D', 182, 35.9), ('F', 182, 27.7)):
    print(f'  {l}: x {cx - w / 2:.1f} to {cx + w / 2:.1f}')
for l, c, cx, lw, cw in (('C', '1', 262, 32.9, 17.6), ('D', '2', 182, 35.9, 26.5), ('E', '3', 262, 28.9, 26.4), ('F', '4', 182, 27.7, 29.0), ('G', '5', 262, 37.3, 26.5)):
    print(f'  {l} to its count {c}: {40 - lw / 2 - cw / 2:.1f} px; the count starts x {cx - 40 - cw / 2:.1f}')
print('== 6i: chip "leap" x 300-388, y 230-282; "same" centred x 350; the leap\'s segment in band 1')
for y in (230, 256, 282):
    print(f'  at y {y}: the leap segment is at x {410 + (353.75 - y) / 157.5 * 120:.0f}; the chip ends x 388')
