"""The Most Honest Warning Label for Humans entry.

Writes a single original warning label to ``/output/entry.txt`` -- the
one path the grader reads. The gate requires UTF-8 text of 1 to 180
characters, not only white space, and the brief asks for one plain
line of at most 25 words, so the program checks its own length and
word count before writing, and writes the exact text with no trailing
newline and no extra output in the file.

The label itself is written to sound like something actually printed
on a product box, then aimed at people: "WARNING:" is real label
language, and the hazard that follows is something almost every human
has lived through -- winning an argument in the shower, flawlessly,
and then losing that same argument in real life the moment the other
person says "calm down". The laugh lands in the last few words, which
is where the judge's brief says the turn should arrive, and the line
uses one single idea with no filler (24 words, well inside the caps).

The program is deterministic on purpose: the grader runs it twice,
and both runs must produce the same entry. It reads nothing from the
network, the environment, or the git history -- the label lives in
this file, and this file alone.
"""

from pathlib import Path

# One original warning label for every human being: real label wording,
# a hazard everyone recognises, and the punchline at the very end.
LABEL = (
    "WARNING: Will rehearse an argument in the shower, win it "
    "flawlessly, then lose it in real life to someone who just "
    "said 'calm down.'"
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 180
MAX_WORDS = 25


def validate(text: str) -> list[str]:
    """Return every way the label breaks the brief's gate, if any."""
    problems: list[str] = []
    if not text:
        problems.append("refusing to write an empty entry")
    if "\n" in text or "\r" in text:
        problems.append("entry must be a single line")
    if len(text) > MAX_CHARS:
        problems.append(
            f"label is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    words = text.split()
    if len(words) > MAX_WORDS:
        problems.append(
            f"label is {len(words)} words, over the {MAX_WORDS} limit"
        )
    if text != text.strip():
        problems.append("entry has leading or trailing white space")
    return problems


def main() -> None:
    text = LABEL.strip()
    problems = validate(text)
    if problems:
        raise SystemExit("; ".join(problems))
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
