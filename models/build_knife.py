#!/usr/bin/env python3
"""Builds models/vector-combat-knife.glb: a flat-shaded, low-poly combat knife in the
Vector FPS style (steel / dark / amber / cyan palette). Pure numpy, no other deps.
Usage: python3 models/build_knife.py [out.glb]
Units: metres. Blade points +Y, origin at the guard, flat faces toward +/-Z."""
import json, struct, sys
import numpy as np

MATS = {  # name: (baseColor rgb, metallic, roughness, emissive rgb)
    "steel": ((0.74, 0.77, 0.80), 0.80, 0.35, (0, 0, 0)),
    "edge":  ((0.89, 0.91, 0.92), 0.85, 0.22, (0, 0, 0)),
    "dark":  ((0.125, 0.145, 0.17), 0.25, 0.70, (0, 0, 0)),
    "amber": ((0.71, 0.42, 0.19), 0.10, 0.60, (0, 0, 0)),
    "glow":  ((0.33, 0.87, 1.00), 0.00, 0.40, (0.33, 0.87, 1.00)),
}
TRIS = {k: [] for k in MATS}  # material -> list of (a,b,c) vertex triples


def tri(m, a, b, c):
    TRIS[m].append((np.array(a, float), np.array(b, float), np.array(c, float)))


def quad(m, a, b, c, d):
    tri(m, a, b, c); tri(m, a, c, d)


def loft(m, rings, cap_start=True, cap_end=True):
    """rings: list of equal-length point lists (CCW seen from +direction of travel)."""
    n = len(rings[0])
    for r0, r1 in zip(rings, rings[1:]):
        for i in range(n):
            j = (i + 1) % n
            a, b, c, d = r0[i], r0[j], r1[j], r1[i]
            if np.allclose(c, d):
                tri(m, a, b, c)
            elif np.allclose(a, b):
                tri(m, a, c, d)
            else:
                quad(m, a, b, c, d)
    for ring, flip, on in ((rings[0], True, cap_start), (rings[-1], False, cap_end)):
        if not on or np.allclose(ring[0], ring[-1]) and np.allclose(ring[0], ring[1]):
            continue
        c = np.mean(ring, axis=0)
        for i in range(n):
            a, b = ring[i], ring[(i + 1) % n]
            tri(m, c, b, a) if flip else tri(m, c, a, b)


def box(m, cx, cy, cz, sx, sy, sz):
    x0, x1, y0, y1, z0, z1 = cx - sx/2, cx + sx/2, cy - sy/2, cy + sy/2, cz - sz/2, cz + sz/2
    P = lambda x, y, z: (x, y, z)
    quad(m, P(x0,y0,z1), P(x1,y0,z1), P(x1,y1,z1), P(x0,y1,z1))
    quad(m, P(x1,y0,z0), P(x0,y0,z0), P(x0,y1,z0), P(x1,y1,z0))
    quad(m, P(x1,y0,z1), P(x1,y0,z0), P(x1,y1,z0), P(x1,y1,z1))
    quad(m, P(x0,y0,z0), P(x0,y0,z1), P(x0,y1,z1), P(x0,y1,z0))
    quad(m, P(x0,y1,z1), P(x1,y1,z1), P(x1,y1,z0), P(x0,y1,z0))
    quad(m, P(x0,y0,z0), P(x1,y0,z0), P(x1,y0,z1), P(x0,y0,z1))


def octo(y, rx, rz, ox=0.0, n=8):
    # counter-clockwise when travelling +Y (seen from +Y looking down: x right, z toward viewer)
    return [(ox + rx*np.cos(-2*np.pi*i/n + np.pi/n), y, rz*np.sin(-2*np.pi*i/n + np.pi/n)) for i in range(n)]


# ---------------- blade: drop-point, flat grind, serrated spine ----------------
# station: (y, spine_x, edge_x, half-thickness)
ST = [(0.000, -0.0150, 0.0165, 0.0034),
      (0.022, -0.0150, 0.0172, 0.0034),
      (0.100, -0.0150, 0.0200, 0.0034),
      (0.170, -0.0150, 0.0212, 0.0033),
      (0.205, -0.0128, 0.0185, 0.0030),
      (0.232, -0.0082, 0.0112, 0.0024),
      (0.252, -0.0030, 0.0030, 0.0012),
      (0.262, -0.0012, -0.0012, 0.0004)]


def section(y, xs, xe, h):
    xb = xs + (xe - xs) * 0.38  # shoulder where primary bevel starts
    # order chosen so the loft winds outward
    return [(xs, y, h), (xb, y, h), (xe, y, 0.0), (xb, y, -h), (xs, y, -h), (xs, y, 0.0)]


rings = [section(*s) for s in ST]
# final station is a point
tip = np.mean(rings[-1], axis=0)
rings[-1] = [tuple(tip)] * 6
loft("steel", rings, cap_start=True, cap_end=False)
# bright edge bevel: thin strip hugging the cutting edge on both faces
for sgn in (1, -1):
    for (y0, _, e0, h0), (y1, _, e1, h1) in zip(ST[1:-2], ST[2:-1]):
        xb0 = e0 - (e0 + 0.015) * 0.20
        xb1 = e1 - (e1 + 0.015) * 0.20
        z0, z1 = sgn * h0 * 0.62, sgn * h1 * 0.62
        a, b, c, d = (xb0, y0, z0), (e0 + 0.0001, y0, 0), (e1 + 0.0001, y1, 0), (xb1, y1, z1)
        (quad("edge", a, b, c, d) if sgn > 0 else quad("edge", b, a, d, c))
# cyan glow inlay (fuller) on both faces
for sgn in (1, -1):
    z = sgn * (0.0034 + 0.0003)
    pts = [(-0.0035, 0.034), (0.0035, 0.034), (0.0040, 0.150), (-0.0030, 0.162)]
    a, b, c, d = [(x, y, z) for x, y in pts]
    (quad("glow", a, b, c, d) if sgn > 0 else quad("glow", b, a, d, c))
# spine serrations (7 wedge teeth)
for i in range(7):
    y0 = 0.050 + i * 0.016
    x0 = -0.0150
    for h in (0.0034,):
        a, b, c = (x0, y0, h), (x0 - 0.0045, y0 + 0.004, h), (x0, y0 + 0.0105, h)
        a2, b2, c2 = (x0, y0, -h), (x0 - 0.0045, y0 + 0.004, -h), (x0, y0 + 0.0105, -h)
        tri("steel", a, b, c); tri("steel", c2, b2, a2)
        quad("steel", a, a2, b2, b); quad("steel", b, b2, c2, c)

# ---------------- guard (dark, with amber accent strip) ----------------
box("dark", 0.0, 0.0025, 0.0, 0.050, 0.010, 0.020)
box("amber", 0.0, 0.0072, 0.0, 0.050, 0.0022, 0.0204)

# ---------------- handle: octagonal prism, ringed grip with amber wraps ----------------
Y0, Y1 = -0.118, -0.002
loft("dark", [octo(Y0, 0.0125, 0.0105), octo(-0.060, 0.0115, 0.0098), octo(Y1, 0.0125, 0.0105)])
for k in range(6):
    y = -0.014 - k * 0.0175
    t = (y - Y0) / (Y1 - Y0)
    r = 0.0098 + 0.0027 * (1 - abs(2 * t - 1) * 0.55)
    loft("amber", [octo(y - 0.004, 0.0129 * (r / 0.0125), (0.0108 * r / 0.0125) + 0.0004),
                   octo(y + 0.004, 0.0129 * (r / 0.0125), (0.0108 * r / 0.0125) + 0.0004)])
# ---------------- pommel: steel hex cap with glow end ----------------
loft("steel", [octo(-0.118, 0.0135, 0.0115, n=6), octo(-0.138, 0.0150, 0.0125, n=6),
               octo(-0.146, 0.0105, 0.0090, n=6)])
box("glow", 0.0, -0.1475, 0.0, 0.007, 0.0016, 0.006)


# ---------------- export GLB ----------------
def build(path):
    bin_chunks, views, accs, prims, mats = [], [], [], [], []
    off = 0
    def push(arr, target):
        nonlocal off
        data = arr.tobytes()
        pad = (-len(data)) % 4
        views.append({"buffer": 0, "byteOffset": off, "byteLength": len(data), "target": target})
        bin_chunks.append(data + b"\0" * pad)
        off += len(data) + pad
        return len(views) - 1
    allmin, allmax = np.full(3, 1e9), np.full(3, -1e9)
    for mi, (name, (col, met, rough, emis)) in enumerate(MATS.items()):
        m = {"name": name, "pbrMetallicRoughness": {"baseColorFactor": [*col, 1.0],
             "metallicFactor": met, "roughnessFactor": rough}}
        if any(emis):
            m["emissiveFactor"] = list(emis)
        mats.append(m)
        T = TRIS[name]
        if not T:
            continue
        pos = np.array([v for t in T for v in t], np.float32)
        nrm = []
        for a, b, c in T:
            n = np.cross(b - a, c - a); l = np.linalg.norm(n)
            n = n / l if l > 1e-12 else np.array([0, 1, 0.0])
            nrm += [n, n, n]
        nrm = np.array(nrm, np.float32)
        idx = np.arange(len(pos), dtype=np.uint32)
        allmin, allmax = np.minimum(allmin, pos.min(0)), np.maximum(allmax, pos.max(0))
        pv, nv, iv = push(pos, 34962), push(nrm, 34962), push(idx, 34963)
        accs += [{"bufferView": pv, "componentType": 5126, "count": len(pos), "type": "VEC3",
                  "min": pos.min(0).tolist(), "max": pos.max(0).tolist()},
                 {"bufferView": nv, "componentType": 5126, "count": len(nrm), "type": "VEC3"},
                 {"bufferView": iv, "componentType": 5125, "count": len(idx), "type": "SCALAR"}]
        a0 = len(accs) - 3
        prims.append({"attributes": {"POSITION": a0, "NORMAL": a0 + 1}, "indices": a0 + 2, "material": mi})
    g = {"asset": {"version": "2.0", "generator": "vector-fps build_knife.py"},
         "scene": 0, "scenes": [{"nodes": [0]}], "nodes": [{"name": "VectorCombatKnife", "mesh": 0}],
         "meshes": [{"name": "VectorCombatKnife", "primitives": prims}], "materials": mats,
         "accessors": accs, "bufferViews": views, "buffers": [{"byteLength": off}]}
    js = json.dumps(g, separators=(",", ":")).encode()
    js += b" " * ((-len(js)) % 4)
    binb = b"".join(bin_chunks)
    with open(path, "wb") as f:
        f.write(struct.pack("<4sII", b"glTF", 2, 12 + 8 + len(js) + 8 + len(binb)))
        f.write(struct.pack("<I4s", len(js), b"JSON") + js)
        f.write(struct.pack("<I4s", len(binb), b"BIN\0") + binb)
    ntri = sum(len(v) for v in TRIS.values())
    print(f"wrote {path}: {ntri} triangles, bounds {allmin.round(3)} .. {allmax.round(3)}")


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else "models/vector-combat-knife.glb")
