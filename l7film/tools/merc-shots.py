"""Write Lesson 7's host passes (merc/shots/<pass>.json) from cues.json, so Merc's and Tavi's
performances follow the narration clock exactly.

  python3 -I tools/merc-shots.py            writes the shot files that changed
  python3 -I tools/merc-shots.py --check    lists them and writes nothing (exit 1 if any)

Three performances (STORYBOARD § The hosts' performances): the m01 pair in S1 (frame 0 to the board's
46.00, 0.1 s after the hook's slide to the right, both right of the column at 300), then m-blue and
m-orange from their leaps in the title (`title` + 2.745) to past the film's end (trap 15), each cut
into chunks at the scene boundaries (`chunks`) and rendered chunk by chunk (tools/merc-pass.mjs
--chunk; the chunks join exactly, Lesson 5 DECISIONS 129).

The scoring is the board's (Lesson 6's, and what this film adds):
  - talk: state `sing` driven by the line's loudness envelope, sound arcs at SPEECH_ARCS, on the
    host's own lines (from 0.05 s before to 0.12 s after). A talker's arcs are out by the first frame
    of each breath before a sung sound, their fade ending on the line's last ARC_FADE (LEAD-ANSWERS
    116), as at a pause;
  - sing (the tune, `twinkle-col`): state `sing` to SING_PAD after the host's last note, one voice
    entry a note at its pitch, full sound arcs over the run. The notes are FACTS 102's, read from
    tools/facts-check.py (`SOUNDS`: each sound's voices, a host or none, with notes or a path);
  - ride (a siren: `siren`, `siren-trill`, `siren-ng`, `model-merc`, `model-tavi`): state `ride` from
    the sound's start to SING_PAD after its end, the voice following the siren's own path in
    RIDE_STEP entries of a fractional MIDI number, so the renderer's glide reading leans the body
    with the slope (forward up the rise, upright through the turn, back down the fall) and its
    rings leave the face while the sound lasts (arcs at 1). The mouth while riding is the
    renderer's `glideMouth`, a mount option, so one for a render: `closed` (the hum's smile: "ng")
    everywhere but S5's chunk of m-blue, `open` for the siren on "oo" (GLIDE_MOUTH; tools/merc-pass.mjs
    reads a chunk's own), and S6's chunk of m-blue, rendered in three parts (BUZZ, `parts`): closed,
    then `buzz` (the lip trill's buzzing lips; LEAD-ANSWERS 105, 110) from a frame in the silence
    before the trill's breath to a frame in his longest silence before the "ng", then closed again;
  - a breath in before every sound a host makes (SUNG_BREATH, the board's 0.3 s): state `sing` with
    the mouth's small o and no sound and no arcs, from the gap before the sound;
  - listen: state `listen` for the first LISTEN_CAP (3 s) of each line the other host speaks (the
    whole line if it is shorter; a remainder under 0.45 s stays in `listen`), then `idle` until the
    line ends (Lesson 5 DECISIONS 161), with its sound arcs scaled to 0 (trap 14: only the host
    making a sound shows arcs); a sound is not talk. Through that listening `idle` the eyes stay
    turned to the speaker: `idle`'s glance away is cancelled in the pose bias, frame by frame, by
    the eye springs' own response to it (`glance_bias`); its glance toward the speaker stays.
    Lines a host does not `listen` to (`no_listen`): b38 and b38a for Tavi, who is turned to the
    viewer and then to the guide with Merc (11g to 11i);
  - idle otherwise: through every sound the host does not make (the eyes held on the singer and
    the drawing; `climb` and `band-notes` have no singer, so both hosts idle through them), and
    through every pause of the script (QUIET), with no arcs: nobody listens to the viewer. main()
    checks every pause: the state is `idle` (or the leap or hops placed in it) and the arcs are 0
    from its first frame to its last. In `turn` the away glance is cancelled too (`watch`): both
    hosts still, turned to the guide;
  - the in-breath of `breathe` (11h; `rise`): both hosts' own idle breath rises through the pause.
    Merc's `idle` starts on the pause's first frame (his line ends there); Tavi's is cued RISE_PRE
    before it, so her breath is at its lowest as the pause starts and near its highest as it ends;
  - where a host is turned (`turns`, the pose bias): the long passes face the subject (FACE) but
    where the board turns them: to the viewer (Merc through b31; both through b38 and `breathe`),
    to the guide (Tavi from b29's fourth second to the end of S10 and through `model-merc`; Merc
    through `model-tavi`; both from b38a through `turn`), and Tavi's six looks to the care card in
    b31, each LOOK_TURN to it, LOOK_HOLD on it and LOOK_TURN back to the guide, on the board's
    words. In S1 both stand right of the column: Merc starts turned to Tavi, on the turn Lesson 6's
    last frame leaves him (L6_LAST; LEAD-ANSWERS 101, 108), holds on her through o1, turns to the
    column (COLUMN_M) for his own lines and the tune and back to her (FACE) for hers; Tavi is turned
    to the column at frame 0 (COLUMN_T), turns to Merc over the board's 0.15 to 0.55 and for each of
    her lines, back to the column for `predict` and the tune, and to her way out (EXIT_T) as o2
    ends, so she slides out to the right facing it (LEAD-ANSWERS 116).
Entrances, hops and the end card's jump are fixed-length states (`fixed`), which win over all the
rest: each leap is one `celebrate` cycle (LEAP_LEN) on its pass's first frame, which the scene
carries in from the frame's edge (Merc from the left, Tavi from the right, both from `title` +
2.745, landed and settled 0.05 s before b5); Merc's two hops are two `hop` states (the renderer's
slot 0, a hop to his right), 0.65 s apart, in the silence between b49 and b53 (from b49's end +
0.185), which the scene carries 590 px each, drawn without the renderer's floor stop marks
(`light`: the `stops` slot at 0; Lesson 5 DECISIONS 162) and, in S12's chunk, without its dotted
arc (CHUNK_LIGHT: the `dots` slot at 0; LEAD-ANSWERS 111); Tavi's end-card hop is one `celebrate`
cycle from `end` + 0.05, which the scene carries 190 px left. A gap under 0.45 s between two runs
joins the run before it, or the run after it when the run before is a fixed state.

Facing (Lesson 5 DECISIONS 130): both hosts render facing screen right (FACE) and Tavi's passes are
mirrored by the scenes (scaleX(-1)), so she faces left; the renderer's `listen` leans and looks to
screen right, so mirrored she leans toward Merc. Merc's passes are never mirrored (his hops go
right), so in S1, where the column wants him turned left for his own lines, his pass is rendered so.

Every time is a cue, a word or a storyboard time mapped onto the voiced clock by
tools/board-clock.py (`board()`), never typed seconds. Passes render at FPS (30 for this step's
labs and critic rounds; the final passes at 60 come after the final voices re-time the film), each
span snapped to that frame grid, so pass frame i is film frame round(filmStart * FPS) + i exactly
(tools/merc-tags.py relies on it). Times in the shot files are shot time (from the pass's start).

Reads cues.json, assets/scenes.js, tools/board-clock.py (its frozen board clock),
tools/facts-check.py (SOUNDS) and assets/voice/<line>.env.json (by path, in the shots); writes
merc/shots/<pass>.json (only those that changed). It leaves no __pycache__ in tools/.

The final passes (`--final`; Lesson 5 DECISIONS 189, 201, 203, 225 and 227, proved and accepted in
its 244 and 245) are the same performances with what those decisions sent to them, at 60 fps. Every
DECISIONS number in this file is Lesson 5's (`l5film/DECISIONS.md`) unless it names another lesson.
This film's final run (brief `briefs/l7-final-run.md`; tools/CHANGES.md, 11 December) adapted the
profile Lesson 6's final run left here: Lesson 6's own additions are gone (its Merc entrance, MERC_IN,
and its sung cues' 0.15 s breath; this film's leaps and its 0.3 s sung breath are the scratch path's,
which the final path shares), and the scratch path's own scoring now reaches the final path too (the
turns and looks as the pose bias, the rides, the rise of `breathe`, the chunks' `floorOff`, light and
mouths). What the final path does:

  python3 tools/merc-shots.py --final            the final shots: merc/shots/, merc/talk/, merc/final-report.md
  python3 tools/merc-shots.py --final --fps=30 --out=lab/passes-proto/shots     a lab's copy, elsewhere
  python3 tools/merc-shots.py --final --check    lists what would change, writes nothing

  - a talk cycle (TALK): each line's loudness envelope is written again as merc/talk/<line>.env.json,
    the mouth opening and shutting TALK['hz'] times a second from each word's start, so a held vowel
    no longer holds one mouth shape (DECISIONS 201);
  - a breath in before a phrase (BREATH_IN): the mouth opens that long before the first word after
    every pause of PAUSE_MIN or more (DECISIONS 189);
  - a blink in every pause of PAUSE_MIN or more that the renderer's blinks can reach (`plan_blinks`):
    a state's blinks run from its start (sim-choreo.ts), so a cue of the state a host is already in
    restarts them, and such a cue BLINK_AT[state] before the pause puts a blink in it; no such cue
    inside the rise of `breathe` (`frozen`: it would restart the idle breath the rise is made of);
  - eyes at rest across every cut (CUT_CLEAR): a `listen` that would start on a cut starts after it
    (DECISIONS 203), and no blink or glance crosses a cut (Tavi's blink on S4's first frame, A-02);
  - S13's chunks at S14's size (CHUNK_SIZE_FINAL; Lesson 5 DECISIONS 225): this film's S13 shows the
    hosts at 300 and S14 at 300 growing to 400, as Lesson 5's and 6's did, so they would sharpen on
    the cut on `end`;
  - a breath in before each host's own sung or sounded cue: the scratch path's SUNG_BREATH (0.3 s, the
    small o, no arcs) on every sound in SINGER, as written without --final;
  - the jumps the scene lifts without the floor light (`floorOff`, LEAD-ANSWERS 141), as the scratch path;
  and this film's items (LEAD-ANSWERS 150, 152, 156, 159, 164, 170; the brief's items 2 to 6):
  - Merc `idle`, turned to Tavi, through o1 and o2 (FINAL_NO_LISTEN), not in `listen`'s wink;
  - the S2 leaps' expression off the S2 to S3 cut (LAND_CUT): each leap's `celebrate` ends just after
    touchdown, so the landing face turns to the next state's 0.2 s or more before the cut;
  - Tavi's eyes up-left on the column's top bead at frame 0 (TOP_BEAD_T), so her turn to Merc over
    0.15 to 0.55 reads; her turn to the right as o2 ends stays (EXIT_T, the scratch path's);
  - Tavi out of `listen` before her first look to the card in b31 (LISTEN_END: the board's 320.73),
    and each of her six looks a turn of the head (CARD_T_FINAL), not only of her eyes;
  - (LEAD-ANSWERS 185, item 1) no `listen` wink for Tavi on Merc's lines from b30 to b42a and on b41, nor for
    Merc on o10 and o11 (NO_WINK): `idle`, eyes on the speaker, turned to Merc in S10 (NO_WINK_TURNS),
    with at most one blink where `listen` held its shut eye (plan_final, step 2b; Track.one_blink).
  - (LEAD-ANSWERS 187, item 1) the same for both hosts from b29's start to b53's end, and on b51 (NO_WINK_SPAN).
Without `--final` the tool writes today's shots, byte for byte.
"""
import importlib.util
import json
import math
import os
import sys

sys.dont_write_bytecode = True   # the tools imported below leave no __pycache__ in tools/

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
CUES = json.load(open(os.path.join(ROOT, 'cues.json')))
C = CUES['cues']
END = CUES['total']

FINAL = '--final' in sys.argv   # the final passes' profile (below); without it, today's shots
FINAL_FPS = 60      # DECISIONS 224, 225: the final passes are at the film's 60 fps
# this step's passes are at 30 (the brief: 30 fps for labs and critic rounds); --fps=<n> sets another
FPS = next((int(a[6:]) for a in sys.argv[1:] if a.startswith('--fps=')), FINAL_FPS if FINAL else 30)
ARC_FADE = 0.08     # seconds: each arcs window fades in before it and out after it
SPEECH_ARCS = 0.5   # arcs level while a host talks (sung notes: 1.0)
SING_PAD = 0.15     # `sing` from this long before a host's sound to this long after it
GAP = 0.45          # an idle or listen run shorter than this between two runs joins a neighbour
LISTEN_CAP = 3.0    # `listen` holds for the first 3 s of the other host's line, then `idle` (DECISIONS 161)
SUNG_BREATH = 0.30  # the breath in before a host's own sound (STORYBOARD: every sound has its 0.3 s gap)
RIDE_STEP = 1 / 60  # a siren's path is handed to the voice in entries this long
RISE_PRE = 2.25     # a fresh `idle` this long before `breathe`: its breath (2.8 s) is at its lowest 0.15 s before
                    # the pause's 1.1 s and at its highest 0.15 s before their end
LOOK_TURN, LOOK_HOLD = 0.2, 0.5   # Tavi's looks to the care card (STORYBOARD: 0.2 s to it, 0.5 s on it, and back)
STEP = 1 / 240      # the renderer's simulation step (src/lib/merc/sim.ts)

# ---- the final passes' profile (--final). Nothing below changes a shot written without it.
VOICED = 0.04           # tools/merc-pass.mjs: an envelope level above this is voiced
PAUSE_MIN = 0.25        # DECISIONS 189: every pause over this gets a visible idle
# The talk cycle (DECISIONS 201). `sing` opens the mouth to 0.2 + level while voiced and shuts it
# when not (sim-choreo.ts), and the scratch passes fed it the line's loudness as it is, so a held
# vowel held one mouth shape (S8 7.7 to 8.1 s: no pixel changed by 16). The cycle shuts the mouth
# for the last (1 - open) of every 1 / hz s, counted from each word's start (a silence of `gap` or
# more restarts it): hz is speech's own syllable rate; `open` leaves a shut of 55 ms, in which the
# renderer's 45 ms voice smoothing takes the mouth about two thirds of the way down, so it pulses
# between a small o and the word's O and never snaps shut; `power` lifts quiet syllables (the
# envelope's 0.4 opens the mouth as 0.58 did, so the open half of the cycle is as wide as the scratch
# mouth was); `gain` is the scratch passes' own 0.55, so the loudest O stays 0.75 of a sung note's
# (1.0) and talk never opens as wide as singing.
TALK = {'hz': 5.5, 'open': 0.70, 'gain': 0.55, 'power': 0.6, 'gap': 0.06, 'rate': 240}
SPEECH_ARCS_FINAL = 0.5  # the arcs' level while a host talks (unchanged), over each phrase; they pulse with the cycle
# The breath in: the mouth opens (the small o, no sound) this long before the first word after a
# pause, at BREATH_LEVEL (just over VOICED: the mouth's smallest open shape, no squash, no arcs).
BREATH_IN = 0.15
BREATH_LEVEL = 0.05
# The renderer's blinks (sim-choreo.ts, blinkMul): each takes BLINK_LEN, at these times from its
# state's start, then every `period`. `listen` holds one eye shut and blinks at 3.3 s, after its 3 s cap.
BLINK_LEN = 0.22
BLINK_AT = {'idle': ((1.1, 3.9, 4.18, 6.6), 8.0), 'sing': ((2.7, 6.9), 9.0), 'listen': ((3.3,), 6.0)}
GLANCE_AT = (2.2, 3.1, 5.0, 5.9)   # idle's glances start and end at these times, every 8 s
BLINK_AFTER = 0.10      # the talker's blink starts this long after the voice stops (the mouth has shut)
BLINK_PAIR = 0.03       # the listener's blink follows the talker's by this much, in a pause of
PAIR_MIN = 0.50         # this length or more (a shorter pause is over before a second blink)
OWN_BLINK = 0.35        # a blink the state has within this of the wanted time is the pause's blink
LONG_PAUSE = 1.2        # a pause longer than this goes into `idle`, whose own first blink (1.1 s) is in it
# A cue of the state a host is in restarts its breath too (sim-choreo.ts, breathe: the squash follows
# amp x sin(2 pi tau / 2.8), amp by state), and the squash spring (3 Hz, damping 0.24) answers a step
# with a bounce: restarting `idle` at the top of a breath (2 %) showed as a 3 px jolt at 240 px, a
# tenth of a second after a cut. So a cue of `idle` goes only where the breath is within BREATH_STEP
# of its start value (0.7 % of the body's height: 1 px at 240). A cue of `sing` goes anywhere: its
# whole breath is 1.2 % (a 2 px lift at 240 when it falls in a pause, nothing seen while he talks),
# under the bounce every word gives the body (the squash follows the loudness by up to 4.4 %).
BREATH = {'idle': 0.02, 'sing': 0.012, 'listen': 0.015}
BREATH_PERIOD = 2.8
BREATH_STEP = {'idle': 0.007, 'listen': 0.007, 'sing': 0.012}
BOUNCE = 0.6            # the squash spring's bounce after a step is over in about this long
RECUE_BACK = 2.6        # how far before a cut a cue that clears it may go (`sing`'s first blink is at 2.7 s)
BREATH_STEP_CUT = 0.012 # a cue that takes an eye move off a cut may step an idle breath this far, BOUNCE before it
# Eyes at rest across a cut (DECISIONS 203): nothing that moves an eye from CUT_CLEAR before a scene
# boundary to CUT_CLEAR after it. 0.2 s is 12 frames at 60 fps and a listener's own reaction time,
# so a `listen` moved off a cut still reads as an answer to the line's first word.
CUT_CLEAR = 0.20
# The final run (Track.shift_entry): a `listen` may end this much earlier or later than its 3 s cap when that
# takes the eye moves of it and of the `idle` after it off a cut, and no cue of `idle`'s own can.
SHIFT_LISTEN = (2.0, 3.25)

# Both render facing screen right; Tavi's passes are mirrored by the scenes (see the docstring).
FACE = [{'t': 0, 'yaw': 0.32, 'lookX': 0.35}]
# Where a host is turned, as the pose bias (render space: positive yaw and lookX are screen right, so
# screen left on Tavi's mirrored passes; positive lookY is up). TOWARD is FACE: the subject, or the
# other host across the floor.
TOWARD = {'yaw': 0.32, 'lookX': 0.35, 'lookY': 0.0}
VIEWER = {'yaw': 0.0, 'lookX': 0.0, 'lookY': 0.0}
# S1, both right of the column. Merc, unmirrored, is turned to screen left, his eyes a little up (the
# column's middle is about 13 degrees above his eye line); Tavi's column is the same turn as FACE with
# the eyes up, and her turn to Merc, 510 px from her and level, is a further turn of the head.
COLUMN_M = {'yaw': -0.32, 'lookX': -0.35, 'lookY': 0.12}
# Merc's turn at frame 0 (LEAD-ANSWERS 101, 108): where Lesson 6's own S13 shot leaves him at its last
# frame (l6film/merc/shots/m-blue.json, chunk m-blue-s13, pass frame 29956: the bias is held from
# shot time 236.42 on at yaw 0.32, lookX 0.35001, lookY 0), turned to screen right, to Tavi; the same
# turn as FACE. main() checks it against that file while the file is there (check_l6).
L6_LAST = {'yaw': 0.32, 'lookX': 0.35, 'lookY': 0.0}
L6_SHOT = os.path.join(os.path.dirname(ROOT), 'l6film', 'merc', 'shots', 'm-blue.json')
COLUMN_T = {'yaw': 0.32, 'lookX': 0.35, 'lookY': 0.15}
MERC_T = {'yaw': 0.5, 'lookX': 0.5, 'lookY': 0.0}
# S10 and S11: the guide stands over Tavi's corner (about 34 degrees above her eye line, a little to her
# left) and up to Merc's right (about 20 degrees); the care card is over Merc's corner, about 10
# degrees above the line from her to him.
GUIDE_T = {'yaw': 0.22, 'lookX': 0.25, 'lookY': 0.35}
GUIDE_M = {'yaw': 0.32, 'lookX': 0.35, 'lookY': 0.2}
CARD_T = {'yaw': 0.4, 'lookX': 0.5, 'lookY': 0.12}
# The final passes (the brief's item 6; LEAD-ANSWERS 164, 170): each look to the card turns her head, not
# only her eyes. CARD_T's yaw is 0.18 from GUIDE_T's, about 10 degrees, which the critics read as a pupil
# shift; the card is over Merc's corner, so the head turns as far as it turns to Merc in S1 (MERC_T, 0.5)
# and a little further, the eyes with it, still about 10 degrees up.
CARD_T_FINAL = {'yaw': 0.58, 'lookX': 0.62, 'lookY': 0.12}
# Tavi at frame 0 in the final passes (the brief's item 5; LEAD-ANSWERS 150, items 12 and 13; 156, item 6):
# her eyes up-left on the column's top bead (C0: x 525 to 570, y 426, from her eyes at about (1800, 735):
# well left and up), so her turn to Merc over the board's 0.15 to 0.55, left and down to his level, reads.
# The head as COLUMN_T; the eyes further up and left than COLUMN_T's, which the critics read as no turn.
TOP_BEAD_T = {'yaw': 0.32, 'lookX': 0.55, 'lookY': 0.32}
# Tavi's way out (LEAD-ANSWERS 116): turned to screen right, the way she slides, from o2's end (the
# board's 45.2) over 0.3 s, 0.1 s before the slide starts; her passes are mirrored, so in render space
# it is FACE turned the other way.
EXIT_T = {'yaw': -0.32, 'lookX': -0.35, 'lookY': 0.0}
TURN = 0.4          # a turn of the head, seconds (smoothstep)
MIRROR = {'blue': False, 'orange': True}

# A leap in from the frame's edge (Lesson 4 DECISIONS 123): one cycle of the renderer's `celebrate`
# (CEL in sim-choreo.ts: crouch 0.15 s, 0.43 s in the air, settled by 0.8 s) on the pass's first
# frame, opening LEAP before the host's first word, so the host lands 0.80 s and is settled 0.58 s
# before it. Tavi's end-card hop is the same cycle.
LEAP, LEAP_LEN = 1.38, 0.8
# A hop: the renderer's `hop`, slot 0 (HOP in sim-choreo.ts: crouch 0.12 s, 0.41 s in the air,
# landed at 0.53 s), held HOP_LEN (Lesson 4's exits: 0.6 s and 0.06 s to settle).
HOP_LEN = 0.66
FIXED = {'celebrate', 'hop'}

# The board clock (tools/board-cues.json, frozen; DECISIONS 127) mapped onto cues.json.
_spec = importlib.util.spec_from_file_location('board_clock', os.path.join(HERE, 'board-clock.py'))
_bc = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_bc)


def board(t):
    """A storyboard time on the voiced clock: by its cue, its word, or its offset in a gap."""
    return round(_bc.where(t)[0], 3)


def cue(cid, edge='start', off=0.0):
    return round(C[cid][edge] + off, 3)


_sj = open(os.path.join(ROOT, 'assets/scenes.js')).read()
SC = json.loads(_sj[_sj.index('=') + 1:].strip().rstrip(';'))


# ---------------------------------------------------------------- the sounds a host makes (FACTS 102)

# tools/facts-check.py holds FACTS 102's table as data (SOUNDS): every sound's voices, each a host
# ('merc', 'tavi' or none), with its notes [(MIDI, onset, length)] or its path [[seconds, MIDI], ...],
# linear in semitones between its points; checked there against the page's code and script.json. A
# cue's `sound` names its entry. Importing it runs none of its checks.
_fspec = importlib.util.spec_from_file_location('facts_check', os.path.join(HERE, 'facts-check.py'))
_fc = importlib.util.module_from_spec(_fspec)
_fspec.loader.exec_module(_fc)
VOICE_OF = {'merc': 'blue', 'tavi': 'orange'}


def note(off, length, midi, cents=0.0, legato=False):
    return {'off': round(off, 4), 'len': round(length, 4), 'midi': midi, 'cents': round(cents, 2), 'legato': legato}


def path_at(path, t):
    """The MIDI number (fractional) a path has at t seconds: linear in semitones between its points."""
    for (ta, ma), (tb, mb) in zip(path, path[1:]):
        if t <= tb:
            return ma + (mb - ma) * (max(t, ta) - ta) / (tb - ta) if tb > ta else mb
    return path[-1][1]


NOTES = {}   # cue id -> host -> the host's own notes in that sound, in order (a tune)
PATHS = {}   # cue id -> host -> the host's own path in that sound (a siren, ridden)
for _k, _c in C.items():
    if _c['type'] != 'sound':
        continue
    assert abs(_fc.length(_c['sound']) - _c['dur']) < 0.02, (_k, _fc.length(_c['sound']), _c['dur'])
    NOTES[_k], PATHS[_k] = {}, {}
    for _v in _fc.SOUNDS[_c['sound']]:
        if _v['host'] is None:
            continue                                         # no host sings it (`climb`, `band-notes`)
        if _v['path']:
            PATHS[_k][VOICE_OF[_v['host']]] = _v['path']
        else:
            NOTES[_k][VOICE_OF[_v['host']]] = [note(_at, _d, _m) for _m, _at, _d in sorted(_v['notes'], key=lambda n: n[1])]
SINGER = {k: sorted(set(NOTES[k]) | set(PATHS[k])) for k in NOTES}
# the hosts never sing at once (FACTS 101), and two sounds have no singer (STORYBOARD: `climb`, `band-notes`)
assert all(len(v) <= 1 for v in SINGER.values()), SINGER
assert sorted(k for k, v in SINGER.items() if not v) == ['band-notes', 'climb'], SINGER

# ---------------------------------------------------------------- the passes

# Every pause of the script: both hosts `idle`, no arcs. The board's holds and the viewer's turn
# (HOLDS) are among them.
QUIET = tuple(k for k, c in C.items() if c['type'] == 'pause')
HOLDS = ('predict', 'q0', 'q-trill', 'predict2', 'predict3', 'breathe', 'turn', 'feel', 'rest', 'notice',
         'q1', 'q2', 'q3', 'break', 'card')
assert all(k in QUIET for k in HOLDS), [k for k in HOLDS if k not in QUIET]
# The two leaps in (HANDOFFS § Entrances and moves): both from `title` + 2.745 (the board's 49.25), in
# the air 0.15 to 0.58 s later, settled at + 0.80 (50.05), 0.05 s before b5, Merc's first word.
LEAP_AT = cue('title', 'start', 2.745)
assert LEAP_AT + LEAP_LEN <= cue('b5', 'start', -0.05) + 1 / FPS, (LEAP_AT, C['b5']['start'])
# Merc's two hops, in the silence before b53 (HANDOFFS § Entrances and moves): hop 1 from b49's end +
# 0.185 (the board's 489.25; in the air + 0.12 to + 0.53), hop 2 the board's 0.65 s later (489.90;
# landed 490.43), its state ending 0.10 s before "Practise" (b53) starts.
HOP_GAP = round(489.90 - 489.25, 3)
HOP1 = cue('b49', 'end', 0.185)
HOP2 = round(HOP1 + HOP_GAP, 3)
for _c in C.values():                    # the pair is wholly inside a silence: no line, no sound
    if _c['type'] in ('line', 'sound'):
        assert _c['end'] + 0.12 <= HOP1 or _c['start'] - 0.05 >= HOP2 + HOP_LEN, ('hops overlap', _c)
# Tavi's end-card hop, 190 px left: from `end` + 0.05.
TAVI_HOP = cue('end', 'start', 0.05)
# The m01 pair ends at the board's 46.00, 0.1 s after the hook's slide to the right (a scene move:
# from o2's end + 0.10, Tavi 0.45 s and Merc 0.60 s), with both hosts beyond the frame's right edge.
M01_END = board(46.00)
assert M01_END >= cue('o2', 'end', 0.10) + 0.60 + 0.05, M01_END
# Each chunk renders at the largest size its scene shows its host (the brief): 300 everywhere but
# the end card (S6 from 107.72, S7, S8 and S9 show them at 240, rendered at 300).
CHUNK_SIZE = {'s14-end': 400}
# The final passes (Lesson 5 DECISIONS 225): S13's chunks render as S14's.
CHUNK_SIZE_FINAL = {'s13-next': 400, 's14-end': 400}
# The mouth while a host rides (the renderer's `glideMouth`, a mount option: one for a render). `closed`,
# its default, is the hum's smile: the "ng" of `siren-ng`, `model-merc` and `model-tavi`, and the lips
# together of `siren-trill` (the renderer's `buzz` would flutter them, but S6 holds the "ng" too).
# `open` is `sing`'s O: the siren on "oo", S5's own chunk. Nothing but `ride` reads it, and S5's siren
# ends 19 s before the chunk does, so the chunk still joins its neighbours (tools/merc-joins.py).
GLIDE_MOUTH = {('m-blue', 's05-siren'): 'open'}
# S6's chunk of m-blue in three parts (LEAD-ANSWERS 105, 110): the lip trill with the renderer's `buzz`
# mouth, the "ng" with the closed smile. A `buzz` mount also turns the body's ripple phase about eight
# times faster while he rides and eases the glide's slope over 0.5 s, not 0.2 s, so a `buzz` mount and
# a closed one draw the same frame only where he has been silent long enough for the ripple (3 Hz,
# critically damped) and the lips to have settled: SPLIT_QUIET or more. The parts meet on the last
# three frames of two such silences, the one before the trill's breath and his longest between the
# trill's end and his next sound (b13's 0.73 s, 129.34 to 130.07); tools/merc-pass.mjs renders those
# frames in both parts and compares them byte for byte, and encodes one WebM. The first part is closed
# so that the chunk's first frames come from the same history as S5's last (a `buzz` mount's history
# rides S5's siren with the fast ripple, and he stopped talking only 0.32 s before the boundary).
BUZZ = {('m-blue', 's06-sounds'): 'siren-trill'}
SPLIT_QUIET = 0.6
# On the final clock his longest silence between the trill and his next sound is 0.40 s (inside b13, 134.955
# to 135.355), so the final passes put the closed part's boundary there, its three frames 0.36 s into the
# silence. The ripple's difference (critically damped at 3 Hz) is then about 0.5 % of what it is as the
# silence starts, against about 0.002 % at the scratch clock's 0.73 s; tools/merc-pass.mjs records the three
# frames' bytes in both parts (`partJoins`) and tools/merc-joins.py reports them.
SPLIT_QUIET_FINAL = 0.35
# S12's chunk of m-blue lights its hops without the renderer's dotted arc (the `dots` slot at 0, over
# the pass's own `light`; LEAD-ANSWERS 111): the board draws no trail, and the scene carries him. The
# slot lights nothing but a hop's dots, so the chunk still joins its neighbours.
CHUNK_LIGHT = {('m-blue', 's12-recap'): {'dots': [0, 0, 0]}}
# The jumps a scene lifts (fix round 02, LEAD-ANSWERS 128): the scene raises the whole pass on an arc over
# the renderer's own (L.mercGate's `leap` lift, 70 px; L.HOSTS.hops' `lift`, 93.7 px), so the floor light
# the renderer draws on its own floor would ride up with him. The pass frames that any 60 fps film frame
# shows inside such a jump's air (the renderer's crouch to touchdown: JUMP_AIR, sim-choreo.ts's CEL and
# HOP) are drawn without the floor light (the chunk's `floorOff`, tools/merc-pass.mjs), and the kit draws
# it on the room's floor instead (L.HOSTS.floorLight). Both leaps in (S2) and Merc's two hops (S12); not
# Tavi's end-card hop, which the scene carries but does not lift.
JUMP_AIR = {'celebrate': (0.15, 0.43), 'hop': (0.12, 0.41)}
FILM_FPS = 60
# The S2 leaps' landing face off the S2 to S3 cut (the final passes; the brief's item 3; LEAD-ANSWERS 150 item
# 6, 152, 156 item 5, 159). The cut is b5's start, 0.85 s after the leap opens; a whole `celebrate` cycle
# (LEAP_LEN) holds its closed-arc eyes to 0.05 s before b5, and its turn to the next state's open eyes (about
# 0.07 s, critic A-02) fell on the cut. In the final passes each S2 leap's cycle ends LAND_CUT after its
# start: the touchdown (crouch + air, JUMP_AIR) and two of the renderer's 1/240 s steps, so the landing
# (its squash and its splash, which the cycle fires on touchdown) is the cycle's own and the eyes open about
# 0.27 s before the cut. Tavi's end-card cycle is whole, as before.
LAND_CUT = round(sum(JUMP_AIR['celebrate']) + 2 * STEP, 3)
LEAP_HOLD = LAND_CUT if FINAL else LEAP_LEN
# Merc's lines through which the final passes keep him `idle`, turned to Tavi, as the scratch passes'
# `no_listen` keeps Tavi through b38 and b38a (the brief's item 2; LEAD-ANSWERS 150 item 8, 156 item 1):
# o1 and o2, Tavi's opening question and the hook; the `listen` wink is the owner's series call.
FINAL_NO_LISTEN = {'m01-blue': ('o1', 'o2')}
# Tavi's `listen` to b31 ends at the board's 320.73 (keyed to its word) in the final passes, 0.25 s before her
# first look to the card on the ring's fill, so the look starts with both eyes open (the brief's item 6;
# LEAD-ANSWERS 164, 170: the scratch passes' `listen` ran 3 s and its lean and shut eye read as the look)
LISTEN_END = {'m-orange': {'b31': board(320.73)}} if FINAL else {}
# LEAD-ANSWERS 185, item 1 (critic F-01, item 1): no listening wink on the care, stop and doctor lines, nor on Tavi's two
# range beliefs. `listen` holds one eye shut (sim-choreo.ts), and on a stop or doctor line that reads as "not serious".
# In the final passes Tavi does not `listen` to Merc's lines from the start of b30 to the end of b42a, nor to b41, and
# Merc does not `listen` to o10 or o11: each idles through them as through a line not listened to (`no_listen`), both
# eyes open, held on the speaker (`glance_bias`), with idle's own blinks (0.22 s). Where the board has Tavi turned to
# the guide (S10: b30, b31, b32), she turns to Merc as each starts (NO_WINK_TURNS), as `listen`'s own look did, and
# back to the guide where its 3 s cap ended it (b30), at her first look to the card (b31), or not at all (b32, whose
# own turn to Merc is at its end). Everywhere else `listen` stays: a series trait, on the owner's look list.
# LEAD-ANSWERS 187, item 1 (critic F-02, problem 1): the span widened to the whole serious stretch, for both hosts:
# from b29's start (316.765) to b53's end (512.330), and on b51 (527.145 to 533.955), neither host winks while the
# other speaks. Tavi idles through every Merc line in it (b29 to b49, b53, and b51), Merc through o13a, o13b, o13c,
# o13d and o14 (and o10, o11, as before); the one-blink rule (step 2b) holds on each, as LEAD-ANSWERS 186.3 reads it.
# The lines 185 named (b30 to b42a, b41) are all inside the span; their turns stay (NO_WINK_TURNS).
NO_WINK_SPAN = (C['b29']['start'], C['b53']['end'])


def span_lines(who):
    """(LEAD-ANSWERS 187, item 1) every line `who` speaks inside NO_WINK_SPAN."""
    return tuple(sorted(k for k, c in C.items() if c['type'] == 'line' and c['who'] == who
                        and c['start'] >= NO_WINK_SPAN[0] - 1e-9 and c['end'] <= NO_WINK_SPAN[1] + 1e-9))


NO_WINK = {
    'm-orange': span_lines('blue') + ('b51',),
    'm-blue': ('o10', 'o11') + span_lines('orange'),
} if FINAL else {}
NO_WINK_TURNS = [(cue('b30'), TURN, TOWARD), (cue('b30', 'start', LISTEN_CAP), TURN, GUIDE_T), (cue('b31'), TURN, TOWARD),
                 (cue('b32'), TURN, TOWARD)] if FINAL else []


def looks():
    """Tavi's six looks to the care card (10d; LEAD-ANSWERS 56, 92): on each ring's fill, the board's
    times, each keyed to its word of b31 by tools/board-clock.py. The final passes turn her head with
    them (CARD_T_FINAL)."""
    card = CARD_T_FINAL if FINAL else CARD_T
    out = []
    for t in (320.93, 323.61, 327.77, 331.01, 332.86, 336.57):
        t = board(t)
        out += [(t, LOOK_TURN, card), (round(t + LOOK_TURN + LOOK_HOLD, 3), LOOK_TURN, GUIDE_T)]
    return out


PASSES = [
    # S1: on screen from frame 0, right of the column at 300. Merc, turned to Tavi from frame 0 (Lesson
    # 6's last frame), listens to o1, turns to the column and talks b1 to b4, breathes in and sings the
    # tune, listens to o1a and o2 turned to her; Tavi turns to Merc (0.15 to 0.55) and talks o1, o1a and
    # o2 turned to him, and is turned to the column through `predict` and the tune; both idle through
    # `predict` and `hook`, and slide right in the hook, Tavi turned her way from o2's end.
    dict(id='m01-blue', who='blue', span=(0.0, M01_END), size=300, quiet=QUIET, base=L6_LAST,
         turns=[(cue('o1', 'end'), TURN, COLUMN_M),
                (cue('o1a'), TURN, TOWARD), (cue('o1a', 'end'), SUNG_BREATH, COLUMN_M),
                (cue('o2'), TURN, TOWARD)]),
    dict(id='m01-orange', who='orange', span=(0.0, M01_END), size=300, quiet=QUIET, base=TOP_BEAD_T if FINAL else COLUMN_T,
         turns=[(board(0.15), round(board(0.55) - board(0.15), 3), MERC_T),
                (cue('b2', 'end'), 0.3, COLUMN_T), (cue('predict', 'end'), 0.3, MERC_T),
                (cue('o1a', 'end'), SUNG_BREATH, COLUMN_T), (cue('twinkle-col', 'end'), 0.3, MERC_T),
                (cue('o2', 'end'), 0.3, EXIT_T)]),
    # Merc from his leap in from the left edge (in the title) to past the end: rides his four sirens,
    # idles through every pause and both sounds with no singer, hops twice right before b53, without
    # the hop's floor stop marks (the `stops` light at 0).
    dict(id='m-blue', who='blue', span=(LEAP_AT, round(END + 0.1, 3)), size=300,
         fixed=[('celebrate', LEAP_AT, LEAP_HOLD), ('hop', HOP1, HOP_GAP), ('hop', HOP2, HOP_LEN)],
         quiet=QUIET, chunked=True, light={'stops': [0, 0, 0]}, watch=('turn',), base=TOWARD, lifted=(LEAP_AT, HOP1, HOP2),
         turns=[(cue('b30', 'end'), TURN, VIEWER), (cue('b31', 'end'), TURN, TOWARD),
                (cue('o13c', 'end'), TURN, GUIDE_M), (cue('model-tavi', 'end'), TURN, VIEWER),
                (cue('b38a'), TURN, GUIDE_M), (cue('turn', 'end'), TURN, TOWARD)]),
    # Tavi from her leap in from the right edge (in the title) to past the end: rides `model-tavi`,
    # looks six times to the care card in b31, idles through every pause, hops left on the end card.
    dict(id='m-orange', who='orange', span=(LEAP_AT, round(END + 0.1, 3)), size=300,
         fixed=[('celebrate', LEAP_AT, LEAP_HOLD), ('celebrate', TAVI_HOP, LEAP_LEN)],
         quiet=QUIET, chunked=True, watch=('turn',), base=TOWARD, no_listen=('b38', 'b38a'), rise=('breathe',), lifted=(LEAP_AT,),
         turns=[(cue('b29', 'start', LISTEN_CAP), TURN, GUIDE_T), *NO_WINK_TURNS, *looks(), (cue('b32', 'end'), TURN, TOWARD),
                (cue('b37', 'end'), SUNG_BREATH, GUIDE_T), (cue('model-merc', 'end'), 0.3, TOWARD),
                (cue('model-tavi', 'end'), TURN, VIEWER), (cue('b38a'), TURN, GUIDE_T),
                (cue('turn', 'end'), TURN, TOWARD)]),
]


def facing(p):
    """Where the pass's host is turned at film time t: the pass's `base`, then each of its `turns`
    (start, length, facing), eased (smoothstep) from the facing before it."""
    turns = sorted(p.get('turns', ()), key=lambda x: x[0])
    for (a, la, _), (b, _, _) in zip(turns, turns[1:]):
        assert a + la <= b + 1e-9, (p['id'], 'turns overlap', a, la, b)

    def at(t):
        cur = p.get('base', TOWARD)
        for a, length, f in turns:
            if t >= a + length:
                cur = f
            elif t > a:
                u = (t - a) / length
                e = u * u * (3 - 2 * u)
                return {k: cur[k] + (f[k] - cur[k]) * e for k in cur}
            else:
                break
        return cur
    return at


def arc_keys(windows, dur):
    """Step keys for the sound arcs: 0 outside every window, its level inside, ARC_FADE linear ramps
    before its start and after its end. Overlapping windows take the larger value."""
    def val(t):
        v = 0.0
        for a, b, lv in windows:
            if t < a - ARC_FADE or t > b + ARC_FADE:
                continue
            w = (t - (a - ARC_FADE)) / ARC_FADE if t < a else ((b + ARC_FADE) - t) / ARC_FADE if t > b else 1.0
            v = max(v, lv * min(1.0, max(0.0, w)))
        return v
    pts = {0.0, dur}
    for a, b, lv in windows:
        for t in (a - ARC_FADE, a, b, b + ARC_FADE):
            if 0.0 <= t <= dur:
                pts.add(round(t, 4))
    keys = [{'t': round(t, 3), 'v': round(val(t), 3)} for t in sorted(pts)]
    out = []
    for i, k in enumerate(keys):
        if 0 < i < len(keys) - 1 and keys[i - 1]['v'] == k['v'] == keys[i + 1]['v']:
            continue
        out.append(k)
    return out


def breath_span(t0, t1, midi):
    """A breath in as a voice entry (the final profile): the mouth's small o from t0 to t1 with no
    sound, a step in and out, at the level a line's breath in has in its talk envelope (BREATH_LEVEL)."""
    return {'t0': round(t0, 4), 't1': round(t1, 4), 'level': BREATH_LEVEL, 'cents': 0, 'steady': 0.95,
            'midi': midi, 'edgeIn': 0, 'edgeOut': 0}


def score(p, t0, t1):
    """The pass's states [(t, state)], voice entries and arcs windows, in shot time."""
    who = p['who']
    other = 'orange' if who == 'blue' else 'blue'
    dur = t1 - t0
    iv, voice, windows = [], [], []   # iv: (start, end, priority, state); the highest priority wins
    heard = []                        # the listening idles: (start, end) while the other host talks
    for cid, c in C.items():
        if c['end'] <= t0 or c['start'] >= t1 or c['end'] <= c['start']:
            continue
        a, b = c['start'] - t0, c['end'] - t0
        if c['type'] == 'line' and c['who'] == who and c['start'] < t0 - 1e-9:
            continue                                         # running when the host comes in: a voice over (b4)
        if c['type'] == 'line' and c['who'] == who and FINAL:
            # the talk cycle's envelope (talk_env), which starts `lead` before the line when the line
            # opens on a breath in; `sing` from 0.05 s before the mouth first moves
            tk = talk_env(cid)
            iv.append((a - tk['lead'] - 0.05, b + 0.12, 2, 'sing'))
            voice.append({'env': f'{TALK_DIR}/{cid}.env.json', 'offset': round(a - tk['lead'], 6), 'gain': 1})
            # the arcs over each phrase, not over the pauses between: the breath in is not a sound
            # (trap 14), and its BREATH_LEVEL would draw them at 3 %
            windows += [(a + pa, a + pb, SPEECH_ARCS_FINAL) for pa, pb in voiced_runs(cid, PAUSE_MIN)]
        elif c['type'] == 'line' and c['who'] == who:
            iv.append((a - 0.05, b + 0.12, 2, 'sing'))
            voice.append({'env': f'assets/voice/{cid}.env.json', 'offset': round(a, 3), 'gain': 0.55})
            windows.append((a, b, SPEECH_ARCS))
        elif c['type'] == 'line' and c['who'] == other:
            if c['start'] < t0 - 1e-9:
                continue                                     # already running when the host comes in
            if cid in p.get('no_listen', ()) or (FINAL and cid in FINAL_NO_LISTEN.get(p['id'], ())) or cid in NO_WINK.get(p['id'], ()):
                # (LEAD-ANSWERS 185, item 1: NO_WINK's lines too)
                # not listened to (11g to 11i: Tavi is turned to the viewer, then the guide, with Merc;
                # in the final passes Merc through o1 and o2, turned to Tavi): `idle`, the eyes held
                # where the pass turns them while the line runs
                heard.append((a, b + 0.12))
            elif cid in LISTEN_END.get(p['id'], {}):
                # the final passes: `listen` only to a set time (Tavi before her first look to the card),
                # then `idle`, the eyes held, to the line's end
                e = LISTEN_END[p['id']][cid] - t0
                assert a + 0.5 < e < b, (p['id'], cid, 'LISTEN_END outside the line')
                iv.append((a, e, 1, 'listen'))
                iv.append((e, b + 0.12, 1, 'idle'))
                heard.append((e, b + 0.12))
            elif b - a <= LISTEN_CAP:
                iv.append((a, b + 0.12, 1, 'listen'))
            else:
                iv.append((a, a + LISTEN_CAP, 1, 'listen'))
                iv.append((a + LISTEN_CAP, b + 0.12, 1, 'idle'))
                heard.append((a + LISTEN_CAP, b + 0.12))
        elif c['type'] == 'sound' and who in SINGER[cid]:
            # a breath in before the host's own sound (STORYBOARD § The hosts' performances; the series'
            # rule from Lesson 6's film, its DECISIONS on Lesson 5's 245): the mouth's small o for
            # SUNG_BREATH before the sound, a step in and out, in `sing` with no arcs. The entry goes
            # before the notes, so the sound wins where they meet
            path = PATHS[cid].get(who)
            ns = NOTES[cid].get(who)
            voice.append(breath_span(a - SUNG_BREATH, a, round(path[0][1]) if path else ns[0]['midi']))
            if path:
                # a siren, ridden: `ride` over the sound, the voice on the siren's own path in RIDE_STEP
                # entries that meet exactly (a step between them; the glide reading eases the pitch)
                length = path[-1][0]
                n = round(length / RIDE_STEP)
                iv.append((a - SUNG_BREATH - 0.05, a, 4, 'sing'))
                iv.append((a, a + length + SING_PAD, 4, 'ride'))
                at = [round(a + length * i / n, 6) for i in range(n + 1)]
                for i in range(n):
                    e = {'t0': at[i], 't1': at[i + 1], 'level': 0.8, 'cents': 0, 'steady': 0.92,
                         'midi': round(path_at(path, (at[i] + at[i + 1]) / 2 - a), 4)}
                    if i > 0:
                        e['edgeIn'] = 0
                    if i < n - 1:
                        e['edgeOut'] = 0
                    voice.append(e)
                # the rings while the sound lasts; they fade in from its first frame, not in the breath
                windows.append((a + ARC_FADE, a + length, 1.0))
            else:
                iv.append((a + ns[0]['off'] - SUNG_BREATH - 0.05, a + ns[-1]['off'] + ns[-1]['len'] + SING_PAD, 4, 'sing'))
                for i, n in enumerate(ns):
                    last = i == len(ns) - 1
                    # a sung note ends 0.04 s before the next when the next follows at once
                    joined = not last and ns[i + 1]['off'] - (n['off'] + n['len']) < 0.04 - 1e-9
                    voice.append({'t0': round(a + n['off'], 4), 't1': round(a + n['off'] + n['len'] - (0.04 if joined else 0), 4),
                                  'level': 0.8, 'cents': n['cents'], 'steady': 0.92, 'midi': n['midi']})
                ra = rb = None
                for n in ns:                                     # full arcs over each run of notes
                    if rb is not None and n['off'] > rb + 1e-6:
                        windows.append((a + ra, a + rb, 1.0))
                        ra = None
                    ra = n['off'] + (ARC_FADE if ra is None and rb is None else 0) if ra is None else ra   # not in the breath
                    rb = n['off'] + n['len']
                windows.append((a + ra, a + rb, 1.0))
        elif c['type'] == 'sound':
            # the other host sings, or nobody does (`climb`, `band-notes`): a sound is not talk, so no
            # `listen`, but an idle beside it keeps its eyes on the singer and the drawing (the glance
            # away is cancelled, as while a line runs)
            heard.append((a, b))
    for cid in p.get('watch', ()):
        # eyes on the drawing: an idle's glance away that would start before the window ends is
        # cancelled, as in a listening idle
        heard.append((C[cid]['start'] - t0, C[cid]['end'] - t0))
    for cid in p.get('quiet', ()):
        iv.append((C[cid]['start'] - t0, C[cid]['end'] - t0, 6, 'idle'))
        # a pause that starts as a line ends (`break`, `card`): the talker's arcs are out by the
        # pause's first frame, their fade ending on the line's last ARC_FADE instead of after it
        qa = C[cid]['start'] - t0
        windows = [(a, qa - ARC_FADE if a < qa < b + ARC_FADE else b, lv) for a, b, lv in windows]
        # and a pause that ends as a line starts (`breathe`, `break`): the talker's arcs fade in from
        # the pause's last frame, not before it
        qb = C[cid]['end'] - t0
        windows = [(qb + ARC_FADE if a - ARC_FADE < qb <= a + 1e-9 else a, b, lv) for a, b, lv in windows]
    for cid, by in SINGER.items():
        # a breath before a sung sound, either host's (LEAD-ANSWERS 116): a talker's arcs are out by its
        # first frame, their fade ending on the line's last ARC_FADE, as at a pause (the sound's own
        # arcs fade in from its first frame, after the breath)
        if not by:
            continue
        qa = C[cid]['start'] - SUNG_BREATH - t0
        windows = [(a, qa - ARC_FADE if a < qa < b + ARC_FADE else b, lv) for a, b, lv in windows]
        assert all(b >= a for a, b, lv in windows), (p['id'], cid, 'a window cut to nothing')
    for cid in p.get('rise', ()):
        # the in-breath of `breathe` (11h): a fresh `idle` RISE_PRE before the pause and through it, so
        # the idle's own breath (2 % of the body's height either way, 2.8 s) is at its lowest as the
        # pause starts and rising all through it. The host must be idle by itself there
        ra, rb = C[cid]['start'] - RISE_PRE, C[cid]['end']
        for k2, c2 in C.items():
            mine = (c2['type'] == 'line' and c2['who'] == who) or (c2['type'] == 'sound' and who in SINGER[k2])
            assert not (mine and c2['start'] - 0.4 < rb and c2['end'] + 0.2 > ra), (p['id'], cid, 'the rise meets', k2)
        iv.append((ra - t0, rb - t0, 6.5, 'idle#rise'))
    for k, (st, at, length) in enumerate(p.get('fixed', ())):
        a = 0.0 if at - t0 < 0.02 else at - t0               # an entrance on the first frame starts it
        iv.append((a, a + length, 7, f'{st}#{k}'))           # numbered: two hops in a row stay two states
    # sweep the intervals' edges: one state between each pair of edges
    edges = sorted({0.0, dur, *(round(min(dur, max(0.0, x)), 4) for a, b, _, _ in iv for x in (a, b))})
    runs = []
    for lo, hi in zip(edges, edges[1:]):
        mid = (lo + hi) / 2
        best = (0, 'idle')
        for a, b, pr, st in iv:
            if a <= mid < b and pr > best[0]:
                best = (pr, st)
        if runs and runs[-1][1] == best[1]:
            runs[-1][2] = hi
        else:
            runs.append([lo, best[1], hi])
    fixed = lambda r: r[1].split('#')[0] in FIXED
    out = []
    for i, r in enumerate(runs):
        short = (r[2] - r[0]) < GAP and 0 < i < len(runs) - 1 and r[1] in ('idle', 'listen')
        if short and out and not fixed(out[-1]):
            out[-1][2] = r[2]
            continue
        if short and not fixed(runs[i + 1]):
            runs[i + 1][0] = r[0]
            continue
        if out and out[-1][1] == r[1] and not fixed(r):
            out[-1][2] = r[2]
            continue
        if out and r[1] == 'idle' and out[-1][1].startswith('idle#'):
            out[-1][2] = r[2]                                # the breath cued for a pause runs on: no cue after it
            continue
        out.append(r)
    if FINAL:
        # the runs as they are ([start, state, end], shot time): main() plans the blinks and the cuts
        # on them, and writes the states and the listening idles from what it planned
        return [[r[0], r[1].split('#')[0], r[2]] for r in out], voice, windows, heard
    states = [(round(r[0], 3), r[1].split('#')[0]) for r in out]
    # the idle runs in which the host listens: each with the end of the line it hears
    listening = []
    for r in out:
        if r[1].split('#')[0] != 'idle':
            continue
        ends = [e for a, e in heard if a < r[2] and e > r[0]]
        if ends:
            listening.append((r[0], r[2], max(ends)))
    return states, voice, windows, listening


# `idle`'s glances (sim-choreo.ts, idle): from its state's start, tau % 8 in (2.2, 3.1) looks away
# (lookX -0.7, lookY 0.1) and in (5.0, 5.9) toward the side it faces (0.6, 0.25). The eye springs
# (sim-springs.ts: lookX and lookY, 3.2 Hz, damping 0.8, rest 0) are linear and stepped at STEP, and
# the eyes are drawn at spring + bias (sim.ts, pose), so adding minus the springs' response to the
# away pulse to the bias cancels it to within a step at the window's edges.
LOOK_F, LOOK_Z = 3.2, 0.8
AWAY = (2.2, 3.1, -0.7, 0.1)


def glance_bias(listening, dur, fps, face):
    """The pose bias keys: where the host is turned (`face`, a function of shot time: facing()) and,
    on every frame a listening idle's away glance moves the eyes, minus the springs' response to it,
    which holds the eyes on the speaker. A key on every frame the bias changes, and on the frames
    either side."""
    n = int(dur / STEP) + 2
    tx = [0.0] * n
    ty = [0.0] * n
    for s0, e, heard_end in listening:
        k = 0
        while s0 + 8 * k + AWAY[0] < heard_end:            # a glance that starts while the line runs
            j0, j1 = round(s0 / STEP), min(round(e / STEP), n)
            for j in range(j0, j1):
                tau = (j - j0) * STEP - 8 * k
                if AWAY[0] < tau < AWAY[1]:
                    tx[j] += AWAY[2]
                    ty[j] += AWAY[3]
            k += 1
    w = 2 * math.pi * LOOK_F
    gx = [0.0] * (n + 1)
    gy = [0.0] * (n + 1)
    x = vx = y = vy = 0.0
    for j in range(n):                                       # g[j]: the springs after j steps
        gx[j], gy[j] = x, y
        vx += (w * w * (tx[j] - x) - 2 * LOOK_Z * w * vx) * STEP
        x += vx * STEP
        vy += (w * w * (ty[j] - y) - 2 * LOOK_Z * w * vy) * STEP
        y += vy * STEP
    N = round(dur * fps)
    vals = []
    for i in range(N + 1):
        g = min(n, round(i / fps / STEP))
        f = face(i / fps)
        vals.append((round(f['yaw'], 5), round(f['lookX'] - gx[g], 5), round(f['lookY'] - gy[g], 5)))
    want = {0}
    for i in range(1, N + 1):
        if vals[i] != vals[i - 1]:
            want |= {i - 1, i, min(N, i + 1)}
    return [{'t': round(i / fps, 6), 'yaw': vals[i][0], 'lookX': vals[i][1], 'lookY': vals[i][2]} for i in sorted(want)]


# ---------------------------------------------------------------- the final passes (--final)

_out = next((a[6:] for a in sys.argv[1:] if a.startswith('--out=')), os.path.join('merc', 'shots'))
OUT_DIR = _out if os.path.isabs(_out) else os.path.join(ROOT, _out)        # the shot files
# the talk cycle's envelopes sit beside the shots; the shots name them from the project's root
TALK_DIR = os.path.relpath(os.path.join(os.path.dirname(OUT_DIR), 'talk'), ROOT).replace(os.sep, '/')
REPORT = os.path.join(os.path.dirname(OUT_DIR), 'final-report.md')
BLIP = {'len': 0.05, 'level': 0.12, 'apart': 0.1}   # a click in a take's pause, not a syllable (voiced_runs)
LISTEN_MOVE = 0.5       # `listen` leans in over 0.5 s and shuts one eye at 0.25 s (sim-choreo.ts)
GLANCE_MOVE = 0.35      # the eye springs (3.2 Hz, damping 0.8) settle in about this long
_ENV, _TALK = {}, {}


def envelope(cid):
    if cid not in _ENV:
        e = json.load(open(os.path.join(ROOT, 'assets', 'voice', cid + '.env.json')))
        _ENV[cid] = (e['rate'], e['level'])
    return _ENV[cid]


def voiced_runs(cid, join=0.0):
    """A line's voiced stretches, [start, end) in seconds from its start: its envelope above VOICED,
    stretches less than `join` apart taken as one. A click is left out: a stretch shorter than
    BLIP['len'] and quieter than BLIP['level'] that stands BLIP['apart'] or more from the stretches
    either side (a breath or a lip noise in a pause; a word's own tail or onset stays)."""
    rate, lv = envelope(cid)
    raw, i, n = [], 0, len(lv)
    while i < n:
        if lv[i] > VOICED:
            j = i
            while j < n and lv[j] > VOICED:
                j += 1
            raw.append((i / rate, j / rate, max(lv[i:j])))
            i = j
        else:
            i += 1
    runs = []
    for k, (a, b, peak) in enumerate(raw):
        before = a - raw[k - 1][1] if k else 1e9
        after = raw[k + 1][0] - b if k + 1 < len(raw) else 1e9
        if b - a < BLIP['len'] - 1e-9 and peak < BLIP['level'] and before >= BLIP['apart'] - 1e-9 and after >= BLIP['apart'] - 1e-9:
            continue
        if runs and a - runs[-1][1] < join - 1e-9:
            runs[-1][1] = b
        else:
            runs.append([a, b])
    return runs


def find_pauses():
    """Every stretch of PAUSE_MIN or more in which nobody talks or sings and no sound plays:
    [(start, end, who talked before or None, the cue before, who talks after or None, the cue after)]."""
    act = []
    for cid, c in C.items():
        if c['type'] == 'line':
            act += [(c['start'] + a, c['start'] + b, c['who'], cid) for a, b in voiced_runs(cid, PAUSE_MIN)]
        elif c['type'] in ('sound', 'sting') and c['end'] > c['start']:
            act.append((c['start'], c['end'], None, cid))
    act.sort()
    out, last = [], None
    for a in act:
        if last is not None and a[0] - last[1] >= PAUSE_MIN - 1e-9:
            out.append((round(last[1], 4), round(a[0], 4), last[2], last[3], a[2], a[3]))
        if last is None or a[1] > last[1]:
            last = a
    return out


PAUSES = find_pauses() if FINAL else []


def talk_env(cid):
    """A line's loudness for the final passes (TALK, BREATH_IN): {rate, level, lead}. `level` starts
    `lead` s before the line (BREATH_IN when the line opens on a breath in, else 0). Each word (voiced
    stretches less than TALK['gap'] apart) opens the mouth at gain * loudness ** power for the first
    `open` of every 1 / hz s from its start and shuts it (level 0: not voiced) for the rest; the
    BREATH_IN before the first word after a pause holds BREATH_LEVEL (the mouth's small o)."""
    if cid in _TALK:
        return _TALK[cid]
    rate, lv = envelope(cid)
    start = C[cid]['start']
    R = TALK['rate']
    runs = voiced_runs(cid)
    after_pause = {round(p[1], 4) for p in PAUSES}
    breaths = [a for a, b in voiced_runs(cid, PAUSE_MIN) if round(start + a, 4) in after_pause]
    lead = BREATH_IN if runs and breaths and abs(breaths[0] - runs[0][0]) < 1e-9 else 0.0
    n = math.ceil((lead + len(lv) / rate) * R)
    out = [0.0] * n
    at = lambda t: max(0, min(n, round((t + lead) * R)))            # the sample that starts at line time t
    word = None
    for a, b in runs:
        if word is None or a - word[1] >= TALK['gap'] - 1e-9:
            word = [a, b]
        word[1] = b
        for j in range(at(a), at(b)):
            t = (j + 0.5) / R - lead
            if ((t - word[0]) * TALK['hz']) % 1.0 < TALK['open']:
                src = lv[min(len(lv) - 1, int(t * rate))]
                out[j] = round(max(BREATH_LEVEL, min(1.0, TALK['gain'] * max(src, 0.0) ** TALK['power'])), 3)
    for a in breaths:
        for j in range(at(a - BREATH_IN), at(a)):
            out[j] = max(out[j], BREATH_LEVEL)
    _TALK[cid] = {'rate': R, 'lead': lead, 'level': out, 'breaths': len(breaths),
                  'from': f'assets/voice/{cid}.env.json', 'talk': TALK, 'breathIn': BREATH_IN}
    return _TALK[cid]


class Track:
    """One host's states in film time, with the eye events the renderer gives them. A state's blinks
    (BLINK_AT) and idle's glances (GLANCE_AT) run from the state's start, so a cue of the state the host
    is already in restarts them: that is how a blink is put where it is wanted, and how one is taken
    off a cut. Such a cue changes nothing else but the breath's phase (under 2 % of the squash)."""

    def __init__(self, runs, t0, heard, talk=(), frozen=()):
        self.cues = [[t0 + a, st] for a, st, b in runs]
        self.frozen = list(frozen)  # film-time windows no added cue may fall in (the rise of `breathe`)
        self.end = t0 + runs[-1][2]
        self.heard = [(t0 + a, t0 + b) for a, b in heard]     # the listening idles' lines (DECISIONS 161)
        self.talk = list(talk)                                # when the host's own voice sounds, film time
        self.cuts = []                                        # the scene boundaries (plan_final)
        self.kept = []          # the blinks planned, {t, how, own, lo, hi}: no later cue may cut or cancel one
        self.added = []         # the cues added, with why

    def at(self, t):
        i = max(k for k, c in enumerate(self.cues) if c[0] <= t + 1e-9) if self.cues[0][0] <= t + 1e-9 else 0
        return i, self.cues[i][0], self.cues[i][1], (self.cues[i + 1][0] if i + 1 < len(self.cues) else self.end)

    def blinks(self, i):
        """Cue i's blinks, [(start, end)], an end past the cue's own end cut to it."""
        s0, st = self.cues[i]
        s1 = self.cues[i + 1][0] if i + 1 < len(self.cues) else self.end
        out = []
        times, period = BLINK_AT.get(st, ((), 1.0))
        k = 0
        while times and s0 + k * period + times[0] < s1:
            out += [(s0 + k * period + b, min(s1, s0 + k * period + b + BLINK_LEN)) for b in times if s0 + k * period + b < s1]
            k += 1
        return out

    def glances(self, i):
        """Cue i's eye moves by idle's glances, [(start, end)]: each glance's start and end, with the
        springs' settle. An away glance in a listening idle is cancelled in the bias (glance_bias)."""
        s0, st = self.cues[i]
        s1 = self.cues[i + 1][0] if i + 1 < len(self.cues) else self.end
        if st != 'idle':
            return []
        ends = [e for a, e in self.heard if a < s1 and e > s0]
        out, k = [], 0
        while s0 + 8 * k + GLANCE_AT[0] < s1:
            for j, g in enumerate(GLANCE_AT):
                if j < 2 and ends and s0 + 8 * k + AWAY[0] < max(ends):
                    continue
                if s0 + 8 * k + g < s1:
                    out.append((s0 + 8 * k + g, min(s1, s0 + 8 * k + g + GLANCE_MOVE)))
            k += 1
        return out

    def jolt(self, i, r):
        """How far a cue at r, inside cue i, steps the breath past what its state allows (BREATH_STEP),
        as a share of the body's height: 0 when it is allowed. Nothing while the host talks there."""
        s0, st = self.cues[i]
        if st == 'sing' and any(a - 0.02 <= r <= b + 0.02 for a, b in self.talk):
            return 0.0
        step = BREATH.get(st, 0.0) * abs(math.sin(2 * math.pi * (r - s0) / BREATH_PERIOD))
        # (the bounce rings for about half a second: none of any size from BOUNCE before a cut to CUT_CLEAR after)
        limit = BREATH_STEP['idle'] if any(c - BOUNCE < r < c + CUT_CLEAR for c in self.cuts) else BREATH_STEP.get(st, 0.0)
        return step if step > limit + 1e-9 else 0.0

    def glancing(self, i, r):
        """Is cue i in a glance at r (the eyes away from rest, or on their way back)?"""
        s0 = self.cues[i][0]
        if self.cues[i][1] != 'idle':
            return False
        tau = (r - s0) % 8.0
        ends = [e for a, e in self.heard if a < r and e > s0]
        for a, b in ((GLANCE_AT[0], GLANCE_AT[1]), (GLANCE_AT[2], GLANCE_AT[3])):
            if a - 0.02 < tau < b + GLANCE_MOVE and not (a == GLANCE_AT[0] and ends and r - tau + AWAY[0] < max(ends)):
                return True
        return False

    def busy(self, i, r, glance_ok=False, moved=None):
        """Would a cue at r, inside cue i, cut a blink short, cancel a planned blink, or (unless
        `glance_ok`) send the eyes back from a glance early? With `moved` (a list), a planned blink that
        was the state's own may move to the new cue's first blink if that is in the same pause; the
        list gets those."""
        if any(a - 1e-6 <= r <= b + 1e-6 for a, b in self.frozen):
            return True
        if any(bs - 1e-6 < r < be + 0.02 for bs, be in self.blinks(i)):
            return True
        if not glance_ok and self.glancing(i, r):
            return True
        s0, st = self.cues[i]
        s1 = self.cues[i + 1][0] if i + 1 < len(self.cues) else self.end
        for k in self.kept:
            if s0 - 1e-6 <= k['t'] < s1 and k['t'] + BLINK_LEN > r - 0.02:
                if moved is not None and k['own'] and k['t'] > r and k['lo'] - 0.03 <= r + BLINK_AT[st][0][0] <= k['hi'] + 1e-6:
                    moved.append(k)
                    continue
                return True
        return False

    def add(self, i, r, why):
        self.cues.insert(i + 1, [r, self.cues[i][1]])
        self.added.append((r, self.cues[i][1], why))

    def blink_in(self, lo, hi, cuts, own=None, cue=True):
        """A blink that starts in [lo, hi]: one the state has there already (within `own` of lo), or
        (with `cue`) one from a cue of the same state BLINK_AT[state][0] earlier. Returns (the blink's
        record, None) or (None, why not)."""
        own = OWN_BLINK if own is None else own
        i, s0, st, s1 = self.at(lo)
        clear = lambda t: all(t + BLINK_LEN < c - CUT_CLEAR or t > c + CUT_CLEAR for c in cuts)
        for k in range(i, len(self.cues)):
            if self.cues[k][0] > hi:
                break
            mine = self.blinks(k)
            for bs, be in mine:
                # (idle blinks twice, 0.28 s apart, at 3.9 s: the second must be clear of a cut too)
                if lo - 0.03 <= bs <= min(hi, lo + own) + 1e-6 and be - bs > BLINK_LEN - 1e-6 \
                        and all(clear(x) for x, _ in mine if bs <= x < bs + 0.5):
                    self.kept.append({'t': bs, 'how': 'its own', 'own': True, 'lo': lo, 'hi': min(hi, lo + own)})
                    return self.kept[-1], None
        if not cue:
            return None, 'it has none there'
        if st == 'listen':
            return None, 'in `listen` (one eye shut; its blink is at 3.3 s, after the 3 s cap)'
        if st not in BLINK_AT:
            return None, f'in `{st}`'
        first = BLINK_AT[st][0][0]
        tb = lo
        while tb <= hi + 1e-6:
            r = tb - first
            if r < s0 + 0.02:
                return None, f'`{st}` starts {tb - s0:.2f} s before it, its first blink is at {first}'
            if not clear(tb):
                tb = next(c for c in cuts if not (tb + BLINK_LEN < c - CUT_CLEAR or tb > c + CUT_CLEAR)) + CUT_CLEAR + 0.01
                continue
            if self.busy(i, r) or self.jolt(i, r) > 0:
                tb += 0.02
                continue
            if tb + BLINK_LEN > s1 - 1e-6:
                # the state would end inside the blink: an `idle` or a `listen` after it starts when the blink ends
                nxt = self.cues[i + 1] if i + 1 < len(self.cues) else None
                after = self.cues[i + 2][0] if i + 2 < len(self.cues) else self.end
                room = nxt and nxt[1] != st and nxt[1] in ('idle', 'listen') and after - (tb + BLINK_LEN + 0.02) >= 0.3
                if not room or tb + BLINK_LEN + 0.02 - nxt[0] > 0.3:
                    return None, f'`{st}` ends {s1 - tb:.2f} s after it starts'
                nxt[0] = tb + BLINK_LEN + 0.02
            self.add(i, r, f'blink at {tb:.2f}')
            self.kept.append({'t': tb, 'how': 'cued', 'own': False, 'lo': lo, 'hi': hi})
            return self.kept[-1], None
        return None, 'no cue fits: the blink before it is too close, or the breath would jolt'

    def moves(self, lo, hi):
        """Every eye move that touches [lo, hi]: (start, end, what, the cue's index)."""
        out = []
        for i, (t, st) in enumerate(self.cues):
            s1 = self.cues[i + 1][0] if i + 1 < len(self.cues) else self.end
            if s1 < lo - 10 or t > hi + 1:
                continue
            prev = self.cues[i - 1][1] if i else None
            if prev is not None and prev != st and 'listen' in (prev, st) and not ({prev, st} & FIXED):
                out.append((t, t + LISTEN_MOVE, f'`{prev}` to `{st}`', i))
            out += [(a, b, 'blink', i) for a, b in self.blinks(i)]
            out += [(a, b, 'glance', i) for a, b in self.glances(i)]
        return [m for m in out if m[0] < hi and m[1] > lo]

    def shift_entry(self, i, cuts, why):
        """The final run's addition (the brief's item 4: no blink or glance crosses a cut): when cue i is the
        `listen` to `idle` change and no cue of `idle`'s own can take its blink or glance off a cut, move the
        change itself, so that `listen` runs SHIFT_LISTEN[0] to SHIFT_LISTEN[1] s (DECISIONS 161's 3 s, a
        little either way; never into `listen`'s own blink at 3.3 s): the nearest time at which neither state
        moves an eye within CUT_CLEAR of a cut, nor the change itself. The idle's own planned blink moves with
        it. True if moved."""
        if i < 1 or self.cues[i][1] != 'idle' or self.cues[i - 1][1] != 'listen':
            return False
        l0, orig = self.cues[i - 1][0], self.cues[i][0]
        s1 = self.cues[i + 1][0] if i + 1 < len(self.cues) else self.end
        near = [c for c in cuts if l0 - 1 < c < s1 + 10]

        def clear_at(x):
            self.cues[i][0] = x
            bad = any(k in (i - 1, i) for c in near for a, b, what, k in self.moves(c - CUT_CLEAR, c + CUT_CLEAR))
            short = any(k == i - 1 for bs, t, k in self.cut_blinks())
            return not bad and not short
        best = None
        for j in range(1, 200):
            for x in (orig - j * 0.01, orig + j * 0.01):
                if l0 + SHIFT_LISTEN[0] - 1e-9 <= x <= min(l0 + SHIFT_LISTEN[1], s1 - 0.3) + 1e-9 and clear_at(x):
                    best = x
                    break
            if best is not None:
                break
        self.cues[i][0] = orig
        if best is None:
            return False
        for k in self.kept:
            if orig - 1e-6 <= k['t'] < s1:
                k['t'] += best - orig
                k['how'] += ', moved with its `idle`'
        self.cues[i][0] = best
        self.added.append((best, 'idle', why + f' (`listen` to `idle` moved from {orig:.3f})'))
        return True

    def one_blink(self, lo, hi, why, others=()):
        """(LEAD-ANSWERS 185, item 1) At most one blink starting in [lo, hi): where the state has more
        (idle's double blink at 3.9 and 4.18 s, or two of its blinks), a cue of the state's own, the
        latest that works, restarts its blinks so that one or none is left there. A cue works when it
        cuts no blink short, keeps every planned blink, ends no glance early, and puts no eye move within
        CUT_CLEAR of a cut. Returns (True when the window ends with one blink or none, what the cue cost).
        (LEAD-ANSWERS 187, item 1) Across the whole span a cue of the state's own restarts blinks that
        were planned long after it (a listening idle runs for many lines), so, as `recue` does: a planned
        blink of the state's own after the cue moves to the cue's first blink if that is in the same
        pause; any other is planned again in its pause (`blink_in`); no window in `others` (the host's
        other NO_WINK lines) is left with more than one blink, or more than it had; and where no such cue
        leaves the breath where it is, the one that steps it least, up to BREATH_STEP_CUT, and BOUNCE or
        more before a cut."""
        def count(a, b):
            return sum(1 for k in range(len(self.cues)) for bs, be in self.blinks(k) if a - 1e-6 <= bs < b)

        def at_cuts():
            return {(round(a, 3), what) for c in self.cuts for a, b, what, k in self.moves(c - CUT_CLEAR, c + CUT_CLEAR)}

        def save():
            return [c[:] for c in self.cues], list(self.kept), [(k, dict(k)) for k in self.kept], list(self.added)

        def load(s):
            self.cues[:] = [c[:] for c in s[0]]
            self.kept[:] = s[1]
            for k, d in s[2]:
                k.clear()
                k.update(d)
            self.added[:] = s[3]
        if count(lo, hi) <= 1:
            return True, ''
        cuts0, short0 = at_cuts(), {round(bs, 3) for bs, t, k in self.cut_blinks()}
        cap = {w: max(1, count(*w)) for w in others}
        best = None
        r = hi
        while r > lo - RECUE_BACK:
            r -= 0.02
            i, s0, st, s1 = self.at(r)
            if st not in BLINK_AT or st == 'listen' or r < s0 + 0.05:
                continue
            if any(a - 1e-6 <= r <= b + 1e-6 for a, b in self.frozen) or self.glancing(i, r) \
                    or any(bs - 1e-6 < r < be + 0.02 for bs, be in self.blinks(i)):
                continue
            raw = BREATH.get(st, 0.0) * abs(math.sin(2 * math.pi * (r - s0) / BREATH_PERIOD))
            step = raw if self.jolt(i, r) > 0 else 0.0
            if step and (raw > BREATH_STEP_CUT + 1e-9 or any(c - BOUNCE < r < c + CUT_CLEAR for c in self.cuts)
                         or (best is not None and step >= best[0] - 1e-9)):
                continue
            before = save()
            mine = sorted((k for k in self.kept if s0 - 1e-6 <= k['t'] < s1 and k['t'] + BLINK_LEN > r - 0.02), key=lambda k: k['t'])
            self.add(i, r, why + (f' (the breath steps {step * 100:.1f} %)' if step else ''))
            first = BLINK_AT[st][0][0]
            ok = True
            for k in mine:
                if k['t'] < r:
                    ok = False      # the cue would cut it short
                    break
                if k['own'] and k['lo'] - 0.03 <= r + first <= k['hi'] + 1e-6:
                    k['t'], k['how'] = r + first, 'its own, after a cue that leaves one blink in a line'
                    continue
                self.kept.remove(k)
                again, _ = self.blink_in(k['lo'], k['hi'], self.cuts)
                if again is None:
                    ok = False
                    break
                self.kept.remove(again)
                k.update(t=again['t'], how=again['how'] + ', planned again after a cue that leaves one blink in a line')
                self.kept.append(k)
            ok = ok and count(lo, hi) <= 1 and all(count(*w) <= n for w, n in cap.items()) and at_cuts() <= cuts0 \
                and {round(bs, 3) for bs, t, k in self.cut_blinks()} <= short0
            if ok:
                best = (step, r, save())
            load(before)
            if ok and not step:
                break
        if best is None:
            return False, ''
        load(best[2])
        return True, (f', the breath stepping {best[0] * 100:.1f} %' if best[0] else '')

    def cut_blinks(self):
        """The blinks a later cue cuts short: (the blink's start, the cue's time, the cue's index)."""
        out = []
        for i in range(len(self.cues) - 1):
            t = self.cues[i + 1][0]
            out += [(bs, t, i) for bs, be in self.blinks(i) if bs < t - 1e-6 and be >= t - 1e-6 and t - bs < BLINK_LEN - 1e-6]
        return out

    def recue(self, i, before, why, half=CUT_CLEAR):
        """A cue of cue i's own state before `before`, so that none of its blinks or glances is under
        way from `before` - half to `before` + half: what the state did before the cue is over before
        that window, and what it does after the cue (its blinks, idle's glances) misses it. A cue inside
        a glance sends the eyes back at once, so it must leave them GLANCE_MOVE to settle. Of the places
        that do, the nearest that leaves the breath where it is (`jolt`); none within RECUE_BACK means
        the cue is not made. True if one was made."""
        s0, st = self.cues[i]
        if st not in BLINK_AT or st == 'listen':
            return False
        times, period = BLINK_AT[st]
        lo, hi = before - half, before + half
        d = half + 0.05
        best = None
        while d < RECUE_BACK and before - d > s0 + 0.05:
            r = before - d
            moved = []
            ok = not self.busy(i, r, glance_ok=True, moved=moved)
            ok = ok and not (self.glancing(i, r) and r + GLANCE_MOVE > lo)
            ok = ok and not any(a < hi and b > lo for a, b in self.blinks(i) if a < r)
            ok = ok and not any(a < hi and min(b, r + GLANCE_MOVE) > lo for a, b in self.glances(i) if a < r)
            ok = ok and not any(r + k * period + b0 < hi and r + k * period + b0 + BLINK_LEN > lo for k in (0, 1) for b0 in times)
            ok = ok and not (st == 'idle' and any(r + g < hi and r + g + GLANCE_MOVE > lo for g in GLANCE_AT))
            if ok:
                # a place that leaves the breath where it is; failing that, one BOUNCE or more before
                # the window (the bounce is over by then) that steps it least, up to BREATH_STEP_CUT
                j = self.jolt(i, r)
                raw = BREATH.get(st, 0.0) * abs(math.sin(2 * math.pi * (r - s0) / BREATH_PERIOD))
                if j == 0:
                    best = (0.0, r, moved)
                    break
                if d >= BOUNCE and raw <= BREATH_STEP_CUT and (best is None or raw < best[0] - 1e-9):
                    best = (raw, r, moved)
            d += 0.02
        if best is None:
            return False
        step, r, moved = best
        self.add(i, r, why + (f' (the breath steps {step * 100:.1f} %, {before - r:.2f} s before it)' if step > 0 else ''))
        for k in moved:
            k['t'], k['how'] = r + times[0], 'its own, after a cue that keeps a cut clear'
        return True


def plan_final(tracks, who_of, span_of):
    """The blinks in the pauses and the eyes at the cuts, on every pass's track. Returns the report's
    rows: the pauses with what each host does in them, and what was moved for the cuts."""
    cuts = sorted(v['start'] for v in SC.values() if v['start'] > 0)
    host = lambda who, t: next((pid for pid in tracks if who_of[pid] == who and span_of[pid][0] <= t and t + 1.0 <= span_of[pid][1]), None)
    notes = []
    for tr in tracks.values():
        tr.cuts = cuts

    def clear_cuts(pid, tr):
        """Nothing moves an eye across a cut, and no cue cuts a blink short."""
        # a `listen` never starts or ends on a cut (DECISIONS 203): it starts CUT_CLEAR after it
        for c in cuts:
            i = 0
            while i + 1 < len(tr.cues):
                i += 1
                t, st = tr.cues[i]
                prev = tr.cues[i - 1][1]
                if prev in FIXED and st == 'listen' and t < c + CUT_CLEAR - 1e-6 and t + LISTEN_MOVE > c - CUT_CLEAR:
                    # (the final run) a `listen` joined to a leap's end by the short-run rule, leaning in and
                    # shutting an eye on a cut (Tavi as S2's leap lands, b5 starting on the cut): `idle` from
                    # the leap's end, `listen` from CUT_CLEAR after the cut
                    nxt = tr.cues[i + 1][0] if i + 1 < len(tr.cues) else tr.end
                    if nxt - (c + CUT_CLEAR) >= 0.3:
                        tr.cues[i][1] = 'idle'
                        tr.cues.insert(i + 1, [c + CUT_CLEAR, 'listen'])
                        tr.added.append((c + CUT_CLEAR, 'listen', f'after the cut at {c:.3f}'))
                        notes.append((c, pid, f'`{prev}` to `listen` at {t:.3f}: `idle` from {t:.3f}, `listen` from {c + CUT_CLEAR:.3f}'))
                    continue
                if prev == st or 'listen' not in (prev, st) or ({prev, st} & FIXED):
                    continue
                if t < c + CUT_CLEAR - 1e-6 and t + LISTEN_MOVE > c - CUT_CLEAR:
                    nxt = tr.cues[i + 1][0] if i + 1 < len(tr.cues) else tr.end
                    if st == 'idle' and (st == 'sing' or nxt - (c + CUT_CLEAR) < 0.3) and tr.shift_entry(i, cuts, f'off the cut at {c:.3f}'):
                        notes.append((c, pid, f'`{prev}` to `{st}` at {t:.3f} moved to {tr.cues[i][0]:.3f}, clear of the cut'))
                        continue
                    if st == 'sing' or nxt - (c + CUT_CLEAR) < 0.3:
                        if (c, pid, i, 'left') not in seen:
                            seen.add((c, pid, i, 'left'))
                            notes.append((c, pid, f'`{prev}` to `{st}` at {t:.3f} is left on the cut: `{st}` cannot wait'))
                        continue
                    notes.append((c, pid, f'`{prev}` to `{st}` moved from {t:.3f} to {c + CUT_CLEAR:.3f} ({t - c:+.3f} s from the cut)'))
                    tr.cues[i][0] = c + CUT_CLEAR
        # a blink or a glance on a cut, or a blink a later cue cuts short: a cue of the state's own,
        # shortly before, restarts its blinks and glances clear of both
        left = set()
        for _ in range(400):
            found = None
            for c in cuts:
                found = next(((c, a, what, i) for a, b, what, i in tr.moves(c - CUT_CLEAR, c + CUT_CLEAR)
                              if what in ('blink', 'glance') and (c, round(a, 3)) not in left), None)
                if found:
                    break
            if found:
                c, a, what, i = found
                if tr.recue(i, c, f'{what} at {a:.2f} off the cut at {c:.3f}'):
                    notes.append((c, pid, f'{what} at {a:.3f} taken off the cut by a cue of its state'))
                elif tr.shift_entry(i, cuts, f'{what} at {a:.2f} off the cut at {c:.3f}'):
                    notes.append((c, pid, f'{what} at {a:.3f} taken off the cut: `listen` to `idle` moved to {tr.cues[i][0]:.3f}'))
                else:
                    left.add((c, round(a, 3)))
                    if (c, pid, round(a, 3)) not in seen:
                        seen.add((c, pid, round(a, 3)))
                        notes.append((c, pid, f'{what} at {a:.3f} IS LEFT ON THE CUT (no cue of its state clears it)'))
                continue
            short = next(((bs, t, i) for bs, t, i in tr.cut_blinks() if (t, round(bs, 3)) not in left), None)
            if not short:
                break
            bs, t, i = short
            nxt, st = tr.cues[i + 1], tr.cues[i][1]
            after = tr.cues[i + 2][0] if i + 2 < len(tr.cues) else tr.end
            if nxt[1] != st and nxt[1] in ('idle', 'listen') and after - (bs + BLINK_LEN + 0.02) >= 0.3 \
                    and all(not (c - CUT_CLEAR - LISTEN_MOVE < bs + BLINK_LEN + 0.02 < c + CUT_CLEAR) for c in cuts):
                # the state after it can wait the rest of the blink (under BLINK_LEN)
                nxt[0] = bs + BLINK_LEN + 0.02
                notes.append((t, pid, f'blink at {bs:.3f} would be cut short by `{nxt[1]}` at {t:.3f}: `{nxt[1]}` waits until {nxt[0]:.3f}'))
            elif st == 'listen' and bs - 0.05 > tr.cues[i][0] + 0.5:
                # a `listen` that runs past its 3 s cap by a short remainder (DECISIONS 161) reaches its
                # blink at 3.3 s and is cut in it: it ends 0.05 s before the blink, in `idle`
                tr.cues.insert(i + 1, [bs - 0.05, 'idle'])
                tr.added.append((bs - 0.05, 'idle', 'listen ends before its blink'))
                notes.append((t, pid, f'`listen` would start its blink at {bs:.3f} and be cut at {t:.3f}: it ends in `idle` at {bs - 0.05:.3f}'))
            elif tr.recue(i, t, f'blink at {bs:.2f} not cut short at {t:.2f}', half=0.03):
                notes.append((t, pid, f'blink at {bs:.3f} would be cut short by the cue at {t:.3f}: restarted clear of it'))
            else:
                left.add((t, round(bs, 3)))
                if (t, pid, round(bs, 3)) not in seen:
                    seen.add((t, pid, round(bs, 3)))
                    notes.append((t, pid, f'blink at {bs:.3f} IS CUT SHORT by the cue at {t:.3f} (no cue of its state moves it)'))

    seen = set()
    # 1. the states as scored: the cuts cleared before any blink is planned, so that a blink is
    #    planned on the blinks and glances the hosts will have
    for pid, tr in tracks.items():
        clear_cuts(pid, tr)
    # 2. the blinks in the pauses: the talker's first, then the listener's.
    #    A state's blinks are at least its first blink's time and a blink apart (`sing`: 2.92 s), so two
    #    pauses closer than that cannot both have the talker's. The pauses up to LONG_PAUSE come first,
    #    the longest first; a longer pause comes after them, and if its blink cannot be cued where it is
    #    wanted, any blink the state has inside it will do (it goes into `idle`, which blinks 1.1 s in)
    rows = [{'p0': p0, 'p1': p1, 'before': cb, 'after': ca, 'talker': wb or wa or 'blue', 'blinks': {}, 'why': {}}
            for p0, p1, wb, cb, wa, ca in PAUSES]
    long_ = lambda r: r['p1'] - r['p0'] > LONG_PAUSE

    def ask(row, pid, lo, hi):
        tb, how = tracks[pid].blink_in(lo, hi, cuts)
        if tb is None and long_(row):
            tb, how2 = tracks[pid].blink_in(lo, hi, cuts, own=hi - lo, cue=False)
        (row['blinks'] if tb is not None else row['why'])[pid] = tb if tb is not None else how

    for row in sorted(rows, key=lambda r: (long_(r), -(r['p1'] - r['p0']) if not long_(r) else r['p0'], r['p0'])):
        pid = host(row['talker'], row['p0'])
        if pid:
            lo = row['p0'] + BLINK_AFTER
            ask(row, pid, lo, max(lo, row['p1'] - BLINK_LEN - 0.02))
    for row in rows:
        p0, p1 = row['p0'], row['p1']
        other = 'orange' if row['talker'] == 'blue' else 'blue'
        pid = host(other, p0)
        if not pid:
            continue
        first = next(iter(row['blinks'].values()), None)
        if p1 - p0 < PAIR_MIN - 1e-9 and first:
            continue
        lo = min(first['t'] + BLINK_LEN + BLINK_PAIR, p0 + BLINK_AFTER + OWN_BLINK) if first else p0 + BLINK_AFTER
        ask(row, pid, lo, max(lo, p1 - 0.05))
        if pid not in row['blinks'] and lo > p0 + BLINK_AFTER + 1e-6:
            # no cue fits after the talker's blink: with it, from the pause's start
            row['why'].pop(pid, None)
            ask(row, pid, p0 + BLINK_AFTER, lo)
    # 2b. (LEAD-ANSWERS 185, item 1) in place of the wink on NO_WINK's lines: both eyes open on the
    #     speaker with at most one blink where `listen` held its shut eye: from the line's start to
    #     LISTEN_CAP after it, or to the line's end (+ 0.12 s, as `listen` ran) if that is sooner. Idle's
    #     double blink there loses its second half to a cue of its own state
    win = lambda cid: (C[cid]['start'], min(C[cid]['start'] + LISTEN_CAP, C[cid]['end'] + 0.12))
    one = lambda pid, tr: [(cid, *win(cid)) for cid in NO_WINK.get(pid, ())
                           if sum(1 for k in range(len(tr.cues)) for bs, be in tr.blinks(k)
                                  if win(cid)[0] - 1e-6 <= bs < win(cid)[1]) > 1]
    # (LEAD-ANSWERS 187, item 1) the lines in time order, each counted when its turn comes: a cue for one
    # line restarts the blinks after it, so a later line's count is the one the cues before it left, and
    # no cue for one line leaves another of the host's NO_WINK lines with a second blink
    for pid, tr in tracks.items():
        wins = sorted((*win(cid), cid) for cid in NO_WINK.get(pid, ()))
        for a, e, cid in wins:
            if sum(1 for k in range(len(tr.cues)) for bs, be in tr.blinks(k) if a - 1e-6 <= bs < e) <= 1:
                continue
            ok, cost = tr.one_blink(a, e, f'one blink in place of the wink on {cid}', [(x, y) for x, y, c in wins if c != cid])
            if ok:
                notes.append((a, pid, f'{cid}: idle\'s second blink from {a:.3f} to {e:.3f} taken off by a cue of its state{cost} (185, item 1)'))
    # 3. the cuts again, for what the planned cues brought (a state's later blinks, a state that waits)
    for pid, tr in tracks.items():
        clear_cuts(pid, tr)
    for pid, tr in tracks.items():
        for cid, a, e in one(pid, tr):
            notes.append((a, pid, f'{cid}: MORE THAN ONE BLINK from {a:.3f} to {e:.3f}, in place of the wink (185, item 1)'))
    return rows, notes, cuts


def floor_off(lifted, a, b):
    """[[i0, i1], ...]: the pass frames from a to b that a 60 fps film frame shows inside the air of one of
    `lifted` ((shot time of the state, state), the jumps the scene lifts), each a run of frames."""
    out = []
    for t, st in lifted:
        crouch, air = JUMP_AIR[st]
        lo, hi = t + crouch + 1e-6, t + crouch + air - 1e-6
        k = max(1, FILM_FPS // FPS)
        fr = [i for i in range(a, b + 1) if any(lo < i / FPS + j / FILM_FPS < hi for j in range(k))]
        if fr:
            assert fr == list(range(fr[0], fr[-1] + 1)), fr
            out.append([fr[0], fr[-1]])
    return out


def chunks(p, P0, N, lifted=()):
    """The pass cut at the scene boundaries: each chunk covers its scene's film frames, one frame
    before them and two after (tools/merc-tags.py shows a pass up to the film frame after the scene).
    `lifted`: the jumps the scene lifts, (shot time, state), for each chunk's `floorOff`."""
    out = []
    for sid, sc in sorted(SC.items(), key=lambda kv: kv[1]['start']):
        s0 = math.ceil(sc['start'] * FPS - 1e-6)
        s1 = math.ceil(sc['end'] * FPS - 1e-6) - 1
        a, b = max(0, s0 - P0 - 1), min(N - 1, s1 + 2 - P0)
        if s1 < P0 or b - a + 1 < 2:
            continue
        out.append({'id': f"{p['id']}-{sid.split('-')[0]}", 'scene': sid, 'from': a, 'to': b,
                    'size': (CHUNK_SIZE_FINAL if FINAL else CHUNK_SIZE).get(sid, 300)})
        if (p['id'], sid) in GLIDE_MOUTH:
            out[-1]['glideMouth'] = GLIDE_MOUTH[(p['id'], sid)]
        if (p['id'], sid) in CHUNK_LIGHT:
            out[-1]['light'] = CHUNK_LIGHT[(p['id'], sid)]
        if (p['id'], sid) in BUZZ:
            out[-1]['parts'] = buzz_parts(p['who'], BUZZ[(p['id'], sid)], P0, a, b)
        off = floor_off(lifted, a, b)
        if off:
            out[-1]['floorOff'] = off
    return out


def own_voice(who):
    """When the host's voice sounds, film time, as tools/merc-pass.mjs hears it: every stretch of its
    own lines' envelopes over VOICED (clicks too), and each sound it makes with the breath before it."""
    out = []
    for k, c in C.items():
        if c['type'] == 'line' and c['who'] == who:
            rate, lv = envelope(k)
            i = 0
            while i < len(lv):
                if lv[i] > VOICED:
                    j = i
                    while j < len(lv) and lv[j] > VOICED:
                        j += 1
                    out.append((c['start'] + i / rate, c['start'] + j / rate))
                    i = j
                else:
                    i += 1
        elif c['type'] == 'sound' and who in SINGER[k]:
            out.append((c['start'] - SUNG_BREATH, c['end'] + SING_PAD))
    return sorted(out)


def longest_quiet(who, lo, hi):
    """The host's longest silence inside [lo, hi], film time: (start, end)."""
    best, last = (lo, lo), lo
    for a, b in [x for x in own_voice(who) if x[1] > lo and x[0] < hi] + [(hi, hi)]:
        if a - last > best[1] - best[0]:
            best = (last, a)
        last = max(last, b)
    return best


def buzz_parts(who, cid, P0, a, b):
    """The parts of a chunk whose host rides `cid` with the `buzz` mouth (BUZZ): closed, `buzz` from the
    last three frames of the silence before the sound's breath, closed again from the last three of
    the host's longest silence between the ride's end and its next sound (or the chunk's end). Each
    part's `from` is the middle one of its three shared frames, in pass frames."""
    s0 = C[cid]['start'] - SUNG_BREATH
    after = [C[k]['start'] - SUNG_BREATH for k, c in C.items() if c['type'] == 'sound' and who in SINGER[k] and c['start'] > C[cid]['end']]
    hi = min(after + [(P0 + b) / FPS])
    parts = [{'from': a, 'glideMouth': 'closed'}]
    quiet_from = max([(P0 + a) / FPS] + [y for x, y in own_voice(who) if y <= s0])   # the silence the breath ends
    for lo, top, mouth in ((quiet_from, s0, 'buzz'), (C[cid]['end'] + SING_PAD, hi, 'closed')):
        q0, q1 = longest_quiet(who, lo, top)
        last = math.ceil(q1 * FPS - 1e-6) - 1                  # the last film frame before the voice is back
        assert (last - 2) / FPS - q0 >= (SPLIT_QUIET_FINAL if FINAL else SPLIT_QUIET) - 1e-9, (cid, 'no silence long enough to change mouths', q0, q1)
        parts.append({'from': last - 1 - P0, 'glideMouth': mouth})
    assert a < parts[1]['from'] - 1 and parts[1]['from'] + 1 < parts[2]['from'] - 1 and parts[2]['from'] + 1 < b, parts
    return parts


def check_l6():
    """Merc's turn at frame 0 is Lesson 6's at its S13 chunk's last frame (L6_LAST), while that file is there."""
    if not os.path.exists(L6_SHOT):
        return 'not checked (Lesson 6\'s shot file is not there)'
    s = json.load(open(L6_SHOT))
    c = next(c for c in s['chunks'] if c['scene'].startswith('s13'))
    t = c['to'] / s['fps']
    keys = sorted(s['bias'], key=lambda k: k['t'])
    got = keys[-1] if t >= keys[-1]['t'] else None
    for k0, k1 in zip(keys, keys[1:]):
        if got is None and k0['t'] <= t < k1['t']:
            u = (t - k0['t']) / (k1['t'] - k0['t'])
            e = u * u * (3 - 2 * u)
            got = {n: k0.get(n, 0) + (k1.get(n, 0) - k0.get(n, 0)) * e for n in ('yaw', 'lookX', 'lookY')}
    assert all(abs(got[n] - L6_LAST[n]) < 1e-3 for n in L6_LAST), ('L6_LAST is not Lesson 6\'s last turn', got)
    return f"Lesson 6's {c['id']} frame {c['to']}: yaw {got['yaw']:.5f}, lookX {got['lookX']:.5f}, lookY {got['lookY']:.5f}"


def main_final():
    """The final passes' shots (see the docstring): merc/shots/<pass>.json (or --out), the talk cycle's
    envelopes beside them (talk/<line>.env.json) and final-report.md, the pauses and the cuts."""
    check = '--check' in sys.argv
    print('frame 0, Merc turned as', check_l6())
    scored, tracks, who_of, span_of = {}, {}, {}, {}
    for p in PASSES:
        t0 = round(p['span'][0] * FPS) / FPS
        t1 = round(p['span'][1] * FPS) / FPS
        runs, voice, windows, heard = score(p, t0, t1)
        scored[p['id']] = (p, t0, t1, voice, windows)
        talk = [(c['start'] + a, c['start'] + b) for cid, c in C.items() if c['type'] == 'line' and c['who'] == p['who']
                for a, b in voiced_runs(cid, TALK['gap'])]
        # the rise of `breathe` (11h): no cue added from RISE_PRE before the pause to its end, in either pass
        # (a cue of `idle` restarts the breath the rise is made of; Merc's idle starts as the pause starts)
        frozen = [(C[k]['start'] - RISE_PRE, C[k]['end']) for k in ('breathe',) if t0 < C[k]['start'] < t1]
        tracks[p['id']] = Track(runs, t0, heard, talk, frozen)
        # a breath in before a sung sound never lies over the host's own voice
        for v in voice:
            if 't0' in v and v['level'] == BREATH_LEVEL:
                assert not any(a < t0 + v['t1'] and b > t0 + v['t0'] for a, b in talk), (p['id'], 'a breath in over a line', v)
        who_of[p['id']], span_of[p['id']] = p['who'], (t0, t1)
    before = {pid: len(tr.cues) for pid, tr in tracks.items()}
    rows, notes, cuts = plan_final(tracks, who_of, span_of)
    files = {}
    for pid, (p, t0, t1, voice, windows) in scored.items():
        tr = tracks[pid]
        dur = t1 - t0
        P0, N = round(t0 * FPS), round(dur * FPS)
        cues = [{'t': round(max(0.0, t - t0), 3), 'state': st} for t, st in tr.cues]
        assert all(b['t'] > a['t'] for a, b in zip(cues, cues[1:])), (pid, 'cues out of order')
        # the idles in which the host listens, cue by cue: a cue of `idle` restarts its glances
        listening = []
        for i, (t, st) in enumerate(tr.cues):
            s1 = tr.cues[i + 1][0] if i + 1 < len(tr.cues) else tr.end
            ends = [e for a, e in tr.heard if a < s1 and e > t]
            if st == 'idle' and ends:
                listening.append((t - t0, s1 - t0, max(ends) - t0))
        shot = {
            'id': pid, 'variant': p['who'], 'size': p['size'], 'quality': 'medium', 'fps': FPS, 'profile': 'final',
            'duration': round(dur, 6), 'filmStart': round(t0, 6), 'view': 'front', 'mirror': MIRROR[p['who']],
            'cues': cues, 'voice': voice, 'arcs': arc_keys(windows, dur),
            'bias': glance_bias(listening, dur, FPS, lambda t, f=facing(p), t0=t0: f(t0 + t)), 'sparkles': 'none',
        }
        if 'light' in p:
            shot['light'] = p['light']
        if p.get('chunked'):
            # the jumps the scene lifts, as the scratch path finds them (their states are fixed: the cues
            # planned around them leave them where they were scored)
            lifts = [T - t0 for T in p.get('lifted', ())]
            lifted = [(c['t'], c['state']) for c in cues if c['state'] in JUMP_AIR and any(abs(c['t'] - x) < 0.5 / FPS for x in lifts)]
            assert len(lifted) == len(lifts), (pid, lifted, lifts)
            shot['chunks'] = chunks(p, P0, N, lifted)
        check_pauses(p, t0, t1, shot)
        files[os.path.join(OUT_DIR, pid + '.json')] = json.dumps(shot, indent=1)
        made = sum(1 for r in rows if pid in r['blinks'])
        print(f"{pid:11s} {t0:7.2f}-{t1:7.2f} {N:6d} fr at {FPS} fps  {len(cues):3d} cues ({len(cues) - before[pid]} added) "
              f"{len(voice):4d} voice  {made} pauses with its blink" + (f"  {len(shot['chunks'])} chunks" if 'chunks' in shot else ''))
    for cid, tk in sorted(_TALK.items()):
        files[os.path.join(ROOT, TALK_DIR, cid + '.env.json')] = json.dumps(tk, separators=(',', ':'))
    files[REPORT] = final_report(rows, notes, cuts, tracks, who_of, span_of)
    print('pauses a talker enters in a silent `sing` (a blink after his line):', ', '.join(f'{a} {b}' for a, b in sorted(QUIET_SING)) or 'none')
    changed = [f for f, text in files.items() if not (os.path.exists(f) and open(f).read() == text)]
    if not check:
        for f in changed:
            os.makedirs(os.path.dirname(f), exist_ok=True)
            open(f, 'w').write(files[f])
    print(f"{len(changed)} of {len(files)} files {'would change' if check else 'written'} under "
          f"{os.path.relpath(os.path.dirname(OUT_DIR), ROOT)}/ (the shots, {len(_TALK)} talk envelopes, final-report.md)")
    if check and changed:
        sys.exit(1)


def final_report(rows, notes, cuts, tracks, who_of, span_of):
    """final-report.md: every pause of PAUSE_MIN or more with what each host does in it, and the cuts."""
    name = {'blue': 'Merc', 'orange': 'Tavi'}
    on = lambda t: [pid for pid in tracks if span_of[pid][0] <= t and t + 1.0 <= span_of[pid][1]]
    seen = [r for r in rows if on(r['p0'])]
    with_blink = [r for r in seen if r['blinks']]
    sung = {cid for cid, by in SINGER.items() if by}   # the sounds a host makes: a breath in before each
    breath = [r for r in seen if r['after'] in C and (C[r['after']]['type'] == 'line' or r['after'] in sung)]
    L = ['# The final passes: pauses and cuts', '',
         f'Generated by `tools/merc-shots.py --final` at {FPS} fps from `cues.json` and the lines\' envelopes. Do not edit.',
         '', '## Constants', '',
         f'- Talk cycle: {TALK["hz"]} Hz, open {TALK["open"]} of each cycle, gain {TALK["gain"]}, power {TALK["power"]}; arcs {SPEECH_ARCS_FINAL} while talking.',
         f'- Breath in: the mouth opens {BREATH_IN} s before the first word after a pause of {PAUSE_MIN} s or more, and {SUNG_BREATH} s before a host\'s own sound ({len(sung)} sounds).',
         f'- Blinks: the talker\'s {BLINK_AFTER} s after the voice stops; the listener\'s {BLINK_PAIR} s after that one, in a pause of {PAIR_MIN} s or more (or when the talker has none).',
         f'- Cuts: no eye move from {CUT_CLEAR} s before a cut to {CUT_CLEAR} s after it.',
         '', '## Pauses', '',
         f'{len(seen)} pauses of {PAUSE_MIN} s or more with a host on screen: {len(with_blink)} have a blink, '
         f'{len(breath)} end on a breath in (a line or a host\'s own sound follows), {sum(1 for r in seen if not r["blinks"] and r not in breath)} have neither.',
         '', '| Pause | Length | After | Before | Merc | Tavi |', '| ----- | ------ | ----- | ------ | ---- | ---- |']
    for r in seen:
        cell = {}
        for who in ('blue', 'orange'):
            pid = next((x for x in on(r['p0']) if who_of[x] == who), None)
            if pid is None:
                cell[who] = 'not on screen'
            elif pid in r['blinks']:
                cell[who] = f"blinks at {r['blinks'][pid]['t']:.2f} ({r['blinks'][pid]['how']})"
            else:
                cell[who] = 'no blink: ' + r['why'].get(pid, 'a blink is there already' if r['blinks'] else 'not asked')
        L.append(f"| {r['p0']:.2f} to {r['p1']:.2f} | {r['p1'] - r['p0']:.2f} | {r['before']} | {r['after']}"
                 f"{' (breath in)' if r in breath else ''} | {cell['blue']} | {cell['orange']} |")
    L += ['', '## Cuts', '', 'What was moved so that no eye moves across a cut, and so that no cue cuts a blink short:', '']
    L += [f'- {t:.3f}, {pid}: {text}' for t, pid, text in sorted(notes)] or ['- nothing']
    L += ['', 'Eye moves left within the clear window of a cut, by pass (none is the aim):', '']
    left = [f'- {c:.3f}, {pid}: {what} from {a:.3f} to {b:.3f}' for pid, tr in tracks.items() for c in cuts
            for a, b, what, i in tr.moves(c - CUT_CLEAR, c + CUT_CLEAR)]
    L += left or ['- none']
    L += ['', 'Cues added (a cue of the state the host is already in restarts its blinks):', '']
    for pid, tr in tracks.items():
        over = [a for a in tr.added if 'the breath steps' in a[2]]
        L.append(f'- {pid}: {len(tr.added)}' + (f'; {len(over)} step an idle breath by more than {BREATH_STEP["idle"] * 100:.1f} %: ' + '; '.join(f'at {a[0]:.2f}, {a[2]}' for a in over) if over else ''))
    return '\n'.join(L) + '\n'


QUIET_SING = set()   # (pass, pause) where a final pass holds a silent `sing` into a pause (check_pauses)


def check_pauses(p, t0, t1, shot):
    """Every pause of the script inside the pass: on each of its frames the state is `idle` (or one
    of the pass's own leaps and hops), and the sound arcs are 0."""
    cues, arcs = shot['cues'], shot['arcs']

    def state(t):
        return [c['state'] for c in cues if c['t'] <= t + 1e-9][-1]

    def arc(t):
        if t <= arcs[0]['t']:
            return arcs[0]['v']
        for a, b in zip(arcs, arcs[1:]):
            if t < b['t']:
                return a['v'] + (b['v'] - a['v']) * (t - a['t']) / (b['t'] - a['t'])
        return arcs[-1]['v']

    for cid in QUIET:
        a, b = max(C[cid]['start'], t0), min(C[cid]['end'], t1)
        for f in range(math.ceil((a - t0) * FPS - 1e-6), math.floor((b - t0) * FPS + 1e-6) + 1):
            t = f / FPS
            if not (a - t0 - 1e-9 <= t <= b - t0 + 1e-9):
                continue
            # (an idle shorter than GAP between a hop and the host's own line joins the line's `sing`:
            # the last 0.1 s of `break` before b53, the mouth shut and the arcs 0 until the first word)
            lead = state(t) == 'sing' and t > b - t0 - GAP and not any(
                'env' not in v and v['t0'] < b - t0 and v['t1'] > a - t0 for v in shot['voice'])
            # (the final passes: a talker's blink planned just after his line may hold `sing` a little into
            # the pause, the state after it waiting for the blink's end (plan_final); the mouth is shut
            # there, no voice of his sounds and the arcs are 0, as checked here and below)
            waits = FINAL and state(t) == 'sing' and not any(x0 - BREATH_IN - 1e-6 <= t0 + t <= x1 + 1e-6 for x0, x1 in own_voice(p['who']))
            assert state(t) in ('idle', 'celebrate', 'hop') or lead or waits, (p['id'], cid, round(t0 + t, 3), state(t))
            if waits:
                QUIET_SING.add((p['id'], cid))
            assert arc(t) == 0, (p['id'], cid, round(t0 + t, 3), arc(t))
    # the breath before every sung sound (LEAD-ANSWERS 116): no arcs on any of its frames, in either pass
    for cid, by in SINGER.items():
        a, b = C[cid]['start'] - SUNG_BREATH, C[cid]['start']
        if not by or a < t0 or b > t1:
            continue
        for f in range(math.ceil((a - t0) * FPS - 1e-6), math.floor((b - t0) * FPS + 1e-6) + 1):
            assert arc(f / FPS) == 0, (p['id'], cid, 'arcs in the breath', round(t0 + f / FPS, 3), arc(f / FPS))
    # every sound: its singer rides or sings it with the arcs on, and the other host (both, when it has
    # no singer) is `idle` with none
    for cid, by in SINGER.items():
        a, b = C[cid]['start'], C[cid]['end']
        if a < t0 or b > t1:
            continue
        for f in range(math.ceil((a - t0) * FPS + 1e-6), math.floor((b - t0) * FPS - 1e-6) + 1):
            t = f / FPS
            if p['who'] in by:
                assert state(t) == ('ride' if p['who'] in PATHS[cid] else 'sing'), (p['id'], cid, round(t0 + t, 3), state(t))
            else:
                assert state(t) == 'idle' and arc(t) == 0, (p['id'], cid, round(t0 + t, 3), state(t), arc(t))


def main():
    if FINAL:
        return main_final()
    out_dir = os.path.join(ROOT, 'merc/shots')
    os.makedirs(out_dir, exist_ok=True)
    check = '--check' in sys.argv
    print('frame 0, Merc turned as', check_l6())
    changed = []
    for p in PASSES:
        t0 = round(p['span'][0] * FPS) / FPS                  # snapped to the frame grid
        t1 = round(p['span'][1] * FPS) / FPS
        dur = t1 - t0
        states, voice, windows, listening = score(p, t0, t1)
        P0, N = round(t0 * FPS), round(dur * FPS)
        shot = {
            'id': p['id'],
            'variant': p['who'],
            'size': p['size'],
            'quality': 'medium',
            'fps': FPS,
            'duration': round(dur, 6),
            'filmStart': round(t0, 6),
            'view': 'front',
            'mirror': MIRROR[p['who']],
            'cues': [{'t': t, 'state': st} for t, st in states],
            'voice': voice,
            'arcs': arc_keys(windows, dur),
            'bias': glance_bias(listening, dur, FPS, lambda t, f=facing(p), t0=t0: f(t0 + t)),
            'sparkles': 'none',
        }
        if 'light' in p:
            shot['light'] = p['light']
        if p.get('chunked'):
            lifts = [T - t0 for T in p.get('lifted', ())]
            lifted = [(t, st) for t, st in states if st in JUMP_AIR and any(abs(t - x) < 0.5 / FPS for x in lifts)]
            assert len(lifted) == len(lifts), (p['id'], lifted, lifts)
            shot['chunks'] = chunks(p, P0, N, lifted)
        path = os.path.join(out_dir, p['id'] + '.json')
        text = json.dumps(shot, indent=1)
        same = os.path.exists(path) and open(path).read() == text
        if not same:
            changed.append(p['id'])
            if not check:
                open(path, 'w').write(text)
        check_pauses(p, t0, t1, shot)
        counts = {}
        for _, st in states:
            counts[st] = counts.get(st, 0) + 1
        sung = [cid for cid, by in SINGER.items() if p['who'] in by and t0 <= C[cid]['start'] < t1]
        print(f"{p['id']:11s} {t0:7.2f}-{t1:7.2f} {N:6d} fr  {len(states):3d} cues {len(voice):4d} voice  "
              + ' '.join(f'{k} {v}' for k, v in sorted(counts.items()))
              + (f"  {len(shot['chunks'])} chunks" if 'chunks' in shot else '') + ('' if same else '  (changed)'))
        print(f"{'':11s} sings {' '.join(sung) if sung else 'nothing'}")
    print(f"{len(changed)} shot{'s' if len(changed) != 1 else ''} {'would change' if check else 'written'}"
          + (': ' + ', '.join(changed) if changed else ''))
    if check and changed:
        sys.exit(1)


if __name__ == '__main__':
    main()
