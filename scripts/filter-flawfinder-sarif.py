#!/usr/bin/env python3
"""Keep only Flawfinder SARIF results at risk level >= MIN_LEVEL.

flawfinder 2.0.x ignores --minlevel when writing SARIF, and prints
warnings (e.g. encoding skips) to stdout ahead of the JSON. Each result
carries rank = level / 5, so filter on that.

usage: filter-flawfinder-sarif.py IN OUT [MIN_LEVEL=4]
"""
import json
import sys


def main() -> int:
    src, dst = sys.argv[1], sys.argv[2]
    min_level = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    raw = open(src, encoding="utf-8").read()
    doc = json.loads(raw[raw.index("{"):])
    kept = 0
    for run in doc["runs"]:
        run["results"] = [
            r for r in run["results"]
            if r.get("rank", 0) * 5 >= min_level - 1e-9
        ]
        kept += len(run["results"])
    with open(dst, "w", encoding="utf-8") as fh:
        json.dump(doc, fh)
    print(f"flawfinder SARIF: kept {kept} result(s) at level >= {min_level}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
