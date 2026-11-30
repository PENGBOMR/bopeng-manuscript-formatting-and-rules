#!/usr/bin/env python3
"""Verify that all verbatim source rule files are 100% byte-identical and SKILL.md links are valid."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / "verbatim_manifest.json"
VERBATIM_DIR = ROOT / "verbatim_sources"
SKILL_MD = ROOT / "SKILL.md"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def check_frontmatter_and_links() -> list[str]:
    errors: list[str] = []
    if not SKILL_MD.exists():
        return ["Missing SKILL.md"]
    text = SKILL_MD.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        errors.append("SKILL.md must start with YAML frontmatter.")
    else:
        end = text.find("\n---\n", 4)
        if end == -1:
            errors.append("SKILL.md YAML frontmatter is not closed.")
        else:
            fm = text[4:end]
            if not re.search(r"(?m)^name:\s*\S+", fm):
                errors.append("SKILL.md frontmatter missing 'name'.")
            if not re.search(r"(?m)^description:\s*.+", fm):
                errors.append("SKILL.md frontmatter missing 'description'.")

    for rel in sorted(set(re.findall(r"\(\./([^)]+)\)", text))):
        target = ROOT / rel
        if not target.exists():
            errors.append(f"Broken relative link in SKILL.md: ./{rel}")
    return errors


def check_manifest(live_source_dir: Path | None = None) -> tuple[list[str], int]:
    errors: list[str] = []
    if not MANIFEST_PATH.exists():
        return ["Missing verbatim_manifest.json"], 0
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    entries = manifest.get("files", [])
    expected_rels = set()

    for item in entries:
        rel = item["relpath"]
        expected_rels.add(rel)
        target = VERBATIM_DIR / rel
        if not target.exists():
            errors.append(f"Missing verbatim file: {rel}")
            continue
        data = target.read_bytes()
        if len(data) != item["bytes"]:
            errors.append(f"Byte length mismatch for {rel}: expected {item['bytes']}, got {len(data)}")
        digest = sha256_bytes(data)
        if digest != item["sha256"]:
            errors.append(f"SHA-256 mismatch for {rel}: expected {item['sha256']}, got {digest}")

        if live_source_dir is not None:
            orig = live_source_dir / rel
            if not orig.exists():
                errors.append(f"Live source missing file: {orig}")
            else:
                orig_data = orig.read_bytes()
                if orig_data != data:
                    errors.append(f"Live source differs from verbatim copy: {rel}")

    actual_rels = {
        p.relative_to(VERBATIM_DIR).as_posix()
        for p in VERBATIM_DIR.rglob("*")
        if p.is_file()
    }
    extra = sorted(actual_rels - expected_rels)
    missing = sorted(expected_rels - actual_rels)
    if extra:
        errors.append(f"Unregistered extra files in verbatim_sources/: {extra}")
    if missing:
        errors.append(f"Missing files in verbatim_sources/: {missing}")

    if live_source_dir is not None and live_source_dir.exists():
        blueprint_name = "manuscript_structure_blueprint.md"
        blueprint_ref = ROOT / "references" / blueprint_name
        live_rels = {
            p.relative_to(live_source_dir).as_posix()
            for p in live_source_dir.rglob("*")
            if p.is_file()
        }
        if blueprint_name in live_rels and blueprint_ref.exists():
            if (live_source_dir / blueprint_name).read_bytes() != blueprint_ref.read_bytes():
                errors.append(f"Live blueprint backup differs from references/{blueprint_name}")
            live_rels.discard(blueprint_name)
        live_extra = sorted(live_rels - expected_rels)
        if live_extra:
            errors.append(f"Files present in live source dir but not packaged: {live_extra}")

    return errors, len(entries)


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify verbatim integrity of packaged rule files.")
    parser.add_argument(
        "--source-dir",
        type=Path,
        default=None,
        help="Optional live source directory to compare byte-for-byte against verbatim_sources/.",
    )
    args = parser.parse_args()

    errors = check_frontmatter_and_links()
    manifest_errors, count = check_manifest(args.source_dir)
    errors.extend(manifest_errors)

    print(f"Skill root: {ROOT}")
    print(f"Verbatim files verified: {count}")
    if args.source_dir:
        print(f"Live source compared: {args.source_dir}")

    if errors:
        print("STATUS: FAIL")
        for err in errors:
            print(f"  - {err}")
        return 1

    print("STATUS: PASS (100% byte-identical, zero abridgment)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
