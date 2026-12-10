#!/usr/bin/env python3
"""Dependency-light repository checks for Vector FPS.

Usage: python3 tools/check_game.py
Requires Node.js for the embedded JavaScript syntax check.
"""
from __future__ import annotations

import re
import struct
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HTML = ROOT / "index.html"
MODEL = ROOT / "models" / "vector-combat-knife.glb"


def fail(message: str) -> None:
    print(f"FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)


def main() -> None:
    if not HTML.is_file():
        fail("index.html is missing")
    if not MODEL.is_file():
        fail("canonical knife GLB is missing")

    raw = HTML.read_bytes()
    if b"\r\n" not in raw:
        fail("index.html is no longer CRLF-preserved")
    text = raw.decode("utf-8")
    scripts = [x for x in re.findall(r"<script[^>]*>(.*?)</script>", text, re.S)
               if "__threeReady.then" in x]
    if len(scripts) != 1:
        fail(f"expected exactly one game script, found {len(scripts)}")
    extracted = ROOT / ".game-check.js"
    try:
        extracted.write_text(scripts[0], encoding="utf-8")
        subprocess.run(["node", "--check", str(extracted)], check=True)
    except FileNotFoundError:
        fail("node is required for the embedded script check")
    finally:
        extracted.unlink(missing_ok=True)

    header = MODEL.read_bytes()
    if len(header) < 12 or header[:4] != b"glTF":
        fail("knife asset is not a GLB")
    declared = struct.unpack_from("<I", header, 8)[0]
    if declared != len(header):
        fail(f"GLB length header is {declared}, actual length is {len(header)}")

    print("PASS: embedded JavaScript syntax")
    crlf_lines = raw.count(b"\r\n")
    print(f"PASS: CRLF production HTML ({crlf_lines} lines)")
    print(f"PASS: knife GLB ({len(header)} bytes)")


if __name__ == "__main__":
    main()
