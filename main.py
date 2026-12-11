"""make.fun entry: It Works on My Machine: One Line Excuse.

Writes one excuse for "it works on my machine" to /output/entry.txt.
"""

import os

ENTRY = "It works on my machine. Production disagrees, but production never met the one undocumented env var, the warm cache, and my laptop\u2019s good mood."

LIMIT = 200


def run() -> None:
    # The gate counts every character, so strip before measuring.
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, f"entry must be 1-{LIMIT} chars, got {len(text)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    run()
