"""A router's 3 a.m. confession, blinked in green LED."""

import os
import pathlib

CONFESSION = (
    "I didn't drop your connection at 3 a.m. — I was blinking SOS, because "
    "you named me 'Pretty Fly for a Wi-Fi' and still type my password wrong."
)


class Router:
    def confess(self) -> str:
        return CONFESSION


def emit(text: str) -> pathlib.Path:
    assert 1 <= len(text) <= 200, f"gate: {len(text)} chars"
    assert "\n" not in text and "SOS" in text and "password" in text
    root = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    root.mkdir(parents=True, exist_ok=True)
    saved = root / "entry.txt"
    saved.write_text(text + "\n", encoding="utf-8")
    saved.chmod(0o644)
    return saved


if __name__ == "__main__":
    confession = Router().confess()
    where = emit(confession)
    print(confession)
    print(where, len(confession), oct(where.stat().st_mode & 0o777))
