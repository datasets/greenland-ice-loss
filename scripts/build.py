#!/usr/bin/env python3
"""Build data/greenland-ice-loss.csv from the GEUS (PROMICE) Greenland mass balance file. Standard library only.

  python3 scripts/build.py            download from the GEUS THREDDS server, then build
  python3 scripts/build.py --offline  build from the copies in archive/

GEUS puts its daily updates on https://thredds.geus.dk/ (the Dataverse page says so). The Dataverse
file API is not used: that site's robots.txt bars scripts from it.

GEUS's daily file is left out: its surface error turns negative on days of net melt, and three days in
February 2026 have zeros where basal melt is missing.
"""
import csv, email.utils, json, pathlib, sys, time, urllib.error, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = "https://thredds.geus.dk/thredds/fileServer/MassBalance/"
NAME = "MB_SMB_D_BMB_ann.csv"
UA = {"User-Agent": "DataHub (+https://datahub.io)"}
HEAD = "time,MB,MB_err,MB_HIRHAM,MB_MAR,MB_RACMO,SMB,SMB_err,SMB_HIRHAM,SMB_MAR,SMB_RACMO,D,D_err,BMB,BMB_err".split(",")
COLS = {"MB": "change_gt", "MB_err": "change_error_gt", "SMB": "surface_gt", "SMB_err": "surface_error_gt",
        "D": "coast_loss_gt", "D_err": "coast_loss_error_gt", "BMB": "base_loss_gt", "BMB_err": "base_loss_error_gt"}
SPLIT = 1986  # reconstruction before, regional climate models and satellite ice speeds from this year


def fetch(name):
    """Retry dropped connections and server errors; a refusal (4xx) stops the build."""
    for attempt in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(BASE + name, headers=UA), timeout=120) as r:
                return r.read(), r.headers["Last-Modified"]
        except urllib.error.HTTPError as e:
            if e.code < 500 or attempt == 4:
                raise
        except (urllib.error.URLError, TimeoutError, ConnectionError):
            if attempt == 4:
                raise
        time.sleep(5 * (attempt + 1))


def read(name):
    with open(ROOT / "archive" / name, newline="") as f:
        r = csv.DictReader(f)
        assert r.fieldnames == HEAD, f"{name}: header changed: {r.fieldnames}"
        return list(r)


def check(label, r):
    v = {k: float(r[k]) for k in COLS}
    assert abs(v["MB"] - (v["SMB"] - v["D"] - v["BMB"])) < 0.01, f"{label}: change is not surface - coast - base"
    assert v["D"] > 0 and v["BMB"] > 0 and all(v[k] > 0 for k in COLS if k.endswith("_err")), f"{label}: sign"
    return v


def write(name, first, rows):
    with open(ROOT / "data" / name, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=[*first, *COLS.values()], lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def main():
    stamp = ROOT / "archive" / "last-modified.json"
    if "--offline" not in sys.argv:
        body, when = fetch(NAME)
        assert body.startswith(b"time,MB,"), "not the expected CSV"
        stamp.parent.mkdir(exist_ok=True)
        (ROOT / "archive" / NAME).write_bytes(body)
        stamp.write_text(json.dumps({NAME: when}, indent=2) + "\n")
    modified = email.utils.parsedate_to_datetime(json.loads(stamp.read_text())[NAME]).date()

    # GEUS runs a week ahead, so the running year could be filled with forecast days. A year counts only
    # once it is over and the slowest model (RACMO, months behind) has covered all of it.
    annual = []
    for r in read(NAME):
        y = int(r["time"])
        if y >= modified.year or not r["MB"] or not r["MB_MAR"] or not r["MB_RACMO"]:
            continue
        v = check(y, r)
        annual.append({"year": y, "series": "reconstruction" if y < SPLIT else "models and satellites",
                       **{COLS[k]: f"{v[k]:.1f}" for k in COLS}})
    years = [r["year"] for r in annual]
    assert years == list(range(1840, years[-1] + 1)) and years[-1] >= 2025, "missing years"
    change = {r["year"]: float(r["change_gt"]) for r in annual}
    # Sign check: gain is positive. 2012 and 2019 were years of very heavy loss, 1996 a year of clear gain.
    assert change[2012] < -300 and change[2019] < -300 and change[1996] > 50, "sign or scale changed"
    write("greenland-ice-loss.csv", ["year", "series"], annual)

    print(f"{len(annual)} years {years[0]}-{years[-1]}; source file of {modified}")


if __name__ == "__main__":
    main()
