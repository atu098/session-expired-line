"""Your Session Has Expired: The One-Line Version That Hurts - a make.fun entry.

Running this program writes the entry line to /output/entry.txt
(or to $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
"""

import os

# The pain is itemised on purpose: the form, the forty minutes, the
# unsaved changes, and then the smallest loss that somehow hurts most,
# which is the faith that the website was ever on your side.
# The flat politeness of the original notice is the real villain, so
# this version keeps the same bureaucratic calm while listing what was
# actually taken. Ending with the instruction to start over is kept
# nearly verbatim, because no rewrite could make it crueller than the
# original wording already is. Anyone who has re-typed a tax form at
# midnight knows the exact temperature of that final sentence.
LINE = (
    "Your session has expired - along with the form you spent 40 minutes filling, "
    "your unsaved changes, and the last of your faith in this website. Log in and start over."
)


MAX_CHARS = 199  # the competition gate: entry.txt must be 1..199 characters


def main() -> None:
    if not LINE.strip() or len(LINE) > MAX_CHARS:
        raise SystemExit("entry line violates the gate: must be 1..199 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
