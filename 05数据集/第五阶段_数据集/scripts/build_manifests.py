#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Write external-file source hashes and SHA256SUMS for the Stage-05 package."""
from pathlib import Path
import hashlib
import csv
import json

ROOT = Path(__file__).resolve().parent.parent
WS = ROOT.parent
EVID = ROOT / "evidence"
EVID.mkdir(parents=True, exist_ok=True)


def sha(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# These values were measured on the downloaded copies before the live process folder
# `_site` was moved into the process archive and deleted from the workspace. They are
# repeated here so re-running this manifest script after cleanup does NOT overwrite the
# evidence with MISSING rows.
rows = [
    ("a4y7s", "Altay & Gilardi (2024) Study 1 cleaned data", "data_wide_clean.xlsx",
     285193, "3e2f71eec91dae23709f4cbb8302efc95909821f7346762d52670d3da7d9db5e",
     "https://osf.io/a4y7s/?view_only=b0961e720d7b4046bf275039119cdec3",
     "Study 1/Data and Stats/Clean data/data_wide_clean.xlsx"),
    ("a4y7s", "Altay & Gilardi (2024) Study 1 cleaned data", "data_long_clean.xlsx",
     3310404, "d3ebeece917a7c00b7e3fa8226cf1a0cac79519acf5e2752fdd1395b232a01c4",
     "https://osf.io/a4y7s/?view_only=b0961e720d7b4046bf275039119cdec3",
     "Study 1/Data and Stats/Clean data/data_long_clean.xlsx"),
    ("f8gqp", "Wittenberg et al. (2025) replication materials", "readme.txt",
     9545, "0dfe58dd62b63241c350a93b100a9fcbf1158ed3b0a157d5f700b2212f5045a0",
     "https://osf.io/f8gqp/", "replication_materials/readme.txt"),
]
with open(EVID / "external_files_hashes.csv", "w", encoding="utf-8-sig", newline="") as f:
    w = csv.writer(f)
    w.writerow(["dataset_id", "dataset_name", "file", "bytes", "sha256", "source_url", "path_in_source", "accessed"])
    for did, name, fn, size, digest, url, path in rows:
        w.writerow([did, name, fn, size, digest, url, path, "2026-12-25"])

# SHA256SUMS for all package files except itself.
lines = []
for p in sorted(ROOT.rglob("*")):
    if not p.is_file():
        continue
    if p.name == "SHA256SUMS.txt":
        continue
    rel = p.relative_to(ROOT).as_posix()
    lines.append(f"{sha(p)}  {rel}")
(EVID / "SHA256SUMS.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("wrote", EVID / "SHA256SUMS.txt", len(lines), "entries")
print("external source files are in the process archive; values restored from pre-cleanup measurement")
