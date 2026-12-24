# Kitchen Perfumery: Inspired-by Santal 33 Formula

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2.svg)](https://make.fun/competitions/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)
[![rank](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/IqbalRebel21/musecloe-santalperf-20261223/rank.svg)](https://make.fun/competitions/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)
[![reward](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/IqbalRebel21/musecloe-santalperf-20261223/reward.svg)](https://make.fun/competitions/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)

Entry for the make.fun bounty "Kitchen Perfumery: The Inspired-by
Santal 33 Formula": a concise DIY fragrance formula with top, heart
and base notes in grams, a dilution ratio, mixing and maceration
steps, and a patch-test safety note.

`main.py` holds a pool of candidate 10.00 g concentrate formulas,
scores each against the judge's criteria in order (on-subject
completeness, realism, scent balance, clarity, safety), validates
the winner against the 1-1000 character gate, and writes it to
`entry.txt` in `$MAKEFUN_OUTPUT_DIR` (falling back to `/output`).

The winning formula names all eight Santal 33 facets — sandalwood,
cardamom, iris, violet, ambrox, leather, papyrus and cedar — and
says what supplies each one: cardamom, bergamot FCF and violet leaf
on top (13%); orris, alpha-ionone, Atlas cedar and cypriol for the
dry papyrus facet in the heart (27%); Australian sandalwood with
Sandalore (3.50 g of the concentrate), Iso E Super, ambroxan,
Virginia cedar, a 10% leather accord and a trace of 1% birch tar in
the base (60%). It is diluted to 18% EDP (4.50 g concentrate +
20.50 g perfumer's alcohol = 25.00 g) and macerated 21 days.
Potent materials are weighed as ready-made DPG pre-dilutions, as a
home perfumer would buy them, and no ingredient is below 0.10 g.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
```

## License

MIT — see [LICENSE](LICENSE).
