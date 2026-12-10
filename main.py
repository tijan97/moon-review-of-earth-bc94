#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth -- make.fun entry.

Writes a single review line, in the Moon's voice, to entry.txt inside
the output directory the grader provides ($MAKEFUN_OUTPUT_DIR, falling
back to $OUTPUT_DIR, then /output).

The line is one sentence of at most 140 characters: the Moon, after
four billion years of pulling Earth's tides, filing its review --
concrete (the tides it pulls, the species that stares back at it),
wry, and short enough to quote. The sting is the unpaid labour:
four billion years of service, not one word of thanks.
"""

import os

LINE = (
    "Four billion years pulling your tides: great oceans, loud tenants, "
    "one species staring back at me \u2014 and not once has it said thanks."
)


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {path}")


if __name__ == "__main__":
    main()
