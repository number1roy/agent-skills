"""Offline checks and comparison for the bundled reconstructed examples."""
import argparse
import difflib
import itertools
import inspect
import fixtures
import json
import runpy
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

HERE = Path(__file__).resolve().parent
score = runpy.run_path(str(HERE.parent / "scripts/score.py"))["score"]


def load(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def check(ok, message):
    if not ok:
        raise ValueError(message)


def verify():
    check(load("cases.json").keys() == load("expected.json").keys(), "case labels differ")
    for row in itertools.product(("0", "1", "2", "3", "NA", "?"), repeat=5):
        applicable = [(int(v), w) for v, w in zip(row, (15,25,20,30,10)) if v.isdigit()]
        expected = None
        if len(applicable) >= 2 and row[0].isdigit() and "?" not in row:
            weight = sum(w for _, w in applicable)
            value = Decimal(100 * sum(v*w for v,w in applicable)) / (3 * weight)
            expected = int(value.quantize(Decimal(1), rounding=ROUND_HALF_UP)), weight
        check(score(row) == expected, row)
        check(score([v if v != "NA" else "N/A" for v in row]) == expected, row)
        check(score(row, partial=True) is None and score(row, stale=True) is None, row)
    check(score("30333") == (75, 100), "ignored switch")
    check(score(["NA"]*4+["3"]) is None, "absent scope")
    for invalid in ("33334", "3333", "333333"):
        try:
            score(invalid)
        except ValueError:
            continue
        raise ValueError(invalid)
    probes, labels = load("probes.json"), load("labels.json")
    check(probes.keys() == labels.keys(), "probe labels differ")
    for key, probe in probes.items():
        for i, side in enumerate(("before", "after")):
            function = implementation(key, side, probe)
            result = getattr(fixtures, key+"_run")(function)
            check(json.dumps(result) == json.dumps(labels[key][i]), (key, side, result))
    print("PASS 7776 rating combinations, aliases, withholding and invalid inputs;",
          len(probes), "paired source probes;", len(load("cases.json")), "case/answer pairs checked for matching keys")


def implementation(key, side, probe):
    return getattr(fixtures, key+"_"+side+"_"+probe["input"].split("(")[0])


def source(key, side, probe):
    text = inspect.getsource(implementation(key, side, probe))
    return text.replace("def "+key+"_"+side+"_", "def ", 1).splitlines(True)


def export(directory):
    directory.mkdir(parents=True, exist_ok=False)
    for key, p in load("probes.json").items():
        diff = difflib.unified_diff(source(key, "before", p), source(key, "after", p),
                                    "a/"+p["path"], "b/"+p["path"])
        (directory/(key+".diff")).write_text(p["contract"]+"\nProbe: "+p["input"]+"\n"+"".join(diff), encoding="utf-8")


def compare(filename):
    labels = load("labels.json")
    rows = json.loads(Path(filename).read_text(encoding="utf-8"))
    check(rows.keys() == labels.keys(), "include all cases, using [] for no findings")
    misses, extras, severity, ownership = [], [], [], []
    for key, expected in labels.items():
        check(isinstance(rows[key], list), key)
        matched = False
        for row in rows[key]:
            if expected[2] is None or matched or json.dumps(row["observed"]) != json.dumps(expected[1]):
                extras.append(key)
                continue
            matched = True
            if row["severity"] != expected[2]:
                severity.append(key)
            if row["dimension"] != expected[3]:
                ownership.append(key)
        if expected[2] is not None and not matched:
            misses.append(key)
    result = dict(missed=misses, unmatched=extras, severity_differences=severity,
                  dimension_differences=ownership)
    print(filename, json.dumps(result))
    return any(result.values())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--export", type=Path)
    parser.add_argument("--compare", nargs="+")
    args = parser.parse_args()
    if args.export:
        export(args.export)
    if args.compare:
        differences = [compare(path) for path in args.compare]
        raise SystemExit(int(any(differences)))
    if not args.export and not args.compare:
        verify()
