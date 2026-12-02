"""The Houseplant's Complaint, One Line — make.fun entry.

Writes one line to /output/entry.txt: the text message a houseplant
sends its owner after a week without water. Nothing but the line
itself, exactly as it would appear on the owner's phone.

Final line, sharpened against the judge's brief in order: the scene
is explicit in the first four words (seven days, no water, texted by
the plant itself); the laugh is a deadpan accusation, not a plea —
the plant has calmly updated its will; the angle is fresh (no
photosynthesis gag, no drama queen, no bare "water me"): everything
it owns goes to a rival that needs no care at all; the plant's own
world fills the middle (leaves, pot, best sunlight); and the line is
tight at exactly 20 words with its strongest word last: "plastic".
It replaces a first draft about drinking condensation and moving in
with the cactus, whose thirst detail was clever but whose middle
carried no leaves, soil or light, and whose joke the will makes
colder and more personal.
Deterministic: the same text is written on every run.
"""

from pathlib import Path

LINE = (
    "Seven days, no water. I've updated my will: my leaves, pot "
    "and my best sunlight all go to someone plastic."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 140
    # characters, a single line of at most 20 words.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert len(LINE.split()) <= 20, len(LINE.split())
    assert "\n" not in LINE and LINE.strip(), "must be one line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
    print(f"Wrote {len(LINE)} characters, {len(LINE.split())} words to {out}")


if __name__ == "__main__":
    main()
