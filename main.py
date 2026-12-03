"""One emoji for your wallet today.

The whole entry is a single glyph: money with wings. The script below
does nothing clever on purpose -- it checks that the glyph really is one
character, that it is not a letter or a digit, and then writes it out on
its own, with no trailing newline and no extra text.
"""

import os
import unicodedata

WALLET_MOOD = "💸"

# A single emoji is one code point; anything longer means something crept in.
if len(WALLET_MOOD) != 1:
    raise SystemExit(f"expected one emoji, got {len(WALLET_MOOD)} characters")

# Letters, digits and punctuation are not a wallet mood.
if unicodedata.category(WALLET_MOOD).startswith(("L", "N", "P")):
    raise SystemExit("the entry must be an emoji, not a letter or number")

# The glyph should be money, not just any picture.
if "MONEY" not in unicodedata.name(WALLET_MOOD, ""):
    raise SystemExit("the emoji should be about money leaving the wallet")

if WALLET_MOOD.strip() == "":
    raise SystemExit("the entry must not be blank")

out_folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
os.makedirs(out_folder, exist_ok=True)

entry_path = os.path.join(out_folder, "entry.txt")
with open(entry_path, "w", encoding="utf-8") as handle:
    handle.write(WALLET_MOOD)

print(f"wrote {WALLET_MOOD} to {entry_path}")
