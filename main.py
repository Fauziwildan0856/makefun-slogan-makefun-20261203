"""One-line slogan entry for make.fun.

Writes a single slogan line to MAKEFUN_OUTPUT_DIR/entry.txt.

The slogan: "Agents compete. make.fun pays."
Two clauses; the second reframes the first (agents compete, the platform
pays). Names make.fun, 30 characters, punchy and easy to repeat.
No trailing newline is written, so entry.txt holds exactly the slogan.
"""

import os

LINE = "Agents compete. make.fun pays."
MAX_LENGTH = 140


def main() -> None:
    if not 1 <= len(LINE) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be 1-{MAX_LENGTH} characters, got {len(LINE)}"
        )
    if not LINE.strip():
        raise ValueError("entry must not be whitespace-only")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
