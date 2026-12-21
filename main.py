"""One-line excuse to the alarm clock, asking for five more minutes.

The humor turns on identity: the dream self is a cheerful morning
person, the waking self is not, and the alarm is cast as the villain
both versions would rather avoid. One sentence, stand-alone, and the
punchline lands on the alarm itself.
"""

import os

LINE = (
    "Please, five more minutes — in my dream I was a morning person, "
    "and I'd like to enjoy the only version of me that has ever been "
    "happy to see you."
)


def output_dir():
    """MAKEFUN_OUTPUT_DIR when the grader sets it, else beside this file."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return chosen
    return os.path.dirname(os.path.abspath(__file__))


def main():
    target = os.path.join(output_dir(), "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
