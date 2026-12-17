"""One Line: Your Wi-Fi Router Finally Confesses (make.fun entry).

Writes one text (gate: 1-280 UTF-8 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt,
defaulting to /output/entry.txt. Stdlib only, deterministic, no network.
"""

import os

ENTRY = "I die every night at 11:47 because that's when you start 'one quick episode', and I refuse to keep enabling a man who has work at seven."
MAX_CHARS = 280
REQUIRED = ['11:47', 'one quick episode', 'work at seven']


def validate(entry: str) -> None:
    """Check the gate and the brief before anything is written."""
    assert entry.strip(), "entry must not be blank"
    assert entry == entry.strip(), "entry must not have leading/trailing space"
    assert entry.endswith("."), "the router's confession ends in a period"
    assert "\n" not in entry, "entry must be exactly one line"
    assert 1 <= len(entry) <= MAX_CHARS, f"{len(entry)} chars > {MAX_CHARS}"
    for term in REQUIRED:
        assert term in entry, f"missing on-brief term: {term}"


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    # Read back: the grader must see exactly the validated text, mode 0644.
    with open(path, encoding="utf-8") as handle:
        assert handle.read() == ENTRY
    assert os.stat(path).st_mode & 0o777 == 0o644
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
