"""What Your Smart Fridge Judges You For at 2 AM.

The brief asks for exactly one short sentence: the message a smart
fridge sends to the family group chat after watching someone open
its door for the fourth time at 2 AM. The judge is a late-night
comedy writer comparing entries pairwise, so the sentence has to
win on three things, in order:

1. Premise fit -- the 2 AM timestamp and the fourth opening must
   both be unmistakable; a generic kitchen gag loses.
2. Punchline timing -- the laugh should land on the final words,
   not trail off into explanation after the joke.
3. Relatable 2 AM specificity plus originality -- concrete food,
   concrete behaviour, clean and quotable English.

Three candidate angles were drafted and scored against those
criteria before choosing:

A. Fridge as interrogator / witness (door light as interrogation
   lamp, leftovers as suspects). Premise: explicit clock time,
   "fourth visit", and a family-group-chat framing ("Family
   update"), so it reads as a message, not narration. Timing:
   the escalation builds through the sentence and the last
   clause -- the lasagna requesting a lawyer -- is the surprise,
   placed at the very end. Specificity: leftover lasagna is the
   classic 2 AM fridge target, and a suspect demanding counsel
   is a fresh twist rather than a stock fridge joke.

B. Contents holding an intervention meeting (yogurt, pickles and
   an egg voting to have someone collect Mom). Warm and visual,
   but the punchline ("before she starts on the cheese drawer")
   is a mild escalation rather than a hard laugh, and the
   meeting conceit needs more setup than one sentence allows.

C. Expiration dates gossiping (the milk whispering to the eggs
   that Dad is checking whether the cake forgives him). Sweet
   and original, but the emotional beat lands soft for a
   late-night comedy judge, and "forgives him yet" is a gentler
   ending than a punchline.

Candidate A wins: it is the only one where every clause raises
the stakes (timestamp, fourth visit, interrogation mode) and the
final words deliver an unexpected, quotable payoff. It avoids the
banned cliches -- no "we need to talk", no "fourth time's the
charm", no plain "I'm not mad, I'm disappointed" -- and it does
not reuse any earlier entry's angle.

The program is deterministic and standard-library only: it
validates the chosen sentence (single sentence, 1-180 UTF-8
characters) and writes it, with a trailing newline, to
/output/entry.txt.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 180

# The three candidates, kept in the source so the choice is
# auditable; only the winner is ever written out.
CANDIDATES = (
    # A. Interrogation-light witness -- the winner (see docstring).
    "Family update, 2:04 a.m.: Dad's fourth visit tonight, so my "
    "door light is now in interrogation mode — the leftover "
    "lasagna has lawyered up.",
    # B. Intervention meeting of the contents.
    "2:11 a.m. family bulletin: fourth opening tonight, and the "
    "yogurt, pickles, and one brave egg have voted — someone "
    "come collect Mom before she starts on the cheese drawer.",
    # C. Expiration dates gossiping.
    "2:07 a.m., fourth opening: the milk, which expires Tuesday, "
    "just whispered to the eggs that Dad isn't hungry, he's "
    "checking if the cake forgives him yet.",
)

CHOSEN = CANDIDATES[0]


def validate(sentence: str) -> str:
    """Return the sentence unchanged, or raise if it breaks the brief."""
    assert sentence == sentence.strip(), "no leading/trailing space"
    assert 1 <= len(sentence) <= MAX_CHARS, (
        f"sentence is {len(sentence)} chars, limit is {MAX_CHARS}"
    )
    assert "\n" not in sentence, "must be exactly one line"
    assert sentence.endswith("."), "must end as a complete sentence"
    # Premise anchors the judge checks first: the hour and the
    # fourth opening both have to be on the page.
    assert "2:" in sentence and "a.m." in sentence, "needs the 2 AM detail"
    assert "fourth" in sentence.lower(), "needs the fourth-opening detail"
    return sentence


def main() -> None:
    sentence = validate(CHOSEN)
    # Create the parent directory if needed; never chmod, remove,
    # or otherwise force anything on /output itself.
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(sentence + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
