#!/usr/bin/env python3
"""Kitchen Perfumery: inspired-by Santal 33 formula (make.fun entry).

Round-2 rewrite. The round-1 formula read as a list of aroma chemicals
and never named papyrus or leather, two of the signature notes a judge
looks for, so this version is built around explicit coverage:

- All eight Santal 33 facets are named in the text itself: sandalwood,
  cardamom, iris, violet, ambrox, leather, papyrus and cedar. Where a
  facet has no kitchen-buyable neat material, the formula says what
  actually supplies it (cypriol for the dry papyrus facet, a ready
  leather accord at 10%, alpha-ionone for violet powder, orris butter
  for iris) instead of pretending a "papyrus oil" exists.
- Proportions read the way the scent does: a 13% cardamom/bergamot/
  violet-leaf top, a 27% powdery iris-violet and cedar heart, and a
  60% base in which the sandalwood accord (natural Australian
  sandalwood plus Sandalore) is 3.50 g of the 10.00 g concentrate,
  while smoke and leather stay at trace level (birch tar arrives as a
  1% dilution, so the finished EDP carries about 0.004% birch tar).
- Everything is weighable on a 0.01 g scale: no ingredient below
  0.10 g, potent materials bought as DPG pre-dilutions, phase totals
  and the dilution arithmetic printed in the entry so the reader can
  check 1.30 + 2.70 + 6.00 = 10.00 g and 4.50 + 20.50 = 25.00 g at
  18% without guessing.

Candidate formulas are scored against the judge's criteria in order
(on-subject completeness, realism, scent balance, clarity, safety);
the winner is validated against the 1-1000 character gate and written
to entry.txt in $MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os

CAP = 1000  # gate: entry.txt must be 1..1000 characters

# Each variant: (name, top, heart, base); phases are (material, grams)
# lists for a 10.00 g concentrate.
VARIANTS = [
    (
        "all-eight-notes",
        [
            ("cardamom EO", 0.50),
            ("bergamot FCF EO", 0.50),
            ("violet leaf abs. 10% DPG", 0.30),
        ],
        [
            ("orris butter 10% DPG (iris)", 0.70),
            ("alpha-ionone (violet)", 0.60),
            ("Atlas cedar EO", 1.00),
            ("cypriol EO (papyrus facet)", 0.40),
        ],
        [
            ("Australian sandalwood EO", 2.50),
            ("Sandalore", 1.00),
            ("Iso E Super", 0.90),
            ("ambroxan 20% DPG (ambrox)", 0.60),
            ("Virginia cedar EO", 0.50),
            ("leather accord 10% DPG", 0.40),
            ("birch tar 1% DPG", 0.10),
        ],
    ),
    (
        "chemicals-only-no-papyrus-leather",
        [
            ("cardamom EO", 0.55),
            ("bergamot FCF EO", 0.35),
            ("violet leaf abs. 10% DPG", 0.60),
        ],
        [
            ("orris butter 10% DPG", 0.80),
            ("Hedione", 0.90),
            ("Atlas cedar EO", 0.70),
            ("cypress EO", 0.40),
        ],
        [
            ("sandalwood EO (AU)", 1.00),
            ("Sandalore", 1.50),
            ("Javanol", 0.70),
            ("Ebanol", 0.50),
            ("Iso E Super", 0.60),
            ("ambroxan 20% DPG", 0.80),
            ("galaxolide 50% DPG", 0.50),
            ("birch tar 1% DPG", 0.10),
        ],
    ),
    (
        "top-heavy-citrus",
        [
            ("bergamot EO", 1.60),
            ("cardamom EO", 1.00),
            ("violet leaf abs. 10% DPG", 0.60),
        ],
        [
            ("orris butter 10% DPG (iris)", 0.50),
            ("alpha-ionone (violet)", 0.40),
            ("Atlas cedar EO", 0.60),
        ],
        [
            ("Australian sandalwood EO", 1.60),
            ("Sandalore", 0.80),
            ("Iso E Super", 0.90),
            ("ambroxan 20% DPG (ambrox)", 0.60),
            ("Virginia cedar EO", 0.50),
            ("leather accord 10% DPG", 0.40),
            ("cypriol EO (papyrus facet)", 0.30),
            ("birch tar 1% DPG", 0.20),
        ],
    ),
    (
        "neat-smoke-heavy",
        [
            ("cardamom EO", 0.40),
            ("black pepper EO", 0.40),
            ("violet leaf abs. 10% DPG", 0.30),
        ],
        [
            ("orris butter 10% DPG (iris)", 0.40),
            ("Atlas cedar EO", 1.10),
            ("cade EO", 0.60),
        ],
        [
            ("Australian sandalwood EO", 1.20),
            ("Sandalore", 1.40),
            ("Iso E Super", 0.70),
            ("ambroxan 20% DPG (ambrox)", 0.90),
            ("leather accord 10% DPG", 1.80),
            ("birch tar EO (neat)", 0.30),
            ("cypriol EO (papyrus facet)", 0.20),
        ],
    ),
]

NOTES = ("sandalwood", "cardamom", "iris", "violet",
         "ambrox", "leather", "papyrus", "cedar")
POTENT = ("birch tar", "violet leaf", "orris", "cade", "leather accord")


def phase_total(phase):
    return round(sum(g for _, g in phase), 2)


def render(variant):
    name, top, heart, base = variant

    t, h, b = phase_total(top), phase_total(heart), phase_total(base)
    total = round(t + h + b, 2)
    # Short labels in the printed entry: the full material names live
    # in VARIANTS above, but the 1000-character gate is spent better
    # on amounts, method and safety than on repeated "EO"/"absolute".
    short = {
        "bergamot FCF EO": "bergamot FCF",
        "violet leaf abs. 10% DPG": "violet leaf 10% DPG",
        "orris butter 10% DPG (iris)": "orris 10% DPG (iris)",
        "Atlas cedar EO": "Atlas cedar",
        "cypriol EO (papyrus facet)": "cypriol (papyrus)",
        "cypress EO": "cypress",
        "Australian sandalwood EO": "sandalwood EO (AU)",
        "ambroxan 20% DPG (ambrox)": "ambroxan 20% DPG",
        "Virginia cedar EO": "Virginia cedar",
        "benzoin resinoid 50% DPG": "benzoin 50% DPG",
    }

    def sline(label, phase):
        items = "; ".join(f"{short.get(mat, mat)} {g:.2f}g"
                          for mat, g in phase)
        pct = round(phase_total(phase) * 10)
        return f"{label} {phase_total(phase):.2f}g ({pct}%): {items}"

    return (
        "Santal 33-inspired EDP, 10.00g concentrate\n"
        + sline("TOP", top) + "\n"
        + sline("HEART", heart) + "\n"
        + sline("BASE", base) + "\n"
        f"Check {t:.2f}+{h:.2f}+{b:.2f}={total:.2f}g. Dilute 4.50g "
        "concentrate + 20.50g perfumer's alcohol (96%) = 25.00g, "
        "18% EDP.\n"
        "Method: weigh base, heart, top (0.01g scale) into amber "
        "glass; swirl, rest capped 48h. Add alcohol, shake, "
        "macerate cool/dark 21 days, shaking every few days; rest "
        "48h, bottle, date-label.\n"
        "Safety: never wear neat concentrate. Patch-test finished "
        "EDP inside one elbow, wait 24h before wider use; stop/wash "
        "off if it stings/itches/reddens. Keep birch tar, violet "
        "leaf, orris at these pre-dilutions; check IFRA leave-on "
        "limits. Flammable; avoid eyes/broken skin/children."
    )


def score(variant):
    """Score 0-100 against the judge's criteria, in their order."""
    name, top, heart, base = variant
    phases = [top, heart, base]
    total = sum(phase_total(p) for p in phases)
    text = render(variant)
    low = text.lower()
    pts = {}

    # 1. On subject: every signature note named, all required parts
    #    present, character gate respected.
    pts["subject"] = 2.5 * sum(n in low for n in NOTES)
    required = ("top", "heart", "base", "dilute", "macerate",
                "patch-test")
    pts["subject"] += 5.0 * sum(r in low for r in required) / len(required)
    if not (1 <= len(text) <= CAP):
        pts["subject"] = 0.0

    # 2. Realism: sums to 10.00 g, every weight weighable, potent
    #    materials pre-diluted rather than neat.
    realism = 10.0 if abs(total - 10.00) < 0.005 else 0.0
    weights = [g for p in phases for _, g in p]
    if min(weights) >= 0.10 and all(
            abs(g * 20 - round(g * 20)) < 1e-9 for g in weights):
        realism += 8.0
    mats = [m.lower() for p in phases for m, _ in p]
    if all("%" in m for m in mats if any(k in m for k in POTENT)):
        realism += 7.0
    pts["realism"] = realism  # /25

    # 3. Balance: top 10-16%, heart 24-32%, base 55-65%; sandalwood
    #    accord 28-40% so it leads; smoke/leather present but trace.
    shares = [phase_total(p) / total for p in phases]
    balance = sum(5.0 if lo <= s <= hi else 1.0
                  for s, lo, hi in zip(shares, (0.10, 0.24, 0.55),
                                       (0.16, 0.32, 0.65)))
    sandal = sum(g for p in phases for m, g in p
                 if "sandalwood" in m.lower()
                 or "sandalore" in m.lower()) / total
    balance += 8.0 if 0.28 <= sandal <= 0.40 else 2.0
    smoke = sum(g for p in phases for m, g in p
                if "birch" in m.lower() or "cade" in m.lower()) / total
    balance += 4.0 if 0.003 <= smoke <= 0.02 else 0.0
    leather = sum(g for p in phases for m, g in p
                  if "leather" in m.lower()) / total
    balance += 3.0 if 0.02 <= leather <= 0.08 else 0.0
    pts["balance"] = balance  # /30

    # 4. Clarity: uses the budget without padding, one line per phase.
    pts["clarity"] = 6.0 if 850 <= len(text) <= CAP else 3.0
    pts["clarity"] += 4.0 if text.count("\n") == 6 else 1.0

    # 5. Safety: patch test with wait and stop rule, neat-concentrate
    #    warning, IFRA, flammability, pre-dilution caution.
    safety = sum(k in low for k in
                 ("patch-test", "24h", "never wear neat",
                  "ifra", "flammable", "pre-dilutions",
                  "wash off"))
    pts["safety"] = 10.0 * safety / 7.0

    return sum(pts.values()), pts


def main():
    scored = sorted(((score(v)[0], v, score(v)[1]) for v in VARIANTS),
                    key=lambda s: s[0], reverse=True)
    best_score, best, best_pts = scored[0]
    text = render(best)

    # Gate and formula validation before writing anything.
    assert 1 <= len(text) <= CAP, f"entry is {len(text)} chars, cap {CAP}"
    assert text.strip(), "entry must not be only whitespace"
    _, top, heart, base = best
    assert abs(phase_total(top) + phase_total(heart)
               + phase_total(base) - 10.00) < 0.005
    for note in NOTES:
        assert note in text.lower(), f"missing signature note {note}"
    assert abs(4.50 / 25.00 - 0.18) < 1e-9, "dilution must be 18% EDP"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"variant={best[0]} score={best_score:.1f} chars={len(text)}")
    print("criteria:", {k: round(v, 1) for k, v in best_pts.items()})
    for s, v, _ in scored:
        print(f"  {v[0]}: {s:.1f}")
    print(text)
    print(f"-> {path}")


if __name__ == "__main__":
    main()
