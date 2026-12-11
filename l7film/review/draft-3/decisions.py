"""One-off: DECISIONS.md for the last script pass: decisions 54 to 69, and BRIEF's one stale word."""
import os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def edit(name, pairs):
    p = os.path.join(ROOT, name)
    s = open(p).read()
    for old, new in pairs:
        assert s.count(old) == 1, (name, old[:70], s.count(old))
        s = s.replace(old, new)
    open(p, 'w').write(s)

edit('BRIEF.md', [("- Icons: the care frame's icon comes from", "- Icons: the care card's icon comes from")])

NEW = '''## The last script pass: the director's calls on script critic 02

The second critic's verdict was ONE MORE PASS, with lines and notes only
(`review/script-02/REPORT.md`). The owner allows two review rounds, so there is no third: the
director checks this pass and the script locks for the storyboard. Calls 26 to 39 are in
`LEAD-ANSWERS.md`; where a call differs from the report's fix, the call wins. The script as the
critic read it is kept in `review/draft-2/as-read-by-critic-02/`, and the pass can be run again
from it: `review/draft-3/apply-calls.py`.

54. **Call 26, "comfortable middle" is defined at its first use: taken.** b4 ends "Put it where
    singing feels easiest: your comfortable middle.", and a chip of its own says so, clear of
    the column. b11 opens "On purpose: a siren never asks for your whole range.", so the turn
    inside the band has the siren's reason and the band is not made a mark of ease. In chapter 4
    the chip hangs from the gauge bar's "less" end, off the chart's height axis; the gauge sits
    above the chart for that. The two singers' comfortable spans are outlined brackets: "lit" is
    the drawing's middle only.
55. **Call 27, the viewer's one action: taken.** b29 opens "Next, a warm-up", so the turn is
    announced once, as "Now you". b38 is "Now you. Notice where it feels easiest. Breathe in.",
    marked `[coach]`. The noticing line is b40a, a hold of 1.5 s (`notice`, room tone only) and
    b40b. The counter is gone, and the head fades at the hill's end; the window is still 8.0 s.
    The branches run "Uncomfortable" (b42, b42a, `rest`), "Effortful" (o13d, b41), then "Easy or
    workable" (b40, b40a, `notice`, b40b), which ends the turn. The coach confirms the order.
56. **Call 28, the hook is answered in a sentence: taken.** b21: "That's why your comfortable
    middle is worth more: a note there may need the least push. Singers call it your
    tessitura." It names what is worth more, so the answer does not lean on a question asked 38
    seconds before; the reason is the page's own first sentence of Step 4 (FACTS 30). b4 has
    defined the words, so b21 does not define them again (the call allows that); the chip beside
    it still does. It is now marked `[coach]`. The gold slice comes back on the column before
    o11, with half a second for it.
    - Considered: the critic's wording, "That's why. Where singing feels easiest is your
      comfortable middle: a note there may need the least push. ...". It is 1.5 s longer on the
      clock, and its bare "That's why." has nothing near it to point at.
57. **Call 29, the whole tune: taken.** b3 is the call's words.
58. **Call 30, "a song like "Twinkle"": taken** in b22, as b47 has it, and the mix-up card's
    miniature slice is named. b22 keeps the mix-up said aloud (call 35).
59. **Call 31, the care loose ends: taken.** The practise card carries the comfort line (picture
    note, FACTS 113, the brief). b31 is the page's one sentence, word for word, with "if" on
    every clause, and is not split: the page's sentence already has one "if" a clause, and a
    split would have made its second half start as a new statement. It runs 17.85 s (18.73 s as
    six sentences).
60. **Call 32, the predict that held its answer: taken.** b19 ends "at the very bottom, or
    higher up?", and b20 opens "Higher up: near a comfortable pitch." Tavi's "At the bottom?"
    stays. The pills are "At the very bottom" and "Higher up".
61. **Call 33, chapter 5 is heard: taken.** `band-notes`, 3.0 s: the six bands' middle notes
    (E3, G3, C4, F4, A4, C5), low to high, half a second each, straight after the six names.
    - **In the page's soft tone, and no host sings them.** The page's band buttons play the
      soft tone, and code beats prose. The six run from E3 to C5, which is wider than the notes
      all of one host's presets share, so a host singing them would break FACTS 115.
    - Marked `[coach]`: the lesson lists "the sounds played only for listening" (FACTS 81 to
      86).
62. **Call 34, the previous items still partly open: taken.**
    - **The "a fair guess" line stands only where Tavi guesses.** At chapter 5's predict the
      line goes: she does not guess there. The other way, a guess of hers ("The same type?"),
      was voiced and measured at 1.4 s, and the ceiling had no room for it (68).
    - Chapter 2's hold is 2.0 s. No picture note or fact calls the trace a "bowl".
    - **Tavi asks the "Effortful" branch**: "What if it felt effortful?". The call's example was
      the "Uncomfortable" one. Hers comes after the doctor lines, where it halves her silence
      (48 s and 46 s; asked first it would leave 70 s) and gives the frame back to the two of
      them after the film's heaviest lines. Her longest silence is now 54.6 s, across the care
      lines before the turn.
    - No voice-type band and no singer's bar carries a note name.
    - **Text on screen.** Every picture note now says what leaves as each new thing lands, and
      none leaves more than about 20 words standing outside a card. The studies are labels of
      four and five words. The mix-up card keeps its two key phrases. The gauge's small print
      is the page's in short: "illustration: the shape, not measurements".
63. **Call 35, length: taken, and the ceiling is held by pace** (68). The promise names one
    warm-up, "a gentle siren". The six chapter leads are 2.2 s: 0.5 s to the cut and 1.7 s of
    card before the voice, so the card keeps most of the lead. b31 is one sentence. b22 and b51
    keep their words, and chapter 3 stays.
64. **Call 36, for the storyboard: taken** in the picture notes: a key of three rows in chapter
    2, and three strokes that all show (a thin plain line, dashes over it, a pair of thin lines
    outside); the trace's two axes and what its nearest point means; no note names in chapter
    5; beads on lines, never in cells.
65. **Call 37, the small ones: taken.**
    - Merc says "Yes." (b13a), Tavi asks "Then why those two?" (o6a), and b14 answers, naming
      both.
    - **The recap says "on the chart".** The call offered that, or naming "pitch line" once in
      chapter 1. Naming it there was voiced and measured at 1.5 s; the ceiling had no room
      (68). So no line says "pitch line".
    - b2 has the page's "such as tenor or alto".
    - The recap's three holds are 2.0 s. The recall's hold (`q0`) keeps its 1.8 s: the call
      names the recap.
    - b1 is the call's words: "Let's see how many notes "Twinkle" asks for."
    - The address is said as before.
66. **Call 38, the lit band and the curriculum: taken.** FACTS 35 wins: the band is a drawing,
    labelled "middle". The signature is drawn as CURRICULUM shows it.
67. **Call 39, the practise card: taken.** One small line, "a broad voice-type guide: a label,
    not a box". FACTS 116 records the director's walk on dev. The card has 46 words against the
    page's 131.
68. **Length: 9:09.4 on the scratch clock** (549.435 s; 79 lines, 1,032 words), under the
    ceiling of 9:10 (call 35), about 9:37 voiced at the director's ratio.
    - **The calls cost more than the report counted.** The report put its fixes at about 12 s
      and its cuts at 18 s. On the clock the calls add 23.3 s: b11's reason 3.9, the six middle
      notes 3.3, b38 2.2, b21 2.1, b4 2.0, b3 2.0, the noticing hold and its split 1.7, b2's
      "such as tenor or alto" 1.5, Tavi's branch question 1.3, "Yes." and "Then why those two?"
      1.1, b20 0.9 (less b19's 0.5), b1 0.7, the recap's holds 0.6, chapter 2's hold 0.5. The
      three cuts the director took return 8.0 s: the chapter leads 4.2, the promise 2.7, b31
      0.9, and b29's shorter opening 0.2. That is 9:18.9, with every call in its shortest form.
    - **So the ceiling is held by pace, and no line is lost to it.** In order of harm, least
      first:
      1. Where a call left a choice, the shorter form: the recap's "on the chart" (65), no
         guess of Tavi's in chapter 5 (62), b21 without a second definition (56).
      2. Two trims of the writer's own: b2 without ": this column" (1.0 s: the column carries
         both units as its label), and b12a as "Will the line change?" (1.0 s: b12 has just
         said "through loose, buzzing lips").
      3. The gaps between lines: 5.5 s over 73 gaps. The hosts answer each other after 0.2 s
         (0.3 before); a host's own next line follows after 0.25 s (0.3); a sound has 0.3 s
         before and after it (0.35); a hold has 0.3 s before it and 0.2 s after. Overall the
         film runs at 113 words a minute; PRODUCTION-PIPELINE § 3 gives 117 for Lesson 1.
      4. Three holds that no call sets: `break`, between the recap and the cards, 1.0 s (1.9);
         `hook`, before the title, 0.5 s (0.8); `card`, after the address, 1.5 s (2.0); and
         the recap's and the tease's leads, 0.9 s and 0.5 s (1.2 and 0.7). Together 2.2 s.
    - **Not touched for length:** any `[coach]` line; any hold a call sets (the predicts, the
      recap's three, `notice`, `feel`, `rest`, `breathe`, the 8.0 s turn); any sound; b15,
      b17, b22 and b51.
    - **What comes back if the ceiling moves**, in the order the writer would restore it: at
      9:12, the three holds (2.2 s); at 9:17, the gaps as Lessons 5 and 6 had them (5.5 s); at
      9:19, "pitch line" named in chapter 1 with the recap's question word for word (1.5 s);
      at 9:20, Tavi's guess in chapter 5 with its kind line (1.4 s). 9:31 on the scratch clock
      is about 10:00 voiced.
    - **Considered and not done:** chapter 2's predict, the next cut in decision 6's order
      (6.5 s): call 34 has just set its hold, and it is the chapter's one predict. b15 without
      "and most had no comparison group" (2.6 s): it is the coach's line and the lesson's
      honesty about the evidence.
69. **Ids, files, tools and facts for the last pass.** New ids: b13a, o6a, o13d, b40b, the sound
    `band-notes` and the hold `notice`. No id was dropped. `script.json` is written by
    `review/draft-3/apply-calls.py` from the copy the critic read. Three runs of `cues.py`
    spoke 21 lines in all (`review/draft-3/cues-run-1.log` to `-3.log`): the first with the
    longer forms (9:25.7), the second with the shorter (9:17.6), the third with the pace
    (9:09.4). A take of "The same type?" from the first run was the writer's own and was
    removed. `tools/script-draft.py` has new picture notes, a header that states the text
    rule, and Tavi's longest silence in its footer, from the clock
    (`review/draft-3/pictures.py`). `tools/facts-check.py` holds `band-notes`, reads the soft
    tone and the band buttons in the page's code, checks the last pass's rules and reads the
    picture notes for the words the calls bar: 109 checks. FACTS adds no number; it rewords 1,
    5, 10, 21, 23, 27, 30, 32, 35, 38, 41, 46, 48, 50, 53, 60, 66a, 85, 86 and 100 to 116, and
    its coach's list has 43 events.

'''
edit('DECISIONS.md', [
 ('''Decision 53 is the director's call on draft 2 (call 25): b21 restored, and the script locked for
its second critic at 9:03.6.''', '''Decision 53 is the director's call on draft 2 (call 25): b21 restored, and the script locked for
its second critic at 9:03.6. Decisions 54 to 69 are the last script pass: the director's calls
on script critic 02 (54 to 67; calls 26 to 39; `review/script-02/REPORT.md`), the length (68)
and the ids, files, tools and facts (69).'''),
 ('''## Draft 1's questions for the director (answered: decision 38)''', NEW + '''## Draft 1's questions for the director (answered: decision 38)'''),
 ('''   9:03.6. So one reserve cut stands, cut 1 (o9), and it stays cut. Left in reserve, in order:
   b21 again (6.4 s); cut 3, chapter 2's predict (6.0 s); cut 5, b31 to the screen, only on the
   director's word.''', '''   9:03.6. So one reserve cut stands, cut 1 (o9), and it stays cut. Left in reserve, in order:
   b21 again (6.4 s); cut 3, chapter 2's predict (6.0 s); cut 5, b31 to the screen, only on the
   director's word.
   The last pass (68): the ceiling is 9:10 and the film is 9:09.4. Call 28 gives b21 the
   hook's answer, so it is no longer in reserve; call 34 sets chapter 2's hold, so cut 3 was not
   taken; calls 31 and 35 keep b31 voiced. The ceiling is held by pace instead, and 68 says
   what comes back if it moves.'''),
])
print('DECISIONS written')
