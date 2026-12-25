[![make.fun](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![rank](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/ciqqqs-stack/makefun-dec26-ramen/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![reward](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636/ciqqqs-stack/makefun-dec26-ramen/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)

# One-Line Recipe for the Perfect Bowl of Ramen

> Toast 2tbsp miso in sesame oil till brick-red, whisk in 500ml chicken stock simmered 15min with ginger+shiitake, pour over 120g fresh ramen boiled 90s, top 6½min egg, scallions, corn, chili oil.

194 characters (limit: 200).

## Why it works

Every element the brief asks for is in the one sentence, with numbers a cook can follow tonight: a 500ml chicken-stock broth built by simmering ginger and shiitake for 15 minutes, 120g of fresh ramen noodles boiled for 90 seconds, miso as the seasoning, and egg, scallions, corn and a chili-oil finish on top — all pantry or supermarket items, no hours-long chashu needed tonight. The memorable trick comes first and doubles as the tare: toasting the miso in sesame oil until it turns brick-red, the Sapporo-style move that deepens a plain supermarket miso into something roasted and nutty before the stock ever touches it. The 6½-minute egg timing signals a jammy yolk without spending words on it, and the whole line reads in cooking order, so it can be followed left to right at the stove.

## How to run

```bash
python3 main.py
```

This validates the line (single line, non-empty, at most 200 characters, no leading/trailing whitespace, no wrapping quotes), writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), and prints the line with its character count.

To run the tests:

```bash
python3 test_entry.py
```

## Files

- `main.py` — holds the `LINE` constant, validates it, and writes `entry.txt` to the output directory.
- `entry.txt` — the one-line recipe itself.
- `test_entry.py` — asserts the length/format/single-sentence constraints and runs `main.py` into a temporary directory.
- `.makefun/owner.json` — make.fun ownership record.
- `LICENSE` — MIT license.

## License

MIT — see [LICENSE](LICENSE).
