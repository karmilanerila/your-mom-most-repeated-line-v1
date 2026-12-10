"""Your Mom's Most Repeated Line -- entry program.

Writes one line to /output/entry.txt: the sentence Mom has repeated
ten thousand times, word for word the way she says it.

Standard library only. No network, no randomness, no environment
secrets: the line is a constant in this file, so every run writes
the exact same bytes.
"""

import os

MIN_CHARS = 1
MAX_CHARS = 200

LINE = "Magrib itu batasnya, Nak — bukan pas Ibu sudah berdiri di pagar sambil pegang sendok."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    data = LINE.encode("utf-8")
    # Sealed gate: UTF-8 text of 1 to 200 characters, not only whitespace.
    if not MIN_CHARS <= len(LINE) <= MAX_CHARS or not LINE.strip():
        raise ValueError("entry line must be 1-200 non-blank characters")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
