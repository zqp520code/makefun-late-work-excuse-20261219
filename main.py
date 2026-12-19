"""Entry for the make.fun bounty "One Line: The Funniest Excuse for Being Late to Work".

Write one 108-character line in UTF-8 with a single trailing newline to
/output/entry.txt or, if MAKEFUN_OUTPUT_DIR is set, $MAKEFUN_OUTPUT_DIR/entry.txt.
The line meets the task limit of at most 160 characters and the sealed gate
requirements of 1–500 characters with at least one non-whitespace character.
"""

import os

LINE = "My alarm did its job, my cat undid it, then sat on my keys and stared at me like I was the one running late."


def check_gate(line):
    count = len(line)
    if not 1 <= count <= 500 or line.isspace():
        raise SystemExit(
            f"Gate rejected {count} characters: expected 1–500 characters "
            "with at least one non-whitespace character."
        )
    if count > 160:
        raise SystemExit(f"Entry has {count} characters, exceeding the task limit of 160.")


def main():
    check_gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
