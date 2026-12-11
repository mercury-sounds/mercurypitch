#!/usr/bin/env python3
"""The storyboard's times, checked: the 0.4 s landing rule and every word a row keys a time to.

  python3 -I tools/board-sweep.py          every check; exit 1 if anything fails
  python3 -I tools/board-sweep.py --md     the closest-pairs table (markdown), for STORYBOARD § Build checks

Three checks. (1) No two separate labels land under 0.40 s apart: LANDINGS below is every landing
on the board (time on the frozen board clock, what lands, its row). A label switch is a landing; a
chip, a tile or a status word lighting, a pulse and a number travelling to its place are not.
(2) Every landing's time is written in its row of STORYBOARD.md, so the list and the board cannot
drift apart. (3) Every `On "word" (time)` in a row is that word's time in tools/board-cues.json
(within 0.011 s), and every cue a row names starts inside the row's span. After a re-time, map the
times with tools/board-clock.py and run this again. One cue has moved on the frozen clock since: RETIMED below
(LEAD-ANSWERS 131 gave the `end` sting a 1.3 s gap, 0.4 before), applied to tools/board-cues.json as it is read.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RETIMED = {'end': 0.9}      # cue: seconds later than tools/board-cues.json has it (LEAD-ANSWERS 131, item 4)
L = [
 (5.53, 'the seven arrows', '1b'), (6.83, '"+6 semitones"', '1b'), (10.88, '"a different tune?"', '1c'),
 (14.75, 'kicker "WHAT WILL STILL MATCH?"', '1d'), (17.66, 'pill "Some of the notes"', '1d'), (18.95, 'pill "The gaps between the notes"', '1d'),
 (28.59, 'the seven "≠"', '1h'), (29.43, '"no note the same"', '1h'), (30.79, 'hook line 1', '1i'),
 (34.66, 'hook line 2', '1i'), (37.59, '"every gap the same"', '1j'),
 (44.32, 'kicker "BY THE END"', '3a'), (45.71, '"step or leap"', '3a'), (47.94, '"intervals by tunes you know"', '3b'), (50.86, '"one phrase · two starting notes"', '3c'),
 (53.77, 'kicker "FROM LESSON 4"', '4a'), (54.20, 'the staircase with its names', '4a'), (55.52, '"D" and the home mark', '4a'),
 (56.32, 'the question', '4a'), (57.09, 'the "?" over stair 3', '4a'), (60.05, '"?" to "F♯"', '4c'), (60.45, '"mi = F♯"', '4c'),
 (61.90, '"E"', '4c'), (64.12, '"the names move with home"', '4c'), (66.10, '"FOUR WORDS YOU\'LL MEET"', '4d'),
 (67.84, 'chip "interval"', '4d'), (68.38, 'chip "step"', '4d'), (68.84, 'chip "leap"', '4d'), (69.28, 'chip "transpose"', '4d'),
 (73.33, 'kicker 01', '5b'), (80.45, '"higher" and its arrow', '5c'), (81.24, '"one row = one semitone"', '5c'),
 (87.37, 'mark "same"', '5e'), (87.87, 'mark "up"', '5e'), (88.37, 'mark "same"', '5e'), (88.87, 'mark "up"', '5e'),
 (89.37, 'mark "same"', '5e'), (89.87, 'mark "down"', '5e'), (98.20, '"contour"', '5f'), (107.08, '": which way"', '5h'),
 (108.78, '"how far?" and its measure', '5h'),
 (112.48, 'kicker 02', '6b'), (117.30, 'chip "interval" and its definition', '6c'), (123.07, 'line 1\'s syllables', '6d'),
 (123.97, 'line 2 and its syllables', '6d'), (125.34, '"How many big jumps?"', '6d'), (137.62, '"One big jump"', '6f'),
 (141.66, '"+7"', '6f'), (143.26, '"C up to G: 7 semitones"', '6f'), (148.31, '"-2"', '6g'), (148.88, '"a tone"', '6g'),
 (153.00, '"-1"', '6h'), (153.53, '"a semitone"', '6h'), (154.32, 'the first line\'s other four numbers', '6h'),
 (156.25, 'the other six numbers', '6h'), (156.66, 'chip "step"', '6i'), (157.50, 'the letters F and E', '6i'),
 (160.98, '"same"', '6i'), (161.45, 'the tally', '6i'), (162.12, 'the ladder C (D E F) G', '6i'), (163.21, 'chip "leap"', '6i'),
 (166.85, 'kicker 03', '7b'), (169.12, 'the letters C C G G A A G', '7b'), (170.68, 'the dashed up arrow', '7b'),
 (171.45, 'the dashed down arrow and "?"', '7b'), (174.13, '"Which changes?"', '7c'), (176.19, 'pill "The numbers"', '7c'),
 (177.17, 'pill "The letters"', '7c'), (183.62, 'the letters E E B B C♯ C♯ B (with the gold, LEAD-ANSWERS 145)', '7e'), (191.84, 'the seven arrows', '7g'),
 (194.28, '"+4"', '7g'), (199.73, 'the letters A A E E F♯ F♯ E (with the gold, LEAD-ANSWERS 145)', '7h'), (205.69, 'chip "transpose" and its definition', '7j'),
 (214.24, 'the names switch', '7k'), (217.00, 'the do-re-mi names', '7l'), (217.90, 'the letters E E B B C♯ C♯ B', '7l'),
 (219.00, 'the letters C C G G A A G', '7l'), (222.03, '"the names move with home (Lesson 4)"', '7l'),
 (226.56, 'kicker 04', '8b'), (228.00, 'the six contour marks', '8b'), (232.40, 'the dashed copy and its "?"', '8c'),
 (233.57, '"every up and down the same"', '8c'), (235.05, '"5 of 7 notes the same"', '8c'), (238.45, 'the two traded numbers', '8c'),
 (242.34, 'the predict\'s question', '8d'), (242.80, 'pill "Yes: most notes are the same"', '8d'), (243.25, 'pill "No: it changes"', '8d'),
 (256.10, '"a fair guess: most notes did match"', '8g'), (261.25, '"2 intervals changed"', '8g'),
 (271.54, 'row 1', '8i'), (273.52, 'row 2', '8i'), (275.67, '"not a list of notes"', '8i'), (278.98, 'row 4\'s belief', '8j'), (279.65, 'row 4, the mix-up', '8j'),
 (281.58, 'row 4, "on a piano"', '8j'), (287.00, '"THE BETTER IDEA"', '8k'), (288.18, '"a tune is a pattern of intervals"', '8k'),
 (295.18, 'kicker 05', '9b'), (302.24, 'the ladder C D E F G with its counts', '9c'), (306.38, '"5 letters: a fifth"', '9c'),
 (308.70, '"7 semitones: perfect"', '9d'), (310.40, '"P5 · 7"', '9d'), (316.40, 'the board\'s row 1', '9f'), (316.90, 'the board\'s heading', '9f'),
 (322.50, 'row 2 and its "?"', '9h'), (325.35, '"wider or narrower than a fifth?"', '9h'), (334.06, '"narrower?"', '9k'),
 (335.86, '"Auld Lang Syne"', '9l'), (337.92, 'the ladder C D E F with its counts', '9l'), (339.76, '"4 letters · 5 semitones"', '9l'),
 (341.24, 'row 2 filled', '9l'), (341.75, '"P4 · 5"', '9l'), (344.15, 'the fifth\'s pair with "P5 · 7"', '9m'),
 (345.50, '"the fifth: a tone wider"', '9m'), (349.31, 'row 3', '9n'), (350.12, '"A3 · Merc" and "A4 · Tavi"', '9n'),
 (356.26, '"Your turn."', '10b'), (358.45, 'the guide\'s six names', '10b'), (359.21, '"Nothing listens"', '10b'), (360.98, 'the comfort line', '10c'), (363.50, '"Just listen along."', '10c'),
 (364.90, 'the reasons', '10c'), (365.60, 'the doctor lines, small', '10d'), (366.34, 'Merc\'s readout', '10d'),
 (367.20, 'Tavi\'s readout', '10d'), (369.36, 'the three ways', '10d'), (372.98, '"at about speaking volume"', '10e'),
 (374.94, 'the stop line', '10f'), (381.43, 'the stop line and the small doctor lines, narrow (line by line, LEAD-ANSWERS 145)', '10g'), (381.95, 'the status list', '10g'),
 (389.33, 'the sweep, parked, with its counter "1"', '11b'), (390.93, 'counter "2"', '11c'), (391.53, 'counter "3"', '11c'),
 (392.13, 'counter "4"', '11c'), (392.73, 'counter "5"', '11c'), (393.33, 'counter "6"', '11c'), (393.93, 'counter "7"', '11c'),
 (395.75, '"How did that feel?"', '11d'), (396.40, 'the four answers', '11d'), (399.27, '"rest before you sing again"', '11d'),
 (401.50, 'the doctor lines, full size', '11d'), (402.90, '"enough singing for today"', '11d'),
 (406.06, '"either way: just listen to the next one"', '11d'), (416.10, 'the turn\'s block, back (line by line, LEAD-ANSWERS 134)', '11f'), (416.80, '"Resting? Just listen"', '11f'),
 (417.25, 'the readout, "do = F3" and "do = F4"', '11f'), (417.70, '"+3 semitones"', '11f'),
 (424.94, 'the sweep, parked, with its counter "1"', '11g'), (426.54, 'counter "2"', '11g'), (427.14, 'counter "3"', '11g'),
 (427.74, 'counter "4"', '11g'), (428.34, 'counter "5"', '11g'), (428.94, 'counter "6"', '11g'), (429.54, 'counter "7"', '11g'),
 (431.36, '"How did that feel?"', '11h'), (432.00, 'the four answers', '11h'), (432.64, '"rest before you sing again"', '11h'),
 (433.55, '"enough singing for today"', '11h'), (434.00, 'the doctor lines, full size', '11h'),
 (437.98, '"one tune · two starting notes"', '11j'), (440.31, 'chip "transpose"', '11j'),
 (443.12, 'kicker "QUICK CHECK" (LEAD-ANSWERS 141: on "Quick")', '12a'), (447.88, 'question 1', '12a'), (451.68, 'the six gap numbers', '12b'),
 (452.41, '"the intervals"', '12b'), (456.60, 'ring 1', '12c'), (457.43, 'ring 2', '12c'), (458.37, 'question 2', '12c'), (463.87, '"a leap?"', '12d'), (467.19, '"P4 · 5"', '12d'),
 (468.15, '"like "Should auld""', '12d'), (470.27, 'question 3 and its seven rings (LEAD-ANSWERS 136: they land together with it)', '12e'), (478.42, '"2 intervals changed"', '12f'),
 (479.04, 'the two traded numbers', '12f'), (483.26, '"the sizes count too"', '12f'),
 (487.31, 'the Interval Trainer card, whole (its lines then light as said: LEAD-ANSWERS 131)', '12h'), (498.46, 'the rest card, whole (LEAD-ANSWERS 141: its lines then light as said)', '12j'),
 (508.65, 'the Leap card and its eyebrow', '12k'),
 (509.88, '"Ear Lab\'s Leap"', '12k'), (510.90, '"two notes: name the interval"', '12k'), (511.60, 'Leap\'s address', '12k'),
 (515.44, 'kicker "NEXT TIME"', '13a'), (516.10, '"an octave · 12"', '13a'), (516.89, 'the tease line', '13a'),
 (519.57, '"2 octaves"', '13a'), (520.10, 'hook line 1', '13b'), (521.78, 'hook line 2', '13b'),
 (525.49, 'the lockup', '14'), (525.89, 'the address', '14'), (526.29, '"Interval Trainer and Leap are free"', '14'),
]
L.sort()


def rows_of(text):
    out = {}
    text = text.split('\n## Shots\n', 1)[1].split('\n## ', 1)[0]      # the shot rows only
    for l in text.split('\n'):
        m = re.match(r'\| (\d+[a-z]?)\s+\|', l)
        if m:
            out[m.group(1)] = l
    return out


def main():
    fails = 0
    pairs = [(b[0] - a[0], a, b) for a, b in zip(L, L[1:])]
    if '--md' in sys.argv:
        print('| Pair | Times | Apart | Rows |')
        print('| ---- | ----- | ----- | ---- |')
        for d, a, b in pairs:
            if d < 0.6 - 1e-9:
                rows = a[2] if a[2] == b[2] else f'{a[2]}, {b[2]}'
                print(f'| {a[1]}, {b[1]} | {a[0]:.2f}, {b[0]:.2f} | {d:.2f} | {rows} |')
        return 0
    for d, a, b in pairs:
        if d < 0.4 - 1e-9:
            print(f'FAIL {a[1]} ({a[0]:.2f}) and {b[1]} ({b[0]:.2f}) land {d:.2f} s apart'); fails += 1
    print(f'{len(L)} landings; the closest are {min(p[0] for p in pairs):.2f} s apart; {sum(1 for p in pairs if p[0] < 0.6 - 1e-9)} pairs under 0.60 s')

    sb = open(os.path.join(ROOT, 'STORYBOARD.md')).read()
    rows = rows_of(sb)
    for t, what, row in L:
        if row not in rows:
            print(f'FAIL the board has no row {row} ({what}, {t:.2f})'); fails += 1
        elif f'{t:.2f}' not in rows[row]:
            print(f'FAIL row {row} does not give {t:.2f} for {what}'); fails += 1

    cues = json.load(open(os.path.join(ROOT, 'tools', 'board-cues.json')))['cues']
    for k, dt in RETIMED.items():
        cues[k] = {**cues[k], 'start': round(cues[k]['start'] + dt, 3), 'end': round(cues[k]['end'] + dt, 3)}
    words = [(w[1], w[0], k) for k, v in cues.items() if v['type'] == 'line' for w in v['words']]
    norm = lambda s: re.sub(r'[^a-z0-9#]', '', s.lower().replace('♯', '#'))
    n = 0
    for rid, l in rows.items():
        for m in re.finditer(r'[Oo]n "([^"]+?)"(?: before "[^"]+?")? \((\d+\.\d+)\)', l):
            tok, t = m.group(1), float(m.group(2)); n += 1
            first = norm(tok.split()[0])
            near = [w for w in words if abs(w[0] - t) <= 0.011]
            if not any(norm(w[1]).startswith(first) or first.startswith(norm(w[1])) for w in near):
                best = min(words, key=lambda w: abs(w[0] - t))
                print(f'FAIL row {rid}: "{tok}" at {t} is no word\'s time (nearest: "{best[1]}" at {best[0]:.2f} in {best[2]})'); fails += 1
        col = l.split('|')[2]
        m = re.match(r'\s*(\d+\.\d+)-(\d+\.\d+)', col)
        if m:
            a, b = float(m.group(1)), float(m.group(2))
            for nm in re.findall(r'`([^`]+)`', col):
                if nm in cues and not (a - 0.2 <= cues[nm]['start'] <= b + 0.2):
                    print(f'FAIL row {rid}: cue {nm} starts at {cues[nm]["start"]:.2f}, outside {a} to {b}'); fails += 1
    print(f'{len(rows)} rows; {n} word-keyed times checked against tools/board-cues.json')
    print(f'{fails} failures')
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
