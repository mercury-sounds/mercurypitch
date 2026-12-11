#!/usr/bin/env python3
"""The storyboard's times, checked: landings, short moves, words standing, and holds outside the pauses.

  python3 -I tools/board-sweep.py          every check; exit 1 if anything fails
  python3 -I tools/board-sweep.py --md     the closest landings and the holds left (markdown), for STORYBOARD § Build checks
  python3 -I tools/board-sweep.py --gaps   every silence of 0.3 s or more outside the pauses, with what covers it
  python3 -I tools/board-sweep.py --words  the fullest frames outside the cards

Lesson 7's board (STORYBOARD.md v2.1; LEAD-ANSWERS 46, 59, 62, 73, and 83 to 93). It holds the board's events as data: LABELS (every
text on screen, from the time it lands to the time it is gone), EVENTS (every other thing that moves: a draw, an
object move, a counted pulse, a light on a large thing, a host's move) and CAM (the camera moves). Six checks:
(1) no two separate labels land under 0.40 s apart (a label switch is a landing; labels that land with one object
    share a group and are one landing; a line lighting from ink-2 is not a landing);
(2) every landing's time is written in its row of STORYBOARD.md, so the list and the board cannot drift apart;
(3) every `on "word" (time)` in a row is that word's time in tools/board-cues.json (within 0.011 s), and every cue a
    row names starts inside the row's span;
(4) no label lands inside a camera move of 2.2 s or less;
(5) outside the cards at most 20 words stand at once;
(6) every silence of 0.3 s or more outside the script's pauses (between two words of a line, or between two events)
    has an event over it. What is left with nothing moving for 0.3 s or more is a hold outside a pause: the script
    prints each, their total and the longest. None may be longer than 0.5 s (the quality bar), and the total is held
    under about 1 s per 30 s of film.
The hosts' idle is not an event (the critic measured it as a hold in Lesson 6's draft 03). A ring timer fades in over
the 0.2 s before its pause and out over the 0.2 s after it. After a re-time, map the times with tools/board-clock.py
and run this again.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
END = 549.435
LAB, EV = [], []


def L(tin, tout, row, text, card=False, group=None, land=True, words=None, fade=0.2):
    """A text on screen from tin (its landing) until tout (gone). card: exempt from the 20 words; group: lands with
    the other labels of that group at the same time (one landing); land=False: not a landing (frame 0, a text that
    comes back from hiding, a part of a text already up); words: its count if not the text's own."""
    LAB.append(dict(tin=tin, tout=tout, row=row, text=text, card=card, group=group, land=land, words=words, fade=fade))


def E(t0, t1, row, what):
    """Something that moves or changes from t0 to t1."""
    EV.append((t0, t1, row, what))


# The camera moves (STORYBOARD § Camera plan): start, end, name
CAM = [(4.31, 5.61, 'push F0 to F-col'), (37.60, 38.80, 'pull F-col to F0'), (80.445, 86.445, 'slow zoom F0 to F-siren'), (86.75, 87.95, 'pull F-siren to F0'),
       (119.035, 125.035, 'slow zoom F0 to F-listen'), (142.26, 143.46, 'pull F-listen to F0'), (218.105, 225.105, 'slow zoom F0 to F-climb'),
       (226.54, 227.74, 'pull F-climb to F0'), (340.91, 342.31, 'push F0 to F-turn'), (391.85, 393.05, 'push F-turn to F-sing'),
       (405.025, 406.225, 'pull F-sing to F-turn'), (46.505, 50.105, 'the title\'s zoom'), (543.235, 549.435, 'the end card\'s zoom')]
# The pauses that carry a ring timer (it fades in 0.2 s before and out 0.2 s after)
RINGS = ['predict', 'q0', 'q-trill', 'predict2', 'predict3', 'q1', 'q2', 'q3']

# ---------------------------------------------------------------- S1
L(0, 4.30, '1a', 'FIND YOUR PITCH · LESSON 07', land=False)
L(0, 12.97, '1a', '2 octaves', land=False)
E(0.15, 0.55, '1a', 'Tavi turns to Merc')
E(1.64, 2.39, '1a', 'the top bead scales 1.2, with an echo ring')
L(3.17, 16.15, '1a', 'more notes = a better singer?')
E(4.31, 5.61, '1b', 'the push')
L(5.75, 30.10, '1b', '“Twinkle, Twinkle”')
E(6.29, 7.05, '1b', 'the three beads slide to the bracket')
E(7.09, 7.39, '1b', 'the bracket eases to its rest, 60 %')   # LEAD-ANSWERS 156, 3
E(7.36, 7.96, '1c', 'the bands close into one band, their gaps travelling into its two edges; the 25 lines come up')
# LEAD-ANSWERS 150, item 11: neither zone word inside "a voice type, such as tenor or alto,"
E(8.105, 9.005, '1c', 'a light runs up the whole bracket, foot to top')   # LEAD-ANSWERS 152, 1
E(9.005, 9.755, '1c', '"2 octaves" pulses 1.2'); E(9.98, 10.83, '1c', 'the light runs back down the bracket')
E(11.05, 11.60, '1c', 'the bracket\'s three ticks light, foot to top')
E(11.62, 12.37, '1c', 'the bracket\'s lower half lights'); E(12.01, 12.76, '1c', 'its upper half lights')
L(12.01, 37.90, '1c', 'middle')
L(12.97, 30.12, '1c', '2 octaves · 24 semitones')
E(12.97, 14.97, '1c', 'a light runs up the 25 lines'); E(14.97, 15.27, '1c', 'the lines settle')
E(13.71, 14.11, '1c', 'the hatch draws over both ends')
L(13.71, 37.90, '1c', 'the ends')
L(16.43, 34.55, '1c', 'Most of it'); E(16.43, 17.18, '1c', 'the pill scales 1.08')
L(17.50, 34.55, '1c', 'Less than half'); E(17.50, 18.25, '1c', 'the pill scales 1.08')
L(20.99, 27.23, '1e', 'most of it?')
E(22.06, 22.36, '1f', 'Merc breathes in'); E(22.36, 26.96, '1f', 'the tune draws as it plays (its lines to ink 70 %); its last light settles')
E(26.68, 26.98, '1g', 'the check draws on; the first pill dims')
L(27.23, 34.55, '1g', 'a fair guess')
E(27.60, 28.20, '1g', 'a light runs the thread')
E(28.10, 28.90, '1g', 'the gold frame closes round the tune')
L(30.12, 37.70, '1g', 'the whole tune: 9 of 24 semitones')
E(30.12, 32.16, '1g', 'the nine steps light, one by one, 0.16 s apart, and ease back')   # LEAD-ANSWERS 150, item 10
E(31.46, 32.21, '1g', 'the bracket\'s two halves light')
E(34.19, 34.94, '1h', 'the gold frame lights once')
E(35.59, 37.60, '1h', 'the slice lifts, slides up six lines, rests, comes back and sets down')
L(35.80, 37.70, '1h', 'you choose where')                    # out with the bracket's label (LEAD-ANSWERS 150, item 7)
E(37.60, 37.90, '1i', 'the two words hide'); E(38.95, 39.25, '1i', 'the band and the hatch dim to 25 % as the chip lands')
E(37.60, 38.80, '1i', 'the pull')
L(38.95, 45.90, '1i', 'comfortable middle: where singing feels easiest')
E(40.70, 41.45, '1i', 'the gold frame lights once')
E(41.37, 41.67, '1i', 'the chip\'s first line lights')
L(42.50, 49.23, '1j', 'Why is your comfortable middle')
L(43.33, 49.23, '1j', 'worth more than your highest note?')
E(44.20, 44.95, '1j', 'the top tick scales 1.2, with an echo ring')
E(45.155, 45.905, '1k', 'the hosts lean back, then slide out')   # LEAD-ANSWERS 150, item 12
E(45.50, 46.40, '1k', 'the chip, the bracket and the column fade; the slice holds and fades 46.10 to 46.40')   # item 4
E(46.00, 46.90, '1k', 'the note flies to the staff')
# ---------------------------------------------------------------- S2
E(46.505, 50.105, '2', 'the title\'s zoom, its notes hopping (after the cut, each landing on its chime) and bobbing')   # LEAD-ANSWERS 152, 3
E(48.93, 49.71, '2', 'the column\'s lines come up, foot to top, as the type leaves')   # LEAD-ANSWERS 150, item 4
L(46.76, 49.23, '2', 'Slides, sirens and your range', card=True)
L(47.16, 49.23, '2', 'Find Your Pitch · Lesson 07', card=True)
E(49.25, 50.25, '2', 'the note flies back; both hosts leap in')
# ---------------------------------------------------------------- S3
# LEAD-ANSWERS 156, 2: the first two labels land at ink-2 with the kicker (50.22, 50.32: one landing, under 0.3 s
# from it) and light as they are said; the third lands lit on "voice", as the kicker has left (20 words at most)
L(50.12, 57.10, '3a', 'BY THE END', group='promise')
L(50.12, 59.72, '3a', 'warm up: one gentle siren', group='promise', fade=0.4)
L(50.12, 59.72, '3a', 'start to find your comfortable middle', group='promise', fade=0.4)
E(50.25, 50.75, '3a', 'the note lands, with an echo ring')
E(51.51, 51.81, '3a', '"warm up: one gentle siren" lights')
E(52.38, 53.78, '3a', 'the note glides up nine lines and back')
E(54.03, 54.33, '3b', '"start to find your comfortable middle" lights')
E(54.50, 56.40, '3b', 'the note wanders: up five lines, down two, and settles')
L(57.13, 59.72, '3c', 'voice types: what they can and can’t tell you')
E(57.13, 57.85, '3c', 'six small outlines step out of the column'); E(58.44, 59.19, '3c', 'the stretch they share lights once, as a feathered wash')
# ---------------------------------------------------------------- S4
L(59.79, 61.49, '4a', '01 What a siren does', card=True)
E(59.79, 61.49, '4a', 'the chapter card')
L(61.61, 72.90, '4b', 'FROM LESSON 3')
E(61.50, 61.80, '4b', 'the column comes back up')
E(62.37, 62.62, '4b', 'the folds\' ring comes up at ink-2')   # LEAD-ANSWERS 150, item 4
E(62.85, 63.60, '4b', 'the note swells once, and the column\'s 25 lines light with it'); E(63.65, 64.42, '4b', 'the note lights, then hops up seven lines')
L(62.52, 69.80, '4b', 'A higher note: what are your vocal folds doing?')   # LEAD-ANSWERS 156, 2: at ink-2
E(65.06, 66.80, '4b', 'the question lights word by word, from "what" to "doing?"')
E(65.47, 66.37, '4b', 'the folds grow out of a ring')
L(66.50, 73.40, '4b', 'vocal folds, from above')
E(69.31, 70.61, '4d', 'the folds stretch')
L(69.80, 73.50, '4d', 'longer and tighter: faster')
E(70.85, 71.60, '4d', 'the note on its higher line scales 1.2, and the folds\' outline lights with it')
E(71.97, 72.67, '4d', 'the folds\' shimmer quickens; ": faster" lights')
# ---------------------------------------------------------------- S5
E(73.59, 74.79, '5a', 'the chart opens: the column rises and narrows, its lines run out')
L(74.49, 105.965, '5a', 'middle', group='P1 words'); L(74.49, 105.965, '5a', 'the ends', group='P1 words')
E(80.145, 80.445, '5c', 'Merc breathes in')
E(74.99, 76.59, '5b', 'the folds stretch and ease back; the note glides up and back'); E(76.60, 76.90, '5b', 'the folds fade')
L(76.92, 87.05, '5b', 'siren: one smooth glide, up and back down')
E(76.90, 77.50, '5b', 'the lines run on to the field\'s end')
E(78.47, 79.07, '5b', 'the note slides out to the field\'s edge: the head'); E(79.64, 80.24, '5b', 'the parked note dips 22 px and back (LEAD-ANSWERS 158)')
E(80.245, 80.445, '5c', 'the band\'s fill and the ends\' hatch run out across the field')
E(80.445, 87.045, '5c', 'the siren sweeps the chart under its push, and settles')
E(86.75, 87.95, '5d', 'the pull')
L(88.31, 95.25, '5d', 'no steps'); E(88.31, 89.70, '5d', 'a light travels the whole hill')
E(89.88, 90.63, '5d', 'the level top lights; its bracket draws')
L(90.73, 95.42, '5d', 'turns round here')
E(91.38, 92.13, '5d', 'the band\'s fill lights once across the chart')
E(92.63, 93.38, '5d', 'the bracket and "turns round here" scale 1.08')
L(93.56, 105.965, '5e', 'Sore, hoarse or unwell today? Just listen along.', card=True)
E(93.36, 93.56, '5e', 'the care card\'s panel draws')
L(94.45, 105.965, '5e', 'Lesson 3’s care lines still apply: stop if your voice feels scratchy or hoarse.', card=True)
E(97.195, 97.945, '5e', 'both hatched ends light once, together, on "range." (LEAD-ANSWERS 136: the marks no longer leave in the silence after "range.", and this covers it)')
L(96.84, 105.965, '5e', 'never the whole range')
E(94.95, 95.42, '5e', '"no steps" and "turns round here" leave, one after the other, on "a" and "siren" (LEAD-ANSWERS 136)')
L(100.12, 105.965, '5f', 'gentle'); L(101.27, 105.965, '5f', 'about speaking volume'); L(103.32, 105.965, '5f', 'only as high as is easy')
E(98.98, 100.23, '5f', 'a light travels the whole hill at an even pace (LEAD-ANSWERS 158)'); E(100.12, 100.87, '5f', 'the hill\'s start lights'); E(101.27, 102.02, '5f', 'its whole length lights'); E(103.32, 104.07, '5f', 'its top lights')
# ---------------------------------------------------------------- S6
L(106.015, 107.615, '6a', '02 Lip trills and “ng”', card=True); E(105.865, 107.615, '6a', 'every label hides from the cut (0.1 s); the chapter card from the cut + 0.15 (LEAD-ANSWERS 158)')
E(107.72, 108.42, '6b', 'both hosts shrink to 240')
L(107.62, 126.70, '6b', 'middle', land=False); L(107.62, 126.70, '6b', 'the ends', land=False)
L(108.11, 167.295, '6b', 'oo lip trill ng')
L(112.94, 126.75, '6c', 'brrr', words=1)
E(110.13, 111.13, '6b', 'a soft light runs along the plain line (LEAD-ANSWERS 158)'); E(110.98, 111.28, '6c', 'the key\'s second entry lights'); E(112.94, 113.74, '6c', 'the workbench lands; the lips draw on'); E(113.72, 114.92, '6c', 'the lips flutter')
L(115.03, 126.75, '6d', 'The line changes'); E(115.03, 115.78, '6d', 'the pill scales 1.08')
L(115.73, 126.75, '6d', 'The same line'); E(115.73, 116.48, '6d', 'the pill scales 1.08')
E(118.735, 119.035, '6e', 'Merc breathes in')
E(119.035, 125.635, '6e', 'the dashes are laid along the path under the push; the line settles')
E(125.56, 125.86, '6f', 'the check draws on')
E(126.70, 127.50, '6g', 'the chart dims; the workbench grows; the side view draws on with it, its outline first (LEAD-ANSWERS 151)')
E(127.50, 128.90, '6g', 'the head\'s inner lines draw (LEAD-ANSWERS 158: to 128.90)')
L(128.96, 135.30, '6g', 'as in “sing”')
E(129.40, 130.10, '6g', 'the tongue draws'); E(130.19, 130.69, '6g', 'the back of the tongue rises to the soft palate')
E(130.755, 131.455, '6g', 'a light runs along the tongue (LEAD-ANSWERS 158)'); E(131.235, 132.185, '6g', 'the contact with the soft palate lit, breathing (LEAD-ANSWERS 158)')
L(131.88, 135.30, '6g', 'soft palate: the back of the roof of your mouth')
E(134.01, 134.61, '6g', 'an arrow draws out through the nose'); E(134.535, 135.835, '6g', 'a light travels the arrow (LEAD-ANSWERS 158)')
E(135.30, 135.96, '6g', 'the workbench eases back; the chart comes up (135.50 to 135.80)')
L(135.80, 149.00, '6g', 'middle', land=False); L(135.80, 149.00, '6g', 'the ends', land=False)
E(135.655, 135.955, '6h', 'Merc breathes in')
E(135.955, 142.555, '6h', 'the pair is laid along the path; the line settles')
E(142.26, 143.46, '6i', 'the pull')
E(143.61, 144.41, '6i', 'a light runs the whole path'); E(144.74, 145.49, '6i', 'the key\'s three entries light in turn'); E(144.74, 145.79, '6i', 'a light runs all three strokes (LEAD-ANSWERS 158)')
L(145.61, 167.295, '6i', 'one line · three sounds')
E(146.50, 147.25, '6i', 'the key\'s three samples light'); E(146.50, 147.55, '6i', 'a light runs all three strokes again'); E(147.37, 148.17, '6i', 'a soft light runs along the plain line'); E(147.97, 148.72, '6i', 'the key\'s second and third entries scale 1.08')
E(149.00, 149.80, '6j', 'the chart dims; the workbench grows; the lips come back beside the side view')
E(149.53, 150.52, '6j', 'the lips flutter, through "trill" (LEAD-ANSWERS 151, item 3)'); E(150.91, 151.91, '6j', 'the arrow through the nose draws again'); E(151.96, 152.66, '6j', 'a light travels the arrow'); E(153.41, 154.61, '6j', 'a light travels the arrow again (LEAD-ANSWERS 158)')
E(152.52, 153.12, '6j', 'four small arrows close on the two narrowings')
L(152.93, 158.94, '6j', 'partly closed')
E(154.40, 155.10, '6j', 'the four arrows close a little more and ease back'); E(155.72, 156.47, '6j', 'the lips\' drawing lights, a light along its outline'); E(156.48, 157.28, '6j', 'the side view lights, a light along its face')
E(157.98, 158.73, '6j', 'the key\'s second and third entries light; both drawings\' lights run again (LEAD-ANSWERS 158)'); E(158.74, 158.94, '6k', 'the two drawings and "partly closed" leave')
L(158.84, 167.295, '6k', 'do they help singers?', card=True)
E(161.09, 161.84, '6k', 'the "?" scales 1.08')
L(162.12, 167.295, '6k', 'studies that test singers: still few', card=True); E(163.37, 164.32, '6k', 'the studies\' line lifts; a soft light along it (LEAD-ANSWERS 158)')
E(165.34, 166.09, '6k', 'the "?" scales 1.08 again')
# ---------------------------------------------------------------- S7
L(167.345, 168.945, '7a', '03 How many notes?', card=True); E(167.195, 168.945, '7a', 'the panel and the labels hide from the cut (0.1 s); the chapter card from the cut + 0.15 (LEAD-ANSWERS 158)')
E(169.05, 170.45, '7b', 'the field closes; the column grows to P3')
L(169.05, 192.08, '7b', 'middle', land=False); L(169.05, 192.08, '7b', 'the ends', land=False)
E(170.49, 171.83, '7b', 'a light climbs the column\'s two sides (LEAD-ANSWERS 158)'); E(170.91, 171.66, '7b', 'the column\'s top line and its outline light once')
L(171.85, 180.43, '7c', 'range: lowest note to highest')
E(172.20, 173.43, '7c', 'a light runs down the column\'s two sides to its foot (LEAD-ANSWERS 158)'); E(173.23, 173.98, '7c', 'the foot line lights; a bead lands'); E(174.20, 175.40, '7c', 'the top line lights; the bracket draws up')
L(175.47, 180.43, '7c', '2 octaves: a guide, not a rule')
E(175.75, 176.50, '7c', 'the bracket\'s two halves light in turn'); E(175.47, 176.83, '7c', 'a light climbs the bracket'); E(176.63, 178.49, '7c', 'a light runs down the bracket (LEAD-ANSWERS 158)'); E(178.52, 179.40, '7c', 'the bracket\'s two ends stir')
L(180.45, 192.08, '7d', 'range')
L(181.19, 192.08, '7d', 'illustration'); E(181.19, 191.90, '7d', 'the bracket\'s two ends drift, and come home')
L(182.76, 192.08, '7d', 'one study · repeated recordings')
L(189.46, 192.08, '7d', 'varied by several semitones'); E(191.44, 191.99, '7d', 'a light runs down the bracket once, gone before the cut (LEAD-ANSWERS 158)')
# ---------------------------------------------------------------- S8
E(192.025, 192.145, '8a', 'S7\'s labels, the column\'s words and what crosses the title\'s ink hide (LEAD-ANSWERS 157, item 2)')
L(192.175, 193.775, '8a', '04 Why the middle?', card=True); E(192.175, 193.775, '8a', 'the chapter card')
E(193.785, 194.085, '8b', 'the drawing comes back up')
E(193.90, 195.10, '8b', 'the column moves to P4'); E(194.90, 196.10, '8b', 'the column\'s lines run out to the right')
L(193.785, 245.10, '8b', 'middle', land=False); L(193.785, 245.10, '8b', 'the ends', land=False)
E(194.68, 195.43, '8b', '"middle" scales 1.2'); E(195.40, 196.40, '8b', 'the middle band lights')
L(196.48, 199.51, '8b', 'a good singer has the widest range?'); E(196.48, 198.70, '8b', 'the belief comes word by word; its dashes draw')
E(197.80, 198.55, '8b', 'the column\'s top and foot lines light'); E(198.40, 199.40, '8b', 'the whole column lights')
L(199.68, 211.20, '8c', 'one small study · quietest notes'); E(199.68, 200.32, '8c', 'the study\'s label comes word by word')
E(200.60, 201.40, '8c', 'the gauge\'s empty bar draws, left to right')
L(201.40, 244.80, '8c', 'illustration: the shape, not measurements')
E(201.88, 202.68, '8c', 'a light runs along the field\'s lines'); E(202.70, 203.50, '8c', 'a light runs along the field\'s lines')
E(203.425, 204.225, '8c', 'a light runs along the field\'s lines; the empty bar lights')
L(204.03, 244.80, '8c', 'less push more'); E(204.03, 204.63, '8c', 'the gauge\'s three words land in turn'); E(204.80, 205.00, '8c', '"notes" lands')
E(205.38, 206.58, '8c', 'a light runs up the column\'s lines'); E(207.10, 207.90, '8c', 'the bar\'s fill runs its length and back')
E(207.83, 209.67, '8c', 'a light runs up the column again'); E(209.47, 210.22, '8c', 'the bar\'s left end lights')
E(209.88, 210.68, '8c', '"push" lights; a light runs along the field\'s lines')
L(211.40, 228.25, '8c', 'At the very bottom'); E(211.68, 212.43, '8c', 'the pill scales 1.08'); E(212.12, 212.87, '8c', 'the pill scales 1.08')
L(212.96, 228.25, '8c', 'Higher up'); E(213.35, 214.10, '8c', 'the pill scales 1.08')
L(216.71, 228.40, '8e', 'at the bottom?'); E(216.71, 217.51, '8e', 'her tag\'s dashes draw')
E(218.00, 225.105, '8f', 'the note climbs; the gauge follows; the trace is left')
E(225.105, 225.50, '8g', 'the note\'s light settles on the top dot'); E(225.43, 225.73, '8g', 'the check draws on'); E(225.88, 226.58, '8g', 'a light runs up the trace'); E(226.54, 227.74, '8g', 'the pull')
E(227.95, 228.40, '8g', 'the pills, the check and her tag leave')
L(228.66, 232.50, '8g', 'a fair guess:'); L(228.99, 232.50, '8g', 'higher notes do need more push', land=False)
E(229.36, 230.36, '8g', 'the nearest dot scales 1.2; the middle band lights'); E(230.36, 232.21, '8g', 'the column\'s upper end lights, rising to the top')
E(231.41, 232.16, '8g', 'the top dot and the full bar light')
E(232.84, 233.84, '8h', 'the middle band lights')
L(233.06, 244.80, '8h', 'comfortable middle = tessitura: where singing feels easiest')
E(233.59, 234.34, '8h', '"middle" scales 1.2'); E(234.47, 235.47, '8h', 'the middle band lights')
E(234.80, 235.30, '8h', 'the tie draws from the chip to the bar\'s left end'); E(235.47, 236.47, '8h', 'the middle band lights')
E(236.17, 236.97, '8h', 'a light runs along the field\'s lines')
L(236.59, 258.39, '8h', 'least'); E(236.59, 237.19, '8h', 'the fill goes back to its least')
E(237.50, 238.44, '8h', 'the gold frame draws on the column; its beads and thread come up'); E(238.69, 239.41, '8h', 'the nine steps light, one by one')
E(239.42, 240.42, '8h', '"= tessitura" and the middle band light'); E(240.28, 241.28, '8h', 'the gold frame and the middle band light')
E(240.82, 241.82, '8i', 'the middle band lights'); E(241.38, 242.80, '8i', 'a light spreads from the middle band to both ends')
E(241.38, 242.13, '8i', 'the column\'s top and foot lines light'); E(242.75, 243.50, '8i', '"the ends" scales 1.2')
E(243.43, 244.63, '8i', '"middle" scales 1.2; the middle band and the gold frame light')
E(244.80, 245.10, '8j', 'the gauge, its print, the chip and its tie leave'); E(245.10, 245.40, '8j', 'the faint lines leave')
E(245.48, 246.28, '8j', 'the card comes up; the chart shrinks into its middle')
L(245.48, 258.39, '8j', 'a good singer has the widest range', card=True); E(245.48, 247.26, '8j', 'the first row comes word by word')
L(246.28, 258.39, '8j', 'push', card=True); E(246.28, 246.58, '8j', 'the trace\'s push axis comes up')
E(247.06, 249.62, '8j', 'the belief\'s dashes draw under it')
L(247.92, 258.39, '8j', 'COMMON MIX-UP', card=True); E(248.38, 249.38, '8j', '"MIX-UP" lands; the small column lights')
L(249.76, 258.39, '8j', 'BETTER a slice, sung with ease, in your comfortable middle', card=True)
E(250.21, 250.81, '8j', 'the small middle band lights'); E(250.85, 251.57, '8j', 'the small slice\'s nine steps light, one by one')
L(252.34, 258.39, '8j', '“Twinkle”: 9 of 24 semitones', card=True); E(252.87, 253.77, '8j', 'the gold rule draws under "9 of 24"')
E(253.82, 254.42, '8j', '"a slice," lights with the small middle band'); E(254.43, 255.03, '8j', 'the small column lights')
E(254.95, 255.55, '8j', 'the small gold frame and the band light'); E(255.38, 255.98, '8j', '"sung" lights'); E(255.78, 256.38, '8j', '"with ease," lights')
E(256.06, 256.66, '8j', 'the small band lights'); E(256.66, 257.26, '8j', '"in your" lights'); E(257.00, 257.60, '8j', '"comfortable middle" and the band light')
E(257.53, 258.13, '8j', 'the band lights once more')
# ---------------------------------------------------------------- S9
E(258.27, 258.39, '9a', 'the card\'s words, its panel, the tune\'s label and what crosses the title\'s ink hide (157, item 2)')
L(258.42, 260.02, '9a', '05 Voice types', card=True); E(258.42, 260.02, '9a', 'the chapter card')
E(259.30, 259.60, '9a', 'the dim trace, its axis and slice fade under the card')
E(259.85, 261.50, '9b', 'the column comes up bare at the bands\' resting look under the leaving card; six outlines step out of it, the farthest first; it gives way to Tenor\'s (166, items 1 and 3)')
L(261.71, 268.14, '9b', 'tenor? alto?'); E(261.71, 262.51, '9b', 'her tags\' dashes draw')
L(262.64, 274.65, '9c', 'voice type: a name for a kind of voice'); E(262.64, 264.67, '9c', 'the chip comes word by word')
E(262.64, 263.99, '9c', 'the six fills light in turn, low to high'); E(264.62, 265.32, '9c', 'the six fills light together')
E(265.20, 265.80, '9c', 'a light runs across the six outlines, low to high')
for t, nm in ((265.77, 'Bass'), (266.52, 'Baritone'), (267.56, 'Tenor'), (268.14, 'Alto'), (268.85, 'Mezzo-soprano'), (270.05, 'Soprano')):
    L(t, 274.65, '9c', nm); E(t, t + 0.75, '9c', f'the fill of {nm} lights')
E(269.35, 270.10, '9c', '"soprano", Mezzo\'s second line, and its fill light')
E(270.85, 271.15, '9d', 'six beads land at the bands\' middles'); E(271.19, 274.19, '9d', 'the six beads light in turn, each with an echo ring')
E(274.35, 274.85, '9e', 'the six bands leave, their names, beads and the chip first (to 274.65)'); E(274.45, 275.05, '9e', 'one range bar draws up')
L(274.81, 300.03, '9e', 'Singer A Singer B'); E(275.25, 275.93, '9e', 'the range bracket draws up the bar\'s left side')
L(275.63, 288.23, '9e', 'same range'); E(275.93, 276.93, '9e', 'the bracket, "same range", the bar\'s edges and rows light')
L(276.90, 282.20, '9e', 'Yes, the same type'); E(276.90, 277.65, '9e', 'the pill scales 1.08')
L(277.75, 282.20, '9e', 'Not always'); E(277.75, 278.50, '9e', 'the pill scales 1.08')
E(280.70, 281.00, '9g', 'the check draws on'); E(281.07, 281.82, '9g', '"Not always" scales 1.08'); E(281.90, 282.20, '9g', 'the pills leave')
E(282.39, 285.70, '9g', 'a row of light runs up the bar')
L(284.02, 288.23, '9g', 'where it is most comfortable'); E(284.02, 285.62, '9g', '"where it is most comfortable" comes word by word')
E(285.42, 286.42, '9g', 'the bar\'s outline and rows light')
L(286.67, 288.23, '9g', 'how it sounds'); E(286.67, 287.39, '9g', '"how it sounds" comes word by word'); E(287.19, 288.19, '9g', 'the bar\'s rows light')
E(288.30, 289.10, '9h', 'the bar splits into two'); E(288.94, 289.94, '9h', 'Singer A\'s rows light'); E(289.49, 290.09, '9h', 'Singer A\'s bracket draws')
L(290.37, 300.03, '9h', 'could be a soprano'); E(290.37, 291.02, '9h', 'her label comes word by word'); E(290.82, 291.82, '9h', 'her span lights')
E(291.55, 292.85, '9h', 'Singer B\'s bar lights to A\'s level'); E(292.94, 293.84, '9h', 'Singer B\'s bracket draws')
L(294.01, 300.03, '9h', 'could be a mezzo-soprano'); E(294.01, 294.69, '9h', 'her label comes word by word'); E(294.49, 295.89, '9h', 'her span lights')
L(295.85, 300.03, '9i', '1 range · 2 comfortable middles · 2 labels')
E(296.04, 297.04, '9i', 'the two bars\' edges and rows light together'); E(297.30, 298.70, '9i', 'the two brackets and spans light')
E(298.64, 299.59, '9i', 'the two labels scale 1.08'); E(298.84, 299.84, '9i', 'the two labels scale again; the bars\' rows light')
E(299.73, 300.03, '9j', 'the tags, the two labels and the summary leave'); E(300.00, 300.60, '9j', 'the two bars cross-fade out as the six bands come in')
L(300.85, 308.08, '9j', 'Bass Baritone Tenor Alto Mezzo-soprano Soprano', fade=0.3)
L(301.32, 308.08, '9j', 'a label, not a box'); E(301.32, 302.39, '9j', '"a label, not a box" comes word by word')
E(302.55, 303.55, '9j', 'each band\'s soft ends stretch 24 px and ease back, in turn')
E(303.92, 304.51, '9j', 'one chrome line draws across the six at D4 (166, item 2)'); E(303.92, 305.42, '9j', 'each band\'s fill lights as the line reaches it, 0.1 s apart')
L(303.19, 308.08, '9j', 'the spans overlap'); E(303.19, 304.12, '9j', '"the spans overlap" comes word by word')
L(305.30, 308.08, '9j', 'broad bands; books draw them differently'); E(305.30, 306.30, '9j', 'the six fills light'); E(306.35, 306.55, '9j', '"books draw them differently" lands')
E(306.69, 307.44, '9j', 'the six names dim and come back'); E(307.05, 307.80, '9j', 'the six bands\' fills light once; the D4 line leaves (to 307.45)')
# ---------------------------------------------------------------- S10
E(308.03, 308.13, '10a', 'what crosses the title\'s ink, the names and the shelf go; Tenor and Alto whole, strokes included')
L(308.18, 309.78, '10a', 'Sing it', card=True); E(308.18, 309.78, '10a', 'the chapter card'); E(308.20, 308.90, '10a', 'both hosts grow to 300')
E(309.00, 309.78, '10a', 'the guide\'s 25 lines draw in lit under the card'); E(309.40, 309.78, '10a', 'the bands leave with the card')
L(309.90, 340.85, '10b', 'warm-up: one gentle siren')
E(310.49, 310.74, '10b', '"warm-up:" lights; " one gentle siren" lands at ink-2'); E(310.49, 311.09, '10b', 'the guide\'s lines go to rest'); E(311.59, 311.69, '10b', '" one gentle siren" lights')
E(311.09, 311.39, '10b', 'the head comes up at the hill\'s start'); E(311.39, 312.59, '10b', 'the hill draws along the lines, as the "ng" pair, behind the head'); E(312.59, 312.89, '10b', 'the head fades at the hill\'s end')
L(312.80, 451.20, '10b', 'NOTHING LISTENS')
L(313.25, 405.60, '10b', 'ng', words=1)
L(314.62, 406.04, '10c', 'Sore, hoarse or unwell today? Just listen along.', card=True)
E(316.95, 317.45, '10c', '"Just listen along." lights')
E(319.70, 336.57, '10d', 'each of six rings draws round over its own condition')
for t in (320.93, 323.61, 327.77, 331.01, 332.86, 336.57):
    E(t, t + 0.75, '10d', 'a ring fills, scales 1.2 and sends an echo ring')
L(336.84, 405.64, '10e', 'listening along? watch the line')
E(338.00, 340.30, '10e', 'a light glides the whole hill')
# ---------------------------------------------------------------- S11
E(340.91, 342.31, '11a', 'the push')
E(342.58, 343.33, '11a', 'the "ng" tag scales 1.2')
L(343.51, 345.00, '11a', 'as in “sing”')
E(344.50, 345.10, '11a', 'the head comes up at the hill\'s start')
L(345.73, 352.95, '11a', 'easy low note'); E(346.17, 346.32, '11a', '"easy" lights to ink'); E(346.63, 346.78, '11a', '"low" lights to ink'); L(348.56, 353.60, '11a', 'only as far as is easy'); L(350.95, 354.22, '11a', 'back down')
E(347.62, 352.20, '11a', 'the head shows the glide, silent: up, level, and back down'); E(352.65, 353.40, '11a', 'the head pulses at the hill\'s end'); E(353.15, 353.90, '11a', 'the head pulses again, and fades (353.55 to 353.75)')
E(354.49, 355.19, '11b', 'the guide\'s 25 lines light once: the rows of the notes she asks about')
L(354.91, 360.86, '11b', 'hit your notes?')
E(355.21, 355.51, '11b', 'two hollow rings land on the hill\'s ends'); E(355.55, 356.30, '11b', 'the two rings scale 1.2, and the hill between them lights once')
L(356.70, 360.86, '11b', 'copy the slide, not the notes')
E(358.00, 359.00, '11b', 'a light glides the whole hill')
L(361.09, 370.73, '11c', 'voice flips?'); E(361.39, 361.87, '11c', 'its dashes draw'); E(361.87, 362.02, '11c', '"voice flips?" lights to ink'); E(361.87, 362.67, '11c', 'the small hill draws, with its break')
E(363.00, 363.45, '11c', 'the small hill\'s line jumps at its break')
L(364.37, 370.73, '11c', 'a change of register · every voice has them')
E(365.70, 366.50, '11c', 'the small hill is traced again, through its break'); E(368.02, 368.77, '11c', 'the break lights'); E(369.11, 369.41, '11c', '"every voice has them" lights')
L(370.69, 406.04, '11d', 'Stop immediately if anything feels uncomfortable.', card=True)
E(374.41, 375.16, '11e', 'the head comes up at the hill\'s start, and the whole hill lights once'); E(375.84, 376.14, '11e', 'Merc breathes in')
L(376.14, 391.30, '11e', 'Merc: lower')
E(376.14, 382.74, '11e', 'Merc\'s path lights behind the head; it settles')
E(382.94, 383.74, '11f', 'Tavi\'s hill draws, twelve lines higher')
L(383.79, 391.30, '11f', 'Tavi: an octave up')
E(382.14, 382.44, '11e', 'the head fades at the hill\'s end'); E(384.26, 384.56, '11f', 'the head comes up at her hill\'s start'); E(384.625, 384.925, '11f', 'Tavi breathes in')
E(384.925, 391.525, '11f', 'Tavi\'s path lights behind the head; it settles')
E(390.925, 391.225, '11f', 'the head fades at her hill\'s end'); E(391.25, 391.85, '11g', 'the two hills become one chrome pair at neither\'s height; the head comes up at its start (391.55)')
E(391.85, 393.05, '11g', 'the push; the "ng" tag moves down 70 with it')
L(393.10, 405.64, '11g', 'notice where it feels easiest')
E(393.55, 394.30, '11g', 'a light runs the hill once')
L(394.11, 406.31, '11g', 'Your siren')
E(394.93, 396.03, '11h', 'the head swells once'); E(395.95, 396.10, '11h', '"Your siren" lights to ink'); E(396.25, 396.55, '11h', 'the head lights')
E(397.025, 403.025, '11i', 'the head sweeps the hill'); E(403.025, 405.025, '11i', 'the head rests on the hill\'s last point and fades, shrinking from r 7.5 to 4')
E(405.025, 406.225, '11j', 'the pull; the guide, the care card and the lines under it leave')
L(406.31, 444.60, '11j', 'How did that feel?'); E(406.73, 406.88, '11j', 'the question lights to ink')
for t, nm in ((407.21, 'Easy'), (407.84, 'Workable'), (408.52, 'Effortful'), (409.42, 'Uncomfortable')):
    L(t, 444.60, '11j', nm); E(t - 0.2, t, '11j', f'the outline of "{nm}" draws')
E(410.10, 412.47, '11j', 'a soft light passes over the four answers: each fills to chrome 18 % and back')
E(412.57, 412.87, '11k', 'the "Uncomfortable" capsule fills')
L(413.71, 434.57, '11k', 'enough singing for today')
L(416.60, 434.57, '11k', 'If hoarseness or discomfort lasts more than a couple of weeks, see a doctor (a GP or an ear, nose and throat specialist). If it’s very painful, or breathing or swallowing is hard, get help straight away.', card=True)
E(416.86, 433.25, '11k', 'the reading line runs under each line, linear in time from its first word to its last, and fades between lines')
E(433.30, 434.05, '11k', 'the two underlines light in turn')
E(436.56, 436.86, '11l', 'the "Effortful" capsule fills')
E(437.60, 438.35, '11l', 'the filled capsule\'s outline lights once')
L(437.91, 441.00, '11l', 'rest before you sing again')
E(439.45, 440.20, '11l', 'the outlines of "Easy" and "Workable" light once, in turn')
E(440.05, 440.80, '11m', '"Easy" fills'); E(440.80, 441.55, '11m', '"Workable" fills')
L(441.62, 444.60, '11m', 'one gentle siren, done')
E(444.30, 444.60, '11n', 'the guide\'s lines come back, lit'); E(444.60, 445.00, '11n', 'the viewer\'s hill comes back')
L(444.85, 451.97, '11n', 'where did the glide feel easiest?')   # S12 takes it out (group E: 451.67 to 451.97)
E(445.10, 446.00, '11n', 'a soft light runs the hill'); E(446.78, 448.28, '11n', 'the light passes the hill once more, slowly')
L(448.96, 451.97, '11n', 'near your comfortable middle')   # S12 takes it out (group E: 451.67 to 451.97)
E(450.70, 451.20, '11n', 'the hill fades; the guide\'s lines rise to 24 %')
# ---------------------------------------------------------------- S12
E(451.50, 452.70, '12a', 'the lines glide left into the recap chart')
L(451.83, 489.50, '12a', 'QUICK CHECK')
L(452.99, 462.30, '12a', 'What does a siren look like?', card=True)
E(452.70, 453.10, '12a', 'a light runs the field\'s lines, left to right')
E(453.45, 454.05, '12a', 'the column forms at the lines\' left')
L(453.45, 473.16, '12a', 'middle', group='PR words'); L(453.45, 473.16, '12a', 'the ends', group='PR words')
E(458.12, 460.10, '12b', 'the hill draws across the field')
L(458.56, 462.30, '12b', 'a smooth hill'); L(460.37, 462.30, '12b', '· no steps'); E(460.64, 460.79, '12b', '"steps" lights from ink-2')
E(460.95, 461.90, '12b', 'a light runs the hill')
L(462.50, 475.03, '12c', 'the best singers have the widest range?', card=True)
E(463.77, 464.52, '12c', 'the column\'s top and foot lines light'); E(464.90, 465.50, '12c', 'a light runs up the column\'s lines')
E(469.76, 470.36, '12d', 'the gold frame draws on'); E(470.40, 471.10, '12d', 'its beads come up, one by one, and their thread')
L(471.86, 475.03, '12d', '“Twinkle”: 9 of 24 semitones')
L(469.76, 475.025, '12d', 'not really'); L(472.96, 475.025, '12d', '· only a slice'); E(472.96, 473.16, '12d', 'the column\'s two words leave as the answer lands whole')
E(473.46, 473.61, '12d', '"slice" lights from ink-2')
E(473.46, 474.16, '12d', 'a chrome light runs round the gold frame'); E(474.14, 474.725, '12d', 'a light runs up the slice')
E(474.98, 475.13, '12e', 'the field\'s strokes inside the bar\'s box go first, linearly'); E(474.98, 475.73, '12e', 'the rest of the chart fades')
E(475.15, 475.75, '12e', 'one range bar draws up in the cleared box (LEAD-ANSWERS 162)')
E(475.96, 476.56, '12e', 'a soft chrome light runs up the bar (LEAD-ANSWERS 169, question 10)')
L(476.79, 489.50, '12e', 'Same range: the same voice type?', card=True)
E(477.11, 477.71, '12e', 'a light runs along the bar\'s foot edge'); E(477.70, 478.85, '12e', 'and along its top edge'); E(479.64, 480.44, '12e', 'a light runs round the bar\'s outline')
L(482.58, 489.50, '12f', 'not always?')
E(483.84, 484.14, '12f', 'her check draws on'); E(485.10, 485.90, '12f', 'the bar splits into two')
E(486.37, 486.97, '12f', 'the two brackets draw'); E(487.64, 488.24, '12f', 'a light runs up each bracket')
E(484.19, 484.99, '12f', 'a soft chrome light runs down the bar\'s middle'); E(485.80, 486.40, '12f', 'a soft chrome light runs up both bars')
E(487.17, 487.77, '12f', 'a soft chrome light runs up both bars, never down the gap (LEAD-ANSWERS 172, item 8)'); E(488.23, 489.08, '12f', 'a soft chrome light runs up both bars, through "too."')
E(489.10, 489.50, '12g', 'everything leaves, in turn'); E(489.25, 490.56, '12g', 'Merc hops twice across the floor (the carry ends at touchdown, 490.43, LEAD-ANSWERS 129; the landing settles in place to the state end)')
L(490.69, 530.35, '12h', 'the rest card', card=True)
for t in (491.11, 493.66, 495.65, 497.06, 499.61):
    E(t, t + 0.3, '12h', 'a line of the rest card lights')
E(495.05, 495.50, '12h', 'the rest card\'s outline lights once'); E(496.63, 497.03, '12h', 'a rule draws under "Rest today"')
E(494.56, 495.06, '12h', 'a soft chrome light runs round the rest card'); E(500.61, 501.25, '12h', 'the rest card moves from its large place to its top-right place (LEAD-ANSWERS 172, item 2)')
E(501.25, 501.85, '12i', 'the practise card\'s panel draws')
L(501.85, 530.35, '12i', 'the practise card', card=True)
E(503.80, 504.20, '12i', 'the practise card\'s outline lights once'); E(504.32, 504.92, '12i', 'the rule under the title draws')
for t in (504.32, 505.94, 507.69, 509.61, 512.36):
    E(t, t + 0.3, '12i', 'a line of the practise card lights')
E(511.56, 512.36, '12i', 'the glyph\'s five dots light, one by one')
E(504.99, 505.79, '12i', 'a light runs round the practise card'); E(506.21, 507.66, '12i', 'a light runs along the rule under its title')
E(514.09, 514.89, '12i', 'a light runs round the card'); E(514.68, 515.38, '12i', 'a light runs along its rule')
E(516.42, 516.72, '12j', '"the span:" lights'); E(518.05, 519.45, '12j', 'a light runs along the rule under its title, across "today’s measurement," (LEAD-ANSWERS 172, item 8)'); E(518.37, 518.67, '12j', '"today’s measurement," lights'); E(519.70, 520.00, '12j', '"not a score" lights')
E(520.60, 521.35, '12j', 'the glyph\'s hill lights, and the card\'s outline with it')
E(515.67, 516.47, '12j', 'a light runs round the card')
E(522.95, 523.25, '12k', '"free, in your browser" lights'); E(524.91, 528.16, '12k', 'the address lights, part by part'); E(524.37, 528.38, '12k', 'its underline draws under each part as it is said, ending with "test."')
E(529.95, 530.35, '12k', 'the cards leave'); E(530.00, 531.35, '12k', 'four dots fly to the grid'); E(530.15, 530.27, '12k', 'the grid\'s lines come in while the cards leave')
# ---------------------------------------------------------------- S13, S14
L(530.91, 536.12, '13a', 'NEXT TIME')
L(531.35, 543.535, '13a', '1 2 3 4 1 2 3 4', words=0)
E(531.35, 531.65, '13a', 'the four claps land, each with a squash'); E(531.35, 532.11, '13a', 'the numbers land in turn, 0.08 s apart')
L(532.21, 536.12, '13a', 'Same song, same speed. Only the claps move.')
E(534.15, 534.45, '13a', '"Only the claps move." lights'); E(534.82, 535.93, '13a', 'the four claps scale 1.2 in turn')
L(535.29, 543.235, '13a', '?', words=0)
L(536.15, 543.235, '13b', 'Why does the same song')
L(537.69, 543.235, '13b', 'feel different when you clap')
L(539.09, 543.235, '13b', 'on 2 and 4 instead of 1 and 3?')
E(536.15, 541.69, '13b', 'the hook\'s words light from ink-2 as Tavi says them, 0.15 s each')
E(539.39, 540.14, '13b', 'the dashed dots on beat 2 scale 1.2, and their beat columns light'); E(539.77, 540.52, '13b', 'the dashed dots on beat 4 scale 1.2, and their beat columns light')
E(541.22, 541.97, '13b', 'the claps on beat 1 scale 1.2, and their beat columns light'); E(541.54, 542.29, '13b', 'the claps on beat 3 scale 1.2, and their beat columns light'); E(542.20, 542.95, '13b', 'the row\'s "?" scales 1.2')
E(542.925, 544.125, '13b', 'the grid shrinks toward the end card'); E(542.935, 543.435, '13b', 'the end card\'s lockup wipes in, across the cut')
L(543.785, END, '14', 'mercurypitch.com/vocal-range-test', card=True)
L(544.185, END, '14', 'The Vocal Range Test is free, in your browser', card=True)
E(543.235, END, '14', 'the end card\'s zoom; the hosts\' moves')


def count_words(lab):
    if lab['words'] is not None:
        return lab['words']
    return sum(1 for w in lab['text'].split() if re.search(r'[A-Za-z0-9]', w))


def union(spans):
    out = []
    for a, b in sorted(spans):
        if out and a <= out[-1][1] + 1e-9:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return out


def silences(cues):
    """Every silence of 0.3 s or more outside the pauses: between two words of a line, or between two events."""
    items = [(k, v) for k, v in cues.items() if v['type'] != 'mark']
    out = []
    for k, v in items:
        if v['type'] == 'line':
            ws = v['words']
            for a, b in zip(ws, ws[1:]):
                if b[1] - a[2] >= 0.3:
                    out.append((a[2], b[1], f"in {k} after '{a[0]}'"))
    for (pk, pv), (nk, nv) in zip(items, items[1:]):
        pe = pv['words'][-1][2] if pv['type'] == 'line' else pv['end']
        ns = nv['words'][0][1] if nv['type'] == 'line' else nv['start']
        if ns - pe >= 0.3 and pv['type'] != 'pause':
            out.append((pe, ns, f'between {pk} and {nk}'))
    return sorted(out)


def rows_of(text):
    out = {}
    text = text.split('\n## Shots\n', 1)[1].split('\n## ', 1)[0]      # the shot rows only
    for l in text.split('\n'):
        m = re.match(r'\| (\d+[a-z]?)\s+\|', l)
        if m:
            out[m.group(1)] = l
    return out


def main():
    args = sys.argv[1:]
    fails = 0
    cues = json.load(open(os.path.join(ROOT, 'tools', 'board-cues.json')))['cues']

    # (1) landings
    seen, lands = set(), []
    for lab in LAB:
        if not lab['land']:
            continue
        key = (lab['group'], round(lab['tin'], 3)) if lab['group'] else None
        if key and key in seen:
            continue
        if key:
            seen.add(key)
        lands.append((lab['tin'], lab['text'] if not lab['group'] else f"{lab['group']} ({lab['text']}, ...)", lab['row']))
    lands.sort()
    pairs = [(b[0] - a[0], a, b) for a, b in zip(lands, lands[1:])]
    cover = union([(t0, t1) for t0, t1, _, _ in EV] + [(lab['tin'], lab['tin'] + lab['fade']) for lab in LAB if lab['land']]
                  + [(lab['tout'] - 0.3, lab['tout']) for lab in LAB if lab['tout'] < END]
                  + [(a, b) for a, b, _ in CAM] + [(cues[r]['start'] - 0.2, cues[r]['end'] + 0.2) for r in RINGS]
                  + [(v['start'], v['end']) for v in cues.values() if v['type'] in ('pause', 'sound', 'sting')])
    holds = []
    sil = silences(cues)
    for a, b, why in sil:
        t = a
        for c0, c1 in cover:
            if c1 <= t:
                continue
            if c0 >= b:
                break
            if c0 - t >= 0.3 - 1e-9:
                holds.append((t, min(c0, b), why))
            t = max(t, c1)
        if b - t >= 0.3 - 1e-9:
            holds.append((t, b, why))
    # words standing outside the cards
    times = sorted({lab['tin'] for lab in LAB} | {lab['tout'] for lab in LAB})
    fullest = []
    for t in times:
        up = [lab for lab in LAB if not lab['card'] and lab['tin'] <= t + 1e-9 and (t < lab['tout'] - 0.25 or lab['tout'] >= END)]
        n = sum(count_words(lab) for lab in up)
        fullest.append((n, t, up))

    if '--md' in args:
        print('| Pair | Times | Apart | Rows |')
        print('| ---- | ----- | ----- | ---- |')
        for d, a, b in pairs:
            if d < 0.6 - 1e-9:
                rows = a[2] if a[2] == b[2] else f'{a[2]}, {b[2]}'
                print(f'| {a[1]}; {b[1]} | {a[0]:.2f}, {b[0]:.2f} | {d:.2f} | {rows} |')
        print()
        print('| Hold outside a pause | Length | Where |')
        print('| -------------------- | ------ | ----- |')
        for a, b, why in holds:
            print(f'| {a:.2f} to {b:.2f} | {b - a:.2f} s | {why} |')
        return 0
    if '--gaps' in args:
        for a, b, why in sil:
            evs = [w for t0, t1, _, w in EV if t0 < b and t1 > a]
            labs = [f'"{lab["text"][:40]}" lands' for lab in LAB if lab['land'] and lab['tin'] < b and lab['tin'] + lab['fade'] > a]
            left = [h for h in holds if h[2] == why and h[0] >= a - 1e-9 and h[1] <= b + 1e-9]
            print(f'{a:8.2f}-{b:8.2f} {b - a:4.2f} s {why:38s} | ' + ('; '.join(evs + labs) or '(a ring timer, a leave or a camera move)') + (f'  | HOLD {left[0][1] - left[0][0]:.2f} s' if left else ''))
        return 0
    if '--words' in args:
        for n, t, up in sorted(fullest, key=lambda x: -x[0])[:12]:
            print(f'{n:3d} words at {t:.2f}: ' + ' | '.join(lab['text'][:28] for lab in up))
        return 0

    for d, a, b in pairs:
        if d < 0.4 - 1e-9:
            print(f'FAIL {a[1]} ({a[0]:.2f}) and {b[1]} ({b[0]:.2f}) land {d:.2f} s apart'); fails += 1
    print(f'{len(lands)} landings; the closest are {min(p[0] for p in pairs):.2f} s apart; {sum(1 for p in pairs if p[0] < 0.6 - 1e-9)} pairs under 0.60 s')

    # (2) every landing's time in its row
    sb = open(os.path.join(ROOT, 'STORYBOARD.md')).read()
    rows = rows_of(sb)
    for t, what, row in lands:
        if row not in rows:
            print(f'FAIL the board has no row {row} ({what}, {t:.2f})'); fails += 1
        elif f'{t:.2f}' not in rows[row] and f'{t:.3f}' not in rows[row]:
            print(f'FAIL row {row} does not give {t:.2f} for {what}'); fails += 1

    # (3) word keys and cues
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

    # (4) no landing inside a short camera move
    for t, what, row in lands:
        for a, b, nm in CAM:
            if b - a <= 2.2 + 1e-9 and a - 1e-9 <= t < b - 1e-9:
                print(f'FAIL {what} lands at {t:.2f}, inside the {nm} ({a} to {b})'); fails += 1
    print(f'{sum(1 for a, b, _ in CAM if b - a <= 2.2 + 1e-9)} short camera moves; no landing inside one' if not fails else '')

    # (5) words
    most = max(fullest, key=lambda x: x[0])
    for n_, t, up in fullest:
        if n_ > 20:
            print(f'FAIL {n_} words stand outside the cards at {t:.2f}: ' + ' | '.join(lab['text'][:24] for lab in up)); fails += 1
    print(f'the most words standing outside the cards: {most[0]}, at {most[1]:.2f}')

    # (6) holds outside the pauses
    total = sum(b - a for a, b, _ in holds)
    longest = max(holds, key=lambda h: h[1] - h[0]) if holds else None
    for a, b, why in holds:
        if b - a > 0.5 + 1e-9:
            print(f'FAIL a hold of {b - a:.2f} s outside a pause, {a:.2f} to {b:.2f} ({why})'); fails += 1
    print(f'{len(sil)} silences of 0.3 s or more outside the pauses; {len(holds)} holds left, {total:.1f} s in all'
          + (f', the longest {longest[1] - longest[0]:.2f} s at {longest[0]:.2f} ({longest[2]})' if longest else ''))
    print(f'{fails} failures')
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
