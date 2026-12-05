#!/usr/bin/env python3
"""Validate browser-uploaded sources and assemble the exact static Pages site.

This script uses only Python's standard library. It does not access the network,
generate narration, transcode media, or modify the source assets.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import tempfile


ROOT = Path(__file__).resolve().parent
VIDEO_NAME = "Security_Awareness_2026.mp4"
SITE_FILES = {
    "index.html", "Security_Awareness_2026.vtt", "Security_Awareness_2026.srt",
    "poster.jpg", "transcript.html", "transcript.txt", "sources.json", ".nojekyll",
}
PART_LIMIT = 8 * 1024 * 1024


def verify_record(record: dict, expected_name: str) -> Path:
    if record.get("filename") != expected_name:
        raise ValueError(f"Unexpected manifest filename: {record.get('filename')!r}")
    size = record.get("size_bytes")
    digest = record.get("sha256")
    if not isinstance(size, int) or isinstance(size, bool) or size < 0:
        raise ValueError(f"Invalid size for {expected_name}")
    if (not isinstance(digest, str) or len(digest) != 64
            or any(c not in "0123456789abcdef" for c in digest)):
        raise ValueError(f"Invalid SHA-256 for {expected_name}")
    path = ROOT / expected_name
    if not path.is_file() or path.is_symlink():
        raise ValueError(f"Required regular file is missing: {expected_name}")
    if path.stat().st_size != size:
        raise ValueError(f"Size mismatch: {expected_name}")
    return path


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def build(output: Path) -> dict:
    manifest = json.loads((ROOT / "video_parts.json").read_text(encoding="utf-8"))
    if manifest.get("format_version") != 1:
        raise ValueError("Unsupported manifest format")
    video = manifest["video"]
    if video.get("filename") != VIDEO_NAME:
        raise ValueError("Unexpected final video filename")
    parts = manifest["parts"]
    assets = manifest["site_files"]
    if not isinstance(parts, list) or not parts:
        raise ValueError("No video parts in manifest")
    if len(assets) != len(SITE_FILES) or {r["filename"] for r in assets} != SITE_FILES:
        raise ValueError("Manifest does not list the intended static assets exactly once")
    if manifest.get("part_size_limit_bytes") != PART_LIMIT:
        raise ValueError("Unexpected part-size limit")
    if output == ROOT or output in ROOT.parents:
        raise ValueError("Output must be a separate build directory")
    if output.exists() and (not output.is_dir() or any(output.iterdir())):
        raise ValueError(f"Output already exists and is not an empty directory: {output}")
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="security-awareness-build-", dir=output.parent) as temporary:
        stage = Path(temporary)
        total_size = 0
        full_digest = hashlib.sha256()
        with (stage / VIDEO_NAME).open("wb") as destination:
            for number, record in enumerate(parts):
                filename = f"{VIDEO_NAME}.part-{number:02d}"
                part = verify_record(record, filename)
                if not 0 < record["size_bytes"] <= PART_LIMIT:
                    raise ValueError(f"Video part exceeds the intended size: {filename}")
                part_digest = hashlib.sha256()
                with part.open("rb") as source:
                    for block in iter(lambda: source.read(1024 * 1024), b""):
                        part_digest.update(block)
                        full_digest.update(block)
                        total_size += len(block)
                        destination.write(block)
                if part_digest.hexdigest() != record["sha256"]:
                    raise ValueError(f"SHA-256 mismatch: {filename}")
        if total_size != video["size_bytes"] or full_digest.hexdigest() != video["sha256"]:
            raise ValueError("Reassembled MP4 does not match the approved original")
        for record in assets:
            filename = record["filename"]
            source = verify_record(record, filename)
            if sha256(source) != record["sha256"]:
                raise ValueError(f"SHA-256 mismatch: {filename}")
            shutil.copyfile(source, stage / filename)
        if {p.name for p in stage.iterdir()} != SITE_FILES | {VIDEO_NAME}:
            raise ValueError("Unexpected files in the assembled website")
        if output.exists():
            output.rmdir()
        os.replace(stage, output)
    return {
        "output": str(output), "published_file_count": len(SITE_FILES) + 1,
        "video_size_bytes": total_size, "video_sha256": full_digest.hexdigest(),
        "validated_part_count": len(parts), "validated_static_asset_count": len(assets),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "_site",
                        help="Empty/new output directory; defaults to _site beside this script")
    args = parser.parse_args()
    output = args.output.expanduser()
    if not output.is_absolute():
        output = ROOT / output
    try:
        result = build(output.resolve())
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(1, f"Build failed: {exc}\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
