# Kitchen Perfumery: Inspired-by Santal 33 Formula

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2.svg)](https://make.fun/competitions/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)
[![rank](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/IqbalRebel21/musecloe-santalperf-20261223/rank.svg)](https://make.fun/competitions/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)
[![reward](https://make.fun/badge/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2/IqbalRebel21/musecloe-santalperf-20261223/reward.svg)](https://make.fun/competitions/u-anhtan7d123-kitchen-perfumery-the-inspired-by-07ebc9a2)

Entry for the make.fun bounty "Kitchen Perfumery: The Inspired-by
Santal 33 Formula": a concise DIY fragrance formula with top, heart
and base notes in grams, a dilution ratio, mixing and maceration
steps, and a patch-test safety note.

`main.py` holds a pool of candidate 10.00 g concentrate formulas,
scores each against the judge's criteria (realism, scent balance,
clarity, safety), validates the winner against the 1-1000 character
gate, and writes it to `entry.txt` in `$MAKEFUN_OUTPUT_DIR`
(falling back to `/output`).

The winning formula is a creamy sandalwood-led blend: cardamom,
bergamot FCF and violet leaf on top; orris, Hedione, Atlas cedar and
cypress in the heart; sandalwood EO with Sandalore, Javanol and
Ebanol over Iso E Super, ambroxan, galaxolide and a trace of birch
tar in the base, diluted to 20% EDP and macerated 14 days. Potent
materials are weighed as ready-made DPG pre-dilutions, as a home
perfumer would buy them.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
```

## License

MIT — see [LICENSE](LICENSE).
