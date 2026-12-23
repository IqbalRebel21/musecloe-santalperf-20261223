#!/usr/bin/env python3
"""Kitchen Perfumery: inspired-by Santal 33 formula (make.fun entry).

Builds several candidate 10.00 g concentrate formulas, scores each one
against the judge's published criteria (realism, scent balance, clarity,
safety), validates the winner against the 1-1000 character gate, and
writes it to entry.txt.

Design notes for the winning style of formula:
- Santal 33 reads as creamy sandalwood first, with cardamom on top,
  powdery iris/violet in the heart, and dry cedar/papyrus, ambrox,
  a whisper of smoke and leather underneath. The base therefore carries
  the largest share and the sandalwood accord alone is over a third of
  the concentrate, while the smoky/leathery material stays a trace.
- Potent or restricted materials (violet leaf absolute, orris butter,
  birch tar, ambroxan, galaxolide) are weighed as ready-made dilutions
  in DPG, the way home perfumers actually buy and weigh them, so no
  ingredient asks for an unweighable 0.01 g of neat material.
- Every gram figure is a multiple of 0.05 g, readable on a 0.01 g
  kitchen/jewellery scale, and the three phases sum to exactly 10.00 g.
"""

import os

CAP = 1000  # gate: entry.txt must be 1..1000 characters

# Each variant: (name, top, heart, base) where each phase is a list of
# (material, grams). All variants are 10.00 g of concentrate.
VARIANTS = [
    (
        "creamy-sandalwood",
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
            ("Ambroxan 20% DPG", 0.80),
            ("galaxolide 50% DPG", 0.50),
            ("birch tar 1% DPG", 0.10),
        ],
    ),
    (
        "essential-oils-only",
        [
            ("cardamom EO", 0.70),
            ("bergamot EO", 0.60),
            ("violet leaf abs. 10% in DPG", 0.40),
        ],
        [
            ("orris butter 10% in DPG", 0.60),
            ("Atlas cedarwood EO", 1.20),
            ("cypress EO", 0.60),
        ],
        [
            ("Australian sandalwood EO", 2.40),
            ("Virginia cedarwood EO", 1.40),
            ("vetiver EO", 0.70),
            ("benzoin resinoid 50% in DPG", 0.80),
            ("labdanum abs. 10% in DPG", 0.60),
        ],
    ),
    (
        "smoky-leather-heavy",
        [
            ("cardamom EO", 0.40),
            ("black pepper EO", 0.40),
            ("violet leaf abs. 10% in DPG", 0.30),
        ],
        [
            ("orris butter 10% in DPG", 0.40),
            ("Atlas cedarwood EO", 1.10),
            ("cade EO", 0.60),
        ],
        [
            ("Australian sandalwood EO", 1.20),
            ("Sandalore", 1.40),
            ("Javanol", 0.50),
            ("Iso E Super", 0.70),
            ("Ambroxan 20% in DPG", 0.90),
            ("birch tar EO (neat)", 0.30),
            ("leather accord", 1.80),
        ],
    ),
    (
        "powdery-iris-violet",
        [
            ("bergamot FCF EO", 0.60),
            ("violet leaf abs. 10% in DPG", 1.00),
            ("cardamom EO", 0.30),
        ],
        [
            ("orris butter 10% in DPG", 1.60),
            ("Hedione", 1.20),
            ("Atlas cedarwood EO", 0.40),
        ],
        [
            ("Australian sandalwood EO", 0.90),
            ("Sandalore", 1.10),
            ("Ebanol", 0.40),
            ("Iso E Super", 0.90),
            ("Ambroxan 20% in DPG", 0.60),
            ("galaxolide 50% in DPG", 1.00),
        ],
    ),
]

SANDALWOOD = ("sandalwood", "sandalore", "javanol", "ebanol")
POTENT = ("birch tar", "violet leaf", "orris", "cade", "labdanum")


def phase_total(phase):
    return round(sum(g for _, g in phase), 2)


def render(variant):
    name, top, heart, base = variant
    def line(label, phase):
        items = "; ".join(f"{mat} {g:.2f}g" for mat, g in phase)
        return f"{label} ({phase_total(phase):.2f}g): {items}"
    t, h, b = phase_total(top), phase_total(heart), phase_total(base)
    total = round(t + h + b, 2)
    return (
        "Santal 33-inspired EDP - 10.00g concentrate\n"
        + line("TOP", top) + "\n"
        + line("HEART", heart) + "\n"
        + line("BASE", base) + "\n"
        f"Total {t:.2f}+{h:.2f}+{b:.2f}={total:.2f}g. "
        "Dilution: 6.00g concentrate + 24.00g perfumer's alcohol "
        "(96% ethanol) = 30.00g, 20% EDP.\n"
        "Method: on a 0.01g scale weigh base, then heart, then top "
        "into amber glass; stir in the alcohol, cap, shake. Macerate "
        "cool/dark 14 days, shaking daily week one; rest 48h, filter "
        "if cloudy, bottle and label with the date.\n"
        "Safety: patch-test one spray on inner elbow, wait 24h; stop "
        "if irritated. Keep birch tar, violet leaf and orris at the "
        "pre-dilutions above; check suppliers' IFRA limits. Flammable: "
        "keep from eyes, broken skin, children, pregnancy."
    )


def score(variant):
    """Score 0-100 against the judge's criteria, in their order."""
    name, top, heart, base = variant
    phases = [top, heart, base]
    total = sum(phase_total(p) for p in phases)
    text = render(variant)
    pts = {}

    # 1. Completeness: all required parts present, gate respected.
    required = ["TOP", "HEART", "BASE", "Dilution", "Macerate",
                "patch-test"]
    pts["completeness"] = 20.0 * sum(r in text for r in required) / len(required)
    if not (1 <= len(text) <= CAP):
        pts["completeness"] = 0.0

    # 2. Realism: sums to 10.00g, every weight weighable (>=0.05g steps
    #    of at least 0.10g), potent materials pre-diluted, no neat tar.
    realism = 0.0
    if abs(total - 10.00) < 0.005:
        realism += 10.0
    weights = [g for p in phases for _, g in p]
    if min(weights) >= 0.10 and all(abs(g * 20 - round(g * 20)) < 1e-9
                                    for g in weights):
        realism += 8.0
    mats = [m.lower() for p in phases for m, _ in p]
    potent_ok = all(("%" in m) for m in mats
                    if any(k in m for k in POTENT))
    realism += 7.0 if potent_ok else 0.0
    pts["realism"] = realism  # /25

    # 3. Balance: top 10-18%, heart 24-34%, base 50-65% of concentrate;
    #    sandalwood accord 30-45% so it leads without swamping; smoky
    #    trace present but tiny.
    shares = [phase_total(p) / total for p in phases]
    balance = 0.0
    for share, lo, hi in zip(shares, (0.10, 0.24, 0.50),
                             (0.18, 0.34, 0.65)):
        balance += 6.0 if lo <= share <= hi else 2.0
    sandal = sum(g for p in phases for m, g in p
                 if any(k in m.lower() for k in SANDALWOOD)) / total
    balance += 8.0 if 0.30 <= sandal <= 0.45 else 3.0
    smoke = sum(g for p in phases for m, g in p
                if "birch" in m.lower() or "cade" in m.lower()) / total
    balance += 4.0 if 0.003 <= smoke <= 0.03 else 0.0
    pts["balance"] = balance  # /30

    # 4. Clarity: concise but complete, one line per phase.
    pts["clarity"] = 10.0 if 750 <= len(text) <= CAP else 6.0
    pts["clarity"] += 5.0 if text.count("\n") == 6 else 2.0

    # 5. Safety: patch test with wait time, IFRA, flammability, dilution
    #    caution all stated.
    safety = sum(k in text.lower() for k in
                 ("patch-test", "24h", "ifra", "flammable",
                  "pre-dilutions"))
    pts["safety"] = 2.0 * safety  # /10

    return sum(pts.values()), pts


def main():
    scored = [(score(v)[0], v) for v in VARIANTS]
    scored.sort(key=lambda s: s[0], reverse=True)
    best_score, best = scored[0]
    text = render(best)

    # Gate validation before writing anything.
    assert 1 <= len(text) <= CAP, f"entry is {len(text)} chars, cap {CAP}"
    assert text.strip(), "entry must not be only whitespace"
    _, top, heart, base = best
    assert abs(phase_total(top) + phase_total(heart)
               + phase_total(base) - 10.00) < 0.005, "phases must sum to 10g"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"variant={best[0]} score={best_score:.1f} chars={len(text)} -> {path}")
    for s, v in scored:
        print(f"  {v[0]}: {s:.1f}")


if __name__ == "__main__":
    main()
