#!/usr/bin/env python3
"""Your fridge light saw everything at 3 a.m. -- v2 line.

Judge criteria, in order (scored 0-2 each, /10 total):
1. Spoken by the fridge light at 3 a.m. -- a witness voice.
2. A concrete leftover is named.
3. A mumbled excuse is quoted.
4. Who gets blamed at breakfast (a person or a pet).
5. The final clause turns the line.

V1 diagnosis (round 2 rank 1086/8330, 57.2% judge win rate):
"I light the crime, he writes the alibi" is abstract -- crime/alibi
are concepts, not anything a light could show. V2 keeps the proven
birthday-cake / dog frame and fixes the closer with a concrete,
visual act of framing, and sharpens the excuse into a loop.

Candidates considered (criterion scores 1+2+3+4+5 = total):
- WINNER (2+2+2+2+2 = 10/10, 159 chars): birthday cake,
  "just evening it out again", dog blamed, "I saw him dab frosting
  on the dog's nose." See below.
- Cake, no loop (2+2+1+2+2 = 9/10, 153 chars): "just evening it
  out" + dab frosting on the dog's nose. The framing turn lands,
  but without "again" the excuse is one cut, not a self-feeding
  loop; one point off criterion 3.
- Cake, crookeder (2+2+2+1+2 = 9/10, 151 chars): "I lit every cut
  that made it crookeder." The excuse-as-crime loop is explicit and
  the cake's state is visual, but the dog's blame is unexplained --
  nothing connects the dog to the cake; one point off criterion 4.
- Cake, paw prints (2+2+2+2+1 = 9/10, 171 chars, OVER GATE):
  frosting paw prints pressed into the rug. Vivid, but 11 chars
  over the 160 gate, so unusable as written.
- Lasagna corner (2+2+2+2+1 = 9/10, 156 chars): "just one corner",
  cat blamed, "I light his second trip back for the corner he
  missed." Good loop, but the turn repeats the eating instead of
  reframing the blame.
- Roast chicken (2+2+1+2+2 = 9/10, 155 chars): "checking it's
  still good", Dad blamed, bones hidden behind the milk. Concrete
  evidence-hiding; the excuse is generic tasting, not itself the
  crime, so criterion 3 loses a point.
- Cold pizza (2+2+2+2+1 = 9/10, 156 chars): "one slice won't
  show", kids blamed, box turned to hide the missing slice. The
  turn is a cover-up the reader must infer; less direct than
  planted frosting.
- Frosting smoothing (2+2+2+2+1 = 9/10, 163 chars, OVER GATE):
  "just smoothing the edge", "I light every lick until the edge
  is gone." Strong excuse-as-crime, but over the gate and the
  leftover blurs into frosting alone.
- Cheesecake fork (2+2+1+2+2 = 9/10, 175 chars, OVER GATE):
  "saving it from spoiling", brother blamed, "I keep the plate
  cold, she leaves the fork warm." The warm fork is a fine visual
  tell; 15 chars over the gate kills it.
- Dumplings (2+2+1+2+1 = 8/10, 164 chars, OVER GATE): "they'd go
  bad by morning", sister blamed, empty steamer rinsed clean.
  Spoilage excuse is stock; rinsing is cleanup, not a turn.
- Ice cream pint (2+2+1+2+1 = 8/10, 169 chars, OVER GATE):
  "preventing freezer burn", cat blamed, empty pint set back with
  the spoon inside. The returned pint is visual, but the excuse is
  a borrowed joke and the line is over the gate.
- Meatballs count (2+2+2+2+0 = 8/10, 177 chars, OVER GATE):
  "counting them", dog blamed, exactly one left "so the count
  looks innocent." Counting is a sharp excuse-as-crime, but the
  closer explains itself instead of turning, and it is over gate.
- Chocolate milk (2+2+1+2+1 = 8/10, 175 chars, OVER GATE):
  "quality control", roommate blamed, milk mustache wiped on his
  mug. Framing by mug is cute but secondhand; over the gate.
- Pumpkin pie (2+2+1+2+1 = 8/10, 170 chars, OVER GATE): "testing
  for cinnamon", wife blamed, her name carved in the crust. The
  carving is too literal to be deadpan, and it is over the gate.

Why the winner wins:
- Criterion 1: "I saw him" puts the light in the final clause as an
  eyewitness, not a commentator -- pure witness voice.
- Criterion 2: half the birthday cake -- a specific, high-stakes
  leftover (someone's birthday), and "half" quantifies the damage.
- Criterion 3: "just evening it out again" -- the excuse IS the
  crime mechanism. Each straightening cut leaves a new crooked
  edge that must be evened again; "again" makes the loop explicit
  and "just" keeps it mumbled and minimizing.
- Criterion 4: the dog takes the blame at breakfast -- and now the
  blame has a cause the reader can see.
- Criterion 5: "dab frosting on the dog's nose" is the concrete
  visual turn v1 lacked. It reframes everything before it: the
  blame is not a mystery, it is manufactured evidence, planted
  with absurd care ("dab", not smear). The light does not judge;
  it reports the one detail that convicts. Deadpan, visual, and
  it closes the causal loop v1 left open.

Writes the winning line to /output/entry.txt.
"""

import os
import re

LINE = (
    '3 a.m.: he ate half the birthday cake, whispering "just evening '
    'it out again"; by breakfast the dog takes the blame \u2014 I saw '
    "him dab frosting on the dog's nose."
)

MIN_CHARS = 130
MAX_CHARS = 160
URLISH = re.compile(r"https?://|www\.|\b\w+\.(?:com|net|org|io|fun|xyz|co)\b", re.I)
QUOTED = re.compile(r'"[^"]+"')


def validate(text=None):
    """Stricter than the gate: raises ValueError on any failure."""
    text = LINE if text is None else text
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"length {len(text)} outside {MIN_CHARS}..{MAX_CHARS}")
    if text != text.strip():
        raise ValueError("leading/trailing whitespace")
    if any(c in text for c in "\n\r\t"):
        raise ValueError("must be a single line, no newline/tab")
    if URLISH.search(text):
        raise ValueError("URLs/domains are not allowed")
    if "!" in text or "?" in text:
        raise ValueError("no ! or ? -- one hushed sentence")
    if not text.startswith("3 a.m."):
        raise ValueError('must open at "3 a.m."')
    stripped = text.replace("3 a.m.", "")
    if stripped.count(".") != 1 or not stripped.endswith("."):
        raise ValueError("periods only inside 3 a.m. plus one final period")
    if "birthday cake" not in text:
        raise ValueError('must name the leftover: "birthday cake"')
    if "dog takes the blame" not in text:
        raise ValueError("must state who takes the blame: the dog")
    quoted = QUOTED.search(text)
    if not quoted:
        raise ValueError("must quote the mumbled excuse")
    if "evening it out again" not in quoted.group(0):
        raise ValueError('excuse must keep the loop: "evening it out again"')
    if "\u2014" not in text:
        raise ValueError("must have the em-dash turn")
    tail = text.split("\u2014", 1)[1].strip()
    if len(tail.split()) < 6:
        raise ValueError("final clause after the dash must be a real turn")
    if "I saw" not in tail:
        raise ValueError("the light must witness in the final clause: I saw")
    if "dab frosting" not in tail or "dog's nose" not in tail:
        raise ValueError("final turn must be the concrete frosting evidence")
    if re.search(r"\b(?:alibi|crime)\b", text, re.I):
        raise ValueError("no abstract v1 closer: the turn stays visual")
    if re.search(r"\b(?:nobody|no one|no-one)\b", text, re.I):
        raise ValueError("blame must land on a person or pet, never on nobody")
    if re.search(r"\bsnacks?\b", text, re.I):
        raise ValueError("no generic snack: the leftover stays concretely named")
    return True


# Negative tests: every case must be rejected by validate().
NEGATIVE_CASES = [
    # v1 abstract closer (no frosting evidence, banned alibi/crime)
    '3 a.m.: he ate half the birthday cake, whispering "just evening '
    'it out"; by breakfast the dog takes the blame \u2014 I light the '
    "crime, he writes the alibi.",
    # missing the excuse loop ("again" dropped)
    '3 a.m.: he ate half the birthday cake, whispering "just evening '
    'it out"; by breakfast the dog takes the blame \u2014 I saw him '
    "dab frosting on the dog's nose.",
    # generic leftover instead of birthday cake
    '3 a.m.: he ate half the snack, whispering "just evening it out '
    'again"; by breakfast the dog takes the blame \u2014 I saw him '
    "dab frosting on the dog's nose.",
    # blame lands on nobody
    '3 a.m.: he ate half the birthday cake, whispering "just evening '
    'it out again"; by breakfast nobody takes the blame \u2014 I saw '
    "him dab frosting on the dog's nose.",
    # unquoted excuse
    "3 a.m.: he ate half the birthday cake, whispering just evening "
    "it out again; by breakfast the dog takes the blame \u2014 I saw "
    "him dab frosting on the dog's nose.",
    # no em-dash turn
    '3 a.m.: he ate the birthday cake, whispering "just evening '
    'it out again"; by breakfast the dog takes the blame and I saw '
    "him dab frosting on the dog's nose.",
    # light absent from the final clause
    '3 a.m.: he ate half the birthday cake, whispering "just evening '
    'it out again"; by breakfast the dog takes the blame \u2014 he '
    "dabbed frosting on the dog's nose.",
    # exclamation breaks the hushed sentence
    '3 a.m.: he ate half the birthday cake, whispering "just evening '
    'it out again"; by breakfast the dog takes the blame \u2014 I saw '
    "him dab frosting on the dog's nose!",
    # URL smuggled in
    '3 a.m.: he ate half the birthday cake, whispering "just evening '
    'it out again"; by breakfast the dog takes the blame \u2014 I saw '
    "him dab frosting, see cake.fun.",
    # over the 160-char gate
    '3 a.m.: he ate half the birthday cake, whispering "just evening '
    'it out again and again"; by breakfast the dog takes the blame '
    "\u2014 I saw him dab frosting on the dog's nose twice over.",
    # under the stricter 130-char floor
    '3 a.m.: he ate the birthday cake, whispering "evening it out '
    'again"; the dog takes the blame \u2014 I saw frosting.',
]


def _check_negative_tests():
    for case in NEGATIVE_CASES:
        try:
            validate(case)
        except ValueError:
            continue
        raise AssertionError(f"negative case was accepted: {case!r}")


def main():
    _check_negative_tests()
    validate()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
