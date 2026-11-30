#!/usr/bin/env python3
"""One Word for Monday — writes the replacement name to /output/entry.txt.

The word is "Mondia": a proper-name reading of Monday (Mon- root kept, bright
-ia ending), easy to say out loud, memorable after hearing it once, brisk
rather than gloomy, and it slides into ordinary sentences wherever "Monday"
would go ("See you on Mondia", "Mondia morning").
"""

import os
import stat

WORD = "Mondia"


def main() -> None:
    # Prefer the grader-owned /output directory; fall back to a local
    # ./output directory when running outside the sandbox.
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)
    # Leave the file readable by every user (the grader collects outputs as
    # another user). Only chmod the file this program created — never /output.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
