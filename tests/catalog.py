"""Validate device type IDs against the generated model."""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
catalog = json.loads((root / "catalog/matter.json").read_text())
devices = {d["id"]: d for d in catalog["devices"] if "id" in d}
clusters = {c["id"]: c for c in catalog["clusters"] if "id" in c}
assert len(devices) == 91 and len(clusters) == 135
assert devices[256]["name"] == "OnOffLight"
assert any(c["name"] == "On" for c in clusters[6]["commands"])
assert (root / "include/DeviceTypes.inc").read_text().splitlines() == [
    '{ %du, "%s" },' % (k, devices[k]["name"]) for k in sorted(devices)]
