#!/usr/bin/env python3
"""Your fridge light saw everything at 3 a.m.

Judge criteria, in order:
1. Spoken by the fridge light at 3 a.m. -- a witness voice.
2. A concrete leftover is named.
3. A mumbled excuse is quoted.
4. Who gets blamed at breakfast (a person or a pet).
5. The final clause turns the line.

Candidates considered:
- "3 a.m.: he finished the lasagna, whispering 'protein'; at breakfast
  the cat gets blamed -- I saw everything, I always see everything."
  (6/10): the closer repeats the premise instead of turning it.
- "3 a.m.: she ate the last dumpling, mumbling 'it was going bad
  anyway'; by morning her brother takes the fall -- I just provide
  the lighting." (7/10): solid, but "provide the lighting" is a shrug,
  not a turn.
- "3 a.m.: he drank the chocolate milk straight from the carton,
  whispering 'quality control'; breakfast blames the roommate -- I
  flicker, therefore I judge." (7/10): "quality control" is funny; the
  Descartes riff is clever but off-tone for a kitchen witness.
- "3 a.m.: she ate half the cheesecake, whispering 'one slice'; the
  dog is accused by 8 -- I keep the evidence cold." (7/10): "keep the
  evidence cold" turns nicely; "one slice" is a weaker excuse than
  "evening it out".
- "3 a.m.: he ate the leftover pizza cold, whispering 'breakfast'; his
  wife blames the kids -- I am the only honest one in this kitchen."
  (6/10): the excuse is thin and the closer is a claim, not a twist.
- "3 a.m.: she finished the ice cream, whispering 'freezer burn
  prevention'; the cat takes the blame -- I light up, she lies down."
  (6/10): the pun closer is cute but forced.
- WINNER (9/10): half the birthday cake, with the excuse "just
  evening it out" -- the excuse is itself the crime, since he
  manufactured the unevenness he claims to fix. The dog takes the
  blame at breakfast, and "I light the crime, he writes the alibi"
  splits the labor: the light as unwilling accomplice, the human as
  author of the lie. All five judge elements inside the char gate.

Writes the winning line to /output/entry.txt.
"""

import os
import re

LINE = (
    '3 a.m.: he ate half the birthday cake, whispering "just evening '
    'it out"; by breakfast the dog takes the blame \u2014 I light the '
    "crime, he writes the alibi."
)

MAX_CHARS = 160
URLISH = re.compile(r"https?://|www\.|\b\w+\.(?:com|net|org|io|fun|xyz|co)\b", re.I)
QUOTED = re.compile(r'"[^"]+"')


def validate(text=None):
    """Stricter than the gate: raises ValueError on any failure."""
    text = LINE if text is None else text
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"length {len(text)} outside 1..{MAX_CHARS}")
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
    if not re.search(r"\bdog\b", text):
        raise ValueError("must name who takes the blame: the dog")
    if not QUOTED.search(text):
        raise ValueError("must quote the mumbled excuse")
    if "\u2014" not in text:
        raise ValueError("must have the em-dash turn")
    tail = text.split("\u2014", 1)[1].strip()
    if len(tail.split()) < 4:
        raise ValueError("final clause after the dash must be a real turn")
    if not re.search(r"\bI\b", tail):
        raise ValueError("the light must speak in the final clause")
    if re.search(r"\b(?:nobody|no one|no-one)\b", text, re.I):
        raise ValueError("blame must land on a person or pet, never on nobody")
    if re.search(r"\bsnacks?\b", text, re.I):
        raise ValueError("no generic snack: the leftover stays concretely named")
    return True


def main():
    validate()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
