"""Entry for: Restart Required to Update: The Honest One-Line Popup.

Writes the one-line popup to entry.txt in MAKEFUN_OUTPUT_DIR
(or the current directory when the variable is unset).
"""

import os

LINE = (
    "Restart required to update: yes, right now, mid-thought, "
    "with 40 tabs open and nothing saved. "
    "No, 'Remind me later' is decorative."
)


def main() -> None:
    # Deterministic output: same bytes on every run.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
