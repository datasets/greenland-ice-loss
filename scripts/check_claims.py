#!/usr/bin/env python3
"""Recompute every number quoted in README.md, the descriptions and the views. Standard library only.

Needs the satellite record for the comparison: pass the path of ice-sheet-mass.csv
(https://datahub.io/core/ice-sheet-mass/_r/-/data/ice-sheet-mass.csv) as the first argument.
"""
import csv, math, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
R = {int(r["year"]): {k: float(v) for k, v in r.items() if k.endswith("_gt")}
     for r in csv.DictReader(open(ROOT / "data" / "greenland-ice-loss.csv"))}
MM = 361.8  # billion tonnes per millimetre of sea level (Mankoff et al. 2021, figure 4)


def mean(col, a, b):
    return sum(R[y][col] for y in range(a, b + 1)) / (b - a + 1)


last = max(R)
gains = [y for y in R if R[y]["change_gt"] > 0]
print("last gain", gains[-1], R[gains[-1]]["change_gt"], "+-", R[gains[-1]]["change_error_gt"],
      "| before it", gains[-2], R[gains[-2]]["change_gt"], "+-", R[gains[-2]]["change_error_gt"])
S = range(gains[-1] + 1, last + 1)
tot = sum(R[y]["change_gt"] for y in S)
rand = math.sqrt(sum(R[y]["change_error_gt"] ** 2 for y in S))
bias = math.sqrt(sum(R[y]["coast_loss_error_gt"] + R[y]["base_loss_error_gt"] for y in S) ** 2
                 + sum(R[y]["surface_error_gt"] ** 2 for y in S))
print(f"{S[0]}-{last}: {tot:.0f} Gt, {tot / len(S):.0f} a year over {len(S)} years, {tot / MM:.1f} mm; "
      f"error {rand:.0f} if years are independent, {bias:.0f} if coast and base errors repeat every year")
print("years in that run smaller than their error:", [y for y in S if -R[y]["change_gt"] < R[y]["change_error_gt"]])
print("worst since 1986:", [(y, R[y]["change_gt"], R[y]["change_error_gt"]) for y in sorted((y for y in R if y >= 1986), key=lambda y: R[y]["change_gt"])[:4]])
print("worst of all:", [(y, R[y]["change_gt"], R[y]["change_error_gt"]) for y in sorted(R, key=lambda y: R[y]["change_gt"])[:4]])
for d in range(1840, 2021, 10):
    b = min(d + 9, last)
    print(f"{d}s ({b - d + 1} years): {mean('change_gt', d, b):.0f}")
for a, b in ((1986, 1997), (1998, last), (2016, last)):
    print(a, b, {c: round(mean(c, a, b)) for c in ("change_gt", "surface_gt", "coast_loss_gt", "base_loss_gt")})
ds, dc, db = (mean(c, 1998, last) - mean(c, 1986, 1997) for c in ("surface_gt", "coast_loss_gt", "base_loss_gt"))
extra = -ds + dc + db
print(f"extra loss {extra:.0f} a year: surface {-ds / extra:.0%}, coast {dc / extra:.0%}, base {db / extra:.0%}")
if len(sys.argv) > 1:
    G = [(float(r["decimal_year"]), float(r["greenland_gt"])) for r in csv.DictReader(open(sys.argv[1])) if r["greenland_gt"]]

    def at(t):
        (t0, m0), (t1, m1) = max(g for g in G if g[0] <= t), min(g for g in G if g[0] > t)
        return m0 + (m1 - m0) * (t - t0) / (t1 - t0), min(t - t0, t1 - t)
    print("year: satellites, this record, its error")
    diffs = []
    for y in range(2003, last + 1):
        (m0, d0), (m1, d1) = at(y), at(y + 1)
        if max(d0, d1) < 0.12:
            diffs.append((y, m1 - m0, R[y]["change_gt"], R[y]["change_error_gt"]))
            print(f"  {y}: {m1 - m0:.0f}, {R[y]['change_gt']:.0f}, {R[y]['change_error_gt']:.0f}")
    print("gap larger than this record's error in", [d[0] for d in diffs if abs(d[1] - d[2]) > d[3]], "of", len(diffs), "years")
    sat, own = at(last + 1)[0] - at(2003)[0], sum(R[y]["change_gt"] for y in range(2003, last + 1))
    print(f"2003-{last}: satellites {sat:.0f} ({sat / (last - 2002):.0f} a year), this record {own:.0f} ({own / (last - 2002):.0f} a year)")
