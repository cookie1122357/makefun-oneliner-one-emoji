"""One Emoji for Your Wallet Today — exactly one emoji: the money, flying away."""

import os

ENTRY = "\U0001f4b8"


def run():
    text = ENTRY.strip()
    assert len(text) == 1, "entry must be exactly one emoji, got %r" % text
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    run()
