"""Validate device type IDs against the generated model."""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
catalog = json.loads((root / "catalog/types.json").read_text())
devices = {d["id"]: d for d in catalog["entries"] if d["kind"] == "device" and "id" in d}
clusters = {c["id"]: c for c in catalog["entries"] if c["kind"] == "cluster" and "id" in c}
assert catalog["schema"] == 1 and catalog["protocol"] == "matter"
assert len(catalog["entries"]) == 233
assert len(devices) == 91 and len(clusters) == 135
assert devices[256]["name"] == "OnOffLight"
assert any(c["name"] == "On" for c in clusters[6]["commands"])
assert (root / "include/DeviceTypes.inc").read_text().splitlines() == [
    '{ %du, "%s" },' % (k, devices[k]["name"]) for k in sorted(devices)]
