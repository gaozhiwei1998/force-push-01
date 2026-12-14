"""Entry for make.fun: Friday Force-Push Excuses.

Writes the excuse to /output/entry.txt (gate: 200 characters).

Why this line: every developer knows a branch that has seen things
— the 3 a.m. commits, the commented-out crimes, the merge that
should never be spoken of. A polite rebase would preserve that
history for the whole team to read on Monday. The force-push is
framed as witness protection, which is both the confession and
the joke. Friday timing makes it worse, and the line knows it.
"""
import os

LINE = "I force-pushed to main on Friday because the branch had seen things, and rebasing it politely would have left witnesses."
# Gate from the competition rules: entry.txt, 1-200 characters.
GATE = 200


def write_entry(line, out_dir):
    """Refuse anything over gate, otherwise write entry.txt."""
    text = line.strip()
    if not text:
        raise ValueError("line is empty")
    if len(text) > GATE:
        raise ValueError("line is over the 200-character gate")
    os.makedirs(out_dir, exist_ok=True)
    destination = os.path.join(out_dir, "entry.txt")
    with open(destination, "w", encoding="utf-8") as out:
        out.write(text)
    return destination


def main():
    write_entry(LINE, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
