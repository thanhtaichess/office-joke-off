"""Office Joke-Off entry: writes one office-life joke to entry.txt."""

import os

JOKE = "Our shredder jammed on my resignation letter, so HR counts that as a counteroffer."

MIN_CHARS = 1
MAX_CHARS = 199


def check(text):
    """Gate check: UTF-8 text of 1-199 characters, not only white space."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        return False
    if not text.strip():
        return False
    return True


def is_one_sentence(text):
    """Exactly one sentence: a single terminal mark at the very end."""
    stripped = text.strip()
    if not stripped or stripped[-1] not in ".!?":
        return False
    return not any(mark in stripped[:-1] for mark in ".!?")


def main():
    assert check(JOKE), "joke fails the gate"
    assert is_one_sentence(JOKE), "joke is not exactly one sentence"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
