"""Resolve a Matter device type or cluster by numeric ID or name."""

import argparse
import json
from pathlib import Path

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kind", choices=("devices", "clusters"))
    parser.add_argument("key")
    args = parser.parse_args()
    catalog = json.loads((Path(__file__).resolve().parents[1] / "catalog/types.json").read_text())
    try:
        key = int(args.key, 0)
    except ValueError:
        key = args.key
    matches = [row for row in catalog["entries"] if row["kind"] == args.kind[:-1] and key in (row.get("id"), row["name"])]
    print(json.dumps(matches, indent=2))
    raise SystemExit(0 if matches else 1)
