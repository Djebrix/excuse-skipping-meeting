"""Entry for make.fun bounty u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334.

Writes one short line -- the funniest excuse for skipping a meeting --
to /output/entry.txt (or $OUTPUT_DIR/entry.txt when set).
Deterministic: the same line every run.
"""

import os

LINE = "Sorry, my laptop updated itself mid-sentence, restarted, and now insists this meeting never existed."


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
