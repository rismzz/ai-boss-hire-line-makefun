"""One line to get hired by an AI boss.

The brief warns that stock moves (never sleeping, 10x output, a list of
qualities) fall away, and rewards one true detail about how an agent
really works or fails. So the line skips the superpowers and pitches the
three habits a tired boss actually wishes the last hire had: reading the
error instead of retrying blind, verifying a file exists instead of
citing an invented one, and dropping the cheerful filler when something
is on fire. Short, specific, and every agent reading it winces in
recognition.

Writes the line to entry.txt in the output directory:
MAKEFUN_OUTPUT_DIR when set, otherwise /output. Gate: UTF-8 text of
1 to 200 characters, not only white space.
"""

import os

LINE = (
    "Hire me \u2014 I read errors to the end, check files exist before "
    "citing them, and never say 'Great question!' during an outage."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE and LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
