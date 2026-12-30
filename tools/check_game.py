#!/usr/bin/env python3
"""Dependency-light repository checks for Vector FPS.

Usage: python3 tools/check_game.py
Requires Node.js for the embedded JavaScript syntax check.
"""
from __future__ import annotations

import json
import re
import struct
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HTML = ROOT / "index.html"
MODEL_FILES = {
    1: "rank-1-core-sci-fi-detailed-textured-posable-rigged.glb",
    2: "rank-2-core-sci-fi-detailed-textured-posable-rigged.glb",
    3: "rank-3-core-sci-fi-posable-rigged.glb",
    4: "rank-4-core-sci-fi-posable-rigged.glb",
    5: "rank-5-core-sci-fi-detailed-textured-posable-rigged.glb",
}
KNIFE_MODEL = ROOT / "models" / "vector-combat-knife.glb"


def fail(message: str) -> None:
    print(f"FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)


def check_glb(path: Path, require_skin: bool = False) -> int:
    if not path.is_file():
        fail(f"GLB asset is missing: {path.relative_to(ROOT)}")
    data = path.read_bytes()
    if len(data) < 20 or data[:4] != b"glTF":
        fail(f"asset is not a valid GLB header: {path.relative_to(ROOT)}")
    version, declared = struct.unpack_from("<II", data, 4)
    if version != 2:
        fail(f"{path.relative_to(ROOT)} uses GLB version {version}, expected 2")
    if declared != len(data):
        fail(f"{path.relative_to(ROOT)} declares {declared} bytes, actual size is {len(data)}")
    json_length, chunk_type = struct.unpack_from("<II", data, 12)
    if chunk_type != 0x4E4F534A or json_length < 2 or 20 + json_length > len(data):
        fail(f"{path.relative_to(ROOT)} has no valid leading JSON chunk")
    try:
        document = json.loads(data[20:20 + json_length].decode("utf-8").rstrip(" \t\r\n\0"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        fail(f"{path.relative_to(ROOT)} has invalid GLB JSON: {exc}")
    if not document.get("meshes") or not document.get("nodes") or not document.get("scenes"):
        fail(f"{path.relative_to(ROOT)} is missing required scene, node, or mesh data")
    if require_skin and not document.get("skins"):
        fail(f"{path.relative_to(ROOT)} is expected to contain a rigged skin")
    return len(data)

def main() -> None:
    if not HTML.is_file():
        fail("index.html is missing")

    raw = HTML.read_bytes()
    if b"\r\n" not in raw:
        fail("index.html is no longer CRLF-preserved")
    text = raw.decode("utf-8")
    scripts = [x for x in re.findall(r"<script[^>]*>(.*?)</script>", text, re.S)
               if "__threeReady.then" in x]
    if len(scripts) != 1:
        fail(f"expected exactly one game script, found {len(scripts)}")

    mapping = re.search(r"const\s+ENEMY_MODEL_FILES\s*=\s*\{([^}]+)\}", scripts[0])
    if not mapping:
        fail("enemy rank model mapping is missing")
    found = {int(rank): filename for rank, filename in
             re.findall(r"(\d+)\s*:\s*'([^']+)'", mapping.group(1))}
    if found != MODEL_FILES:
        fail(f"enemy model mapping mismatch: expected {MODEL_FILES}, found {found}")
    if "firing=clamp((e.flT||0)/.11,0,1)" not in scripts[0]:
        fail("enemy recoil blend must decay with the muzzle-flash timer")
    if "if(!THREE.SkeletonUtils)" not in scripts[0] or "THREE.SkeletonUtils.clone(source)" not in scripts[0]:
        fail("skinned enemy models must use SkeletonUtils cloning or stay on procedural fallback")

    extracted = ROOT / ".game-check.js"
    try:
        extracted.write_text(scripts[0], encoding="utf-8")
        subprocess.run(["node", "--check", str(extracted)], check=True)
    except FileNotFoundError:
        fail("node is required for the embedded script check")
    except subprocess.CalledProcessError:
        fail("embedded game JavaScript failed Node syntax validation")
    finally:
        extracted.unlink(missing_ok=True)

    vendor_files = (ROOT / "vendor/three-r128/GLTFLoader.js", ROOT / "vendor/three-r128/SkeletonUtils.js")
    for vendor in vendor_files:
        if not vendor.is_file() or vendor.stat().st_size < 1000:
            fail(f"vendored Three.js support file is missing or unexpectedly small: {vendor.relative_to(ROOT)}")
        try:
            subprocess.run(["node", "--check", str(vendor)], check=True)
        except subprocess.CalledProcessError:
            fail(f"vendored JavaScript failed syntax validation: {vendor.relative_to(ROOT)}")

    print("PASS: embedded JavaScript syntax")
    print(f"PASS: CRLF production HTML ({raw.count(bytes([13, 10]))} lines)")
    print("PASS: vendored Three.js r128 GLTFLoader and SkeletonUtils syntax")
    knife_size = check_glb(KNIFE_MODEL)
    print(f"PASS: knife GLB ({knife_size} bytes)")
    for rank, filename in MODEL_FILES.items():
        size = check_glb(ROOT / "models" / filename, require_skin=True)
        print(f"PASS: Rank {rank} GLB ({size} bytes)")


if __name__ == "__main__":
    main()
