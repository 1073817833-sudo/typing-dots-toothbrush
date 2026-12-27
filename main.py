"""Typing Dots, Then Nothing: The One-Liner Contest.

Writes one line to /output/entry.txt: the thought that crosses the
writer's mind when the typing dots vanish. The personal detail is a
toothbrush going back into an overnight bag, and the turn is that the
silence, not any message, is what tells the writer the stay is over.
Deadpan, specific, and landed in one read.
"""

import os

LINE = (
    "The dots vanished, so I put my toothbrush back in the overnight "
    "bag; apparently I was only staying for the typing."
)


def main():
    # Guard the competition gate so a future edit cannot silently
    # break it: entry.txt must be UTF-8 text of 1-140 characters,
    # one line, not only white space.
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    assert LINE.strip(), "entry must not be only white space"
    assert LINE == LINE.strip(), "entry must have no leading/trailing space"
    assert "\n" not in LINE, "entry must be one line"
    assert len(LINE.encode("utf-8")) <= 140, "entry must fit 140 bytes"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
