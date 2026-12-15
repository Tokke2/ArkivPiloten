#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Bygg releasepaketet som appens autouppdatering hämtar."""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import re
import subprocess
import sys
import zipfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from pdfsorter_system import (  # noqa: E402
    UPDATE_ASSET_NAME,
    UPDATE_CONTENT_FILES,
    UPDATE_FILES,
    UPDATE_MANIFEST_NAME,
    UPDATE_SUMS_NAME,
)

MODULES = ("pdfsorter.py", "pdfsorter_data.py", "pdfsorter_read.py",
           "pdfsorter_system.py", "pdfsorter_theme.py", "pdfsorter_diag.py")
_VERSION_RE = re.compile(r'((?:APP_)?VERSION\s*=\s*")(\d+\.\d+\.\d+)(")')

def app_version(root: pathlib.Path = ROOT) -> str:
    versions = {}
    for namn in MODULES:
        m = _VERSION_RE.search((root / namn).read_text(encoding="utf-8"))
        versions[namn] = m.group(2) if m else ""
    return list(versions.values())[0]

def build(outdir: pathlib.Path = ROOT / "dist",
          root: pathlib.Path = ROOT) -> dict:
    version = app_version(root)
    outdir.mkdir(parents=True, exist_ok=True)
    zip_path = outdir / UPDATE_ASSET_NAME
    
    file_hashes = {
        name: hashlib.sha256((root / name).read_bytes()).hexdigest()
        for name in UPDATE_CONTENT_FILES if (root / name).is_file()
    }
    try:
        commit = subprocess.run(
            ["git", "-C", str(root), "rev-parse", "HEAD"],
            check=True, capture_output=True, text=True, timeout=10,
        ).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        commit = ""
    manifest = {
        "schema": 1,
        "version": version,
        "tag": f"v{version}",
        "commit": commit,
        "files": file_hashes,
    }
    manifest_path = outdir / UPDATE_MANIFEST_NAME
    manifest_path.write_text(
        json.dumps(manifest, ensure_ascii=False, sort_keys=True, indent=2) + "\n",
        encoding="utf-8",
    )

    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for namn in UPDATE_CONTENT_FILES:
            if (root / namn).is_file():
                zf.write(root / namn, arcname=namn)
        zf.write(manifest_path, arcname=UPDATE_MANIFEST_NAME)

    digest = hashlib.sha256(zip_path.read_bytes()).hexdigest()
    sums = outdir / UPDATE_SUMS_NAME
    sums.write_text(f"{digest}  {UPDATE_ASSET_NAME}\n", encoding="utf-8")
    meta = {
        "version": version,
        "tag": f"v{version}",
        "asset": zip_path.name,
        "zip": str(zip_path),
        "sums": str(sums),
        "sha256": digest,
        "commit": commit,
    }
    (outdir / "release.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    return meta

def main(argv=None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default=str(ROOT / "dist"))
    args = parser.parse_args(argv)
    build(pathlib.Path(args.out))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
