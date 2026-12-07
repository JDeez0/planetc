#!/usr/bin/env python3
"""Measure a render against the manifest, and say where the two disagree.

    scripts/verify.py                          # the newest render in design-notes/renders/
    scripts/verify.py design-notes/renders/X   # a named one

The sheet (`scripts/paper.py`) draws what `design/` says. The render draws what SwiftUI
does with `design/`. Those are not the same claim, and when they part company the sheet
cannot see it — D-191 lost a flexible spacer and a text style that way, both found only by
measuring a PNG by hand. This script is that measurement, automated: it reads the render's
pixels and compares them to the numbers in the manifest, so a render *verifies itself*.

It measures S5 (the sheet) because that is where the pile of geometry lives. Add beats as
they grow geometry worth checking.

Exit code is 0 when every measurement is within tolerance, 1 otherwise, so it can gate.
"""
from __future__ import annotations

import json
import pathlib
import sys

try:
    from PIL import Image
except ImportError:  # pragma: no cover
    sys.exit("needs Pillow: pip install pillow")

ROOT = pathlib.Path(__file__).resolve().parent.parent
CANVAS_H = 874.0          # the page's height in points; every y below is "above its bottom edge"
TOL = 2.5                 # points. Hairlines are 0.5 pt and land on half-pixels; 2.5 is honest.

INK = (0.55, 0.62, 0.70)  # `sheetInk` #5E6B77 — dark against the sheet, used to find the lines


def load(name):
    return json.loads((ROOT / "design" / name).read_text())


def token(tokens, dotted, default=None):
    """`chrome.field.height` → its value in pt, or `default` when absent."""
    node = tokens
    for part in dotted.split("."):
        if not isinstance(node, dict) or part not in node:
            return default
        node = node[part]
    if isinstance(node, dict) and "$value" in node:
        node = node["$value"]
    if isinstance(node, dict):
        return node.get("value", default)
    return node


def hex_rgb(value):
    value = value.lstrip("#")
    return tuple(int(value[i:i + 2], 16) for i in (0, 2, 4))


class Shot:
    """One render, with the measurements the checks ask for, cached."""

    def __init__(self, path):
        self.path = path
        self.im = Image.open(path).convert("RGB")
        self.w, self.h = self.im.size
        self.scale = self.h / CANVAS_H
        self.px = self.im.load()

    # -- geometry ---------------------------------------------------------
    def hairlines(self, x_lo, x_hi, min_fraction=0.6):
        """Every row that is ink across most of `x_lo…x_hi`, as y above the base."""
        hits, span = [], x_hi - x_lo
        for y in range(self.h):
            dark = 0
            for x in range(int(x_lo * self.scale), int(x_hi * self.scale), 2):
                r, g, b = self.px[x, y]
                if r < 140 and g < 150 and b < 170:
                    dark += 1
            if dark > min_fraction * span * self.scale / 2:
                hits.append(y)
        return self._group(hits)

    def vertical_hairline(self, y_lo, y_hi, min_fraction=0.6):
        """The x of a vertical ink line most of the way through `y_lo…y_hi`."""
        hits, span = [], y_hi - y_lo
        for x in range(self.w):
            dark = 0
            for y in range(int((CANVAS_H - y_hi) * self.scale), int((CANVAS_H - y_lo) * self.scale), 2):
                r, g, b = self.px[x, y]
                if r < 140 and g < 150 and b < 170:
                    dark += 1
            if dark > min_fraction * span * self.scale / 2:
                hits.append(x)
        return [round(x / self.scale, 1) for x in self._group(hits, convert=False)]

    def _group(self, rows, convert=True):
        if not rows:
            return []
        out, cur = [], [rows[0]]
        for y in rows[1:]:
            if y - cur[-1] <= 2:
                cur.append(y)
            else:
                out.append(cur)
                cur = [y]
        out.append(cur)
        if not convert:
            return [round(sum(g) / len(g), 1) for g in out]
        return [round(CANVAS_H - sum(g) / len(g) / self.scale, 1) for g in out]

    def rgb(self, x, y):
        """The pixel at (`x`, `y`), where `y` counts up from the page's bottom edge."""
        px, py = int(round(x * self.scale)), int(round((CANVAS_H - y) * self.scale))
        if not (0 <= px < self.w and 0 <= py < self.h):
            return None
        return self.px[px, py]

    # -- colour -----------------------------------------------------------
    def blob(self, hexv, y_lo, y_hi, x_lo=0, x_hi=None, tol=26, min_px=300):
        """Centroid and diameter of the pixels matching `hexv` inside a window."""
        want = hex_rgb(hexv)
        x_hi = x_hi if x_hi is not None else self.w / self.scale
        xs, ys = [], []
        for y in range(int((CANVAS_H - y_hi) * self.scale), int((CANVAS_H - y_lo) * self.scale)):
            for x in range(int(x_lo * self.scale), int(x_hi * self.scale)):
                r, g, b = self.px[x, y]
                if abs(r - want[0]) < tol and abs(g - want[1]) < tol and abs(b - want[2]) < tol:
                    xs.append(x)
                    ys.append(y)
        if len(xs) < min_px:
            return None
        d = ((max(xs) - min(xs)) + (max(ys) - min(ys))) / 2 / self.scale
        return (round(sum(xs) / len(xs) / self.scale, 1),
                round(CANVAS_H - sum(ys) / len(ys) / self.scale, 1), round(d, 1))


def main(argv):
    tokens = load("tokens.json")
    layout = load("layout.json")

    if len(argv) > 1:
        target = pathlib.Path(argv[1])
    else:
        made = sorted((ROOT / "design-notes" / "renders").iterdir())
        target = made[-1]
    if target.is_dir():
        found = sorted(target.rglob("onboarding-08-sheet.png"))
        shot_path = found[0] if found else target / "onboarding-08-sheet.png"
    else:
        shot_path = target
    if not shot_path.exists():
        sys.exit(f"no render at {shot_path}")

    shot = Shot(shot_path)
    print(f"→ verifying {shot_path.relative_to(ROOT)}  ({shot.w}×{shot.h} px, {shot.scale:.2f} px/pt)\n")

    cell = token(tokens, "grid.cell", 40)
    field = token(tokens, "chrome.field.height", 80)
    picker = token(tokens, "chrome.field.pickerHeight", 100)
    block_bottom = token(tokens, "chrome.sheet.blockBottom", 104)
    sheet_base = layout["elements"]["plan.sheet"]["y"]["bottom"]
    box_top = sheet_base + block_bottom + 5 * field + picker
    box_floor = sheet_base + block_bottom
    swatch = token(tokens, "chrome.swatch.size", 28)
    gap = token(tokens, "chrome.swatch.gap", 16)
    row_gap = token(tokens, "chrome.swatch.rowGap", 8)
    label_w = token(tokens, "chrome.swatch.labelWidth", 68)
    inset = token(tokens, "chrome.field.inset", 16)
    rail_l = cell + inset

    rows, failures = [], 0

    def check(name, expected, measured, note=""):
        nonlocal failures
        if measured is None:
            rows.append((name, expected, "—", "missing", False))
            failures += 1
            return
        delta = measured - expected
        ok = abs(delta) <= TOL
        failures += 0 if ok else 1
        rows.append((name, f"{expected:g}", f"{measured:g}", f"{delta:+g}", ok))

    # the box and its seams, read as one set of hairlines
    lines = shot.hairlines(cell, 9 * cell)
    print(f"   hairlines found at y = {lines}\n")
    wanted = [box_top] + [box_floor + k * field for k in range(6)]  # box top + five seams + floor
    if picker > 0:                                                  # the picker's seam is at 100
        wanted = [box_top, box_floor + 5 * field] + [box_floor + k * field for k in range(5)] + [box_floor]
    for w in sorted(set(wanted), reverse=True):
        near = min(lines, key=lambda v: abs(v - w)) if lines else None
        check(f"hairline y={w:g}", w, near if near is not None and abs(near - w) <= 6 else None)

    # the sheet's base is the panel's own edge, not an ink line — find it at x = 20 pt
    edge = None
    for y in range(int((CANVAS_H - sheet_base - 40) * shot.scale), int((CANVAS_H - sheet_base + 40) * shot.scale)):
        r, g, b = shot.px[int(20 * shot.scale), y]
        if r + g + b < 330:
            edge = CANVAS_H - y / shot.scale
            break
    check("sheet base y", sheet_base, round(edge, 1) if edge else None)

    # the Date?/Time? divider: the third section down from the top (picker, Gate, Repeat, Date)
    mid = shot.vertical_hairline(box_floor + 2 * field + 6, box_floor + 3 * field - 6)
    # the box's own borders are vertical too; ignore them or they answer for the divider
    inside = [x for x in mid if cell + 8 < x < 9 * cell - 8]
    check("Date/Time divider x", 5 * cell, inside[0] if inside else None)

    # the picker's two rows and their pitch, by colour — the palette's own hexes
    # the block of two rows is centred in the picker's section
    block = 2 * swatch + row_gap
    top_y = box_top - (picker - block) / 2 - swatch / 2
    bot_y = top_y - (swatch + row_gap)
    order = [f"color.swatch.{i}" for i in range(2, 12)]
    found = []
    for i, key in enumerate(order, start=2):
        hexes = tokens.get("color", {}).get(f"swatch.{i}", {})
        hexv = hexes.get("$value") if isinstance(hexes, dict) else None
        if not hexv:
            continue
        blob = shot.blob(hexv, box_floor + 5 * field - 6, box_top - 6)
        if blob:
            found.append((i, blob))
    top = [b for i, b in found if i <= 5]
    bottom = [b for i, b in found if i >= 6]
    if top:
        # swatch 1 is unpainted (it *is* the surface), so the first blob found is swatch 2
        first = rail_l + label_w + gap + swatch / 2 + (swatch + gap)
        check("top row 2nd swatch x", first, top[0][0])
        check("top row y", top_y, top[0][1])
        if len(top) > 1:
            check("swatch pitch", swatch + gap, round(top[1][0] - top[0][0], 1))
        check("swatch diameter", swatch, top[0][2])
    if bottom:
        first = rail_l + label_w - 3 * ((swatch + gap) / 2) + gap + swatch / 2
        check("bottom row 1st swatch x", first, bottom[0][0])
        check("bottom row y", bot_y, bottom[0][1])
    check("swatches found", 10, len(found))

    # the first swatch is the **panel's** own colour, so it must match the surface beside it: the box's
    # gradient drawn in the box's coordinates and clipped to the disc (D-197, D-203). A derivation that
    # has drifted — `distanceFromBoxTop` is the one number here that is derived rather than stated —
    # shows up as a step; nothing else in this file measures colour, and four renders of geometry could
    # not see it. It is also what will catch the box's fill and the disc's paint parting company.
    one_x = rail_l + label_w + gap + swatch / 2
    disc, near = shot.rgb(one_x, top_y), shot.rgb(one_x + 26, top_y)
    if disc and near:
        step = max(abs(a - b) for a, b in zip(disc, near))
        ok = step <= 3
        failures += 0 if ok else 1
        rows.append(("swatch 1 is the surface (Δ/255)", "≤ 3", str(step),
                     "ok" if ok else "a step", ok))
    else:
        failures += 1
        rows.append(("swatch 1 is the surface (Δ/255)", "≤ 3", "—", "missing", False))

    width = max(len(r[0]) for r in rows)
    print(f"   {'measurement'.ljust(width)}  {'expect':>7}  {'found':>7}  {'Δ':>6}")
    for name, exp, got, delta, ok in rows:
        print(f"   {'ok ' if ok else 'BAD'} {name.ljust(width)}  {exp:>7}  {got:>7}  {delta:>6}")

    print()
    if failures:
        print(f"✗ {failures} measurement(s) disagree with design/ — the render, not the manifest, is the truth")
        return 1
    print("✓ every measurement agrees with design/")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
