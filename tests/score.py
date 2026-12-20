#!/usr/bin/env python3
"""Score scan.py on two sets of made-up files.

    python3 tests/score.py

We wrote the files, the answers and the scanner, so this shows what it can and can't see.
It is not a benchmark, and it doesn't predict results on your files.
"""
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parent)]
import samples  # noqa: E402
import scan  # noqa: E402

SETS = {"Set one, written with the scanner": samples.SET_ONE, "Set two, other styles": samples.SET_TWO}


def score(sample):
    with tempfile.TemporaryDirectory() as temp:
        answers = samples.write(Path(temp), sample)
        _, findings, _ = scan.scan(temp)
    found = {("/".join(f.file), f.line) for f in findings}
    planted = {k: what for k, (kind, what) in answers.items() if kind == "P"}
    safe = {k: what for k, (kind, what) in answers.items() if kind == "S"}
    return {
        "planted": planted, "safe": safe,
        "caught": sorted(k for k in planted if k in found),
        "missed": sorted(k for k in planted if k not in found),
        "false_alarms": sorted(k for k in found if k not in planted),
    }


def main():
    for name, sample in SETS.items():
        s = score(sample)
        print(f"== {name} ==")
        print(f"Planted secrets caught: {len(s['caught'])} of {len(s['planted'])}")
        print(f"Safe lines left alone: {len([k for k in s['safe'] if k not in s['false_alarms']])} of {len(s['safe'])}")
        print(f"False alarms: {len(s['false_alarms'])}")
        for title in ("missed", "false_alarms"):
            print(f"{title.replace('_', ' ').capitalize()}:")
            for file, line in s[title]:
                print(f"  {file}:{line}  {s['planted'].get((file, line)) or s['safe'].get((file, line), 'another line')}")
        print()


if __name__ == "__main__":
    main()
