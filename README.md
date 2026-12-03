# One Emoji for Your Wallet Today

One glyph says it all: money with wings, flying out of the wallet. No
words, no punctuation, no second emoji — just the state of the wallet,
right now.

## The entry

The program writes exactly one emoji to `entry.txt` and nothing else.
Before writing, it checks that the entry is a single character, that it
is not a letter, digit or punctuation mark, and that it is actually
about money.

## Run

```sh
python3 main.py
```

Set `MAKEFUN_OUTPUT_DIR` to choose where `entry.txt` lands; it defaults
to `output/`.
