"""
Extra checks on the Phase 1 ranking (added 24 Dec 2026, after publication).

These are NOT part of the MCI-v4.1 preprint. They were chosen after the Phase 1
results were known, so read them as exploration, not as a test of the index.

  Check 1: drop one of the six categories at a time and rank again.
  Check 2: score only battlefield skill (x1a), campaigns (x2) and innovation (x4).

Python 3.9+ standard library only. Prints to the screen and writes no files.
Usage: python extra_checks.py
"""

import json
import math
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RATERS = ["neon", "fable", "astra"]
FIELDS = ["x1a", "x1b", "x2", "x3", "x4", "x5", "x6a", "x6b", "F", "H_qual", "H_res", "C_era", "N"]
WEIGHTS = {"x1": 0.20, "x2": 0.22, "x3": 0.20, "x4": 0.12, "x5": 0.13, "x6": 0.13}
CATEGORY_NAMES = {
    "x1": "x1 tactics and losses", "x2": "x2 campaigns", "x3": "x3 strategy and war end",
    "x4": "x4 innovation", "x5": "x5 command", "x6": "x6 crisis and politics",
}
FOCUS = "Napoleon Bonaparte"


def geo_mean(values, weights):
    """Weighted geometric mean; the weights are rescaled to sum to 1."""
    total = sum(weights)
    return math.exp(sum(w / total * math.log(v) for v, w in zip(values, weights)))


def context(v):
    """The v4.1 context multiplier (at most +/-10%)."""
    k = 0.50 * v["F"] + 0.30 * 0.5 * (v["H_qual"] + v["H_res"]) + 0.20 * v["C_era"]
    return 1.0 + 0.05 * k


def full_score(v, drop=None):
    """(Observed, Overall) as in v4.1, optionally without one category."""
    x = {
        "x1": math.sqrt(v["x1a"] * v["x1b"]), "x2": v["x2"], "x3": v["x3"],
        "x4": v["x4"], "x5": v["x5"], "x6": math.sqrt(v["x6a"] * v["x6b"]),
    }
    keep = [c for c in WEIGHTS if c != drop]
    s = geo_mean([x[c] for c in keep], [WEIGHTS[c] for c in keep]) * context(v)
    neff = min(v["N"], 6.0)
    return min(100.0, 10.0 * s), 10.0 * (5.0 + neff / (neff + 2.0) * (s - 5.0))


def battlefield_score(v, weights=(1, 1, 1), use_context=True):
    s = geo_mean([v["x1a"], v["x2"], v["x4"]], weights)
    return 10.0 * s * (context(v) if use_context else 1.0)


def ranking(commanders, score):
    """Mean of the three raters' scores, highest first."""
    rows = [(sum(score(c[r]) for r in RATERS) / len(RATERS), c["name"]) for c in commanders]
    return sorted(rows, reverse=True)


def place(rows, name=FOCUS):
    return [n for _, n in rows].index(name) + 1


def main():
    path = os.path.join(BASE_DIR, "data", "phase1_raw.json")
    with open(path, encoding="utf-8") as f:
        raw = json.load(f)["commanders"]
    commanders = [
        {"name": c["name"], **{r: dict(zip(FIELDS, c[r])) for r in RATERS}} for c in raw
    ]

    print("CHECK 1: drop one category at a time (remaining weights rescaled)")
    print(f"{'':32}{'Overall':>16}{'Observed':>16}   first on Overall")
    for drop in [None] + list(WEIGHTS):
        label = "published v4.1 (nothing dropped)" if drop is None else "without " + CATEGORY_NAMES[drop]
        ovr = ranking(commanders, lambda v: full_score(v, drop)[1])
        obs = ranking(commanders, lambda v: full_score(v, drop)[0])
        print(f"{label:32}{'Napoleon #' + str(place(ovr)):>16}{'Napoleon #' + str(place(obs)):>16}   {ovr[0][1]}")

    print("\nCHECK 2: battlefield skill (x1a), campaigns (x2) and innovation (x4) only")
    w = (WEIGHTS["x1"], WEIGHTS["x2"], WEIGHTS["x4"])
    variants = [
        ("equal weights, with context", (1, 1, 1), True),
        ("equal weights, no context", (1, 1, 1), False),
        ("v4.1 weights, with context", w, True),
        ("v4.1 weights, no context", w, False),
    ]
    for label, weights, use_context in variants:
        rows = ranking(commanders, lambda v: battlefield_score(v, weights, use_context))
        print(f"\n{label}: Napoleon #{place(rows)}")
        for i, (score, name) in enumerate(rows, 1):
            print(f"  {i:2}. {name:28}{score:6.1f}")


if __name__ == "__main__":
    main()
