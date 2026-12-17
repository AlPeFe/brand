#!/usr/bin/env python3
"""Generate deterministic 16x16 1-bit bitmap icons and orthographic 3D Bayer 4x4 / Atkinson dithered renders.

Reads exact brand colors from tokens/tokens.json so every asset stays 100% synced with the system.
Outputs:
  assets/icons-16/icon-{opt,dev,agt,arc}-{dark,light,1bit}.svg
  assets/3d/{opt,dev,agt,arc}-{light,dark,thermal}.png
"""

from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
TOKENS = json.loads((ROOT / "tokens" / "tokens.json").read_text(encoding="utf-8"))
ICONS_DIR = ROOT / "assets" / "icons-16"
OUT_3D_DIR = ROOT / "assets" / "3d"

# ---------------------------------------------------------------------------
# 1. 16x16 1-bit utility pixel icons (Monome Norns / Playdate / Susan Kare)
# ---------------------------------------------------------------------------

ICON_GRIDS: dict[str, list[str]] = {
    # OPT: Rangefinder camera (X100VI silhouette + viewfinder + aperture lens)
    "opt": [
        "................",
        ".........####...",
        "..############..",
        ".##..##......##.",
        ".##..##..###.##.",
        ".##.....#####.#.",
        ".##....##...#.#.",
        ".##....#..#.#.#.",
        ".##....#....#.#.",
        ".##....##...#.#.",
        ".##.....#####.#.",
        ".##......###..#.",
        ".##############.",
        "..############..",
        "................",
        "................",
    ],
    # DEV: IC microcontroller package with crisp 4-sided pins & pin-1 notch
    "dev": [
        "....#..#..#.....",
        "....#..#..#.....",
        "...#########....",
        "..##.......##...",
        "###..#####..###.",
        "..#..#...#..#...",
        "..#..#.#.#..#...",
        "###..#...#..###.",
        "..#..#####..#...",
        "..#.........#...",
        "###..##.....###.",
        "..##.......##...",
        "...#########....",
        "....#..#..#.....",
        "....#..#..#.....",
        "................",
    ],
    # AGT: 3x3 Matrix node grid with active signal link
    "agt": [
        "................",
        "..###..###..###.",
        "..###..###..###.",
        "..###..###..###.",
        "........#....#..",
        "........#...#...",
        "..###..###..###.",
        "..###..###..###.",
        "..###..###..###.",
        "........#.......",
        "........#.......",
        "..###..###..###.",
        "..###..###..###.",
        "..###..###..###.",
        "................",
        "................",
    ],
    # ARC: Stacked modular 2U self-hosted rack / archive blades
    "arc": [
        "................",
        ".##############.",
        ".#............#.",
        ".#.###..#.#.#.#.",
        ".#............#.",
        ".##############.",
        "................",
        ".##############.",
        ".#............#.",
        ".#.###..#.#.#.#.",
        ".#............#.",
        ".##############.",
        "...##......##...",
        "..####....####..",
        "................",
        "................",
    ],
}

# Accent pixels (row, col) per 16x16 icon for optional accented variant
ICON_ACCENTS: dict[str, set[tuple[int, int]]] = {
    "opt": {(7, 10), (1, 10), (1, 11)},
    "dev": {(6, 7), (10, 5), (10, 6)},
    "agt": {(1, 12), (1, 13), (1, 14), (2, 12), (2, 13), (2, 14), (3, 12), (3, 13), (3, 14), (6, 7), (6, 8), (6, 9), (7, 7), (7, 8), (7, 9), (8, 7), (8, 8), (8, 9)},
    "arc": {(3, 12), (9, 12)},
}


def build_icon_svg(name: str, ink: str, accent: str | None = None) -> str:
    grid = ICON_GRIDS[name]
    acc_set = ICON_ACCENTS[name] if accent else set()
    lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16" shape-rendering="crispEdges">'
    ]
    for y, row in enumerate(grid):
        for x, ch in enumerate(row):
            if ch == "#":
                fill = accent if (y, x) in acc_set else ink
                lines.append(f'  <rect x="{x}" y="{y}" width="1" height="1" fill="{fill}"/>')
    lines.append("</svg>\n")
    return "\n".join(lines)


def generate_icons() -> None:
    ICONS_DIR.mkdir(parents=True, exist_ok=True)
    ink_light = TOKENS["colors"]["light"]["ink"].lower()
    ink_dark = TOKENS["colors"]["dark"]["ink"].lower()
    acc_light = TOKENS["colors"]["light"]["accentInk"].lower()
    acc_dark = TOKENS["colors"]["dark"]["accentInk"].lower()

    for name in ICON_GRIDS:
        (ICONS_DIR / f"icon-{name}-light.svg").write_text(
            build_icon_svg(name, ink_light, acc_light), encoding="utf-8"
        )
        (ICONS_DIR / f"icon-{name}-dark.svg").write_text(
            build_icon_svg(name, ink_dark, acc_dark), encoding="utf-8"
        )
        (ICONS_DIR / f"icon-{name}-1bit.svg").write_text(
            build_icon_svg(name, ink_light, None), encoding="utf-8"
        )
    print(f"wrote 12 16x16 bitmap SVGs to {ICONS_DIR.relative_to(ROOT)}")


# ---------------------------------------------------------------------------
# 2. Pure-NumPy Orthographic 3D Z-Buffer + Freestyle Edges + Bayer/Atkinson
# ---------------------------------------------------------------------------

BAYER_4X4 = (
    np.array(
        [
            [0, 8, 2, 10],
            [12, 4, 14, 6],
            [3, 11, 1, 9],
            [15, 7, 13, 5],
        ],
        dtype=np.float32,
    )
    + 0.5
) / 16.0


def hex_to_rgb(hx: str) -> tuple[int, int, int]:
    h = hx.lstrip("#")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


class MeshBuilder:
    """Collects parametric 3D triangles with material tags: 0=body, 1=recess/dark, 2=accent."""

    def __init__(self) -> None:
        self.tris: list[tuple[np.ndarray, np.ndarray, np.ndarray, int, float]] = []

    def add_quad(self, p0, p1, p2, p3, mat: int = 0, shade_bias: float = 0.0) -> None:
        v0 = np.asarray(p0, dtype=np.float32)
        v1 = np.asarray(p1, dtype=np.float32)
        v2 = np.asarray(p2, dtype=np.float32)
        v3 = np.asarray(p3, dtype=np.float32)
        self.tris.append((v0, v1, v2, mat, shade_bias))
        self.tris.append((v0, v2, v3, mat, shade_bias))

    def add_box(
        self,
        cx: float,
        cy: float,
        cz: float,
        sx: float,
        sy: float,
        sz: float,
        mat: int = 0,
        top_mat: int | None = None,
        front_mat: int | None = None,
        shade_bias: float = 0.0,
    ) -> None:
        x0, x1 = cx - sx / 2, cx + sx / 2
        y0, y1 = cy - sy / 2, cy + sy / 2
        z0, z1 = cz - sz / 2, cz + sz / 2
        tm = mat if top_mat is None else top_mat
        fm = mat if front_mat is None else front_mat

        # +Z front
        self.add_quad((x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1), fm, shade_bias)
        # -Z back
        self.add_quad((x1, y0, z0), (x0, y0, z0), (x0, y1, z0), (x1, y1, z0), mat, shade_bias)
        # +Y top
        self.add_quad((x0, y1, z1), (x1, y1, z1), (x1, y1, z0), (x0, y1, z0), tm, shade_bias)
        # -Y bottom
        self.add_quad((x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1), mat, shade_bias)
        # +X right
        self.add_quad((x1, y0, z1), (x1, y0, z0), (x1, y1, z0), (x1, y1, z1), mat, shade_bias)
        # -X left
        self.add_quad((x0, y0, z0), (x0, y0, z1), (x0, y1, z1), (x0, y1, z0), mat, shade_bias)

    def add_cylinder(
        self,
        cx: float,
        cy: float,
        cz: float,
        radius: float,
        length: float,
        axis: str = "z",
        segs: int = 24,
        mat: int = 0,
        cap_mat: int | None = None,
        shade_bias: float = 0.0,
    ) -> None:
        cm = mat if cap_mat is None else cap_mat
        half = length / 2.0

        def pt(angle: float, along: float, r: float) -> tuple[float, float, float]:
            ca, sa = math.cos(angle) * r, math.sin(angle) * r
            if axis == "z":
                return (cx + ca, cy + sa, cz + along)
            if axis == "y":
                return (cx + ca, cy + along, cz + sa)
            return (cx + along, cy + ca, cz + sa)

        c_pos = pt(0.0, half, 0.0)
        c_neg = pt(0.0, -half, 0.0)

        for i in range(segs):
            a0 = 2 * math.pi * i / segs
            a1 = 2 * math.pi * (i + 1) / segs
            p00 = pt(a0, -half, radius)
            p10 = pt(a1, -half, radius)
            p11 = pt(a1, half, radius)
            p01 = pt(a0, half, radius)
            if axis == "y":
                self.add_quad(p00, p01, p11, p10, mat, shade_bias)
                self.tris.append((np.array(c_pos, np.float32), np.array(p11, np.float32), np.array(p01, np.float32), cm, shade_bias))
                self.tris.append((np.array(c_neg, np.float32), np.array(p00, np.float32), np.array(p10, np.float32), cm, shade_bias))
            else:
                self.add_quad(p00, p10, p11, p01, mat, shade_bias)
                self.tris.append((np.array(c_pos, np.float32), np.array(p01, np.float32), np.array(p11, np.float32), cm, shade_bias))
                self.tris.append((np.array(c_neg, np.float32), np.array(p10, np.float32), np.array(p00, np.float32), cm, shade_bias))


def build_opt_camera() -> MeshBuilder:
    """Compact rangefinder camera (Fujifilm X100VI-inspired)."""
    m = MeshBuilder()
    # Main body (matte grip lower)
    m.add_box(0.0, -0.06, 0.0, 2.30, 1.08, 0.66, mat=0, shade_bias=-0.06)
    # Machined top deck
    m.add_box(0.0, 0.60, 0.0, 2.34, 0.28, 0.70, mat=0, shade_bias=0.10)
    # Bottom anodized baseplate
    m.add_box(0.0, -0.66, 0.0, 2.32, 0.14, 0.68, mat=0, shade_bias=0.05)
    # Optical viewfinder window (top-left front)
    m.add_box(-0.78, 0.59, 0.36, 0.34, 0.18, 0.06, mat=1)
    # Rangefinder secondary sensor window
    m.add_box(-0.36, 0.59, 0.36, 0.12, 0.12, 0.05, mat=1)
    # Hot shoe (center-top)
    m.add_box(0.04, 0.78, -0.02, 0.38, 0.08, 0.36, mat=0, shade_bias=0.14)
    # Shutter speed dial & exposure comp dial (top-right)
    m.add_cylinder(0.56, 0.80, 0.02, 0.20, 0.14, axis="y", segs=20, mat=0, shade_bias=0.12)
    m.add_cylinder(0.95, 0.78, -0.04, 0.14, 0.11, axis="y", segs=18, mat=0, shade_bias=0.10)
    # Shutter release button (ACCENT pink)
    m.add_cylinder(0.86, 0.80, 0.18, 0.09, 0.14, axis="y", segs=16, mat=2)
    # Multi-stage machined lens barrel
    m.add_cylinder(0.08, -0.04, 0.44, 0.56, 0.22, axis="z", segs=28, mat=0, shade_bias=0.06)
    m.add_cylinder(0.08, -0.04, 0.65, 0.48, 0.24, axis="z", segs=28, mat=0, shade_bias=-0.04)
    m.add_cylinder(0.08, -0.04, 0.82, 0.44, 0.14, axis="z", segs=28, mat=0, shade_bias=0.12)
    # Recessed optical glass element
    m.add_cylinder(0.08, -0.04, 0.86, 0.31, 0.09, axis="z", segs=24, mat=1)
    # Subtle lens alignment dot (ACCENT pink)
    m.add_box(0.08, 0.48, 0.64, 0.08, 0.06, 0.08, mat=2)
    return m


def build_dev_hardware() -> MeshBuilder:
    """Exploded ESP32 / OLED module (Teenage Engineering / Nothing CAD style)."""
    m = MeshBuilder()
    # Lower PCB substrate
    m.add_box(0.0, -0.56, 0.0, 2.20, 0.14, 1.56, mat=0, shade_bias=-0.04)
    # 4 corner brass/anodized standoffs
    for sx in (-0.94, 0.94):
        for sz in (-0.62, 0.62):
            m.add_cylinder(sx, -0.32, sz, 0.075, 0.36, axis="y", segs=12, mat=0, shade_bias=0.12)
    # USB-C port shroud on left edge
    m.add_box(-1.08, -0.44, 0.0, 0.28, 0.16, 0.42, mat=0, shade_bias=0.14)
    m.add_box(-1.22, -0.44, 0.0, 0.04, 0.09, 0.30, mat=1)
    # QFN microcontroller package on PCB
    m.add_box(-0.24, -0.43, 0.05, 0.64, 0.12, 0.64, mat=1)
    # Tactile reset button
    m.add_box(0.68, -0.43, 0.32, 0.24, 0.12, 0.24, mat=0, shade_bias=0.10)
    m.add_cylinder(0.68, -0.34, 0.32, 0.07, 0.08, axis="y", segs=12, mat=2)
    # Pin headers along front and back rails
    for i in range(7):
        px = -0.66 + i * 0.22
        m.add_box(px, -0.42, 0.66, 0.07, 0.18, 0.07, mat=0, shade_bias=0.10)
        m.add_box(px, -0.42, -0.66, 0.07, 0.18, 0.07, mat=0, shade_bias=0.10)
    # Exploded floating OLED display housing hovering above PCB
    m.add_box(0.06, 0.46, -0.02, 1.72, 0.20, 1.18, mat=0, shade_bias=0.10)
    # Recessed OLED screen well on top face
    m.add_box(0.06, 0.56, -0.02, 1.38, 0.05, 0.86, mat=1)
    # Active status bar on OLED (ACCENT pink)
    m.add_box(-0.34, 0.59, -0.26, 0.48, 0.04, 0.10, mat=2)
    return m


def build_agt_matrix() -> MeshBuilder:
    """Isometric physical Matrix 3x3 hardware core (Monome / au neon style)."""
    m = MeshBuilder()
    # Stepped milled square base
    m.add_box(0.0, -0.42, 0.0, 2.24, 0.28, 2.24, mat=0, shade_bias=-0.06)
    m.add_box(0.0, -0.18, 0.0, 2.02, 0.24, 2.02, mat=0, shade_bias=0.06)
    # Recessed well tray
    m.add_box(0.0, -0.04, 0.0, 1.74, 0.06, 1.74, mat=1)

    pat = TOKENS["matrix3x3"]["lines"]["AGT"]
    coords = (-0.54, 0.0, 0.54)
    for idx, val in enumerate(pat):
        row, col = divmod(idx, 3)
        x = coords[col]
        z = coords[row]
        if val == 0:
            h = 0.14
            m.add_box(x, -0.02 + h / 2, z, 0.42, h, 0.42, mat=0, shade_bias=-0.12)
        elif val == 1:
            h = 0.44
            m.add_box(x, -0.02 + h / 2, z, 0.44, h, 0.44, mat=0, shade_bias=0.08)
        else:
            h = 0.72
            m.add_box(x, -0.02 + h / 2, z, 0.44, h, 0.44, mat=0, top_mat=2, shade_bias=0.10)
            # Small top bevel cap in accent
            m.add_box(x, -0.02 + h + 0.02, z, 0.36, 0.05, 0.36, mat=2)
    return m


def build_arc_rack() -> MeshBuilder:
    """Modular self-hosted server rack / archive tower (Braun / Dieter Rams stack)."""
    m = MeshBuilder()
    # Base plinth
    m.add_box(0.0, -0.96, 0.0, 1.76, 0.14, 1.44, mat=1)

    blade_ys = (-0.60, -0.02, 0.62)  # Top blade slightly lifted/exploded
    for idx, by in enumerate(blade_ys):
        bias = 0.08 if idx == 2 else 0.02
        m.add_box(0.0, by, 0.0, 1.98, 0.44, 1.56, mat=0, shade_bias=bias)
        # Recessed front face bay
        m.add_box(-0.18, by, 0.78, 1.32, 0.24, 0.06, mat=1)
        # Drive bay vertical dividers
        for dx in (-0.54, -0.18, 0.18):
            m.add_box(dx, by, 0.80, 0.05, 0.24, 0.05, mat=0, shade_bias=0.10)
        # Right-side status LED block (top blade accented pink)
        led_mat = 2 if idx == 2 else 1
        m.add_box(0.72, by, 0.79, 0.22, 0.12, 0.05, mat=led_mat)
        # Left & right rack ear handles
        m.add_box(-0.94, by, 0.82, 0.07, 0.32, 0.10, mat=0, shade_bias=0.14)
        m.add_box(0.94, by, 0.82, 0.07, 0.32, 0.10, mat=0, shade_bias=0.14)

    # Top ventilation louver ribs
    for rz in (-0.42, -0.14, 0.14, 0.42):
        m.add_box(0.0, 0.86, rz, 1.46, 0.05, 0.10, mat=1)
    return m


MODELS = {
    "opt": build_opt_camera,
    "dev": build_dev_hardware,
    "agt": build_agt_matrix,
    "arc": build_arc_rack,
}


def rotation_matrix(yaw_deg: float, pitch_deg: float) -> np.ndarray:
    yaw = math.radians(yaw_deg)
    pitch = math.radians(pitch_deg)
    cy, sy = math.cos(yaw), math.sin(yaw)
    cp, sp = math.cos(pitch), math.sin(pitch)
    ry = np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]], dtype=np.float32)
    rx = np.array([[1, 0, 0], [0, cp, -sp], [0, sp, cp]], dtype=np.float32)
    return rx @ ry


def rasterize_orthographic(
    mesh: MeshBuilder, size: int = 160, yaw_deg: float = -36.0, pitch_deg: float = 28.0
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Return (shade [H,W], mat [H,W], depth [H,W], normal [H,W,3]) buffers."""
    rot = rotation_matrix(yaw_deg, pitch_deg)
    light_dir = np.array([-0.46, 0.78, 0.56], dtype=np.float32)
    light_dir /= np.linalg.norm(light_dir)

    # Project all vertices first to auto-fit tightly with clean margin
    all_pts = []
    transformed = []
    for v0, v1, v2, mat, bias in mesh.tris:
        p0, p1, p2 = rot @ v0, rot @ v1, rot @ v2
        n = np.cross(p1 - p0, p2 - p0)
        nlen = float(np.linalg.norm(n))
        if nlen < 1e-6:
            continue
        n = n / nlen
        # Orthographic view looks along -Z (towards +Z camera)
        if n[2] <= 0.0:
            continue
        all_pts.extend((p0, p1, p2))
        transformed.append((p0, p1, p2, n, mat, bias))

    pts_arr = np.stack(all_pts, axis=0)
    min_xy = pts_arr[:, :2].min(axis=0)
    max_xy = pts_arr[:, :2].max(axis=0)
    span = float(max(max_xy[0] - min_xy[0], max_xy[1] - min_xy[1]))
    center_xy = (min_xy + max_xy) * 0.5
    scale = (size * 0.82) / span

    depth = np.full((size, size), -1e9, dtype=np.float32)
    shade = np.zeros((size, size), dtype=np.float32)
    mat_buf = np.full((size, size), -1, dtype=np.int16)
    norm_buf = np.zeros((size, size, 3), dtype=np.float32)

    for p0, p1, p2, n, mat, bias in transformed:
        s0x = (p0[0] - center_xy[0]) * scale + size * 0.5
        s0y = size * 0.5 - (p0[1] - center_xy[1]) * scale
        s1x = (p1[0] - center_xy[0]) * scale + size * 0.5
        s1y = size * 0.5 - (p1[1] - center_xy[1]) * scale
        s2x = (p2[0] - center_xy[0]) * scale + size * 0.5
        s2y = size * 0.5 - (p2[1] - center_xy[1]) * scale

        x_min = max(0, int(math.floor(min(s0x, s1x, s2x))))
        x_max = min(size - 1, int(math.ceil(max(s0x, s1x, s2x))))
        y_min = max(0, int(math.floor(min(s0y, s1y, s2y))))
        y_max = min(size - 1, int(math.ceil(max(s0y, s1y, s2y))))
        if x_min > x_max or y_min > y_max:
            continue

        denom = (s1y - s2y) * (s0x - s2x) + (s2x - s1x) * (s0y - s2y)
        if abs(denom) < 1e-6:
            continue

        xs = np.arange(x_min, x_max + 1, dtype=np.float32) + 0.5
        ys = np.arange(y_min, y_max + 1, dtype=np.float32) + 0.5
        gx, gy = np.meshgrid(xs, ys)

        w0 = ((s1y - s2y) * (gx - s2x) + (s2x - s1x) * (gy - s2y)) / denom
        w1 = ((s2y - s0y) * (gx - s2x) + (s0x - s2x) * (gy - s2y)) / denom
        w2 = 1.0 - w0 - w1

        inside = (w0 >= -1e-4) & (w1 >= -1e-4) & (w2 >= -1e-4)
        if not np.any(inside):
            continue

        z_interp = w0 * p0[2] + w1 * p1[2] + w2 * p2[2]
        sub_depth = depth[y_min : y_max + 1, x_min : x_max + 1]
        closer = inside & (z_interp > sub_depth)
        if not np.any(closer):
            continue

        ndotl = float(max(0.0, np.dot(n, light_dir)))
        if mat == 1:
            lum = 0.14 + 0.14 * ndotl
        else:
            lum = float(np.clip(0.24 + 0.72 * ndotl + bias, 0.12, 0.96))

        sub_depth[closer] = z_interp[closer]
        shade[y_min : y_max + 1, x_min : x_max + 1][closer] = lum
        mat_buf[y_min : y_max + 1, x_min : x_max + 1][closer] = mat
        norm_buf[y_min : y_max + 1, x_min : x_max + 1][closer] = n

    return shade, mat_buf, depth, norm_buf


def detect_freestyle_edges(mat_buf: np.ndarray, depth: np.ndarray, norm_buf: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Return (silhouette_edges, interior_crease_edges) as 1px boolean masks."""
    fg = mat_buf >= 0
    h, w = mat_buf.shape
    sil_edges = np.zeros((h, w), dtype=bool)
    int_edges = np.zeros((h, w), dtype=bool)

    for dy, dx in ((0, 1), (1, 0)):
        fg_a = fg[: h - dy, : w - dx]
        fg_b = fg[dy:, dx:]
        sil = fg_a ^ fg_b
        dz = np.abs(depth[: h - dy, : w - dx] - depth[dy:, dx:]) > 0.22
        dot = np.sum(norm_buf[: h - dy, : w - dx] * norm_buf[dy:, dx:], axis=-1)
        crease = (dot < 0.76) & fg_a & fg_b
        seam = (mat_buf[: h - dy, : w - dx] != mat_buf[dy:, dx:]) & fg_a & fg_b

        sil_edges[: h - dy, : w - dx] |= sil & fg_a
        sil_edges[dy:, dx:] |= sil & fg_b

        interior = (dz & fg_a & fg_b) | crease | seam
        int_edges[: h - dy, : w - dx] |= interior & fg_a
        int_edges[dy:, dx:] |= interior & fg_b
    return sil_edges, int_edges


def atkinson_dither(lum: np.ndarray, mask: np.ndarray) -> np.ndarray:
    """1-bit Atkinson error diffusion (ideal for thermal printing & OLED)."""
    h, w = lum.shape
    buf = lum.copy()
    out = np.zeros((h, w), dtype=bool)
    for y in range(h):
        for x in range(w):
            if not mask[y, x]:
                continue
            old = buf[y, x]
            new = 1.0 if old >= 0.5 else 0.0
            out[y, x] = new > 0.5
            err = (old - new) / 8.0
            for dy, dx in ((0, 1), (0, 2), (1, -1), (1, 0), (1, 1), (2, 0)):
                ny, nx = y + dy, x + dx
                if 0 <= ny < h and 0 <= nx < w and mask[ny, nx]:
                    buf[ny, nx] += err
    return out


def compose_dithered_rgba(
    shade: np.ndarray,
    mat_buf: np.ndarray,
    sil_edges: np.ndarray,
    int_edges: np.ndarray,
    *,
    light_rgb: tuple[int, int, int],
    dark_rgb: tuple[int, int, int],
    accent_rgb: tuple[int, int, int] | None,
    mode: str = "bayer",
    dark_surface: bool = False,
    scale: int = 3,
) -> Image.Image:
    h, w = shade.shape
    fg = mat_buf >= 0
    is_accent = mat_buf == 2

    # On dark anodized mode, compress top highlights slightly so Bayer grain stays crisp and anodized
    eff_shade = np.clip(shade * 0.82, 0.08, 0.82) if dark_surface else shade

    if mode == "atkinson":
        dither_light = atkinson_dither(eff_shade, fg & ~is_accent)
    else:
        tiled = np.tile(BAYER_4X4, (h // 4 + 1, w // 4 + 1))[:h, :w]
        dither_light = eff_shade > tiled

    rgba = np.zeros((h, w, 4), dtype=np.uint8)
    body_mask = fg & ~is_accent
    rgba[body_mask & dither_light, :3] = light_rgb
    rgba[body_mask & ~dither_light, :3] = dark_rgb
    rgba[body_mask, 3] = 255

    if accent_rgb is not None:
        rgba[is_accent, :3] = accent_rgb
        rgba[is_accent, 3] = 255
    else:
        rgba[is_accent, :3] = dark_rgb
        rgba[is_accent, 3] = 255

    if dark_surface:
        # Outer silhouette glows crisp light off the dark OLED well; interior creases adapt to local tone
        bright_int = int_edges & ~is_accent & (eff_shade >= 0.48)
        dark_int = int_edges & ~is_accent & (eff_shade < 0.48)
        rgba[bright_int, :3] = dark_rgb
        rgba[bright_int, 3] = 255
        rgba[dark_int, :3] = light_rgb
        rgba[dark_int, 3] = 255
        rgba[sil_edges & ~is_accent, :3] = light_rgb
        rgba[sil_edges & ~is_accent, 3] = 255
    else:
        all_edges = (sil_edges | int_edges) & ~is_accent
        rgba[all_edges, :3] = dark_rgb
        rgba[all_edges, 3] = 255

    img = Image.fromarray(rgba, mode="RGBA")
    if scale > 1:
        img = img.resize((w * scale, h * scale), Image.Resampling.NEAREST)
    return img


def generate_3d_renders() -> None:
    OUT_3D_DIR.mkdir(parents=True, exist_ok=True)
    L = TOKENS["colors"]["light"]
    D = TOKENS["colors"]["dark"]

    light_paper = hex_to_rgb(L["surface"])
    light_ink = hex_to_rgb(L["ink"])
    light_accent = hex_to_rgb(L["accentInk"])

    dark_ink = hex_to_rgb(D["ink"])
    dark_well = hex_to_rgb(D["wellBg"])
    dark_accent = hex_to_rgb(D["accentInk"])

    for name, builder in MODELS.items():
        mesh = builder()
        shade, mat_buf, depth, norm_buf = rasterize_orthographic(mesh, size=144)
        sil_edges, int_edges = detect_freestyle_edges(mat_buf, depth, norm_buf)

        # Putty Stone (light mode) — Bayer 4x4 bicromo + separate pink accent
        img_light = compose_dithered_rgba(
            shade,
            mat_buf,
            sil_edges,
            int_edges,
            light_rgb=light_paper,
            dark_rgb=light_ink,
            accent_rgb=light_accent,
            mode="bayer",
            dark_surface=False,
            scale=3,
        )
        img_light.save(OUT_3D_DIR / f"{name}-light.png", optimize=True)

        # Anodized Charcoal (dark mode) — Bayer 4x4 bicromo + adaptive OLED edges + pale-pink accent
        img_dark = compose_dithered_rgba(
            shade,
            mat_buf,
            sil_edges,
            int_edges,
            light_rgb=dark_ink,
            dark_rgb=dark_well,
            accent_rgb=dark_accent,
            mode="bayer",
            dark_surface=True,
            scale=3,
        )
        img_dark.save(OUT_3D_DIR / f"{name}-dark.png", optimize=True)

        # 1-bit Thermal / OLED (Atkinson dithering, pure 2-tone)
        img_thermal = compose_dithered_rgba(
            shade,
            mat_buf,
            sil_edges,
            int_edges,
            light_rgb=(255, 255, 255),
            dark_rgb=(0, 0, 0),
            accent_rgb=None,
            mode="atkinson",
            dark_surface=False,
            scale=2,
        )
        img_thermal.save(OUT_3D_DIR / f"{name}-thermal.png", optimize=True)

        print(f"rendered 3D orthographic dithered assets for {name.upper()} (light, dark, thermal)")


def main() -> int:
    generate_icons()
    generate_3d_renders()
    return 0


if __name__ == "__main__":
    sys.exit(main())
