#!/usr/bin/env python3
"""Fortune in One Breath: one-sentence fortune for a person living in 2026.

Writes one sentence (1-80 chars) to /output/entry.txt.
Fortune: attention is the one feed that never refreshes — spend it
where it grows. Wise, memorable, about screens and speed in 2026,
generous counsel rather than a scolding.
"""
import os

LINE = (
    "Your attention is the only feed that never refreshes "
    "\u2014 spend it where it grows."
)


def main():
    text = LINE
    assert 1 <= len(text) <= 80, f"line is {len(text)} chars, must be 1-80"
    assert text.strip(), "line must not be only whitespace"
    # Self-check: one sentence, wise and memorable, about 2026 screens,
    # generous counsel — not a scolding or a slogan.
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    assert "!" not in text and "?" not in text, "fortune tone: no shout, no question"
    assert "attention" in text and "feed" in text, "must speak to 2026 screens"
    assert " \u2014 " in text, "turn must pivot on the em-dash"
    assert "spend it where it grows" in text, "must end on generous counsel"
    assert not text.startswith(("Stop ", "Don't ", "Never ", "Quit ")), \
        "counsel, not a scolding"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
