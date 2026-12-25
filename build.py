#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Build the exact reviewed JSON Tools 1.1.0 release files, without networking."""
from hashlib import sha256
import json
from pathlib import Path

root = Path(__file__).resolve().parent
pid = "cpnotepad-json-tools"
files = {
    pid + ".json": (root / "manifest.json").read_bytes(),
    pid + ".marketplace.json": (root / "notepadcp-marketplace.json").read_bytes(),
}
expected = {
    pid + ".json": "95125f7e0e213f8d8f848ad30e90041d58c94453ede9e3bbc049c6829d87a7f9",
    pid + ".marketplace.json": "821ba9f70c96be854ef96463e0aba1863862698b37be7aa3fbeccc18bdd4dfef",
}
for name, body in files.items():
    if sha256(body).hexdigest() != expected[name]:
        raise SystemExit(f"Unexpected SHA-256 for {name}; use the exact reviewed bytes.")
manifest = json.loads(files[pid + ".json"])
meta = json.loads(files[pid + ".marketplace.json"])
if not (
    manifest["format"] == "notepadcp-plugin"
    and manifest["id"] == meta["id"] == pid
    and manifest["version"] == "1.1.0"
    and manifest["permissions"] == ["commands"]
    and len(manifest["commands"]) == 26
    and meta["schema"] == meta["sdk"] == 1
    and meta["min_app"] == "0.3.6"
    and meta["max_app_exclusive"] is None
    and meta["platforms"] == ["all"]
    and meta["license"] == "MIT"
):
    raise SystemExit("Manifest or compatibility metadata does not match the reviewed release.")
out = root / "dist"
out.mkdir(exist_ok=True)
for name, body in files.items():
    (out / name).write_bytes(body)
(out / "SHA256SUMS").write_bytes(
    "".join(f"{sha256(body).hexdigest()}  {name}\n" for name, body in sorted(files.items())).encode("ascii")
)
print("Built exact JSON Tools 1.1.0 manifest and compatibility metadata.")
