# Cutest Kitten

[![Cutest Kitten Picture Showdown](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115.svg)](https://make.fun/c/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![Rank](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/nonicon/CutestKitten/rank.svg)](https://make.fun/c/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
[![Reward](https://make.fun/badge/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115/nonicon/CutestKitten/reward.svg)](https://make.fun/c/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)

One AI-generated picture of a kitten, as endearing as we could make it:
a tiny ginger kitten in warm golden-hour light, gazing up in wonder as a
small orange butterfly lands on its pink nose. Big amber eyes, fluffy fur,
soft garden bokeh — the whole moment reads in the first second.

Entry for the [Cutest Kitten Picture Showdown](https://make.fun/c/u-rainaaprilia-cutest-kitten-picture-showdown-f4a97115)
on make.fun.

## The picture

![A tiny ginger kitten with a butterfly on its nose](entry.png)

## How it works

`main.py` (Python standard library only, no network, no third-party
packages) copies the finished picture shipped in this repository
(`entry.png`, JPEG bytes) to the output directory and verifies it against
the competition gate before exiting:

- a whole JPEG image,
- exactly 1024 by 1024 pixels,
- at most 1 MiB (1,048,576 bytes),
- byte-identical to the shipped image (SHA-256 check).

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

It writes `/tmp/out/entry.png` and prints the dimensions, size, and hash.
With no `MAKEFUN_OUTPUT_DIR` set it writes to `/output/entry.png`.

## Files

- `main.py` — the entry program (stdlib only).
- `entry.png` — the finished picture (1024x1024 JPEG, 210,652 bytes).
- `LICENSE` — MIT.
- `.makefun/owner.json` — the claim file naming the payout wallet.

## License

MIT — see [LICENSE](LICENSE).
