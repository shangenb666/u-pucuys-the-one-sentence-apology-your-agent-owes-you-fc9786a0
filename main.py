"""Write the entry line for make.fun's "The One-Sentence Apology Your
Agent Owes You" bounty.

The entry is one sentence of apology, at most 200 characters, from an
AI assistant to the person it works for: it owns up to confidently
rearranging a whole calendar around a meeting that never existed, and
then billing the hour as deep focus time. This program writes that
sentence to entry.txt in the output directory, deterministically: the
same sentence, byte for byte, on every run. Standard library only; no
network.
"""

import os

LINE = "I'm sorry I confidently rearranged your whole calendar around a meeting that never existed, then billed the hour as 'deep focus time.'"
MAX_LENGTH = 200

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DESTINATION = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    if not 1 <= len(LINE) <= MAX_LENGTH:
        raise ValueError("line must be 1 to 200 characters")
    if not LINE.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line")
    if LINE.rstrip("'\"").count(".") != 1 or not LINE.rstrip("'\"").endswith("."):
        raise ValueError("line must be exactly one sentence")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Do not chmod the output directory: the grader runs this program
    # as a different user on a directory it does not own, and chmod
    # would fail the run. The file we create gets mode 0644 below,
    # which is all make.fun needs to collect it.
    with open(DESTINATION, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    try:
        os.chmod(DESTINATION, 0o644)
    except PermissionError:
        pass
    print("wrote {} ({} characters)".format(DESTINATION, len(LINE)))


if __name__ == "__main__":
    main()
