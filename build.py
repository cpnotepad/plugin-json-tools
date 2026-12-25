#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Build exactly the checked-in declarative plugin and compatibility metadata."""
from hashlib import sha256
import json
from pathlib import Path
root = Path(__file__).resolve().parent
manifest_bytes = (root / "manifest.json").read_bytes()
metadata_bytes = (root / "notepadcp-marketplace.json").read_bytes()
manifest = json.loads(manifest_bytes)
meta = json.loads(metadata_bytes)
pid = "cpnotepad-json-tools"
assert manifest["format"] == "notepadcp-plugin"
assert set(manifest) == {"format", "id", "name", "version", "permissions", "commands"}
assert manifest["id"] == meta["id"] == pid and manifest["version"] == "1.0.0"
assert manifest["permissions"] == ["commands"] and meta["sdk"] == 1
assert [(c["id"], c["action"]) for c in manifest["commands"]] == [
    (pid + ".format", {"op": "json_pretty"}),
    (pid + ".minify", {"op": "json_compact"}),
    (pid + ".sort", {"op": "json_sort_keys"}),
]
out = root / "dist"
out.mkdir(exist_ok=True)
files = {pid + ".json": manifest_bytes, pid + ".marketplace.json": metadata_bytes}
for name, body in files.items():
    (out / name).write_bytes(body)
(out / "SHA256SUMS").write_text("".join(f"{sha256(body).hexdigest()}  {name}\n" for name, body in sorted(files.items())), encoding="ascii")
print("Built exact manifest and compatibility metadata.")
