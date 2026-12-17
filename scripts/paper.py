#!/usr/bin/env python3
"""Every screen as a live paper sheet — the layout, from the data, with no render.

**What this is and is not** (D-239). It is a *locator*: the fastest way to answer "where does this sit" for
free. It is **not** the arbiter of how anything looks — it re-implements the SwiftUI shapes by hand (the dub,
the raindrop, the vanish, the swatch stagger, the arc light), so the two can drift, and only `scripts/verify.py`
measuring a real render can settle a disagreement. The founder's ruling is that this cost is worth the instant
preview; a later pass should read that ruling before proposing to delete any of it.

    scripts/paper.py                 write samples/ghost/index.html (every beat, one page)
    scripts/paper.py S3b             same, but open on one beat (adds `?beat=S3b`)
    scripts/paper.py --open          write and print the URL

Each panel is 402 × 874 at 1:1 in an SVG: the words come from `COPY.md`, the anchors from
`design/layout.json`, the sizes and colours from `design/tokens.json`. A baseline lands exactly
where `Placed` puts it, so a number can be checked against the manifest without a Codemagic run.

What this is not: a likeness. The font is the browser's, not SF Pro, so glyph widths and line
wrapping are approximations; anything a stack lays out (the plan sheet), anything animated (the
arc, the dub rising) and anything composited (the blur on S7) is drawn as a marker or left out.
It answers *where things sit*, which is the question a layout edit asks.

A move is still checked one element at a time, against the real render:
"""

import colorsys
import html
import json
import math
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LAYOUT = ROOT / "design/layout.json"
TOKENS = ROOT / "design/tokens.json"
COPY = ROOT / "COPY.md"
# where each screen sits on the node canvas, and which transitions join them (D-251)
GRAPH = ROOT / "design/graph.json"
OUT = ROOT / "samples/ghost/index.html"

sys.path.insert(0, str(Path(__file__).resolve().parent))
import graphview                                                    # noqa: E402

def _side_light(uid, index):
    """An angle for one light, from the figure's own id — **irregular, and the same every time**.

    The founder asked for light arriving from "different random sides", and a true random would be
    wrong here: the page is regenerated on every change, so a random angle would move the planet's
    lighting every time the file was built (D-271 records what a date-dependent drawing cost). Deriving
    the angle from the id gives the look of chance with none of the drift — `7A`, `8A`, `8B` and `12A`
    each get their own lighting and each keeps it."""
    base = sum(ord(c) for c in uid) * 37
    return (base + index * 131) % 360


def _orb(uid, colour, cx, cy, r, key, core_a, mid_a, rim_a, shade_a, lights, ring_w=1.5,
         fast=False, ring_a=0.0, ring_colour=None, ring_opacity=0.9,
         rim_target="#000000", body_at=None, shade_colour="#000000", shade_angle=None):
    """**A body in three gradients** (founder, 10 Dec). One function, so the sun and the planets are made
    the same way and differ only in their numbers and in their flags:

    1. **the body** — a radial with an off-centre hotspot, `colour` taken `core_a`, `mid_a` and `rim_a` of
       the way toward `rim_target`, so the light sits in a corner and the far side of the disc falls away;
    2. **a diagonal shade** — nothing at the top left to `shade_a`'s deepest value at the bottom right;
    3. **one directional gradient per light**, each entering from its own side.

    Three flags, each earned by an instruction rather than by taste: **`fast`** is the planet's timing,
    kept off the star (D-346); **`rim_target`** lets a body darken toward a colour that is not black; and
    **`body_at`** overrides where the body turns over, so one body can be given a slower fade than the
    other without either of them moving (D-350).
    """
    core = _mix(colour, rim_target, core_a)
    mid = _mix(colour, rim_target, mid_a)
    rim = _mix(colour, rim_target, rim_a)
    s1, s2 = shade_a[1], shade_a[2]

    if body_at:
        body_mid, body_rim = body_at
    else:
        body_mid, body_rim = (0.18, 0.5) if fast else (0.42, 1.0)
    shade_from, shade_mid, shade_deep = (0.02, 0.3, 0.7) if fast else (0.1, 0.55, 1.0)
    if shade_angle is None:
        shade_angle = 45.0
    light_dim, light_gone = (0.18, 0.5) if fast else (0.5, 1.0)
    light_dim_ratio = 0.35 if fast else 0.3

    light_defs, light_shapes = "", ""
    for n, (angle, strength) in enumerate(lights):
        rad = math.radians(angle)
        dx, dy = math.cos(rad), math.sin(rad)
        light_defs += (
            f'<linearGradient id="{key}lit{n}-{uid}" x1="{0.5 - 0.5 * dx:g}" y1="{0.5 - 0.5 * dy:g}" '
            f'x2="{0.5 + 0.5 * dx:g}" y2="{0.5 + 0.5 * dy:g}">'
            f'<stop offset="0" stop-color="{colour}" stop-opacity="{strength:g}"/>'
            f'<stop offset="{light_dim:g}" stop-color="{colour}" '
            f'stop-opacity="{strength * light_dim_ratio:g}"/>'
            f'<stop offset="{light_gone:g}" stop-color="{colour}" stop-opacity="0"/>'
            f'</linearGradient>'
        )
        light_shapes += (
            f'<rect x="{cx - r:g}" y="{cy - r:g}" width="{2 * r:g}" height="{2 * r:g}" '
            f'fill="url(#{key}lit{n}-{uid})" clip-path="url(#{key}clip-{uid})"/>'
        )

    body = (
        f'<stop offset="0" stop-color="{core}"/>'
        f'<stop offset="{body_mid:g}" stop-color="{mid}"/>'
        f'<stop offset="{body_rim:g}" stop-color="{rim}"/>'
        + (f'<stop offset="1" stop-color="{rim}"/>' if body_rim < 1.0 else '')
    )
    shade = (
        f'<stop offset="{shade_from:g}" stop-color="{shade_colour}" stop-opacity="0"/>'
        f'<stop offset="{shade_mid:g}" stop-color="{shade_colour}" stop-opacity="{s1:g}"/>'
        f'<stop offset="{shade_deep:g}" stop-color="{shade_colour}" stop-opacity="{s2:g}"/>'
        + (f'<stop offset="1" stop-color="{shade_colour}" stop-opacity="{s2:g}"/>' if fast else '')
    )

    return (
        f'<defs>'
        f'<radialGradient id="{key}-{uid}" cx="0.34" cy="0.26" fx="0.28" fy="0.18" r="0.92">{body}'
        f'</radialGradient>'
        f'<clipPath id="{key}clip-{uid}"><circle cx="{cx:g}" cy="{cy:g}" r="{r:g}"/></clipPath>'
        f'<linearGradient id="{key}shade-{uid}" x1="{0.5 - 0.5 * math.cos(math.radians(shade_angle)):g}" '
        f'y1="{0.5 - 0.5 * math.sin(math.radians(shade_angle)):g}" '
        f'x2="{0.5 + 0.5 * math.cos(math.radians(shade_angle)):g}" '
        f'y2="{0.5 + 0.5 * math.sin(math.radians(shade_angle)):g}">{shade}'
        f'</linearGradient>'
        f'{light_defs}'
        f'</defs>'
        f'<circle cx="{cx:g}" cy="{cy:g}" r="{r:g}" fill="url(#{key}-{uid})"/>'
        f'<rect x="{cx - r:g}" y="{cy - r:g}" width="{2 * r:g}" height="{2 * r:g}" '
        f'fill="url(#{key}shade-{uid})" clip-path="url(#{key}clip-{uid})"/>'
        f'{light_shapes}'
        f'<circle cx="{cx:g}" cy="{cy:g}" r="{r:g}" fill="none" '
        f'stroke="{ring_colour or _mix(colour, rim_target, ring_a)}" '
        f'stroke-width="{ring_w:g}" opacity="{ring_opacity:g}"/>'
    )


def _sun_orb(uid, planet, cx, cy, r):
    """The star: the form above at its gentler numbers (D-340…D-342)."""
    # **its ring is a touch brighter and more saturated than the colourway itself** (founder,
    # 10 Dec): the pure hue pushed toward a cleaner blue and drawn at full opacity, so the star's edge
    # stays the one fully-lit line on the screen
    # **the star's two directions are its own, and its dark side is not dark** (founder, 10 Dec): the
    # light arrives from an angle derived from the figure's id and the shade falls from a second one, so
    # no two screens are lit alike and none of them changes when the page is rebuilt (D-344's rule). The
    # shade itself is **an ultralight chartreuse, almost white** rather than black — the far side of the
    # star is lit, not shadowed, which is what makes it read as a star rather than as a sphere.
    # **the star is blue again, and more so** (founder, 10 Dec): the three body stops come back toward
    # the colourway — 0.22 · 0.58 · 0.90 became **0.05 · 0.35 · 0.72** — and the light it carries is
    # stronger (0.5 → 0.7). The chartreuse shade stays, so the far side is still lit rather than dark;
    # what changes is how much blue there is to be lit.
    return _orb(uid, planet, cx, cy, r, "sun", 0.05, 0.35, 0.72, (0.1, 0.28, 0.66),
                [(_side_light(uid, 0), 0.7)], ring_colour=_mix(planet, "#3F7FFF", 0.4),
                ring_opacity=1.0, shade_colour="#F0FFD6", shade_angle=_side_light(uid, 3))


def _mix(hex_a, hex_b, amount):
    """`amount` of the way from `hex_a` to `hex_b`. Colours are mixed where they are *derived* from
    other colours, so a hue that belongs to the product has one home rather than two hexes that can
    drift apart (D-302, D-312)."""
    a = [int(hex_a[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(hex_b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#{:02X}{:02X}{:02X}".format(*[round(x + (y - x) * amount) for x, y in zip(a, b)])


# **The form's four experiments** (founder, 10 Dec). Each is a complete set of the same roles, so a
# panel's number and its palette together say exactly one thing, and swapping which panel wears which
# is one line. `amount` is how far a role is mixed toward `color.base`; `flat` drops the gradient.
PRESETS = {
    # A · flat and barely there: no gradient anywhere, the box a shade above the sheet
    # **the outlines and dividers sit brighter on the panels** (founder, 15 Dec, twice): edge 0.62 →
    # 0.44, hair 0.88 → 0.48 — both up, the section breaks especially, so they read over the blur
    "A": dict(surface=(0.985, 0.985), box=(0.955, 0.955), edge=0.0, hair=0.58, glow=0.10,
              flat=True, hold=0.0, label="flat, barely there"),
    # B · a deep gradient: the sheet darkens toward its foot, the box a shade above it
    "B": dict(surface=(0.99, 0.95), box=(0.965, 0.925), edge=0.54, hair=0.82, glow=0.16,
              flat=False, hold=0.55, label="deep gradient"),
    # C · the box the darker of the two: the surface lifts, the box sinks into it, the outline stronger
    "C": dict(surface=(0.96, 0.91), box=(0.99, 0.975), edge=0.46, hair=0.78, glow=0.14,
              flat=False, hold=0.55, label="box darker than sheet"),
    # D · the line only: nothing is filled at all, so the black ground *is* the sheet
    "D": dict(surface=(1.0, 1.0), box=(1.0, 1.0), edge=0.48, hair=0.74, glow=0.0,
              flat=True, hold=0.0, label="outline only, no fill"),
}

# which panel wears which experiment, so the whole board can be re-lettered by editing this table
PANEL_PALETTE = {
    # **every panel wears the flat, barely-there palette** (founder, 15 Dec): the subtle translucent
    # version — `A`, the one `6N` already wore — not the outline-only `D` it was mistaken for
    "gateSecond": "A", "gateOptions": "A", "timeOneOff": "A", "timeOneOn": "A",
    "datePicker": "A", "timePicker": "A", "repeatLocked": "A", "repeatUnlocked": "A",
    "punishmentOptions": "A", "punishmentCustom": "A", "goalOptions": "A", "unitsMenu": "A",
    "charge": "A", "durationOptions": "A", "gateEmpty": "A", "gateOne": "A", "gateTwo": "A",
    "gateThree": "A", "gateOptionsOne": "A", "gateOptionsTwo": "A",
}


def _theme(tone, base, preset="B"):
    """**The dark form system** (founder, 10 Dec). One tone — the plan's own colour — the page's black,
    and a preset that says how each role is made. Nothing here is a new hex: every value is either
    `tone` or `color.text`, mixed toward `color.base`, so a change to a colourway or to black moves the
    whole form at once.

    | role | what it is | what it draws |
    |---|---|---|
    | `surface_far` / `surface_near` | the tone mixed toward black, by the preset's two amounts | the sheet and the panel ground, top → bottom |
    | `box_far` / `box_near` | the same, by the box's two amounts | the form box and its rows |
    | `edge` | the tone, closer to its own colour | the box's outline, every pill, every toggle ring |
    | `hair` | the tone, nearer the black | the dividers between sections |
    | `glow` + `glow_opacity` | the tone, behind the surface; 0 means no glow at all | the light under the sheet |
    | `ink` / `ink_muted` | the app's own text, mixed toward black | every word on the form |
    """
    p = PRESETS[preset]
    sf, sn = p["surface"]
    bf, bn = p["box"]
    flat = p["flat"]
    return {
        "preset": preset,
        "label": p["label"],
        "flat": flat,
        "hold": p["hold"],
        "surface_far": _mix(tone, base, sf),
        "surface_near": _mix(tone, base, sf if flat else sn),
        "box_far": _mix(tone, base, bf),
        "box_near": _mix(tone, base, bf if flat else bn),
        "edge": _mix(tone, base, p["edge"]),
        "hair": _mix(tone, base, p["hair"]),
        "glow": _mix(tone, base, 0.70),
        "glow_opacity": p["glow"],
        # **the three ranks of word, in neutral greys** (founder, 10 Dec): no text takes its colour from
        # the sheet it sits on, because a tinted word on a tinted ground is how text disappears. Labels
        # are a mid grey, values a light one, and anything not in force a dark one — the same three
        # values on every screen, on every palette, so legibility is not a per-panel judgement.
        "label_ink": "#A0A0A8",
        "ink": "#C9C9D2",
        "ink_muted": "#70707A",
    }


# What each beat puts on the screen. Copy is named by its `COPY.md` id, elements by their
# `design/layout.json` key, so neither the words nor the numbers are repeated here. Markers are
# the few things a view draws rather than places: the sun, the dub, the pill, the swatches, the
# counter. Beats with nothing yet in the manifest say so instead of guessing.
BEATS = [
    ("0A", "launch", [("copy", "wordmark", "C-001")]),
    ("1A", "premise", [
        ("copy", "left.line1", "C-002"),
        ("copy", "left.line2", "C-003"),
        ("copy", "left.line3", "C-004"),
        ("button", "continueButton", "C-005"),
    ]),
    ("2A", "star", [
        ("copy", "left.line1", "C-006"),
        ("copy", "left.line2", "C-007"),
        ("copy", "s2.line3", "C-008"),
        ("swatches", "left.swatches"),
        ("button", "continueButton", "C-005"),
    ]),
    ("3A", "dubFirst", [
        ("copy", "s3.line1", "C-009"),
        ("sun", "sun"),
    ]),
    ("3B", "dubSecond", [
        ("copy", "s3.line1", "C-009"),
        ("sun", "sun"),
        ("dub", None),
    ]),
    ("3C", "dubThrown", [
        ("sun", "sun"),
        ("drop", "sun", "the same drop, on the sun, in dark blue (D-219)"),
        ("button", "continueButton", "C-005"),
        ("counter", None),
    ]),
    ("4A", "plans", [
        ("glow", None, None),
        ("copy", "plans.line1", "C-011"),
        ("sun", "sun"),
        ("counter", None),
    ]),
    # **Gen's introduction, and the sequence's fifth beat** (D-285): the app's personified host, her
    # face the blended mark, her line the first person. It was drawn as a concept screen arguing with
    # the plan sheet; it is now an onboarding beat that leads nowhere until the founder narrates the
    # way out. The sheet therefore begins at 6A (D-285's renumber).
    # **no bar on Gen's screen** (founder, 10 Dec): the tab bar came with 11B's figure and was never
    # asked for on this beat — a screen inside onboarding should not carry the app's chrome. The mark
    # and her two lines are all that is left, which is what the beat is for.
    ("5A", "meetGen", [("ground", None, None),
                        ("ledge", None, None),
                        ("glow", "bottom", None),
                        ("marker", None,
                          "Gen, the app's personified host: her face is the mark, her voice the first "
                          "person. Swipe up returns to the System (12A); swipe down opens the plan sheet (6A)"),
                         ("blob", None, ""),
                          ("prompt", None, None)]),
    # **Gen's text entry** (founder, 15 Dec): the bottom of 5A opens a prompt field with the keyboard.
    ("5B", "genTyping", [("ground", None, None), ("ledge", None, None), ("glow", "bottom", None),
                          ("marker", None, "Gen's text entry — the prompt in focus, the keyboard up"),
                          ("blob", None, ""), ("kb", None, None)]),
    ("6A", "sheet", [("sheet", "plan.sheet", "C-013", "6A"), ("marker", None, "the seven fields are a stack")]),
    ("6B", "sheetSkipped", [("sheet", "plan.sheet", "C-014", "6B"), ("marker", None, "blurred — Tier B, the render's")]),

    # Ordered by the box's own sections — colour, gate, time, charge — and every select shows both its
    # state and the options it opens (founder, 8 Dec). State and options are separate variants because
    # they answer different questions: what it looks like when set, and what can be chosen.
    # **the sheet comes back with the title in it** (founder, 10 Dec): the person has typed, the keyboard
    # is gone, and the Title section holds what they wrote — `study`, our example planet — centred in
    # its band with no label and no box. Nothing else on the form has been filled yet.
    # **the title being typed** (founder, 10 Dec): the sheet stays exactly where it is and the form behind
    # the field is **blurred**, the iOS keyboard's space is **blocked out** at the foot, and the field is
    # one line above it — `Title?` and an orange rule, the same shape as 5A's prompt.
    ("6C", "titleTyping", [("sheet", "plan.sheet", "C-013", "6C"),
                            ("marker", None, "the form out of focus behind the field; the keyboard is 336 pt of blocked space")]),
    # Ordered by the box's own sections — colour, gate, time, charge — and every select shows both its
    # state and the options it opens (founder, 8 Dec). State and options are separate variants because
    # they answer different questions: what it looks like when set, and what can be chosen.
    # **the sheet comes back with the title in it** (founder, 10 Dec): the person has typed, the keyboard
    # is gone, and the Title section holds what they wrote — `study`, our example planet — centred in
    # its band with no label and no box. Nothing else on the form has been filled yet.
    ("6D", "sheetTitleTyped", [("sheet", "plan.sheet", "C-013", "6D"),
                                ("marker", None, "`study` sits alone in the middle of the Title section")]),
    # **and then the next field up the list** (founder, 10 Dec): the same moment as 6C, for the
    # Description — the form blurred, the keyboard up, `Description` over its rule.
    # **and then the next field up the list** (founder, 10 Dec): the same moment as 6C, for the
    # Description — the form blurred, the keyboard up, `Description` over its rule.
    ("6E", "descriptionTyping", [("sheet", "plan.sheet", "C-013", "6E"),
                                  ("marker", None, "the second field, the same moment as 6C one section up")]),
    # **the title being typed** (founder, 10 Dec): the sheet stays exactly where it is and the form behind
    # the field is **blurred**, the iOS keyboard's space is **blocked out** at the foot, and the field is
    # one line above it — `Title?` and an orange rule, the same shape as 5A's prompt.
    # **the sheet again, with the description in it** (founder, 10 Dec): the second return — the person
    # has typed both text fields, and both now sit alone in their bands: `study` and `math`.
    ("6F", "sheetDescriptionTyped", [("sheet", "plan.sheet", "C-013", "6F"),
                                      ("marker", None, "`study` and `math`, each alone in its own section")]),
    ("6G", "charge", [("panel", "plan.sheet", None, "charge"),
                       ("marker", None, "the charge: a wheel of three, the value in force centred")]),
    ("6H", "timeOneOff", [("panel", "plan.sheet", None, "timeOneOff"),
                           ("marker", None, "one time, due date off — the due line greyed, not gone")]),
    ("6I", "timeOneOn", [("panel", "plan.sheet", None, "timeOneOn"),
                          ("marker", None, "one time, due date on — the date and time in force")]),
    ("6J", "datePicker", [("panel", "plan.sheet", None, "datePicker"),
                           ("marker", None, "the month view: today, and the future. Weekday initials are C-048, unwritten")]),
    ("6K", "timePicker", [("panel", "plan.sheet", None, "timePicker"),
                           ("marker", None, "the time wheel, 11:59 pm by default")]),
    ("6L", "repeatLocked", [("panel", "plan.sheet", None, "repeatLocked"),
                             ("marker", None, "repeat with Streak on — locked at 7 days + all lost")]),
    ("6M", "repeatUnlocked", [("panel", "plan.sheet", None, "repeatUnlocked"),
                               ("marker", None, "repeat with Streak off — goal and punishment become the person's")]),
    ("6N", "punishmentOptions", [("panel", "plan.sheet", None, "punishmentOptions"),
                                  ("marker", None, "what a missed turn can cost: two options")]),
    ("6O", "goalOptions", [("panel", "plan.sheet", None, "goalOptions"),
                            ("marker", None, "the goal as a value wheel, its period button beside it")]),
    ("6P", "unitsMenu", [("panel", "plan.sheet", None, "unitsMenu"),
                          ("marker", None, "the goal's unit menu: four periods to commit over")]),
    ("6Q", "gateEmpty", [("panel", "plan.sheet", None, "gateEmpty"),
                          ("marker", None, "the gate panel at first: only the `select` field — no gate set yet")]),
    ("6R", "gateOptions", [("panel", "plan.sheet", None, "gateOptions"),
                            ("marker", None, "the gate menu, first opening: camera, comment and score all available")]),
    # **the `custom` submenu** (founder, 14 Dec): opened from `custom` on `6N`, a track with its value
    # above it and `day(s) missed lost` alongside — proportion of the planet's earned points, 10–90 %.
    ("6S", "punishmentCustom", [("panel", "plan.sheet", None, "punishmentCustom"),
                                 ("marker", None, "the custom penalty: day(s) missed with its toggle, and a percentage slider, 10 to 90")]),
    # **the duration options** (founder, 15 Dec): how long the scheduled occurrence lasts; opened
    # from the Duration row in the time panel, default `30 min`
    ("6T", "durationOptions", [("panel", "plan.sheet", None, "durationOptions"),
                               ("marker", None, "the duration menu: 15 min, 30 min, 45 min, 1 hr, 2 hr")]),
    # **the gate panel grows as gates are added** (founder, 15 Dec): one row per chosen gate, the
    # `select` field moving down; a reopened menu shows the chosen gate(s) darkened.
    ("6U", "gateOne", [("panel", "plan.sheet", None, "gateOne"),
                       ("marker", None, "one gate set above the `select` field that adds another")]),
    ("6V", "gateTwo", [("panel", "plan.sheet", None, "gateTwo"),
                       ("marker", None, "two gates set, the select field moved down to make room")]),
    ("6Y", "gateThree", [("panel", "plan.sheet", None, "gateThree"),
                         ("marker", None, "all three gates set — camera, comment, score")]),
    ("6W", "gateOptionsOne", [("panel", "plan.sheet", None, "gateOptionsOne"),
                              ("marker", None, "the gate menu reopened: the chosen gate is darkened, the other two still open")]),
    ("6X", "gateOptionsTwo", [("panel", "plan.sheet", None, "gateOptionsTwo"),
                              ("marker", None, "the gate menu with two gates set: only the last is still open")]),
    ("7A", "planetBorn", [
        ("born", None, "the planet arriving around the sun"),
        ("counter", None),
    ]),
    # **the same screen as `8A` with nothing to throw at** (founder, 10 Dec): `7B` sits beside the birth
    # and shows what the System looks like once a planet is up — sun, planet, orbit, the counter and the
    # dub at rest — with the arc removed, because the arc is what *8A* is about.
    ("7B", "arcWithoutArc", [
        ("born", "lift-40", "the same sun, planet and oval as `7A`, lifted — and set 40 pt lower than `8A`"),
        ("dub", None),
        ("counter", None),
        ("marker", None, "`8A` with the arc taken away: the planet, the dub and nothing to aim along"),
    ]),
    # **7C — the System after the throw, the planet greyed out** (founder, 15 Dec): the 7A variant
    # 8C's `continue` lands on, instead of the blank 9A.
    ("7C", "planetGreyed", [("spent", "grey", None), ("counter", None),
                            ("marker", None, "7A's System after the throw — the planet greyed out, its saturation gone")]),
    ("8A", "arc", [
        ("born", "lift", "the same sun, planet and oval as S6, lifted — S7 is S6 with the arc and the dub added"),
        ("arc", None, None),
        ("dub", None),
        ("counter", None),
        ("marker", None, "C-017 above the dub and C-018/C-019 in the arc's own picker are the render's stacks"),
    ]),
    ("8B", "arcWide", [
        ("born", "lift", "the same sun, planet and oval as S6, lifted"),
        ("arc", "wide", None),
        ("dub", "tilt", None),
        ("counter", None),
        ("marker", None, "the arc from twice the radius over the same span, lit from inside the cup (D-209)"),
    ]),
    ("8C", "arcScored", [
        ("born", "vanish", "the same sun and oval as S6, in its own place — and the planet drawn as a "
                          "burst: two small arcs at the middle and six rays pointing at it (D-229…D-233)"),
        ("scoreburst", None, "four short, faint rays around the score's digit (D-235)"),
        ("counter", "2", None),
        ("drop", None, "a maroon raindrop three quarters of the planet's diameter, on its top right, just "
                       "inside the rim (D-218)"),
        ("button", "continueButton", "C-005"),
        ("marker", None, "S7c: the throw is over — no arc, no dub, and the score reads 2"),
    ]),
    ("9A", "close", [("marker", None, "S8 closes on a blurred System — the blur is the render's")]),
    ("10A", "open", [("counter", None), ("marker", None, "the tab bar appears — chrome, placed by tokens")]),

    # The planet card: what a planet says when it is clicked after it exists (founder, 8 Dec). Two
    # variants because a planet is one of two shapes — due once, or committed to a goal — and the
    # fourth line carries whichever gates it demands.
    ("11A", "planetCardDue", [("counter", None),
                              ("card", "plan.sheet", None, "due"),
                              ("marker", None, "the counter stays because the card is a popup over the System")]),
    ("11B", "planetCardRepeat", [("counter", None),
                                  ("card", "plan.sheet", None, "repeat"),
                                  ("marker", None, "the same card with a Goal in place of the Due line")]),

    # The main screen itself: the whole System, with the bar that D-24 gives it. Its own row, because
    # every other row is a surface *of* the app and this is the app.
    ("12A", "systemBar", [("born", None, ""),
                          ("counter", None),
                          ("genmark", None),
                          ("tabbar", None),
                          ("marker", None, "the System, complete, with the five tabs of D-24 beneath it")]),

    # **a copy of Gen's screen, at the foot of the canvas** (founder, 10 Dec): the same drawing placed
    # last of all, so the next beat has somewhere to be built from. It keeps the bar 5A lost, because
    # the copy was taken before the bar came off, and it holds nothing new of its own.
    ("13A", "genDraft", [("ground", None, None),
                         ("ledge", None, None),
                         ("glow", "bottom", None),
                         ("marker", None,
                          "a copy of Screen 5A, placed at the foot of the canvas as somewhere to build "
                          "the next beat; the bar came off 5A and stayed here"),
                         ("blob", None, ""),
                         ("prompt", None, None),
                         ("tabbar", None)]),
    # **the Plans tab** (founder, 15 Dec): the messaging-shaped list — preview bars that expand in
    # place. Two example planets from the frame-6 objects: `study`/`math` in the plan's own warm
    # swatch, and `math`/`study` in the second swatch blue with a score gate and a streak goal.
    ("14A", "plansList", [("plans", None, "list"), ("tabbar", "plans", None),
                          ("marker", None, "the Plans tab: two planets as preview bars; tap one to expand")]),
    ("14B", "planScreen", [("plans", None, "detail"), ("tabbar", "plans", None),
                          ("marker", None, "tapping a plan opens its own screen — swatch, name, `details`")]),
    ("14C", "planDetails", [("plans", None, "details"), ("tabbar", "plans", None),
                           ("marker", None, "the details screen — gate, time, duration, charge, score history")]),
    # **the Calendar tab** (founder, 15 Dec; D-401): month, day, and the drag-create ghost.
    ("15A", "calendarMonth", [("calendar", None, "month"), ("tabbar", "calendar", None),
                              ("marker", None, "the Calendar tab: December 2026, Monday first, marks under the dates")]),
    ("15B", "calendarDay", [("calendar", None, "day"), ("tabbar", "calendar", None),
                            ("marker", None, "the day view: the 15:00–midnight timeline, blocks by duration, the now line")]),
    ("15C", "calendarDrag", [("calendar", None, "drag"), ("tabbar", "calendar", None),
                             ("marker", None, "drag-create in empty time: a dashed 17:00 · 30 min ghost")]),
    # **the move/resize prompts** (founder, 15 Dec; D-403): after any drag on an existing
    # occurrence, ask whether it applies to just this event or all events in the planet.
    ("15D", "promptTime", [("calendar", None, "promptTime"), ("tabbar", "calendar", None),
                           ("marker", None, "`Change time for all events?` — yes / no, over the day view")]),
    ("15E", "promptDuration", [("calendar", None, "promptDuration"), ("tabbar", "calendar", None),
                               ("marker", None, "`Change duration for all events?` — yes / no, over the day view")]),
    ("15F", "promptDate", [("calendar", None, "promptDate"), ("tabbar", "calendar", None),
                           ("marker", None, "`Change date for all events?` — yes / no, over the month view")]),
    # **the states the canon already names** (frame 16): the empty System, a spent planet, an empty
    # month and an empty day; frame 17 is the Shop and its empty log.
    ("16A", "systemEmpty", [("sun", "sun"), ("counter", "2"), ("tabbar", None),
                            ("marker", None, "the System at N = 0 on first launch: the sun, the counter at 2, no planets")]),
    ("16B", "systemSpent", [("spent", None, None), ("counter", "2"), ("tabbar", None),
                            ("marker", None, "the System with one spent planet: orbit and planet dimmed to 35 %")]),
    ("16C", "calendarMonthEmpty", [("calendar", None, "monthEmpty"), ("tabbar", "calendar", None),
                                   ("marker", None, "the month view with no planets scheduled — the grid and the today ring only")]),
    ("16D", "calendarDayEmpty", [("calendar", None, "dayEmpty"), ("tabbar", "calendar", None),
                                 ("marker", None, "the day view with nothing scheduled — the plain timeline")]),
    ("17A", "shop", [("shop", None, "shop"), ("tabbar", "shop", None),
                     ("marker", None, "the Shop: total points at the top, the log at the bottom, nothing between (D-68)")]),
    ("17B", "shopEmpty", [("shop", None, "empty"), ("tabbar", "shop", None),
                          ("marker", None, "the Shop with no log yet — total 0")]),
    ("17C", "shopRows", [("shop", None, "rows"), ("tabbar", "shop", None),
                         ("marker", None, "the log row content cases — photo + score, score only, photo only, neither")]),
    # **the score history sheet** (frame 18), opened from `14C`'s `score history` row.
    ("18A", "scoreHistory", [("history", None, "history"),
                             ("marker", None, "the score history for a planet — the throws, date left, points right")]),
    ("18B", "scoreHistoryEmpty", [("history", None, "empty"),
                                  ("marker", None, "the score history with no throws yet")]),
]

# What each primary screen is for, in one line — the row header's third line (D-234). The variants
# carry their own notes; this is the role, not the detail.

PAGE = """<!doctype html>
<meta charset="utf-8">
<!-- the sheet is regenerated constantly, so a stale copy is never worth keeping: this page wants a
     plain reload to mean a plain reload, not a cache hit -->
<meta http-equiv="cache-control" content="no-store, no-cache, must-revalidate">
<title>paper · every beat</title>
<style>
  body {{ margin:0; background:#0B0B10; color:#F2F2F5;
         font:14px/1.6 -apple-system,system-ui,Segoe UI,sans-serif; padding:26px 34px 80px }}
  h1 {{ font-size:17px; font-weight:600; margin:0 0 3px }}
  p.sub {{ color:#9C9CA8; margin:0 0 18px; max-width:680px }}
  b {{ color:#F2F2F5 }}
  code {{ color:#9C9CA8 }}
  .bar {{ position:sticky; top:0; z-index:20; display:flex; gap:6px; align-items:center;
         padding:10px 0 12px; margin:0 0 20px; background:#0B0B10ee; border-bottom:1px solid #1E1E27;
         color:#6E6E7A; flex-wrap:wrap }}
  .bar button {{ font:inherit; color:#9C9CA8; background:#17171F; border:1px solid #26262F;
                border-radius:6px; padding:3px 10px; cursor:pointer }}
  .bar button.on {{ color:#0B0B10; background:#DCEBFF; border-color:#DCEBFF }}
  .bar .lbl {{ margin-left:12px }}
  /* **One row per primary screen** (D-228): the screens run down the page in order, and a beat's
     variants — S3b, S3c, S5b, S7b, S7c — sit to the right of the screen they belong to. Sub-beats are
     read as detail on their parent, not as a separate screen in the sequence.
     A row never wraps (D-232): a variant is always to the right of its parent and never below, so the
     page scrolls sideways instead of re-flowing — the arrangement is the meaning, and a wrapped row would
     silently state something else about the order. */
  .wrap {{ display:flex; flex-direction:column; gap:66px; align-items:flex-start; overflow-x:auto;
          max-width:100% }}
  /* a row is its **label above its screens**, and the screens run rightwards from there (D-236). The
     label is one line: the screen, how many variants it has, and what it is for. */
  .row {{ display:flex; flex-direction:column; gap:14px; align-items:flex-start }}
  .rowpanels {{ display:flex; flex-wrap:nowrap; gap:30px; align-items:flex-start }}
  .rowpanels figure {{ flex:0 0 auto }}
  .rowhead {{ display:flex; align-items:baseline; gap:16px; flex-wrap:wrap; max-width:820px }}
  .rowhead b {{ font-size:30px; font-weight:600; letter-spacing:-.5px; color:#F2F2F5 }}
  .rowhead .n {{ font-size:11px; letter-spacing:.06em; text-transform:uppercase; color:#7C8AA0 }}
  .rowhead .d {{ font-size:12.5px; line-height:1.45; color:#9C9CA8 }}

  /* one screen = a 22 pt lead of numbers, a 16 pt head of numbers, then the 402 × 874 screen.
     The rulers sit *outside* the screen so no label ever covers the picture (D-43). */
  .shot {{ display:grid; grid-template-columns:22px 402px; grid-template-rows:16px 874px }}
  .rt {{ grid-column:2; grid-row:1; position:relative }}
  .rl {{ grid-column:1; grid-row:2; position:relative }}
  /* the screen's own edge: a hairline outline, so a panel still reads as a screen with the grid
     off — box-shadow rather than border, so it follows the corner radius and costs no layout */
  .panel {{ grid-column:2; grid-row:2; position:relative; width:402px; height:874px;
           border-radius:11px; overflow:hidden; background:{base};
           box-shadow:0 6px 28px #000a, 0 0 0 3px #FFFFFF3D }}
  .rt i, .rl i {{ position:absolute; font:9.5px/1 ui-monospace,SFMono-Regular,Menlo,monospace;
                 color:#7C8AA0; font-style:normal; white-space:nowrap }}
  .rt i {{ top:2px; transform:translateX(-50%) }}
  .rl i {{ right:4px; transform:translateY(-50%) }}

  .grid {{ position:absolute; inset:0; pointer-events:none; opacity:0;
          background-image:linear-gradient(to right,#6FB6FF2E 1px,transparent 1px),
                           linear-gradient(to bottom,#6FB6FF2E 1px,transparent 1px);
          background-size:var(--cell, 40px) var(--cell, 40px);
          background-position:0 var(--off, 0px) }}
  body[data-grid="on"] .grid {{ opacity:1 }}
  .origin {{ position:absolute; left:0; right:0; height:1px; background:#6FB6FF55; opacity:0 }}
  /* copy, wrapped by the browser inside the same gutters the app keeps. The hairline is the
     exact baseline; the glyphs sit on it to within the browser font's own metrics. */
  .copy {{ position:absolute; font-family:-apple-system, system-ui, Segoe UI, sans-serif;
          white-space:normal; overflow-wrap:break-word; white-space:pre-line }}
  /* the baseline guide: hidden unless asked for with B, because at rest it reads as an underline */
  .hair {{ position:absolute; height:1px; background:#F2F2F530; display:none }}
  body[data-base="on"] .hair {{ display:block }}
  /* the continue button, drawn at life size: a capsule the height the token says, outline only */
  .cap {{ position:absolute; display:flex; align-items:center; gap:8px; border-radius:999px;
         border:{stroke}px solid {tint}; color:{tint};
         font-family:-apple-system, system-ui, Segoe UI, sans-serif; font-weight:400;
         white-space:nowrap }}
  .cap span {{ opacity:.85 }}
  body[data-grid="on"] .origin {{ opacity:1 }}

  /* **A panel row is laid out by the browser, not measured in Python.** The pill's width was
     estimated from `len(text) * size * 0.42` while the browser drew a proportional font, so the gap
     between a word and its own edge varied by up to 8 pt from pill to pill — the inconsistency the
     founder saw on 8 Dec. A flex row and an inline-block pill cannot disagree with the text: the
     browser does the measuring, and the padding is exact at every word length. */
  /* Two columns, and they are the only two x positions a section's contents may end on: labels
     right-justified to `chrome.field.labelRight` (160), values to `chrome.field.valueRight` (310).
     `padding-right` on the row is what makes the value column end there rather than at the box rail. */
  /* A row carries the form's own type, not the page's. Without this the spans inherited the
     document's 14 px near-white and were invisible on a pale box — which is what "practically
     invisible" was, on every row of every panel and on both sheets (founder, 8 Dec). One rule, so
     a row cannot drift from the rest of the form again. */
  .prow {{ position:absolute; display:flex; align-items:center; gap:{pillgap}px; box-sizing:border-box;
           font-family:-apple-system, system-ui, Segoe UI, sans-serif;
           font-size:{bodypx}px; line-height:{bodylead}px; font-weight:400; color:{inkcol} }}
  /* A label is one line, always, and its right edge is the column edge. This rule was lost when the
     block above was rewritten and the labels wrapped — `due date` became two lines — which is what the
     founder saw on 8 Dec. It is separate from `.prow` so it cannot be lost the same way twice. */
  .prow .lab {{ text-align:right; white-space:nowrap }}
  /* a strip of options: the row's own type, spread evenly across what the label leaves */
  .opts {{ display:flex; flex:1 1 auto; justify-content:space-between; align-items:center }}
  .opts .opt {{ text-align:center; min-width:0 }}
  /* a list item and an empty field both hang on the left margin, like the pill above them */
  .opt-line {{ flex:1 1 auto; text-align:left; white-space:nowrap }}
  .opt-centre {{ flex:1 1 auto; text-align:center; white-space:nowrap }}
  .slash {{ white-space:nowrap; opacity:.78 }}
  .caption {{ flex:1 1 auto; text-align:left; white-space:nowrap; font-weight:400 }}
  /* a label on the row's left edge rather than right-aligned on 160, when the value needs the width */
  .lab-left {{ flex:1 1 auto; text-align:left; white-space:nowrap }}
  .pill.fill.muted {{ opacity:.78 }}
  .pills {{ display:flex; align-items:center; gap:{pillgap}px; margin-left:auto }}
  .pill {{ display:inline-flex; align-items:center; justify-content:center;
           height:{pillh}px; padding:0 {pillpad}px; border-radius:{pillh}px;
           border:{sep}px solid {ctrl}; box-sizing:border-box; white-space:nowrap }}
  /* **a filled pill is not filled** (founder, 10 Dec): the outline alone says this value is set. A
     ground behind it crowded the gate panel's two capsules — `camera` and `select` — which read as
     blocks rather than as words in a shape. The class keeps its name and its layout; only the fill
     goes. */
  .pill.fill {{ flex:1 1 auto; justify-content:flex-start; padding-left:{pillpad}px;
                background:none }}
  /* **A segmented control is one pill with a second pill inside it** (founder, 8 Dec): the outer
     holds both words in two equal halves, the inner is exactly half the outer's width and exactly its
     height, and it sits on whichever half is chosen. Each word is centred in its own half, so the
     inner pill centres a word perfectly without knowing which word it is. The whole control is
     centred in its row — not pushed to either side. */
  .seg {{ position:relative; display:flex; height:{pillh}px; width:{segw}px; box-sizing:border-box;
          border:{sep}px solid {ctrl}; border-radius:{pillr}px; margin:0 auto }}
  .seghalf {{ flex:1 1 50%; display:flex; align-items:center; justify-content:center;
              padding:0 {pillpad}px; white-space:nowrap; box-sizing:border-box }}
  /* the inner pill is the outer's exact height: it is inset by half the stroke on each side, so its
     own edge lands on the outer's edge and the selected half reads as *outlined*, not *filled* */
  .segsel {{ position:absolute; top:-{halfsep}px; bottom:-{halfsep}px; left:0; width:50%;
             box-sizing:border-box; border:{sep}px solid {ctrl_on}; border-radius:{pillr}px }}
  .segsel.right {{ left:50% }}
  .pill.muted {{ opacity:.55; font-weight:300 }}
  .pill.dashed {{ border-style:dashed }}
  /* a default or an unchosen option: no box, and only a *very slightly* lighter ink than a filled
     value. 0.78, not 0.55 — at 22 pt on this surface anything below ~0.7 stops being readable at a
     glance, which is what "almost imperceptible" was (founder, 8 Dec) */
  .muted {{ opacity:.78 }}
  /* a field that is present but not in force — the date and time under a due-date toggle that is off */
  .off {{ opacity:.5 }}
  .prow .tick {{ margin-left:auto }}
  /* the switch: a shape, not a field, so it keeps its pill */
  .sw {{ width:52px; height:30px; border-radius:30px; border:{sep}px solid {ctrl};
         box-sizing:border-box; position:relative; display:inline-block }}
  .sw::after {{ content:""; position:absolute; top:3px; left:3px; width:22px; height:22px;
                border-radius:50%; background:{ctrl} }}
  /* **on, the switch fills with the chosen control grey and its knob goes dark** — one state, one
     value, the same on every panel (founder, 10 Dec) */
  .sw.on {{ background:{ctrl_on}; border-color:{ctrl_on} }}
  .sw.on::after {{ left:auto; right:3px; background:{base} }}

  figcaption {{ color:#9C9CA8; font-size:12px; margin-top:8px; max-width:402px; line-height:1.55 }}
  figcaption b {{ color:#F2F2F5; font:600 12px/1.5 ui-monospace,SFMono-Regular,Menlo,monospace }}
  .small {{ color:#6E6E7A; font-size:12px; margin-top:16px; max-width:680px }}
  /* **semantic action regions** (D-423): invisible on the sheet, used by the mockup's DOM hit-testing */
  .act {{ display:none }}
<!--GRAPHSTYLE-->
</style>
<body data-grid="off">
<h1>paper · every beat, from the data</h1>
<p class="sub">Words from <code>COPY.md</code>, anchors from <code>design/layout.json</code>, sizes from
<code>design/tokens.json</code> — 1:1, SVG baselines, no render. Numbers run <b>across from the left</b>
and <b>up from the bottom left</b>: 0 is the top of the foot band, so a number grows as the eye goes up.
The browser's font is not SF Pro: positions are exact, glyph widths are not.<br>
<b>The screens run down the page in order</b>; a screen's variants sit to its right — S3b and S3c beside S3,
S5b beside S5, S7b and S7c beside S7. A variant is detail on its parent, not a new screen in the sequence.</p>
<div class="bar" id="viewbar">
  <span class="lbl">grid</span>
  <button type="button" data-cell-control="off" class="on">off</button>
  <button type="button" data-cell-control="40">40 pt</button>
  <button type="button" data-cell-control="20">20 pt</button>
  <span class="lbl">ruler</span>
  <button type="button" data-unit-control class="on">units</button>
  <span class="lbl">baselines</span>
  <button type="button" data-base-control title="a hairline at every text baseline — off by default">B</button>
</div>
<!--GRAPHBODY-->
<div class="wrap">
{panels}
</div>
<p class="small">{unstaged}</p>
<script>
(function () {{
  const CANVAS = {{ w: {w}, h: {h}, foot: {foot} }};
  const TOP = CANVAS.h;                      // y = 0 is the page's own bottom edge (D-132)
  const CELLS = {{ off: 0, '40': 40, '20': 20 }};
  const body = document.body;

  /* **one state, every control** — the rows view's top bar and the canvas's expandable card carry the
     same buttons, drawn from this object, so they cannot disagree and neither is the "real" one.
     The state survives a reload, since a session sets the overview once and expects it to stay. */
  const state = {{ cell: 0, units: true, baselines: false }};
  try {{
    const saved = JSON.parse(localStorage.getItem('planetc.view') || 'null');
    if (saved) {{
      if ([0, 40, 20].includes(saved.cell)) state.cell = saved.cell;
      state.units = saved.units !== false;
      state.baselines = !!saved.baselines;
    }}
  }} catch (_) {{}}
  const save = () => {{ try {{ localStorage.setItem('planetc.view', JSON.stringify(state)); }} catch (_) {{}} }};

  const fmt = n => String(Math.round(n * 100) / 100).replace(/\.0$/, '');

  /* **the ruler is rebuilt only when its content changes.** A toggle of labels or baselines must not
     touch the ruler elements at all: the earlier version cleared and refilled every shot on every
     press, and an exception in one of the duplicated graph copies aborted the loop halfway through,
     leaving the later screens' rulers empty and the page reporting a half-applied state. Now each
     shot is guarded, labels/baselines are CSS-only, and the geometry is drawn only on a cell or
     unit change. */
  let rulersFor = '';
  function drawRulers() {{
    document.querySelectorAll('.shot').forEach(shot => {{
      const panel = shot.querySelector('.panel');
      const head = shot.querySelector('.rt');
      const left = shot.querySelector('.rl');
      if (!panel || !head || !left) return;
      const c = state.cell || 40;
      panel.style.setProperty('--cell', c + 'px');
      panel.style.setProperty('--off', ((CANVAS.h % c) - c) + 'px');
      head.replaceChildren();
      left.replaceChildren();
      if (!state.cell) return;
      const fragL = document.createDocumentFragment(), fragT = document.createDocumentFragment();
      for (let y = 0; y < TOP; y += state.cell) {{
        const el = document.createElement('i');
        el.style.top = (TOP - y) + 'px';
        el.textContent = state.units ? fmt(y / 40) : y;
        fragL.append(el);
      }}
      for (let x = state.cell; x < CANVAS.w; x += state.cell) {{
        const el = document.createElement('i');
        el.style.left = x + 'px';
        el.textContent = state.units ? fmt(x / 40) : x;
        fragT.append(el);
      }}
      left.append(fragL);
      head.append(fragT);
    }});
  }}

  function syncControls() {{
    document.querySelectorAll('[data-cell-control]').forEach(b =>
      b.classList.toggle('on', CELLS[b.dataset.cellControl] === state.cell));
    document.querySelectorAll('[data-unit-control]').forEach(b => {{
      b.textContent = state.units ? 'units' : 'points';
      b.classList.toggle('on', state.units);
    }});
    document.querySelectorAll('[data-base-control]').forEach(b =>
      b.classList.toggle('on', state.baselines));
  }}

  function paint() {{
    body.dataset.grid = state.cell ? 'on' : 'off';
    body.dataset.base = state.baselines ? 'on' : 'off';
    syncControls();
    const key = state.cell + ':' + state.units;
    if (key !== rulersFor) {{ rulersFor = key; drawRulers(); }}
  }}

  function set(k, v) {{ state[k] = v; save(); paint(); }}

  /* one delegated handler serves both control sets, including the canvas card built after this
     script's markup — no listener can go stale when a control is added */
  document.addEventListener('click', e => {{
    const t = e.target.closest('[data-cell-control],[data-unit-control],[data-base-control]');
    if (!t) return;
    if (t.hasAttribute('data-cell-control')) set('cell', CELLS[t.dataset.cellControl] || 0);
    else if (t.hasAttribute('data-unit-control')) set('units', !state.units);
    else set('baselines', !state.baselines);
  }});
  addEventListener('keydown', e => {{
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    const t = e.target;
    if (t && (t.isContentEditable || /^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName))) return;
    const k = e.key.toLowerCase();
    if (k === 'g') set('cell', state.cell === 0 ? 40 : (state.cell === 40 ? 20 : 0));
    else if (k === 'u') set('units', !state.units);
    else if (k === 'b') set('baselines', !state.baselines);
  }});
  window.planetcPaint = paint;
  const want = new URLSearchParams(location.search).get('beat');
  if (want) document.querySelector(`[data-beat="${{want}}"]`)?.scrollIntoView({{ block: 'start' }});
  paint();
}})();
</script>
<!--GRAPHJS-->
"""


# **every fallback is recorded, because a fallback is a silent lie about the manifest.** 103 call
# sites still pass one, and several of those copies are already stale — `arc.radius` 210 against a
# token of 450, `chrome.calendar.width` 336 against 352, `color.sheetPlan` `#E3AC83` against
# `#DBAD8B`. Renaming a token would have reverted the drawing to an abandoned value with no error.
TOKEN_FALLBACKS = []


# the demonstrated date, wherever a screen shows one
DEMO_DATE = {"month": "Dec", "day": 8}


def token(node, path, default=None):
    """`design/tokens.json` mixes nested groups with dotted *keys* (`chrome.button.height`), so at
    each step the whole remaining path is tried as one key before it is split."""
    parts = path.split(".")
    for i, part in enumerate(parts):
        if not isinstance(node, dict):
            return default
        rest = ".".join(parts[i:])
        if rest in node:
            node = node[rest]
            break
        node = node.get(part, {})
    if isinstance(node, dict):
        node = node.get("$value", default)
    if isinstance(node, dict):
        node = node.get("value", default)
    if node is None:
        # No fallback is ever used today — all 103 call sites name tokens that exist — so this can be
        # a build error rather than a warning: a renamed token must stop the generator instead of
        # quietly reverting the drawing to a value someone abandoned.
        TOKEN_FALLBACKS.append(path)
        raise SystemExit(f"paper: token `{path}` does not exist in design/tokens.json")
    return node


def copies():
    """`COPY.md`'s table → {id: string}, backticks stripped, nothing interpreted."""
    found = {}
    for line in COPY.read_text().splitlines():
        m = re.match(r"^\|\s*(C-\d+)\s*\|\s*`(.*?)`\s*\|", line)
        if m:
            found[m.group(1)] = m.group(2)
    return found


def dub_path(x, y, w, h, tokens):
    """`Lozenge` in SVG: a diamond whose four corners are drawn in by `dub.rounding` and pulled round by
    quad curves through the corners, with its widest line at `dub.shoulder` of its height (D-212). The
    curves are sampled, and the result is normalised onto its own bounding box exactly as the Swift is —
    a quad reaching a corner only gets three quarters of the way there (D-120)."""
    rounding = float(token(tokens, "dub.rounding", 0.24))
    shoulder = float(token(tokens, "dub.shoulder", 0.58))
    waist = y + h * shoulder
    points = [(x + w / 2, y), (x + w, waist), (x + w / 2, y + h), (x, waist)]
    cut = min(w, h) * rounding

    def shortened(a, b, distance):
        dx, dy = b[0] - a[0], b[1] - a[1]
        length = max(0.001, math.hypot(dx, dy))
        return (a[0] + dx / length * distance, a[1] + dy / length * distance)

    sampled = []
    for i in range(4):
        corner = points[i]
        previous, following = points[(i + 3) % 4], points[(i + 1) % 4]
        start = shortened(corner, previous, cut)
        end = shortened(corner, following, cut)
        sampled.append(start)
        for step in range(1, 12):                      # the quad through the corner, sampled
            t = step / 12
            sampled.append((
                (1 - t) ** 2 * start[0] + 2 * (1 - t) * t * corner[0] + t * t * end[0],
                (1 - t) ** 2 * start[1] + 2 * (1 - t) * t * corner[1] + t * t * end[1],
            ))
    xs = [p[0] for p in sampled]
    ys = [p[1] for p in sampled]
    box_w, box_h = max(xs) - min(xs), max(ys) - min(ys)
    sx, sy = w / box_w, h / box_h
    normalised = [((px - min(xs)) * sx + x, (py - min(ys)) * sy + y) for px, py in sampled]
    return "M " + " L ".join(f"{px:g} {py:g}" for px, py in normalised) + " Z"

def _row_html(row):
    """One row: the primary screen's label, then the screen and its variants to the right (D-228, D-234).

    The count includes the primary — every screen is a variant of the moment it shows (D-237)."""
    # **every screen counts**, the primary included: a bare screen is 1 variant, S3 is 3 (D-237)
    variants = len(row["panels"])
    count = "1 variant" if variants == 1 else f"{variants} variants"
    head = (
        f'<div class="rowhead"><b>{html.escape(row["id"] or "")}</b>'
        f'<span class="n">{count}</span></div>'
    )
    return ('<div class="row">' + head
            + '<div class="rowpanels">' + "".join(row["panels"]) + "</div></div>")


def main(argv):
    layout = json.loads(LAYOUT.read_text())
    tokens = json.loads(TOKENS.read_text())
    words = copies()
    canvas = layout["canvas"]
    down = lambda value: canvas["height"] - value    # y counts up from the page bottom (D-132)

    base = token(tokens, "color.base", "#0B0B10")
    ink = token(tokens, "color.text", "#C9C9D2")
    muted = token(tokens, "color.text.muted", "#9C9CA8")
    faint = token(tokens, "color.text.faint", "#5F5F6C")
    accent = token(tokens, "color.accent", "#BFD9FF")
    tint = token(tokens, "color.accentMuted", "#92A6C2")      # the onboarding's continue capsule
    # **controls speak in greys, not in the planet's colour** (founder, 10 Dec): a pill, a segmented
    # control, a toggle and a tick are the interface, and the interface is the same interface on every
    # screen. Three values and no tinting: the line a control is drawn with, the state it takes when it
    # is chosen, and the ground under a filled control.
    ctrl = "#5A5A66"                                          # every control's hairline
    ctrl_on = "#C7C7D0"                                       # its chosen state
    ctrl_fill = "#2A2A31"                                     # the ground of a filled control
    sheet = token(tokens, "color.sheet", "#B6C8D8")           # the plan sheet, near end (D-154/155)
    sheet_deep = token(tokens, "color.sheetDeep", "#8FA5BA")  # …and its far end
    glow = token(tokens, "chrome.sheet.glow", 18)             # the rim's blur radius
    # **the two purples of the Gen screens** (D-312), both derived: 4A's light is the mark's purple a
    # long way toward the page's black, and Gen's own ground is that light taken a little further
    # still — so the screen she stands on is the colour her neighbour's light fades *out of*.
    blob_purple = token(tokens, "color.blob.purple", "#A96BFF")
    glow_purple = _mix(blob_purple, base, 0.62)
    # **a purple that is almost the black** (founder, 10 Dec): 0.92 of the way from the light to the page's
    # black — three points of red, three of green and eight of blue, which is not a colour so much as the
    # memory of one. Anything lighter read as a surface; this reads as the room the light is in.
    gen_ground = _mix(glow_purple, base, 0.92)
    stroke = token(tokens, "chrome.button.stroke", 1)
    planet = token(tokens, "color.planet.1", "#5B8DEF")
    dub_w = token(tokens, "dub.width", 200)
    dub_h = token(tokens, "dub.height", 120)
    avatar = token(tokens, "avatar.diameter", 56)
    top_air = token(tokens, "chrome.topAir", 64)
    gutter = token(tokens, "chrome.gutter", 24)

    missing = []

    # **`BEATS` and `graph.json` are two lists of the same screens, so they are compared before
    # anything is drawn.** A screen added to one and not the other used to vanish in silence — from the
    # canvas, or from the page — and nothing would say so. One check here makes that impossible.
    if GRAPH.exists():
        listed = json.loads(GRAPH.read_text()).get("nodes", [])
        here = [b[0] for b in BEATS]
        there = [n["id"] for n in listed]
        only_here = [b for b in here if b not in there]
        only_there = [b for b in there if b not in here]
        if only_here or only_there:
            raise SystemExit(
                "paper: `BEATS` and `design/graph.json` disagree about which screens exist — "
                f"in paper.py only: {only_here or 'none'}; in graph.json only: {only_there or 'none'}")
        stray = [n["id"] for n in listed if not isinstance(n.get("step"), int) or n["step"] < 0]
        if stray:
            raise SystemExit(f"paper: these screens have no valid frame: {stray}")

    def svg_text(text, x, y, size, weight, colour, anchor="start", track=0, baseline=None):
        """`baseline` is the SVG `dominant-baseline`: pass `central` to centre a glyph on the point
        instead of sitting it on a baseline, which is the only way to be *precisely* centred — the
        cap-height arithmetic cannot know the font's real metrics."""
        dom = f' dominant-baseline="{baseline}"' if baseline else ""
        return (
            f'<text x="{x:g}" y="{y:g}" text-anchor="{anchor}" fill="{colour}"{dom} '
            f'font-family="-apple-system, system-ui, Segoe UI, sans-serif" '
            f'font-size="{size:g}" font-weight="{weight}" '
            f'letter-spacing="{track:g}">{html.escape(text)}</text>'
        )

    panels = []        # one entry per row: a primary screen followed by its variants
    rows_by_frame = {} # frame number → the row it belongs to (variants attach by number)
    figures = {}       # the same figure html, keyed by beat, for the node canvas (D-251)
    for beat_id, beat, items in BEATS:
        body, notes, buttons, texts, acts = [], [], [], [], []

        def act(x, y, w, h, action):
            # an action region in the screen's own coordinates: the mockup binds to it as a real DOM
            # element, so the browser's hit-testing replaces any coordinate map (D-423)
            acts.append(f'<div class="act" data-act="{action}" style="left:{x:g}px;top:{y:g}px;'
                        f'width:{w:g}px;height:{h:g}px"></div>')

        for item in items:
            kind = item[0]
            if kind == "copy":
                _, element, copy_id = item
                row = layout["elements"].get(element)
                text = words.get(copy_id)
                if not row or text is None:
                    missing.append(f"{beat_id}: {copy_id} / {element}")
                    continue
                (xa, xv), = [(k, v) for k, v in row["x"].items()]
                (ya, yv), = [(k, v) for k, v in row["y"].items()]
                step = "wordmark" if element == "wordmark" else (
                    "body" if "continue" in element or "pill" in element else "statement")
                size = token(tokens, f"type.size.{step}.size", 22)
                track = token(tokens, f"type.size.{step}.tracking", 0)
                weight = 600 if element in ("wordmark",) else 400
                colour = ink if element in ("wordmark", "continueButton", "continueButton.thrown") else muted
                # the same box the app gives the run: the far gutter is always kept, so the line
                # wraps where the render would wrap it
                if xa == "left":
                    left, width, align = xv, canvas["width"] - xv - gutter, "left"
                elif xa == "right":
                    left, width, align = gutter, xv - gutter, "right"
                else:
                    left, width, align = gutter, canvas["width"] - 2 * gutter, "center"
                baseline = down(yv) if ya == "baseline" else down(yv) + size * 0.75
                # the hairline is exact; the glyphs sit on it to within the browser font's metrics
                texts.append(
                    f'<div class="hair" style="top:{baseline:g}px; left:{left:g}px; width:{width:g}px"></div>'
                )
                texts.append(
                    f'<div class="copy" style="top:{baseline - size * 0.945:g}px; left:{left:g}px;'
                    f' width:{width:g}px; font-size:{size:g}px; line-height:{(size * 1.27):g}px;'
                    f' font-weight:{weight}; letter-spacing:{track:g}px; color:{colour};'
                    f' text-align:{align}">'
                    f'{re.sub(r"\*(.+?)\*", r"<em>\1</em>", re.sub(r"_(.+?)_", r"<u>\1</u>", html.escape(text).replace("\\n", "<br>")))}</div>'
                )
                notes.append(f"{copy_id} · {element}")
            elif kind == "button":
                # **the capsule** — the `continue` control, which four beats declared and no branch
                # ever drew: `buttons` was created, joined into every figure and never appended to, so
                # Screen 1A, 2A, 3C and 7C were all missing the only control they have.
                # Drawn at life size from `chrome.button.height`, outline only (D-136), its right edge
                # on the x = 9 line (`design/layout.json`), its label's baseline on the grid. The
                # capsule is centred on the text's optical middle, which is half a cap height above a
                # baseline — the same rule the counter's badge follows (D-143).
                _, element, copy_id = item
                row = layout["elements"].get(element)
                text = words.get(copy_id)
                if not row or text is None:
                    missing.append(f"{beat_id}: {copy_id} / {element}")
                    continue
                (xa, xv), = [(k, v) for k, v in row["x"].items()]
                (ya, yv), = [(k, v) for k, v in row["y"].items()]
                pill_h = token(tokens, "chrome.button.height", 44)
                size = token(tokens, "type.size.statement.size", 22)
                pad = token(tokens, "chrome.pill.padX", 18)
                centre = down(yv) - size * 0.34
                buttons.append(
                    f'<div class="cap" style="right:{canvas["width"] - xv:g}px;'
                    f' top:{centre - pill_h / 2:g}px; height:{pill_h:g}px;'
                    f' padding:0 {pad:g}px; font-size:{size:g}px">'
                    f'<span>{html.escape(text)}</span></div>'
                )
                cap_w = len(text) * size * 0.62 + 2 * pad
                act(xv - cap_w - 6, centre - pill_h / 2 - 8, cap_w + 12, pill_h + 16, "continue")
                notes.append(f"{copy_id} · {element}")
            elif kind == "sun":
                _, element = item
                row = layout["elements"][element]
                cx, cy = row["x"].get("centre", 201), down(row["y"].get("centre", 0))
                r = avatar * 1.35 / 2
                body.append(_sun_orb(beat_id, planet, cx, cy, r))
                notes.append(f"the sun · {element}")
            elif kind == "dub":
                x = canvas["width"] / 2 - dub_w / 2
                y = canvas["height"] - top_air - dub_h
                # The dub is a diamond with very curved corners, its widest line below the middle, so its
                # top half is longer than its bottom — an abstracted arrowhead, still 200 × 120 (D-212).
                # S7b turns it clockwise so its long axis points up the arc (D-209); the `W` turns with it.
                turn = float(token(tokens, "dub.tilt", 20)) if item[1] == "tilt" else 0.0
                pivot = f"{x + dub_w / 2:g} {y + dub_h / 2:g}"
                spin = f' transform="rotate({turn:g} {pivot})"' if turn else ""
                body.append(
                    f'<g{spin}><path d="{dub_path(x, y, dub_w, dub_h, tokens)}" fill="#DCDCE2"/>'
                    f'<text x="{canvas["width"] / 2:g}" y="{y + dub_h / 2 + 22:g}" '
                    f'text-anchor="middle" fill="#14141A" font-family="-apple-system, system-ui, sans-serif" '
                    f'font-size="60" font-weight="500">W</text></g>'
                )
                notes.append("the dub · chrome.topAir")
            elif kind == "counter":
                # the count: a grey `W` tile, then the number in the point gold. The number sits on
                # a grid baseline (`count`); the tile is centred on the number's optical middle, not
                # on the baseline — which is why the W rides higher than the digit (D-143).
                row = layout["elements"]["count"]
                (xa, xv), = [(k, v) for k, v in row["x"].items()]
                (ya, yv), = [(k, v) for k, v in row["y"].items()]
                size = token(tokens, "type.size.statement.size", 22)
                gold = token(tokens, "color.point", "#E9CD8F")
                side = token(tokens, "chrome.badge.size", 20)
                radius = token(tokens, "chrome.badge.radius", 4)
                tile = token(tokens, "color.text.faint", "#5F5F6C")
                digit = size * 0.6                       # a tabular digit's advance, near enough
                baseline = down(yv)
                num_x = xv
                badge_x = num_x - digit - 6 - side
                badge_y = baseline - size * 0.714 / 2 - side / 2
                body.append(
                    f'<rect x="{badge_x:g}" y="{badge_y:g}" width="{side:g}" height="{side:g}" '
                    f'rx="{radius:g}" fill="{tile}"/>'
                )
                body.append(svg_text("W", badge_x + side / 2,
                                     badge_y + side / 2 + side * 0.58 * 0.36,
                                     side * 0.58, 700, base, "middle"))
                body.append(svg_text(item[1] or "1", num_x, baseline, size, 400, gold, "end"))
                notes.append("the count · a W badge centred on the digit, in the point gold")
            elif kind == "swatches":
                # **Five big discs, side by side, and the sun's own blue is one of them** (D-291). This
                # is not the plan sheet's picker: 2A asks what colour *you* are, and your colour is the
                # colour of the star you throw dubs at. So the five are the app's five colourways —
                # `color.planet.1…5`, the same tokens the sun and the planets are painted with — and the
                # first of them **is** the sun's current blue, wearing the ring that marks it chosen
                # (D-188). A palette invented here would be a second source of colour for one product.
                row = layout["elements"][item[1]]
                (xa, xv), = [(k, v) for k, v in row["x"].items()]
                (ya, yv), = [(k, v) for k, v in row["y"].items()]
                # the discs are **derived from the screen**, not sized by a new token: five discs and
                # four gaps across the measure the copy is set on, so the row is symmetric about 201 and
                # lands on the gutter at both ends. A 58 pt disc with a 16 pt gap is what falls out.
                gutter = float(xv)
                gap = token(tokens, "chrome.swatch.gap", 16)
                d = (canvas["width"] - 2 * gutter - 4 * gap) / 5
                cy = down(yv) + d / 2
                sep = token(tokens, "chrome.separator.width", 0.5)
                ring_ink = token(tokens, "color.text.muted", "#9C9CA8")
                for i in range(5):
                    cx = gutter + d / 2 + i * (d + gap)
                    colour = token(tokens, f"color.planet.{i + 1}", "#5B8DEF")
                    body.append(f'<circle cx="{cx:g}" cy="{cy:g}" r="{d / 2:g}" fill="{colour}"/>')
                    if i == 0:
                        # the sun's blue, chosen — a hairline ring 4 pt clear of the disc, the sheet's
                        # own way of saying this one is in force (D-188)
                        body.append(f'<circle cx="{cx:g}" cy="{cy:g}" r="{d / 2 + 4:g}" fill="none" '
                                    f'stroke="{ring_ink}" stroke-width="{sep * 2:g}"/>')
                notes.append(item[2] if len(item) > 2 and item[2] else "")
            elif kind == "scoreburst":
                # the vanish's language around the score's digit: four short, faint rays, stopping clear of
                # the `W` badge to its left (D-235)
                row = layout["elements"]["count"]
                (xa, xv), = [(k, v) for k, v in row["x"].items()]
                (ya, yv), = [(k, v) for k, v in row["y"].items()]
                size = token(tokens, "type.size.statement.size", 22)
                step = size * 0.6
                cx = xv - step / 2
                cy = down(yv) - size * 0.714 / 2
                rays = int(token(tokens, "score.rays", 4))
                inner = token(tokens, "score.inner", 5)
                length = token(tokens, "score.length", 4)
                weight = token(tokens, "score.width", 1)
                faint = float(token(tokens, "score.opacity", 0.45))
                colour = token(tokens, "color.text.muted", "#9C9CA8")
                for i in range(rays):
                    body.append(
                        f'<line x1="{cx:g}" y1="{cy - inner:g}" x2="{cx:g}" y2="{cy - inner - length:g}" '
                        f'stroke="{colour}" stroke-opacity="{faint:g}" stroke-width="{weight:g}" '
                        f'stroke-linecap="round" transform="rotate({360 / rays * i:g} {cx:g} {cy:g})"/>'
                    )
                notes.append(item[2] or "")
            elif kind == "sheet":
                # the surface (a blurred rim and a shaded fill) then the form inside it (D-155/156)
                _, element, copy_id, which = item
                # **the demonstration is the second drawing of the sheet, and it is `5B`.** This
                # compared against `S5b`, the id before D-264 renamed everything, so it was never
                # true: the filled sheet has been drawing empty, with no red swatch, no `math` and
                # no `study` (C-071, C-072), and 6A's note describing the colour it chose was about a
                # choice that screen never made.
                # **frame 6 is a narrated order** (founder, 10 Dec): each screen is one moment in a
                # person filling the form — a colour chosen, a field typed, the sheet coming back. The
                # stage is data, so adding a moment is one row here and one `BEATS` entry.
                STAGE = {
                    "6A": dict(colour=False, typing=None, title=None, description=None),
                    "6B": dict(colour=True, typing=None, title=None, description=None),
                    "6C": dict(colour=True, typing="title", title=None, description=None),
                    "6D": dict(colour=True, typing=None, title="study", description=None),
                    "6E": dict(colour=True, typing="description", title="study", description=None),
                    "6F": dict(colour=True, typing=None, title="study",
                               description=words.get("C-072", "math")),
                }
                stage = STAGE.get(which, dict(colour=True, typing=None, title=None, description=None))
                filled = stage["colour"]              # the plan whose colour was chosen
                typing = stage["typing"]              # which field is being typed, if any
                # everything this figure draws is gathered so that, on 6C, it can be blurred as one
                # object — the sheet does not move and nothing is lifted; only the focus changes
                body_mark, text_mark = len(body), len(texts)
                # Every id in this document is shared by all thirteen panels, and an SVG id is
                # document-wide: with a bare `sheetfill`, S5's blue gradient answered for S5b's red one
                # and the second sheet drew blue while the file said otherwise. The suffix makes each
                # panel's defs its own (D-207).
                uid = f"{beat_id}-{which}"
                row = layout["elements"][element]
                (xa, xv), = [(k, v) for k, v in row["x"].items()]
                (ya, yv), = [(k, v) for k, v in row["y"].items()]
                # `base_y`, not `base`: `base` is the page's own background colour, and shadowing it
                # here filled every panel after S5 with the number 698 instead of a colour.
                base_y = down(yv)
                rise = canvas["width"] * 0.09
                path = (
                    f'M 0 0 L {canvas["width"]} 0 L {canvas["width"]} {base_y - rise:g} '
                    f'Q {canvas["width"] / 2:g} {base_y + rise * 0.15:g} 0 {base_y:g} Z'
                )
                # **the sheet takes the plan's colour** (founder, 6 Dec; D-205): on S5 it is the app's
                # pale blue, on S5b — a plan being made in red — the surface, its glow and the box inside
                # it are all carried into that colour
                # **the form is dark now** (founder, 10 Dec): the plan's colour is carried by an outline
                # and by the gradient's tint rather than by a lit surface — see `_theme`
                # **`6A` and `6B` wear B**, the middle of the four experiments, so the sheet and the
                # panels it opens are recognisably one form (founder, 10 Dec)
                tone = token(tokens, "color.sheetPlan", "#E3AC83") if filled else sheet
                th = _theme(tone, base, "B")
                # **the sheet takes the panels' line colours** (founder, 15 Dec): its box outline is
                # the tone itself (`color.sheetPlan` once a colour is chosen; the sheet's own blue on
                # `6A`) and its section dividers the same 0.58 toward black the panels use
                th["edge"] = _mix(tone, base, 0.0)
                th["hair"] = _mix(tone, base, 0.58)
                near, far = th["surface_near"], th["surface_far"]
                curve = (f'M 0 {base_y:g} Q {canvas["width"] / 2:g} {base_y + rise * 0.15:g} '
                         f'{canvas["width"]:g} {base_y - rise:g}')
                body.append(
                    f'<defs><filter id="sheetglow-{uid}" x="-10%" y="-10%" width="120%" height="120%">'
                    f'<feGaussianBlur stdDeviation="{glow / 3:g}"/></filter>'
                    f'<linearGradient id="sheetfill-{uid}" x1="0" y1="0" x2="0" y2="1">'
                    f'<stop offset="0" stop-color="{far}"/>'
                    # **the dark end holds** (founder, 10 Dec): the surface is the far colour for the
                    # first 55 % of its height and only then turns toward the near one, so most of the
                    # sheet is dark and the lighter end is a foot rather than a half
                    f'<stop offset="{th["hold"]:g}" stop-color="{far}"/>'
                    f'<stop offset="1" stop-color="{near}"/>'
                    f'</linearGradient>'
                    # the same fill in *page* coordinates, so anything that must be the page's own
                    # colour can take it verbatim instead of guessing a hex (D-197)
                    f'<linearGradient id="pagecolor-{uid}" gradientUnits="userSpaceOnUse" '
                    f'x1="0" y1="0" x2="0" y2="{base_y:g}">'
                    f'<stop offset="0" stop-color="{far}"/><stop offset="1" stop-color="{near}"/>'
                    f'</linearGradient></defs>'
                    + (f'<path d="{path}" fill="{th["glow"]}" opacity="{th["glow_opacity"]:g}" '
                       f'filter="url(#sheetglow-{uid})"/>' if th["glow_opacity"] else '')
                    + f'<path d="{path}" fill="url(#sheetfill-{uid})"/>'
                    # **only the bottom edge is outlined** (founder, 10 Dec), in a hairline: the same curve
                    # as `fill:none`. Outlining the whole path drew a frame down both sides and across the
                    # top, and 1 pt read as a border rather than as an edge.
                    + f'<path d="{curve}" fill="none" stroke="{tone}" stroke-width="{token(tokens, "chrome.separator.width", 0.5):g}"/>'
                )
                # the block: five sections of two cells each, dividers on the boundaries, every run
                # centred between its lines, all in the sheet's one ink (D-168)
                Tokens_cell = 40.0                     # the 40 pt cell the box is drawn in
                body_size = token(tokens, "type.size.statement.size", 22)
                title_size = token(tokens, "type.size.wordmark.size", 28)
                sec = token(tokens, "chrome.field.height", 80)
                sep_w = token(tokens, "chrome.separator.width", 0.5)
                ink = th["ink"]                       # every word on the form, light on the dark
                hair = th["hair"]                     # every divider — the plan's colour, faint
                col_left = token(tokens, "chrome.field.columnLeft", 120)
                col_right = token(tokens, "chrome.field.columnRight", 280)

                line_h = body_size * 1.41
                picker_h = token(tokens, "chrome.field.pickerHeight", 100)
                form_h = sec * 5 + picker_h
                block_bottom = token(tokens, "chrome.sheet.blockBottom", 64)
                top = base_y - block_bottom - form_h   # the form, and the box around it (D-177…179)
                # the box is a panel now: a fill a touch lighter than the sheet, far end to near end,
                # with the hairline kept as its edge (D-203)
                box, box_deep = th["box_near"], th["box_far"]
                box_r = token(tokens, "chrome.field.boxRadius", 20)
                body.append(
                    f'<defs><linearGradient id="boxfill-{uid}" x1="0" y1="0" x2="0" y2="1">'
                    f'<stop offset="0" stop-color="{box_deep}"/>'
                    f'<stop offset="{th["hold"]:g}" stop-color="{box_deep}"/>'
                    f'<stop offset="1" stop-color="{box}"/>'
                    # `</defs>` was missing here, and an unclosed `<defs>` swallows every element after it:
                    # the panel, its dividers and the swatch edges all vanished while the page still parsed
                    f'</linearGradient></defs>'
                )

                def text_at(top_y, text, size, colour, x, width, align):
                    texts.append(
                        f'<div class="copy" style="top:{top_y:g}px; left:{x:g}px; width:{width:g}px;'
                        f' font-size:{size:g}px; line-height:{size * 1.41:g}px; font-weight:400;'
                        f' color:{colour}; text-align:{align}">{html.escape(text)}</div>'
                    )

                # the words come from the register by id, so a recased word cannot drift here
                # the box the whole form sits in: edges on x = 1…9 and y = 7…19

                body.append(
                    f'<rect x="{Tokens_cell:g}" y="{top:g}" '
                    f'width="{8 * Tokens_cell:g}" height="{form_h:g}" '
                    f'rx="{token(tokens, "chrome.field.boxRadius", 20):g}" fill="url(#boxfill-{uid})" '
                    f'stroke="{th["edge"]}" stroke-width="{sep_w:g}"/>'
                )

                # Six sections, in the founder's order (8 Dec, BRIEFS.md B1 §2): color, gate, time,
                # charge, description, title. A section with nothing chosen shows its label and a faint
                # dash, and nothing else — "label + faint dash", ruled the same day.
                # (label, value, kind, size) — the label is the section's name and the value is what
                # is in it, so a filled section shows both rather than replacing one with the other
                rows = [
                    (words.get("C-069", "Color:"), None, "swatches", None),
                    (words.get("C-066", "Gate?"), words.get("C-091", "select"), "default", None),
                    (words.get("C-068", "Time?"), words.get("C-074", "one time"), "default", None),
                    (words.get("C-089", "charge"), "1", "default", None),
                    (words.get("C-022", "Description"), stage["description"], "field", None),
                    (words.get("C-021", "Title"), stage["title"], "field", title_size),
                ]
                typed = th["ink"]                     # a value, not a prompt (D-203)
                heights = [picker_h] + [sec] * 5
                for i, (label, value, kind, size) in enumerate(rows):
                    y = top + sum(heights[:i])
                    sec_here = heights[i]
                    bottom = y + sec_here
                    # the five sheet rows open their panels (the swatches carry their own acts)
                    row_act = {1: "sheet:gate", 2: "sheet:time", 3: "sheet:charge",
                               4: "sheet:description", 5: "sheet:title"}.get(i)
                    if row_act:
                        act(40, y, 322, sec_here, row_act)
                    if i < len(rows) - 1:        # every boundary carries a line
                        body.append(
                            f'<rect x="{Tokens_cell:g}" y="{bottom:g}" '
                            f'width="{8 * Tokens_cell:g}" height="{sep_w:g}" fill="{hair}"/>'
                        )
                    if kind == "swatches":
                        # ten swatches, five per row, one 12 pt gap on every side (D-180)
                        sw = token(tokens, "chrome.swatch.size", 32)
                        gap = token(tokens, "chrome.swatch.gap", 12)
                        label_w = token(tokens, "chrome.swatch.labelWidth", 70)
                        # the colour row is **not** held to the box's one margin: the founder released
                        # it (8 Dec), and the discs spend that on spacing instead. The label and the
                        # grid use the narrower field inset, so eleven discs get 288 pt of width rather
                        # than 256 and the row breathes without changing the box.
                        inset = token(tokens, "chrome.field.inset", 16)
                        row_gap = token(tokens, "chrome.swatch.rowGap", 8)
                        rail_l = Tokens_cell + inset
                        rail_r = 9 * Tokens_cell - token(tokens, "chrome.field.marginRight", 40)
                        content_w = rail_r - rail_l

                        # **The label has its own line, and the discs have the whole width.** Side by
                        # side, eleven discs and a word cannot both fit: laid out from the right they
                        # ran over `Color:` (founder, 8 Dec). So the word sits above, and the discs
                        # divide the row's full content width — six across, five above them stepped
                        # half a pitch, each disc in the gap below (D-181).
                        # **The word sits beside the discs again, and the block keeps its bottom
                        # margin.** Stacking the label cost the row its whole height, so the discs ran
                        # to the divider — which is what "not margined correctly from the bottom" was
                        # (founder, 8 Dec). Side by side the block is two rows tall (62 pt) in a 100 pt
                        # row, so it centres with ~19 pt above and below, as it did before.
                        block_h = sw * 2 + row_gap
                        btop = y + (sec_here - block_h) / 2
                        cy1, cy2 = btop + sw / 2, btop + sw + row_gap + sw / 2
                        # the swatch section's word is a **label** like every other section's
                        text_at(cy1 - line_h / 2, words.get("C-069", "Color:"), body_size,
                                th["label_ink"], rail_l, label_w, "left")
                        grid_top = btop
                        # **Ten discs, five to a row, as far apart as the stagger allows.** With the
                        # half-pitch step (D-181) a five-disc row needs 4½ pitches plus one disc, so the
                        # pitch is what is left over that: (206 − 28) / 4.5 = 39.6, a 11.6 pt gap against
                        # the 7.6 that eleven discs allowed. One colour fewer buys a third more air,
                        # and removing more would not widen it further — 4½ pitches is the ceiling.
                        # the group sits a little **left of the content edge** (founder, 8 Dec): it
                        # keeps its pitch and loses the flush right, which reads better than a row that
                        # stops dead on the margin. The word's column and the gap give back the 14 pt.
                        grid_l = rail_l + label_w + gap         # the discs begin clear of the word
                        grid_r = rail_r - gap                   # and stop one gap short of the edge
                        pitch = (grid_r - grid_l - sw) / 4.5
                        grid_x2 = grid_l                        # the lower row
                        grid_x = grid_l + pitch / 2             # the upper row, half a pitch in

                        ring = token(tokens, "chrome.swatch.ring", 8)
                        # S5 has the page's own blue chosen; S5b has the red, which is what the planet on
                        # S6 is then born in (D-203)
                        chosen = 8 if filled else 0

                        def dot(i, cx, cy):
                            # the first *is* the page's own colour — now the **panel's**, since the
                            # picker sits inside the box: the box's gradient in the box's coordinates,
                            # so it lands on whatever the surface reads at that point (D-189, D-197,
                            # D-203). A flat hex could not, and the verifier samples it.
                            if i == 0:
                                # the app's own pale blue, flat (D-210): on S5b the sheet turns red, so
                                # a swatch painted "the surface's colour" would turn red with it
                                body.append(
                                    f'<circle cx="{cx:g}" cy="{cy:g}" r="{sw / 2:g}" '
                                    f'fill="{tone}"/>'
                                )
                            else:
                                colour = token(tokens, f"color.swatch.{i + 1}", "#5B8DEF")
                                body.append(
                                    f'<circle cx="{cx:g}" cy="{cy:g}" r="{sw / 2:g}" fill="{colour}"/>'
                                )
                            # every disc wears an edge: without one the first is a hole in the
                            # surface, which is what made it read as unset (D-197)
                            body.append(
                                f'<circle cx="{cx:g}" cy="{cy:g}" r="{sw / 2 - sep_w:g}" '
                                f'fill="none" stroke="{ink}" stroke-width="{sep_w:g}"/>'
                            )
                            act_colour = (token(tokens, "color.sheetPlan", "#DBAD8B") if i == 0
                                          else token(tokens, f"color.swatch.{i + 1}", "#5B8DEF"))
                            act(cx - sw / 2, cy - sw / 2, sw, sw, f"colour:{act_colour}")
                            if i == chosen:  # the selection ring, in the dividers' style (D-188, D-203)
                                body.append(
                                    f'<circle cx="{cx:g}" cy="{cy:g}" r="{(sw + ring) / 2:g}" '
                                    f'fill="none" stroke="{ink}" stroke-width="{sep_w:g}"/>'
                                )
                        for col in range(5):
                            dot(col, grid_x + sw / 2 + col * pitch, cy1)
                        for col in range(5):
                            dot(5 + col, grid_x2 + sw / 2 + col * pitch, cy2)
                    elif isinstance(label, tuple):
                        # the vertical divider at the halfway line, in the same style (D-182)
                        body.append(
                            f'<rect x="{5 * Tokens_cell - sep_w / 2:g}" y="{y:g}" '
                            f'width="{sep_w:g}" height="{sec_here:g}" fill="{ink}"/>'
                        )
                        for name, cx in zip(label, (col_left, col_right)):
                            text_at(bottom - (sec_here + line_h) / 2, name, body_size, ink, cx - 60, 120, "center")
                    else:
                        # **Two columns.** The label is right-justified to `chrome.field.labelRight`
                        # (160) and the value to `chrome.field.valueRight` (310) — the founder's two x
                        # positions, applied here and in every panel, so a label and its value end on
                        # the same two lines whatever section they belong to.
                        rail_l_sheet = Tokens_cell + token(tokens, "chrome.field.margin", 32)
                        rail_r_sheet = 9 * Tokens_cell - token(tokens, "chrome.field.marginRight", 40)
                        lab_r = token(tokens, "chrome.field.labelRight", 160)
                        val_r = token(tokens, "chrome.field.valueRight", 310)
                        s_here = size or body_size
                        # a typed value is the person's ink; a default is the muted ink; an empty
                        # text field has nothing to show and no default to invent
                        if kind == "field":
                            # **the two text fields are centred in their sections** (founder, 10 Dec):
                            # with nothing typed, the label sits in the middle of its band; with words
                            # typed, the words sit there alone — no label, no box, nothing to the left.
                            word = value if value else label
                            colour_here = typed if value else th["label_ink"]
                            # **the big word is light** (founder, 10 Dec): `study` is set at the
                            # wordmark size, where a 400 weight reads as a heading shouting — at the same
                            # value a 300 holds the section without competing with the form's labels
                            # **350, not 300** (founder, 10 Dec): the wordmark size needed less than a
                            # heading and more than a whisper, and the system face is variable, so the
                            # value between the two steps is available
                            weight_here = 350 if s_here > body_size + 0.5 else 400
                            texts.append(
                                f'<div class="copy" style="top:{y + (sec_here - s_here * 1.41) / 2:g}px; '
                                f'left:{rail_l_sheet:g}px; width:{rail_r_sheet - rail_l_sheet:g}px; '
                                f'font-size:{s_here:g}px; line-height:{s_here * 1.41:g}px; '
                                f'font-weight:{weight_here}; color:{colour_here}; '
                                f'text-align:center">{html.escape(word)}</div>'
                            )
                            continue
                        muted = kind == "default"
                        ink_here = typed if (kind == "field" and filled and value) else ink
                        value_html = ""
                        if value:
                            cls = "muted" if muted else ""
                            value_html = (
                                f'<span class="{cls}" style="margin-left:auto;'
                                f' font-size:{s_here:g}px;'
                                f' font-weight:{300 if (kind == "field" and size) else 400};'
                                f' color:{ink_here}; text-align:right">{html.escape(value)}</span>'
                            )
                        texts.append(
                            f'<div class="prow" style="top:{y:g}px; left:{rail_l_sheet:g}px;'
                            f' width:{rail_r_sheet - rail_l_sheet:g}px; height:{sec_here:g}px;'
                            f' padding-right:0px">'
                            f'<span class="lab" style="flex:0 0 {lab_r - rail_l_sheet:g}px; '
                            f'color:{th["label_ink"]}">'
                            f'{html.escape(label)}</span>{value_html}</div>'
                        )
                act(0, 640, canvas["width"], canvas["height"] - 640, "save")
                notes.append(f"{element} — the surface, its rim, and the form")
                if typing:
                    # **the form goes out of focus, not up the screen** (founder, 10 Dec): everything drawn
                    # above is blurred where it stands — the SVG in a group, the placed words one by one,
                    # because they are HTML in a layer above the drawing — and then two things are drawn on
                    # top of it, in focus: the **keyboard's space, blocked out**, and the **field**.
                    # **further out of focus, softer, and nearer the camera than the field** (founder,
                    # 10 Dec): a 12 pt blur with the colour taken out (a `saturate` pass at 0.5), the
                    # whole group **scaled 1.12 about the screen's centre**, and a thin scrim of the page
                    # over it so the background recedes instead of competing. The field, the rule and the
                    # keyboard are drawn after this and are untouched by all three.
                    body[body_mark:] = [
                        f'<defs><filter id="soften-{uid}" x="-10%" y="-10%" width="120%" height="120%">'
                        f'<feGaussianBlur stdDeviation="26 16"/>'
                        f'<feColorMatrix type="saturate" values="0.8"/></filter></defs>'
                        f'<g filter="url(#soften-{uid})" '
                        f'transform="translate({canvas["width"] / 2:g} {canvas["height"] / 2:g}) '
                        f'scale(1.12 1.05) '
                        f'translate({-canvas["width"] / 2:g} {-canvas["height"] / 2:g})">'
                        + "".join(body[body_mark:]) + '</g>'
                        f'<rect x="0" y="0" width="{canvas["width"]:g}" height="{canvas["height"]:g}" '
                        f'fill="{base}" opacity="0.18"/>'
                    ]
                    # the placed words are HTML above the drawing, so they take the same three effects in
                    # CSS — and a full-size wrapper, because a transformed element becomes the containing
                    # block for its absolutely positioned children
                    texts[text_mark:] = [
                        f'<div style="position:absolute; inset:0; filter:blur(16px) saturate(0.8); '
                        f'transform:scale(1.12, 1.05); transform-origin:50% 50%">'
                        + "".join(texts[text_mark:]) + '</div>'
                    ]
                    # **the keyboard's own height, measured** (founder, 10 Dec): its platter top sits at
                    # 546 on this screen, so it takes 328 pt — not the 336 that was standing in for a
                    # measurement. One hairline marks its top edge.
                    kb = 328.0
                    kb_top = canvas["height"] - kb
                    keyboard_ink = _mix(tone, base, 0.965)
                    body.append(
                        f'<rect x="0" y="{kb_top:g}" width="{canvas["width"]:g}" height="{kb:g}" '
                        f'fill="{keyboard_ink}"/>'
                        f'<rect x="0" y="{kb_top:g}" width="{canvas["width"]:g}" height="0.5" '
                        f'fill="{hair}"/>'
                    )
                    # **the keyboard itself, drawn from measurements** (founder, 10 Dec): the iPhone 17 /
                    # 16 Pro geometry at 402 × 874 on iOS 26, from a screenshot-measured reference —
                    # platter top **546** (328 pt tall), a **52 pt** suggestion bar, four rows on a **54 pt**
                    # pitch with tops at 598 · 652 · 706 · 760, letter keys **33.5 × 43** on a 39.5 pitch
                    # with a 6 pt gap and 6.7 pt side margins, shift and delete 45.3 and 45.7, a bottom row of
                    # 123 (92.7) · space (191.3) · return (93), the last row's foot at **803**, and a **71 pt
                    # chin** carrying the globe and the mic above the home indicator.
                    platter = "#222223"                      # the system's dark platter, measured
                    key_fill = "#6B6B6B"                     # letter keys, dark
                    special_fill = "#474747"                 # shift, delete, 123, return
                    glyph = "#C9C9D2"
                    bar_top, rows_top = kb_top, kb_top + 52.0
                    key_w, key_h, pitch = 33.5, 43.0, 39.5
                    margin = 6.7
                    # the suggestion bar: three slots, two hairlines 24 pt tall, 1 pt wide
                    for sx in (133.0, 268.0):
                        body.append(f'<rect x="{sx:g}" y="{bar_top + 13:g}" width="1" height="24" '
                                    f'fill="{glyph}" opacity="0.25"/>')
                    def key(x, y, w, label, kind="letter", size=22.0):
                        body.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{key_h:g}" '
                                    f'rx="9.5" fill="{special_fill if kind == "special" else key_fill}"/>')
                        if label:
                            body.append(
                                f'<text x="{x + w / 2:g}" y="{y + key_h / 2 + size * 0.36:g}" '
                                f'text-anchor="middle" fill="{glyph}" font-family="-apple-system, '
                                f'system-ui, sans-serif" font-size="{size:g}" font-weight="300">'
                                f'{label}</text>'
                            )
                    # row 1 · ten letters, the full width
                    for j, letter in enumerate("qwertyuiop"):
                        key(margin + j * pitch, rows_top, key_w, letter)
                    # row 2 · nine letters, centred — a half pitch either side
                    r2 = (canvas["width"] - (8 * pitch + key_w)) / 2
                    for j, letter in enumerate("asdfghjkl"):
                        key(r2 + j * pitch, rows_top + 54, key_w, letter)
                    # row 3 · shift, seven letters, delete
                    key(margin, rows_top + 108, 45.3, "⇧", "special", 16.0)
                    for j, letter in enumerate("zxcvbnm"):
                        key(margin + 45.3 + 6 + j * pitch, rows_top + 108, key_w, letter)
                    key(canvas["width"] - margin - 45.7, rows_top + 108, 45.7, "⌫", "special", 16.0)
                    # row 4 · 123, space, return — the globe and the mic are in the chin, not here
                    key(margin, rows_top + 162, 92.7, "123", "special", 16.0)
                    key(margin + 92.7 + 6, rows_top + 162, 191.3, "space", "letter", 16.0)
                    key(margin + 92.7 + 6 + 191.3 + 6, rows_top + 162, 93.0, "return", "special", 15.0)
                    # the chin: the system's globe and mic, then the home indicator
                    chin_y = rows_top + 162 + key_h + 35   # **lower than iOS draws them** (founder, 10 Dec)
                    body.append(f'<text x="30" y="{chin_y:g}" text-anchor="middle" fill="{glyph}" '
                                f'font-family="-apple-system, system-ui, sans-serif" font-size="20" '
                                f'opacity="0.8">🌐</text>')
                    body.append(f'<text x="{canvas["width"] - 30:g}" y="{chin_y:g}" text-anchor="middle" '
                                f'fill="{glyph}" font-family="-apple-system, system-ui, sans-serif" '
                                f'font-size="20" opacity="0.8">🎙</text>')
                    body.append(f'<rect x="{(canvas["width"] - 140) / 2:g}" y="{canvas["height"] - 22:g}" '
                                f'width="140" height="5" rx="2.5" fill="{glyph}" opacity="0.55"/>')
                    # the field, one line above the keyboard: `Title?` over an orange rule — the same
                    # shape as 5A's prompt, in the plan's own colour
                    margin = token(tokens, "chrome.field.margin", 32)
                    rail = canvas["width"] - 2 * margin
                    # **raised 60 pt, and centred** (founder, 10 Dec): the field sits clear of the keyboard
                    # rather than tucked against it, and the word over it is grey — the form's second ink —
                    # so it reads as a prompt rather than as a value someone has typed
                    rule_y = kb_top - 86
                    field_word = (words.get("C-022", "Description") if typing == "description"
                                  else words.get("C-021", "Title?"))
                    texts.append(
                        f'<div class="copy" style="top:{rule_y - 14 - body_size * 0.945:g}px; '
                        f'left:{margin:g}px; width:{rail:g}px; font-size:{body_size:g}px; '
                        f'line-height:{line_h:g}px; font-weight:400; color:{th["ink_muted"]}; '
                        f'text-align:center">{html.escape(field_word)}</div>'
                    )
                    body.append(
                        f'<defs><linearGradient id="typingrule-{uid}" x1="0" y1="0" x2="1" y2="0">'
                        f'<stop offset="0" stop-color="{tone}" stop-opacity="0"/>'
                        f'<stop offset="0.3" stop-color="{tone}" stop-opacity="0.55"/>'
                        f'<stop offset="0.7" stop-color="{tone}" stop-opacity="0.55"/>'
                        f'<stop offset="1" stop-color="{tone}" stop-opacity="0"/>'
                        f'</linearGradient></defs>'
                        f'<rect x="{margin:g}" y="{rule_y:g}" width="{rail:g}" height="1.5" rx="0.75" '
                        f'fill="url(#typingrule-{uid})"/>'
                    )
                    notes.append("`Title?` over the plan's own rule, the keyboard's 336 pt blocked below")

            elif kind == "panel":
                # The sub-panels the form opens, drawn from the founder's description (BRIEFS.md B1
                # §3–§6) and four rulings of 8 Dec:
                #   • every panel is 304 pt wide — 24 narrower than the sheet's 320 pt box, the same
                #     amount on all of them
                #   • a **title section** at the top, full section height, carrying the section's own
                #     word from the register (`Gate?`, `Date?`, `Time?`, `charge`)
                #   • **both colour steps of the chosen swatch**, as the sheet uses them: the plate is
                #     the surface step, the rows sit on the box step
                #   • the title and the block are **one block, centred in the usable area** — the
                #     canvas above the home-indicator band, not the raw 874
                # Content is left- or right-aligned only: a descriptor goes left, its control goes
                # right, and nothing is centred.
                _, element, copy_id, which = item
                row = layout["elements"][element]
                (xa, xv), = [(k, v) for k, v in row["x"].items()]
                cell = 40.0
                inset = token(tokens, "chrome.field.inset", 16)
                sec = token(tokens, "chrome.field.height", 80)
                sep_w = token(tokens, "chrome.separator.width", 0.5)
                # **the panel is dark too, and the same system as the sheet** (founder, 10 Dec)
                preset = PANEL_PALETTE.get(which, "A")
                tone = token(tokens, "color.sheetPlan", "#E3AC83")
                th = _theme(tone, base, preset)
                # **the sheet is behind every panel, and it is the same sheet every time** (founder,
                # 10 Dec): the surface comes from preset B — the treatment `6A` and `6B` wear — so what a
                # panel varies is *the section*, never the ground it sits on. Without this, `6F`, `6J`
                # and `6N` had no sheet at all (D was unfilled) and `6G`, `6K` had one too dark to see,
                # which made the four experiments incomparable.
                sheetth = _theme(tone, base, "B")
                # the caption says which experiment this panel is wearing, so the board can be argued
                # with by letter rather than by description (founder, 10 Dec)
                notes.append(f"palette {preset} · {th['label']}")
                ink = th["ink"]                       # every word
                hair = th["hair"]                     # every divider and every pill's outline
                body_size = token(tokens, "type.size.statement.size", 22)
                line_h = body_size * 1.41
                box_r = token(tokens, "chrome.field.boxRadius", 20)
                knob = ink
                uid = which

                # the two steps of the colour the swatch set — the demonstration's, which is the red
                # S5b chooses and the planet is then born in (D-203). Changing the swatch changes both.
                surf_near, surf_far = sheetth["surface_near"], sheetth["surface_far"]
                curve = (f'M 0 {base_y:g} Q {canvas["width"] / 2:g} {base_y + rise * 0.15:g} '
                         f'{canvas["width"]:g} {base_y - rise:g}')
                box_near, box_far = th["box_near"], th["box_far"]

                W = words
                # (title, rows) — a row is (label, control); every word here is from the register
                panels_spec = {
                    # **the gate panel, from empty to full** (founder, 15 Dec): it starts with only a
                    # `select` field; a chosen gate fills a row, and each further choice adds a row
                    # beneath while the select field moves down. `6R` offers all three until one is set.
                    "gateEmpty": (W.get("C-066", "Gate?"), [
                        ("", "empty_field"),
                    ]),
                    "gateOne": (W.get("C-066", "Gate?"), [
                        (W.get("C-086", "camera"), "chosen"),
                        ("", "empty_field"),
                    ]),
                    "gateTwo": (W.get("C-066", "Gate?"), [
                        (W.get("C-086", "camera"), "chosen"),
                        (W.get("C-087", "comment"), "chosen"),
                        ("", "empty_field"),
                    ]),
                    "gateThree": (W.get("C-066", "Gate?"), [
                        (W.get("C-086", "camera"), "chosen"),
                        (W.get("C-087", "comment"), "chosen"),
                        (W.get("C-088", "score"), "chosen"),
                    ]),
                    "timeOneOff": (W.get("C-068", "Time?"), [
                        (W.get("C-074", "one time"), "segment_first"),
                        ("Duration", "duration_value"),
                        ("due date", "toggle_off"),
                        ("", "example_when_off"),
                    ]),
                    "timeOneOn": (W.get("C-068", "Time?"), [
                        (W.get("C-074", "one time"), "segment_first"),
                        ("Duration", "duration_value"),
                        ("due date", "toggle_on"),
                        ("", "example_when"),
                    ]),
                    "durationOptions": (None, [
                        ("15 min", "option_c"),
                        ("30 min", "option_c"),
                        ("45 min", "option_c"),
                        ("1 hr", "option_c"),
                        ("2 hr", "option_c"),
                    ]),
                    "repeatLocked": (W.get("C-068", "Time?"), [
                        (W.get("C-074", "one time"), "segment_second"),
                        (W.get("C-076", "Streak"), "toggle_on"),
                        (W.get("C-077", "Goal"), "goal_locked"),
                        (W.get("C-078", "Punishment:"), "locked_all_lost"),
                    ]),
                    "repeatUnlocked": (W.get("C-068", "Time?"), [
                        (W.get("C-074", "one time"), "segment_second"),
                        (W.get("C-076", "Streak"), "toggle_off"),
                        (W.get("C-077", "Goal"), "goal_open"),
                        (W.get("C-078", "Punishment:"), "punishment_menu"),
                    ]),
                    "gateOptions": (None, [
                        # first opening: nothing chosen yet, all three available
                        (W.get("C-086", "camera"), "option"),
                        (W.get("C-087", "comment"), "option"),
                        (W.get("C-088", "score"), "option"),
                    ]),
                    "gateOptionsOne": (None, [
                        # reopened with one gate set: the chosen one is lightened (unavailable), the rest open
                        (W.get("C-086", "camera"), "option_used"),
                        (W.get("C-087", "comment"), "option"),
                        (W.get("C-088", "score"), "option"),
                    ]),
                    "gateOptionsTwo": (None, [
                        (W.get("C-086", "camera"), "option_used"),
                        (W.get("C-087", "comment"), "option_used"),
                        (W.get("C-088", "score"), "option"),
                    ]),
                    "punishmentOptions": (None, [
                        # **two options only** (founder, 14 Dec; D-365): `day(s) missed lost` moves under
                        # `custom`, beside the percentage slider (6S)
                        (W.get("C-079", "all lost"), "option_c"),
                        (W.get("C-081", "custom"), "option_c"),
                    ]),
                    "punishmentCustom": (None, [
                        # the custom submenu (founder, 15 Dec): two sections, each a toggle row with its
                        # label on the same line — day(s) missed off, percent lost on — and the slider
                        # under the second
                        (W.get("C-080", "day(s) missed"), "toggle_off_long"),
                        (W.get("C-108", "% points lost"), "toggle_on_long"),
                        ("", "percent_slider"),
                    ]),
                    "unitsMenu": (None, [
                        (W.get("C-094", "day"), "option_c"),
                        (W.get("C-095", "week"), "option_c"),
                        (W.get("C-084", "month"), "option_c"),
                        (W.get("C-085", "year"), "option_c"),
                    ]),
                    "goalOptions": (None, [
                        (W.get("C-077", "Goal"), "caption"),
                        ("", "goal_row"),
                    ]),
                    "charge": (W.get("C-089", "charge"), [
                        (W.get("C-092", "points"), "charge_wheel"),
                    ]),
                    "datePicker": (None, [
                        ("", "monthnav"),
                        ("", "weekdays"),
                        ("", "monthgrid"),
                    ]),
                    "timePicker": (W.get("C-068", "Time?"), [
                        ("", "wheel"),
                    ]),
                }
                title, rows = panels_spec[which]

                # the month view is wider than a panel: seven columns of days need the room, and the
                # founder asked for it explicitly (8 Dec). Everything else is 304.
                is_calendar = any(c == "monthgrid" for (_, c) in rows)
                pw = (token(tokens, "chrome.calendar.width", 336) if is_calendar
                      else token(tokens, "chrome.field.panelWidth", 320))
                # **every panel's box spans the sheet's own grid lines** (founder, 15 Dec): x = 1 to
                # x = 9 (40…360), 8 cells wide, exactly as the box on 6A does. The calendar keeps its
                # own wider box, centred, because seven day columns need the room.
                px = ((canvas["width"] - pw) / 2 if is_calendar else 40.0)
                # a row is one section tall, except the month view, which needs a block with
                # proportions rather than a strip (founder, 8 Dec: "more of a proper square")
                # the token is the block's whole height, so the row is the block less its title section
                cal_h = token(tokens, "chrome.calendar.height", 328) - sec
                week_h = token(tokens, "chrome.calendar.weekdayRow", 40)
                heights = [(cal_h if c == "monthgrid" else
                            week_h if c == "weekdays" else sec) for (_, c) in rows]
                # a panel that is a **submenu of a submenu** carries no title (founder, 8 Dec): the
                # thing that opened it already said what it is. Its box is then just its rows.
                head = sec if title else 0
                ph = head + sum(heights)
                # **the two due-date states close up at the foot** (founder, 10 Dec): on `6H` and `6I`
                # the box's bottom rises 20 pt, the due line rises 20 with it, and the divider between
                # the toggle and the line is removed — the line belongs to the toggle rather than being
                # a section of its own, so nothing separates them.
                lift_last = 20.0 if which in ("timeOneOff", "timeOneOn") else 0.0
                if lift_last:
                    ph -= lift_last

                # **A box's top sits on the 40 pt grid** (founder, 8 Dec), on the line its own size asks
                # for — and a section is counted **including the title**, which is a section like any
                # other: five sections on y = 18.5, four on 17, three on 16, and two stay on 15. Lines
                # are counted up from the page's foot, which is how every y in this document is counted
                # (D-132), so a line is 40 pt above the one below it and `top` is measured down from
                # the canvas's top edge.
                sections = (1 if title else 0) + len(rows)     # the title counts, when there is one
                # the month view sits on 17 whatever its section count — the founder's call, and it
                # keeps a block that tall out of the middle of the screen
                # two sections sit on 15.5, not 15: the charge and time boxes moved **up 20 pt** on the
                # founder's call (8 Dec), which is half a line
                # the calendar's top is **17** (founder, 8 Dec), which puts the rule above its weekday
                # initials on 15 and the one below on 14 — the whole box moved down rather than the row
                # between the rules growing
                # the box top for each section count, hand-fitted on 8 Dec. An unlisted count used to
                # fall through to 18.5 and move the box 60 pt without a word; it stops the build now,
                # because the number is the only thing standing between a panel and the grid.
                if is_calendar:
                    grid_line = 17
                else:
                    grid_line = {2: 15.5, 3: 16, 4: 17, 5: 18.5}[sections]
                top = canvas["height"] - grid_line * 40

                # **The screen keeps S5b's surface** (founder, 8 Dec): the same bottom shape in the same
                # two steps of the chosen colour, full width, anchored where the sheet's is. The panel is
                # not a plate of its own — it is a box *on* that surface, and the surface is what the
                # screen's background is.
                (ya, yv), = [(k, v) for k, v in row["y"].items()]
                base_y = down(yv)
                rise = canvas["width"] * 0.09
                path = (
                    f'M 0 0 L {canvas["width"]} 0 L {canvas["width"]} {base_y - rise:g} '
                    f'Q {canvas["width"] / 2:g} {base_y + rise * 0.15:g} 0 {base_y:g} Z'
                )
                # **the sheet behind the panel is the filled sheet, out of focus** (founder, 15 Dec):
                # the same treatment `6C` already gives its background — blurred in both the SVG
                # (26 16 + saturate 0.8) and the HTML words (blur 16px), scaled 1.12 × 1.05 about the
                # centre, with the 0.18 scrim over it. It is lifted from the finished `6F` figure, with
                # every id suffixed per panel so the copies cannot answer each other's gradients.
                bg_svg, bg_texts = "", ""
                _src6 = figures.get("6F", "")
                if _src6:
                    _p0 = _src6.find('<div class="panel">')
                    _s0 = _src6.find('<svg', _p0)
                    _s0 = _src6.find('>', _s0) + 1
                    _s1 = _src6.find('</svg>', _s0)
                    _bg = _src6[_s0:_s1] if _p0 >= 0 and _s1 > _s0 else ""
                    _tail = _src6[_s1 + len('</svg>'):]
                    _tail = re.sub(r'<div class="grid"></div>', '', _tail, count=1)
                    # drop the copied semantic action regions too (D-423): the blurred sheet behind
                    # a panel is decoration and must not answer clicks meant for the panel
                    _tail = re.sub(r'<div class="act"[^>]*></div>', '', _tail)
                    _tail = re.sub(r'<div class="origin"[^>]*></div>', '', _tail, count=1)
                    _end = _tail.find('</div></div><figcaption>')
                    if _end >= 0:
                        _tail = _tail[:_end]
                    _suf = f"-bg{beat_id}"
                    _bg = re.sub(r'id="([^"]+)"', lambda m: f'id="{m.group(1)}{_suf}"', _bg)
                    _bg = re.sub(r'url\(#([^)]+)\)', lambda m: f'url(#{m.group(1)}{_suf})', _bg)
                    # **the swatches go darker on the blurred backgrounds only** (founder, 15 Dec):
                    # the ten colour discs (r="14") mixed 30 % toward black, so they recede under the
                    # blur instead of glowing through it; everything else on the sheet is untouched
                    _bg = re.sub(
                        r'(<circle cx="[^"]+" cy="[^"]+" r="14" fill=")(#[0-9A-Fa-f]{6})(")',
                        lambda m: m.group(1) + _mix(m.group(2), "#000000", 0.30) + m.group(3), _bg)
                    _tail = re.sub(r'id="([^"]+)"', lambda m: f'id="{m.group(1)}{_suf}"', _tail)
                    _tail = re.sub(r'url\(#([^)]+)\)', lambda m: f'url(#{m.group(1)}{_suf})', _tail)
                    bg_svg, bg_texts = _bg, _tail
                if bg_svg:
                    _cx, _cy = canvas["width"] / 2, canvas["height"] / 2
                    bg_layer = (
                        f'<defs><filter id="softenbg-{uid}" x="-10%" y="-10%" width="120%" height="120%">'
                        f'<feGaussianBlur stdDeviation="26 16"/>'
                        f'<feColorMatrix type="saturate" values="0.8"/></filter></defs>'
                        f'<g filter="url(#softenbg-{uid})" '
                        f'transform="translate({_cx:g} {_cy:g}) scale(1.12 1.05) translate({-_cx:g} {-_cy:g})">'
                        + bg_svg + '</g>'
                        f'<rect x="0" y="0" width="{canvas["width"]:g}" height="{canvas["height"]:g}" '
                        f'fill="{base}" opacity="0.18"/>'
                    )
                    if bg_texts:
                        texts.append(
                            f'<div style="position:absolute; inset:0; filter:blur(16px) saturate(0.8); '
                            f'transform:scale(1.12, 1.05); transform-origin:50% 50%">' + bg_texts + '</div>'
                        )
                    notes.append("the sheet blurred behind, as 6C's")
                else:
                    bg_layer = (
                        (f'<path d="{path}" fill="{th["glow"]}" opacity="{th["glow_opacity"]:g}" '
                         f'filter="url(#sheetglow-{uid})"/>' if th["glow_opacity"] else '')
                        + f'<path d="{path}" fill="url(#panelsurf-{uid})"/>'
                        + f'<path d="{curve}" fill="none" stroke="{tone}" '
                          f'stroke-width="{token(tokens, "chrome.separator.width", 0.5):g}"/>'
                    )
                body.append(
                    f'<defs><filter id="sheetglow-{uid}" x="-10%" y="-10%" width="120%" height="120%">'
                    f'<feGaussianBlur stdDeviation="{token(tokens, "chrome.sheet.glow", 24) / 3:g}"/></filter>'
                    f'<linearGradient id="panelsurf-{uid}" x1="0" y1="0" x2="0" y2="1">'
                    f'<stop offset="0" stop-color="{surf_far}"/>'
                    f'<stop offset="{th["hold"]:g}" stop-color="{surf_far}"/>'
                    f'<stop offset="1" stop-color="{surf_near}"/>'
                    f'</linearGradient>'
                    f'<linearGradient id="panelbox-{uid}" x1="0" y1="0" x2="0" y2="1">'
                    f'<stop offset="0" stop-color="{box_far}"/>'
                    f'<stop offset="{th["hold"]:g}" stop-color="{box_far}"/>'
                    f'<stop offset="1" stop-color="{box_near}"/>'
                    f'</linearGradient></defs>'
                    + bg_layer
                    # the box: **one colour only** — the lighter step, nothing darker inside it. Its
                    # margins are the same on all four sides, and its rows are the same height as the
                    # title's section, so the spacing is the grid's and not a set of exceptions.
                    + f'<rect x="{px:g}" y="{top:g}" width="{pw:g}" height="{ph:g}" rx="{box_r:g}" '
                    f'fill="url(#panelbox-{uid})" stroke="{th["edge"]}" stroke-width="{sep_w:g}"/>'
                )
                act(0, 0, canvas["width"], canvas["height"], "panel-outside")
                act(12, 18, 48, 52, "back")
                # **the on-screen back control for every sub-menu** (founder, 15 Dec): a chevron at
                # the screen's top-left, outside the panel box, returning to the previous screen
                body.append(
                    f'<path d="M 38 34 L 27 46 L 38 58" fill="none" stroke="{ink}" '
                    f'stroke-width="{sep_w * 2:g}" stroke-linecap="round" stroke-linejoin="round"/>')
                if title:
                    body.append(
                        f'<rect x="{px:g}" y="{top + sec:g}" width="{pw:g}" height="{sep_w:g}" fill="{hair}"/>'
                    )
                margin = token(tokens, "chrome.field.margin", 32)
                # the right margin is 8 pt wider than the left on every box but the month view
                margin_r = (margin if is_calendar
                            else token(tokens, "chrome.field.marginRight", 40))
                rail_l = px + margin
                rail_r = px + pw - margin_r

                def label_at(cy, text, size=body_size, colour=None, x=None, width=None, align="left",
                             muted=False):
                    # `muted` is the form's one way of saying *default, not chosen*: the lighter face
                    # and a third of the ink gone, never a different colour (founder, 8 Dec)
                    x = rail_l if x is None else x
                    width = (rail_r - rail_l) if width is None else width
                    # **a label defaults to the label ink** — mostly grey, tinted by the chosen colour —
                    # while anything that is a value or a control is passed `ink` explicitly (founder,
                    # 10 Dec), so the two ranks of word on a panel cannot swap places by accident
                    col = th["label_ink"] if colour is None else colour
                    weight = 300 if muted else 400
                    opacity = ' opacity="0.55"' if muted else ''
                    texts.append(
                        f'<div class="copy" style="top:{cy - size * 1.41 / 2:g}px; left:{x:g}px;'
                        f' width:{width:g}px; font-size:{size:g}px; line-height:{size * 1.41:g}px;'
                        f' font-weight:{weight}; color:{col};{opacity} text-align:{align}">'
                        f'{html.escape(text)}</div>'
                    )

                # **Anything a person can touch is a pill** (founder, 8 Dec): one thin hairline, one
                # radius (half the height, so it is a true pill at every size), one padding, one gap.
                # The height and padding are the button's, the stroke is the separator's, so a pill
                # cannot drift from the rest of the form.
                pill_h = token(tokens, "chrome.button.height", 44)
                pill_pad = token(tokens, "chrome.pill.padX", 18)
                pill_gap = token(tokens, "chrome.swatch.gap", 16)
                pill_r = pill_h / 2

                def text_width(text, size=body_size):
                    return len(text) * size * 0.42

                def pill(right_x, cy, text, size=body_size, dashed=False, align="right",
                         width=None, muted=False):
                    """One pill around `text`, its right edge on `right_x`. Returns its left edge.
                    `muted` draws the word in the lighter face: a **default**, not a choice."""
                    w = width if width is not None else text_width(text, size) + 2 * pill_pad
                    x = right_x - w
                    body.append(
                        f'<rect x="{x:g}" y="{cy - pill_h / 2:g}" width="{w:g}" height="{pill_h:g}" '
                        f'rx="{pill_r:g}" fill="none" stroke="{ctrl}" stroke-width="{sep_w:g}"'
                        + (' opacity="0.55"' if muted else '')
                        + (' stroke-dasharray="4 4"' if dashed else '') + '/>'
                    )
                    if text:
                        label_at(cy, text, size=size, colour=ink, x=x, width=w,
                                 align="center", muted=muted)
                    return x

                def pill_row(cy, text):
                    """A pill that *is* the row: the full inner width, its word to the left. Used where
                    the whole line is the thing you touch, rather than a value at the end of a line."""
                    x0, x1 = rail_l, rail_r
                    body.append(
                        f'<rect x="{x0:g}" y="{cy - pill_h / 2:g}" width="{x1 - x0:g}" '
                        f'height="{pill_h:g}" rx="{pill_r:g}" fill="none" stroke="{ctrl}" '
                        f'stroke-width="{sep_w:g}"/>'
                    )
                    if text:
                        label_at(cy, text, colour=ink, x=x0 + pill_pad, width=x1 - x0 - 2 * pill_pad)

                # the title, in its own section, **centred** (founder, 8 Dec) — and centred by the same
                # flex row every other line uses, so its baseline cannot drift from theirs
                if title:
                    texts.append(
                        f'<div class="prow" style="top:{top:g}px; left:{px:g}px; width:{pw:g}px;'
                        f' height:{sec:g}px; justify-content:center">'
                        f'<span class="lab" style="color:{th["label_ink"]}">{html.escape(title)}</span></div>'
                    )

                # **Rows are laid out by the browser.** A pill's width used to be estimated from
                # `len(text) * size * 0.42` while the browser drew a proportional font, so the gap
                # between a word and its own edge varied by up to 8 pt from pill to pill. A flex row
                # cannot disagree with the text it holds.
                #
                # **Only a filled value carries a pill** (founder, 8 Dec). A default or an unchosen
                # option is plain text in a very slightly lighter ink — no border, no box. So the pill
                # marks *this is set*, and its absence marks *this is what it will be unless you touch
                # it*. The ink difference is small on purpose: the pill does the saying.
                def esc(t):
                    return html.escape(t)

                # **One margin, both sides.** The rail is the box inset by `chrome.field.margin`, so a
                # label's column starts 24 pt in and a value ends 24 pt out — the same number, and it
                # cannot drift apart the way two absolute edges can (founder, 8 Dec).
                lab_right = token(tokens, "chrome.field.labelRight", 160)
                lab_w = lab_right - rail_l
                pad_r = 0

                def row_div(y, inner, style=""):
                    # every row ends its label on 160 and its value on 310 — the two x positions the
                    # founder named, and the only two a section's contents may end on
                    return (f'<div class="prow" style="top:{y:g}px; left:{rail_l:g}px;'
                            f' width:{rail_r - rail_l:g}px; height:{sec:g}px;'
                            f' padding-right:{pad_r:g}px;{style}">{inner}</div>')

                def row_div_box(y, inner, style=""):
                    """A row that spans the **box**, not the rail. Anything centred goes through this, so
                    it centres on the box's axis (201) rather than on a rail that is asymmetric by the
                    wider right margin (197)."""
                    return (f'<div class="prow" style="top:{y:g}px; left:{px:g}px;'
                            f' width:{pw:g}px; height:{h_here:g}px; justify-content:center;{style}">'
                            f'{inner}</div>')

                def lab(text, muted=False):
                    return (f'<span class="lab{" muted" if muted else ""}" '
                            f'style="flex:0 0 {lab_w:g}px">{esc(text)}</span>')

                acc = top + head
                for i, (label, control) in enumerate(rows):
                    y = acc
                    h_here = heights[i]
                    acc += h_here
                    last_lifted = bool(lift_last) and i == len(rows) - 1
                    if last_lifted:
                        y -= lift_last                    # the line rises with the box's foot
                    # **a caption keeps its control in its own section** (founder, 15 Dec): no hairline
                    # between a caption row and the row it names — the divider falls only between
                    # sections, so the caption and its control read as one block
                    if i and not last_lifted and rows[i - 1][1] not in ("caption", "toggle_on_long"):
                        body.append(
                            f'<rect x="{px:g}" y="{y:g}" width="{pw:g}" height="{sep_w:g}" fill="{hair}"/>'
                        )
                    # **semantic action for this row** (D-423): derived from the panel and the control,
                    # never from a coordinate table
                    row_act = None
                    if control in ("segment_first", "segment_second"):
                        act(px, y, pw / 2, h_here, "time-mode:one-time")
                        act(px + pw / 2, y, pw / 2, h_here, "time-mode:repeat")
                    elif control.startswith("toggle"):
                        lbl_l = label.strip().lower()
                        if "due date" in lbl_l:
                            row_act = "toggle-due"
                        elif "streak" in lbl_l:
                            row_act = "toggle-streak"
                        elif which == "punishmentCustom":
                            row_act = "toggle-custom-day" if "day" in lbl_l else "toggle-custom-pct"
                    elif control == "empty_field":
                        row_act = "gate-select"
                    elif control == "chosen":
                        row_act = f"gate-remove:{label}"
                    elif control in ("option", "option_used", "option_c"):
                        if which.startswith("gateOptions"):
                            row_act = f"gate-pick:{label}"
                        elif which == "durationOptions":
                            row_act = f"duration:{label}"
                        elif which == "punishmentOptions":
                            row_act = f"penalty:{label}"
                        elif which == "unitsMenu":
                            row_act = f"unit:{label}"
                    elif control in ("duration_value",):
                        row_act = "open-duration"
                    elif control in ("punishment_menu",):
                        row_act = "open-penalty"
                    elif control in ("goal_open", "goal_locked"):
                        row_act = "open-goal"
                    elif control == "goal_row":
                        act(px + 140, y, pw - 140, h_here, "open-units")
                    if row_act:
                        act(px, y, pw, h_here, row_act)
                    if control == "caption":
                        # a word that heads the rows beneath it, hung on the left margin like the list
                        # items it introduces (the shape `Color:` already uses over the discs)
                        texts.append(row_div(y, f'<span class="caption">{esc(label)}</span>'))
                    elif control == "option_used":
                        # an option that cannot be chosen here, because it is already in force above.
                        # Lightened to the `.off` level — the same "not in force" the form already uses
                        # — so it reads as unavailable rather than as a default waiting to be taken.
                        texts.append(row_div(y, f'<span class="opt-line off">{esc(label)}</span>'))
                    elif control == "option_c":
                        # an option **centred** in its row (founder, 8 Dec) — the punishment menu and the
                        # unit menu read as centred lists, where the gate menu stays hung on the margin
                        texts.append(row_div(y, f'<span class="opt-centre">{esc(label)}</span>'))
                    elif control == "option":
                        # an option is a **list item**, not a label: it hangs on the left margin so a
                        # menu shares one left edge whatever each word's length
                        texts.append(row_div(y, f'<span class="opt-line">{esc(label)}</span>'))
                    elif control == "goal_row":
                        # **The goal as a value wheel, with its period button beside it** (founder, 8 Dec):
                        # the same three slots as the charge — the value in force centred, the value
                        # above it shaded, the slot below empty at the foot of the range — and to its
                        # right the menu that opens the unit list (S5m).
                        col_w = 50.0
                        cy = y + h_here / 2
                        cx = rail_l
                        dy_step = (sec - line_h) / 2
                        for v, dy, strong in (("2", -dy_step, False), ("1", 0, True)):
                            texts.append(
                                f'<div class="copy" style="top:{cy + dy - body_size * 0.7:g}px;'
                                f' left:{cx:g}px; width:{col_w:g}px; font-size:{body_size:g}px;'
                                f' line-height:{body_size * 1.41:g}px; font-weight:400; color:{ink};'
                                f' opacity:{1 if strong else 0.78}; text-align:center">{v}</div>'
                            )
                        # **"time per" beside the middle value** (founder, 8 Dec), so the line reads
                        # `1 time per day ▾` — the number, the phrase, then the period it is per
                        texts.append(
                            f'<div class="copy" style="top:{cy - body_size * 0.7:g}px;'
                            f' left:{cx + col_w + 10:g}px; width:120px; font-size:{body_size:g}px;'
                            f' line-height:{body_size * 1.41:g}px; color:{ink};'
                            f' text-align:left">{html.escape(W.get("C-098", "time per"))}</div>'
                        )
                        texts.append(row_div(y, (
                            f'<span class="pills"><span class="muted" data-role="goal-unit-btn">'
                            f'{esc(W.get("C-094", "day"))} ▾</span></span>')))
                    elif control == "timeframe":
                        # **the same shape as S5j's bottom row** (founder, 8 Dec): the label in the label
                        # column, and a menu value with its down arrow on the value edge
                        texts.append(row_div(y, lab(label) + (
                            f'<span class="pills"><span class="muted">'
                            f'{esc(W.get("C-082", "days"))} ▾</span></span>')))
                    elif control in ("numbers", "units", "tens1", "tens2"):
                        # **A selector laid out flat**, so the possibilities are visible rather than
                        # implied. The strip takes **whatever the label leaves** — and when there is no
                        # label it takes the whole rail, which is what the units and the charge steps
                        # need: four words and ten numerals do not fit in a column beside a word.
                        if control == "numbers":
                            opts = [str(n) for n in range(1, 8)]
                        elif control == "units":
                            opts = [W.get("C-082", "days"), W.get("C-083", "weeks"),
                                    W.get("C-084", "month"), W.get("C-085", "year")]
                        elif control == "tens1":
                            opts = [str(n) for n in range(1, 6)]
                        else:
                            opts = [str(n) for n in range(6, 11)]
                        cells = "".join(f'<span class="opt">{esc(o)}</span>' for o in opts)
                        texts.append(row_div(y, (lab(label) if label else "")
                                                + f'<span class="opts">{cells}</span>'))
                    elif control == "chosen":
                        # a value that *is* set: the whole row is the pill — and it carries a **✕**, not
                        # a tick, because a set gate needs a way out and this is it (Q-45, founder, 8 Dec)
                        texts.append(row_div(y, (
                            f'<span class="pill fill"><span>{esc(label)}</span>'
                            f'<svg class="tick" width="20" height="20" viewBox="0 0 20 20" '
                            f'aria-hidden="true">'
                            f'<path d="M5 5 L15 15" fill="none" stroke="{ink}" '
                            f'stroke-width="{sep_w * 3:g}" stroke-linecap="round"/>'
                            f'<path d="M15 5 L5 15" fill="none" stroke="{ink}" '
                            f'stroke-width="{sep_w * 3:g}" stroke-linecap="round"/>'
                            f'</svg></span>')))
                    elif control.startswith("toggle_"):
                        on = control.startswith("toggle_on")
                        # a long label left-justified rather than in the label column, with the switch
                        # on the right edge (founder, 14 Dec, `6S`)
                        lbl = (f'<span class="lab-left">{esc(label)}</span>'
                               if control.endswith("_long") else lab(label))
                        texts.append(row_div(y, (
                            lbl +
                            f'<span class="pills"><span class="sw{" on" if on else ""}"></span></span>')))
                    elif control in ("segment_first", "segment_second"):
                        # one pill holding both words, a half-width pill inside it on the chosen side,
                        # and the pair centred in the row (founder, 8 Dec)
                        other = W.get("C-075", "repeat")
                        texts.append(row_div_box(y, (
                            f'<span class="seg"><span class="segsel'
                            f'{" right" if control == "segment_second" else ""}"></span>'
                            f'<span class="seghalf">{esc(label)}</span>'
                            f'<span class="seghalf">{esc(other)}</span></span>')))
                    elif control == "goal_locked":
                        # locked by the streak, so these are set values and they wear their pills. The
                        # label sits on the row's left edge and the value is **`7x / week`** — the count
                        # carries its `x`, and the slash is a cell of its own between the two pills, so
                        # the gap either side of it is the same (founder, 8 Dec)
                        texts.append(row_div(y, (
                            f'<span class="lab-left">{esc(label)}</span>'
                            f'<span class="pills"><span class="pill">7x</span>'
                            f'<span class="slash">/</span>'
                            f'<span class="pill">{esc(W.get("C-095", "week"))}</span></span>')))
                    elif control == "locked_all_lost":
                        texts.append(row_div(y, (
                            lab(label) +
                            f'<span class="pills"><span class="pill">'
                            f'{esc(W.get("C-079", "all lost"))}</span></span>')))
                    elif control == "goal_open":
                        # Streak off, so nothing is set yet: the defaults in the lighter ink, no box —
                        # `1x / week`, in the same three cells as the locked row
                        texts.append(row_div(y, (
                            f'<span class="lab-left">{esc(label)}</span>'
                            f'<span class="pills"><span class="muted">1x</span>'
                            f'<span class="slash">/</span>'
                            f'<span class="muted" data-role="goal-unit">{esc(W.get("C-095", "week"))}</span></span>')))
                    elif control == "duration_value":
                        texts.append(row_div(y, (
                            lab(label) +
                            f'<span class="pills"><span class="pill" data-role="duration">30 min</span></span>')))
                    elif control == "punishment_menu":
                        texts.append(row_div(y, (
                            lab(label) +
                            f'<span class="pills"><span class="muted">'
                            f'{esc(W.get("C-079", "all lost"))} ▾</span></span>')))
                    elif control in ("example_when", "example_when_off"):
                        # the due line: today, and 11:59 pm. **With the toggle on they are the values in
                        # force, so they are black; with it off the line is still there, greyed** — the
                        # box keeps its three rows and its place on the grid either way (founder, 8 Dec)
                        # **the sheet must not depend on the machine's clock.** This was
                        # `date.today()` and `strftime('%b')`, so the page changed daily and its month
                        # name changed with the locale, while three other places hard-coded `Dec` and
                        # `8`. One constant now feeds every demonstrated date (D-271).
                        when = f"{DEMO_DATE['month']} {DEMO_DATE['day']}"
                        # **in force, the line is the brightest thing in its row; out of force, it is the
                        # dimmest** (founder, 10 Dec). It used to be `#000000` — black on a dark panel,
                        # i.e. invisible — so the only state that mattered read as an empty row.
                        if control == "example_when_off":
                            inner = (f'<span style="color:{th["ink_muted"]}">{esc(when)}</span>'
                                     f'<span style="color:{th["ink_muted"]}">11:59 pm</span>')
                        else:
                            inner = (f'<span style="color:{th["ink"]}; font-weight:500">'
                                     f'{esc(when)}</span>'
                                     f'<span style="color:{th["ink"]}; font-weight:500">11:59 pm</span>')
                        texts.append(row_div(y, f'<span class="pills">{inner}</span>'))
                    elif control == "empty_field":
                        # the field that appears when one gate is set (B1 §3). It is never blank: it
                        # carries `select` in the muted face, and the word starts where the chosen
                        # gate's pill starts, so the panel reads as one list
                        texts.append(row_div(y, (
                            f'<span class="pill fill muted"><span>'
                            f'{esc(W.get("C-091", "select"))}</span></span>')))
                    elif control == "vertical":
                        # **A vertical number slider** (founder, 8 Dec), in place of the horizontal
                        # track and the separate range: ten steps down the row, 10 at the top, the
                        # numerals beside their ticks on the row's own margins, and a knob on the value.
                        steps = 10
                        track_x = rail_l + 14
                        num_x = rail_l + 44
                        step_h = h_here / steps
                        for i in range(steps):
                            value = steps - i
                            ty = y + step_h * (i + 0.5)
                            body.append(
                                f'<rect x="{rail_l:g}" y="{ty - sep_w / 2:g}" width="26" '
                                f'height="{sep_w:g}" fill="{ink}" opacity="0.55"/>'
                            )
                            texts.append(
                                f'<div class="copy" style="top:{ty - body_size * 0.7:g}px;'
                                f' left:{num_x:g}px; width:60px; font-size:{body_size:g}px;'
                                f' line-height:{body_size * 1.41:g}px; color:{ink};'
                                f' text-align:left">{value}</div>'
                            )
                        # the track and the knob: the default is 1, so the knob starts at the foot
                        body.append(
                            f'<rect x="{track_x:g}" y="{y + step_h * 0.5:g}" width="{sep_w:g}" '
                            f'height="{h_here - step_h:g}" fill="{ink}" opacity="0.55"/>'
                            f'<circle cx="{track_x + sep_w / 2:g}" cy="{y + step_h * 9.5:g}" r="9" '
                            f'fill="{knob}"/>'
                        )
                    elif control == "slider":
                        # the track is a shape, so it stays in the SVG; the value is text
                        label_at(cy := y + sec / 2, label, x=rail_l)
                        value_left = rail_r - 46
                        track_r = value_left - pill_gap
                        track_l = track_r - 150
                        body.append(
                            f'<rect x="{track_l:g}" y="{cy - sep_w / 2:g}" '
                            f'width="{track_r - track_l:g}" height="{sep_w:g}" fill="{ink}" '
                            f'opacity="0.55"/>'
                            f'<circle cx="{(track_l + track_r) / 2:g}" cy="{cy:g}" r="9" fill="{knob}"/>'
                        )
                        texts.append(row_div(y, '<span class="pills"><span class="muted">1</span></span>'))
                    elif control == "percent_slider":
                        # **the percentage penalty** (founder, 15 Dec): the value sits **above the knob**
                        # with no `%`, the track across the rail with its knob at the mid-point, lifted
                        # so its margin to the section's bottom hairline matches the row's sides
                        track_l, track_r = rail_l, rail_r
                        knob_x = (track_l + track_r) / 2
                        # **the track sits on the y = 11.5 grid line** (founder, 15 Dec): 460 pt up
                        # from the page's foot
                        track_y = down(11.5 * 40)
                        texts.append(
                            f'<div class="copy" style="top:{track_y + 16:g}px; left:{knob_x - 40:g}px;'
                            f' width:80px; font-size:{body_size:g}px;'
                            f' line-height:{body_size * 1.41:g}px; font-weight:400; '
                            f'color:{ink}; text-align:center">50</div>')
                        body.append(
                            f'<rect x="{track_l:g}" y="{track_y - sep_w / 2:g}" '
                            f'width="{track_r - track_l:g}" height="{sep_w:g}" fill="{ink}" '
                            f'opacity="0.55"/>'
                            f'<circle cx="{knob_x:g}" cy="{track_y:g}" r="9" fill="{knob}"/>'
                        )
                    elif control == "monthnav":
                        # **Switching months** (founder, 8 Dec): a chevron on each content edge and the
                        # month centred on the box's axis. The chevrons are the same two-stroke mark
                        # used elsewhere — no fill, round caps, the separator's stroke — and both sit
                        # on the rail, so the row obeys the same 81…313 as every other.
                        # **Chevrons either side of the month**, the three reading as one control
                        # (founder, 8 Dec), and the cluster centred on the box's axis. The gaps are
                        # the row's own gap on both sides, so the word sits dead centre between them.
                        cy = y + h_here / 2
                        gw, gh = 12.0, 14.0
                        month = "Dec"
                        # **The chevrons never move** (founder, 8 Dec): their positions are fixed at the
                        # box's axis ± 88, not derived from the month's length, so the row is identical
                        # in May and September. The month is centred in a fixed 120 pt box between
                        # them, wide enough for the longest name and set `nowrap` so a short one cannot
                        # break across two lines — which `Dec` was doing at 36 pt wide.
                        axis = canvas["width"] / 2
                        left_x = axis - 88
                        right_x = axis + 88
                        month_w = 120.0
                        body.append(
                            f'<path d="M {left_x + gw:g} {cy - gh / 2:g} L {left_x:g} {cy:g} '
                            f'L {left_x + gw:g} {cy + gh / 2:g}" fill="none" stroke="{ink}" '
                            f'stroke-width="{sep_w * 2:g}" stroke-linecap="round" '
                            f'stroke-linejoin="round"/>'
                            f'<path d="M {right_x - gw:g} {cy - gh / 2:g} L {right_x:g} {cy:g} '
                            f'L {right_x - gw:g} {cy + gh / 2:g}" fill="none" stroke="{ink}" '
                            f'stroke-width="{sep_w * 2:g}" stroke-linecap="round" '
                            f'stroke-linejoin="round"/>'
                        )
                        texts.append(
                            f'<div class="copy" style="top:{cy - body_size * 0.7:g}px;'
                            f' left:{axis - month_w / 2:g}px; width:{month_w:g}px;'
                            f' font-size:{body_size:g}px; line-height:{body_size * 1.41:g}px;'
                            f' color:{ink}; white-space:nowrap; text-align:center">'
                            f'{html.escape(month)}</div>'
                        )
                    elif control == "weekdays":
                        # the seven initials, on the grid's own columns so a letter sits over its
                        # column of days
                        cy = y + h_here / 2
                        gwid = (rail_r - rail_l) / 7
                        initials = W.get("C-104", "S M T W T F S").split()
                        for i, letter in enumerate(initials):
                            cxx = rail_l + gwid * (i + 0.5)
                            texts.append(
                                f'<div class="copy" style="top:{cy - body_size * 0.7:g}px;'
                                f' left:{cxx - gwid / 2:g}px; width:{gwid:g}px;'
                                f' font-size:{body_size:g}px; line-height:{body_size * 1.41:g}px;'
                                f' color:{ink}; opacity:.78; text-align:center">'
                                f'{html.escape(letter)}</div>'
                            )
                    elif control == "monthgrid":
                        # Seven columns and six rows, each divided out of the block's whole content area
                        # so the days are evenly spaced in both directions. Six rows is the capacity a
                        # month can need; the example month uses five, and those five are **centred in
                        # the block**, so the space above and below them is the same rather than all of
                        # it falling at the foot (founder, 8 Dec).
                        cols, rows_n = 7, 6
                        days = 31
                        used = -(-days // cols)
                        gw = (rail_r - rail_l) / cols
                        gh = h_here / rows_n
                        cell = min(gw, gh)
                        drop = (rows_n - used) * gh / 2
                        for r_i in range(used):
                            for c_i in range(cols):
                                n = r_i * cols + c_i + 1
                                if n > days:
                                    continue
                                pxd = rail_l + gw * (c_i + 0.5)
                                pyd = y + drop + gh * (r_i + 0.5)
                                if n == token(tokens, "chrome.calendar.today", 9):
                                    body.append(
                                        f'<circle cx="{pxd:g}" cy="{pyd:g}" r="{cell * 0.40:g}" '
                                        f'fill="none" stroke="{ink}" stroke-width="{sep_w:g}"/>'
                                    )
                                texts.append(
                                    f'<div class="copy" style="top:{pyd - body_size * 0.7:g}px;'
                                    f' left:{pxd - gw / 2:g}px; width:{gw:g}px; font-size:{body_size:g}px;'
                                    f' line-height:{body_size * 1.41:g}px; font-weight:400; color:{ink};'
                                    f' text-align:center">{n}</div>'
                                )
                    elif control == "wheel":
                        # Three values down each column — the selected in full ink, its neighbours at
                        # 0.78 — laid out from the right, with the **colon in a column of its own**
                        # between the hour and the minute. It used to sit over the hour's right edge.
                        col_w = 50.0
                        colon_w = 12.0
                        gap = 6.0        # minute to meridiem: tighter, so `59 pm` reads as one value
                        cy = y + h_here / 2
                        # laid out from the right: **the colon sits between the hour and the minute**
                        # (founder, 8 Dec), and the minute is drawn **closer to the meridiem** — the same
                        # amount further from the hour, since the hour and the meridiem do not move
                        pm_x = rail_r - col_w
                        min_x = pm_x - gap - col_w
                        colon_x = min_x - colon_w
                        hour_x = colon_x - col_w

                        def column(x, vals, align="right", width=None):
                            w = width if width is not None else col_w
                            for k, v in enumerate(vals):
                                strong = k == 0
                                dy = 0 if strong else (-line_h if k == 1 else line_h)
                                texts.append(
                                    f'<div class="copy" style="top:{cy + dy - body_size * 0.7:g}px;'
                                    f' left:{x:g}px; width:{w - 6:g}px; font-size:{body_size:g}px;'
                                    f' line-height:{body_size * 1.41:g}px; font-weight:400; color:{ink};'
                                    f' opacity:{1 if strong else 0.78}; text-align:{align}">{v}</div>'
                                )

                        # the hour column reversed (founder, 8 Dec): 10 above the selected 11, 12 below
                        # the hour column sits **two spaces further left** (founder, 8 Dec), so it has
                        # room to breathe from the colon; the minute shows **58 above and 1 below** so
                        # it reads as a wheel like the others rather than a lone number; and the
                        # meridiem carries **`am` above its `pm`** in the same faded ink as every other
                        # neighbour on the row
                        column(hour_x - 2 * body_size * 0.28, ("11", "10", "12"))
                        column(min_x, ("59", "58", "1"))
                        column(pm_x, ("pm", "am"))
                        texts.append(
                            f'<div class="copy" style="top:{cy - body_size * 0.7:g}px;'
                            f' left:{colon_x:g}px; width:{colon_w:g}px; font-size:{body_size:g}px;'
                            f' line-height:{body_size * 1.41:g}px; color:{ink};'
                            f' text-align:center">:</div>'
                        )
                    elif control == "charge_wheel":
                        # **The charge in the time wheel's style** (founder, 8 Dec): the value in force
                        # is centred in the row, the value above it shaded, and — because 1 is the foot
                        # of the range — the slot below is **empty**, which is what a real wheel does at
                        # its end. The column sits **slightly left of the box's axis** so the `points`
                        # label can be right-aligned on 160 like every other section's.
                        texts.append(row_div(y, lab(label)))     # `points`, right-aligned on 160
                        # the column sits a little further left than the box's axis, and its numerals are
                        # right-aligned so they share the value column's edge like every other value
                        col_w = 50.0
                        cy = y + h_here / 2
                        cx = 160 - col_w / 2 + 20               # right edge on 200, clear of the label
                        # the slots are a quarter of a section apart, so three of them fit inside a
                        # standard 80 pt row — the charge is no taller than any other section
                        dy_step = (sec - line_h) / 2
                        for v, dy, strong in (("2", -dy_step, False), ("1", 0, True)):
                            texts.append(
                                f'<div class="copy" style="top:{cy + dy - body_size * 0.7:g}px;'
                                f' left:{cx:g}px; width:{col_w:g}px; font-size:{body_size:g}px;'
                                f' line-height:{body_size * 1.41:g}px; font-weight:400; color:{ink};'
                                f' opacity:{1 if strong else 0.78}; text-align:right">{v}</div>'
                            )
                notes.append(f"{which} — a panel the form opens: title section, both colour steps, centred")

            elif kind == "blob":
                # **A circle of blended colour, and a line beneath it** (founder, 8 Dec): chartreuse
                # and the app's blue, blended chaotically rather than in a tidy gradient — several
                # blurred radials inside a circular clip, displaced by turbulence so no two points of
                # the circle are the same colour. The line under it is the onboarding's own face.
                size = token(tokens, "type.size.statement.size", 22)
                ink = token(tokens, "color.sheetInk", "#5E6B77")
                # **a light saturated purple over a dark blue** (founder, 8 Dec): the disc reads dark
                # and the purple passes over it, rather than two bright colours fighting
                a = token(tokens, "color.blob.purple", "#A96BFF")
                b = token(tokens, "color.blob.deep", "#1B3A8F")
                uid = f"{beat_id}-blob"              # the id is the screen plus the branch (D-271)
                # **80 pt across, its left edge on the x = 1 line** (founder, 8 Dec), and the line
                # beneath it left-justified to the same edge — the two elements share one left column
                r = token(tokens, "chrome.mark.diameter", 80) / 2
                # **the mark moves 40 pt right, to the x = 2 line** (founder, 10 Dec), which puts its
                # right edge on x = 4 — where her name begins, one line up (D-293). **Only the mark
                # moved**: the two sentences below stayed on the x = 1 line, so the words hang 40 pt
                # left of the circle rather than following it (founder, 10 Dec, D-294).
                left_edge = 80.0                              # the mark: x = 2, the gridline
                text_left = 40.0                              # the words: x = 1, where they always were
                cx, cy = left_edge + r, 250.0
                word = words.get("C-103", "I make plans. You take Ws")
                body.append(
                    f'<defs>'
                    f'<clipPath id="blobclip-{uid}"><circle cx="{cx:g}" cy="{cy:g}" r="{r:g}"/></clipPath>'
                    f'<radialGradient id="blobA-{uid}"><stop offset="0" stop-color="{a}"/>'
                    f'<stop offset="1" stop-color="{a}" stop-opacity="0"/></radialGradient>'
                    f'<radialGradient id="blobB-{uid}"><stop offset="0" stop-color="{b}"/>'
                    f'<stop offset="1" stop-color="{b}" stop-opacity="0"/></radialGradient>'
                    # blur first, then displace with fractal noise — the blend is chaotic rather
                    # than tidy, which is the whole point of this mark
                    f'<filter id="blobSoft-{uid}" x="-30%" y="-30%" width="160%" height="160%">'
                    f'<feGaussianBlur stdDeviation="8"/>'
                    f'<feTurbulence type="fractalNoise" baseFrequency="0.014" numOctaves="3" '
                    f'seed="9" result="n"/>'
                    f'<feDisplacementMap in="SourceGraphic" in2="n" scale="34" '
                    f'xChannelSelector="R" yChannelSelector="G"/></filter>'
                    f'</defs>'
                    f'<g clip-path="url(#blobclip-{uid})">'
                    f'<rect x="{cx - r:g}" y="{cy - r:g}" width="{r * 2:g}" height="{r * 2:g}" '
                    f'fill="{b}" opacity="0.55"/>'
                    f'<g filter="url(#blobSoft-{uid})">'
                    f'<circle cx="{cx - r * 0.35:g}" cy="{cy - r * 0.3:g}" r="{r * 0.95:g}" fill="url(#blobA-{uid})"/>'
                    f'<circle cx="{cx + r * 0.45:g}" cy="{cy + r * 0.2:g}" r="{r * 0.9:g}" fill="url(#blobB-{uid})"/>'
                    f'<circle cx="{cx + r * 0.1:g}" cy="{cy + r * 0.55:g}" r="{r * 0.8:g}" fill="url(#blobA-{uid})"/>'
                    f'<circle cx="{cx - r * 0.5:g}" cy="{cy + r * 0.45:g}" r="{r * 0.7:g}" fill="url(#blobB-{uid})"/>'
                    f'</g>'
                    # a turbulence pass over the whole disc, so the blend is chaotic rather than tidy
                    f'</g>'
                )
                # **the intro's own type** (founder, 8 Dec): the statement size, the intro's leading
                # (1.27, not 1.41), its tracking, its muted ink, and its gutter — so the line reads as
                # the same voice as S1 and S2 rather than as a caption in the form's face
                text_size = token(tokens, "type.size.statement.size", 22)
                track = token(tokens, "type.size.statement.tracking", 0)
                lead = text_size * 1.27
                # **both sentences start on baselines, with one empty line between them** (founder,
                # 10 Dec). A baseline is legal only on the 4 pt rhythm (D-118), which on an 874 pt
                # screen with a 34 pt foot band means a baseline is a multiple of 4 — so the pair is
                # snapped rather than nudged: 392, then one *double* lead below it at 448, the empty
                # line sitting between them. `0.945` is the offset the placed copy uses everywhere.
                def on_rhythm(y):
                    return round(y / 4.0) * 4.0

                text_baseline = on_rhythm(cy + r + 80 + text_size * 0.945)   # 80 pt below the circle
                text_top = text_baseline - text_size * 0.945
                muted_ink = token(tokens, "color.text.muted", "#9C9CA8")
                texts.append(
                    f'<div class="copy" style="top:{text_top:g}px; left:{text_left:g}px;'
                    f' width:{canvas["width"] - 2 * text_left:g}px; font-size:{text_size:g}px;'
                    f' line-height:{lead:g}px; font-weight:400; letter-spacing:{track:g}px;'
                    f' color:{muted_ink};'
                    f' text-align:left">{html.escape(word)}</div>'
                )
                # **a second line, in the same voice and the same type** (founder, 8 Dec), directly
                # under the first — the concept's one sentence of instruction, spoken in the first
                # person, which is exactly the thing this screen exists to test
                second_top = on_rhythm(text_baseline + 2 * lead) - text_size * 0.945
                texts.append(
                    f'<div class="copy" style="top:{second_top:g}px; left:{text_left:g}px;'
                    f' width:{canvas["width"] - 2 * text_left:g}px; font-size:{text_size:g}px;'
                    f' line-height:{lead:g}px; font-weight:400; letter-spacing:{track:g}px;'
                    f' color:{muted_ink};'
                    f' text-align:left">{html.escape(words.get("C-105", ""))}</div>'
                )
                # **`I'm Gen.` — her name, at x = 4 and on line 18** (founder, 10 Dec): 160 pt from the
                # left, its baseline 720 pt up from the page's bottom edge (screen y 154), in her own
                # face and ink. It is the one place she says who she is.
                texts.append(
                    f'<div class="copy" style="top:{154 - text_size * 0.945:g}px; left:160px;'
                    f' width:{canvas["width"] - 160 - 24:g}px; font-size:{text_size:g}px;'
                    f' line-height:{lead:g}px; font-weight:400; letter-spacing:{track:g}px;'
                    f' color:{muted_ink};'
                    f' text-align:left">{html.escape(words.get("C-106", "I\'m Gen."))}</div>'
                )
                notes.append("the mark: purple over deep blue, blended and displaced — Gen's face; the line is C-103 in the onboarding's face")

            elif kind == "glow":
                # **A wide purple light lying across the top edge of `4A`** (founder, 10 Dec). It is an
                # **ellipse, not a circle**, and its centre sits above the screen: the light therefore
                # reaches 80 pt down in the middle and only 34 pt at the two edges, which is the curve it
                # is for — a sky with a horizon, rather than a band ruled across the screen. One radial
                # gradient in the mark's own light purple, stopped at **0.40 · 0.165 · 0.04 · 0** (founder,
                # 10 Dec: more noticeable, still subtle — the same shape and fall-off, a third more light
                # at every point) so the fade is smooth by construction and nothing has to be blurred to
                # hide an edge.
                side = item[1] if len(item) > 1 and item[1] else "top"
                cx = canvas["width"] / 2
                # **shorter than D-300, and still across the whole top** (founder, 10 Dec): the ellipse
                # reaches **150 pt** down the axis and **101 pt** at each side — 49 pt of curve between
                # them, where a band would be none — and it still spans **−119 … 521** horizontally, well
                # past both edges. Covering the width is the point; covering the screen was too much.
                rx, ry, rise = 320.0, 220.0, 70.0
                # **`bottom` is the same light turned over** (founder, 10 Dec): the ellipse's centre goes
                # below the screen's foot instead of above its top, so the light rises from the bottom
                # edge and curves the same way — one shape, one set of stops, mirrored by arithmetic.
                cy = canvas["height"] + rise if side == "bottom" else -rise
                deep = glow_purple
                uid = f"topglow-{beat_id}"
                # the gradient is circular and the light is not, so **the scale goes on the gradient**:
                # one ellipse of radius `ry` in both axes, stretched `rx / ry` along x. The shape and the
                # fall-off are then the same object, and the ellipse's own edge is where opacity is zero.
                body.append(
                    f'<defs><radialGradient id="{uid}" gradientUnits="userSpaceOnUse" '
                    f'cx="{cx:g}" cy="{cy:g}" r="{ry:g}" '
                    f'gradientTransform="translate({cx:g} {cy:g}) scale({rx / ry:g} 1) '
                    f'translate({-cx:g} {-cy:g})">'
                    f'<stop offset="0" stop-color="{deep}" stop-opacity="0.40"/>'
                    f'<stop offset="0.5" stop-color="{deep}" stop-opacity="0.165"/>'
                    f'<stop offset="0.8" stop-color="{deep}" stop-opacity="0.04"/>'
                    f'<stop offset="1" stop-color="{deep}" stop-opacity="0"/>'
                    f'</radialGradient></defs>'
                    # **the paint surface is the screen, not an ellipse.** The gradient is already
                    # elliptical; giving it a circular element to fill clipped the light to a 220 pt
                    # disc, so it never reached the shape the numbers promised — the same ellipse on a
                    # 402 × 874 rect lets the fall-off be the only edge (founder, 10 Dec).
                    f'<rect x="0" y="0" width="{canvas["width"]:g}" height="{canvas["height"]:g}" '
                    f'fill="url(#{uid})"/>'
                )
                notes.append(f"the light across the top · color.blob.purple at 0.30, an ellipse rx {rx:g} ry {ry:g}")

            elif kind == "ledge":
                # **the sheet's edge, in the sheet's own style** (founder, 10 Dec): what crosses the top of
                # Gen's screen is not a drawn line but the *bottom of the plan sheet* — the same filled
                # surface as 6A, the same dark gradient with preset B's hold, the same 0.30 glow behind it,
                # and the same curve, `width × 0.09` of rise. It is cut short: its foot sits on the
                # **y = 20.5 line** (820 pt up from the page's foot, 54 from the top), so Gen's screen wears
                # the top of a sheet whose bottom you have already seen.
                th_sheet = _theme(token(tokens, "color.sheet", "#B6C8D8"), base, "B")
                depth = canvas["height"] - (20.5 * 40.0)
                rise = canvas["width"] * 0.09
                uid = f"ledge-{beat_id}"
                path = (
                    f'M 0 0 L {canvas["width"]:g} 0 L {canvas["width"]:g} {depth - rise:g} '
                    f'Q {canvas["width"] / 2:g} {depth + rise * 0.15:g} 0 {depth:g} Z'
                )
                body.append(
                    f'<defs><filter id="{uid}-glow" x="-10%" y="-10%" width="120%" height="120%">'
                    f'<feGaussianBlur stdDeviation="{glow / 3:g}"/></filter>'
                    f'<linearGradient id="{uid}-fill" x1="0" y1="0" x2="0" y2="1">'
                    f'<stop offset="0" stop-color="{th_sheet["surface_far"]}"/>'
                    f'<stop offset="{th_sheet["hold"]:g}" stop-color="{th_sheet["surface_far"]}"/>'
                    f'<stop offset="1" stop-color="{th_sheet["surface_near"]}"/>'
                    f'</linearGradient></defs>'
                    f'<path d="{path}" fill="{th_sheet["glow"]}" '
                    f'opacity="{th_sheet["glow_opacity"]:g}" filter="url(#{uid}-glow)"/>'
                    f'<path d="{path}" fill="url(#{uid}-fill)"/>'
                    f'<path d="M 0 {depth:g} Q {canvas["width"] / 2:g} {depth + rise * 0.15:g} '
                    f'{canvas["width"]:g} {depth - rise:g}" fill="none" '
                    f'stroke="{token(tokens, "color.sheet", "#B6C8D8")}" '
                    f'stroke-width="{token(tokens, "chrome.separator.width", 0.5):g}"/>'
                )
                notes.append("the sheet's own bottom edge, filled and lit as 6A's is, its foot on y = 20.5")

            elif kind == "ground":
                # **Gen's screen stands on a purple of its own** (founder, 10 Dec): the colour 4A's light
                # fades into, taken a little nearer the black, so the two screens read as one room lit
                # from the same lamp — and her screen is the darker half.
                body.append(f'<rect x="0" y="0" width="{canvas["width"]:g}" '
                            f'height="{canvas["height"]:g}" fill="{gen_ground}"/>')
                notes.append(f"the ground · {gen_ground}")

            elif kind == "prompt":
                # **`type something...`, and a blue-to-purple rule beneath it** (founder, 10 Dec): the
                # invitation to answer Gen, in the body size because a placeholder is not narration
                # (D-117), centred on the screen's axis with its baseline on the y = 6.5 line, and the
                # rule 10 pt below the words — the one element on this screen that answers rather than
                # speaks. The colours are the mark's own two, so the field belongs to her.
                # **The placement is inline, not a `layout.json` element, on purpose**: the register
                # admits an element only once a Swift view places it, and `5A` has never been built in
                # Swift (the sheet and the System have). The numbers are still named rather than buried:
                # centre **201**, the screen's axis; baseline **260** — the y = 6.5 line, 260 pt up from
                # the page's foot. When Gen's screen reaches the render, this moves into the register
                # unchanged and the inline pair goes.
                cx = 201.0
                baseline = down(260)
                body_size = token(tokens, "type.size.body.size", 17)
                muted_ink = token(tokens, "color.text.muted", "#9C9CA8")
                word = words.get("C-107", "type something...")
                texts.append(
                    f'<div class="copy" style="top:{baseline - body_size * 0.945:g}px; left:0;'
                    f' width:{canvas["width"]:g}px; font-size:{body_size:g}px;'
                    f' line-height:{body_size * 1.41:g}px; font-weight:400; letter-spacing:0;'
                    f' color:{muted_ink}; text-align:center">{html.escape(word)}</div>'
                )
                # **the rule: centred, the mark's own two colours, and lighter than it was** (founder,
                # 10 Dec). D-295's muted, hard-edged line is reverted: this is the earlier shape — a
                # 240 pt rule centred on the axis, blue `#5B8DEF` into purple `#A96BFF`, fading out at
                # both ends — drawn at **0.5 where it had been 0.85**, so it reads as a hint of an edge
                # rather than an underline.
                half = 120.0
                rule_y = baseline + 10
                blue = token(tokens, "color.planet.1", "#5B8DEF")
                purple = token(tokens, "color.blob.purple", "#A96BFF")
                grad = f"promptrule-{beat_id}"
                body.append(
                    f'<defs><linearGradient id="{grad}" x1="0" y1="0" x2="1" y2="0">'
                    f'<stop offset="0" stop-color="{blue}" stop-opacity="0"/>'
                    f'<stop offset="0.3" stop-color="{blue}" stop-opacity="0.5"/>'
                    f'<stop offset="0.7" stop-color="{purple}" stop-opacity="0.5"/>'
                    f'<stop offset="1" stop-color="{purple}" stop-opacity="0"/>'
                    f'</linearGradient></defs>'
                    f'<rect x="{cx - half:g}" y="{rule_y:g}" width="{half * 2:g}" height="1.5" rx="0.75" '
                    f'fill="url(#{grad})"/>'
                )
                notes.append("C-107 · the prompt")

            elif kind == "genmark":
                # **The upward chevron and `gen`**, centred on the screen's axis with their feet on the
                # y = 20.5 line (founder, 8 Dec). The chevron has **no base** — two strokes meeting at
                # the apex — and the word follows it at the same baseline, so the pair reads as one mark.
                size = token(tokens, "type.size.statement.size", 22)
                ink = token(tokens, "color.sheetInk", "#5E6B77")
                sep_w = token(tokens, "chrome.separator.width", 0.5)
                word = W.get("C-102", "gen")
                baseline = canvas["height"] - 20.5 * 40          # the y = 20.5 line
                cw, gap = 18.0, 8.0                              # chevron width, and its gap to the word
                tw = size * 0.55 * len(word)                     # near enough for a centred pair
                left = canvas["width"] / 2 - (cw + gap + tw) / 2
                apex = baseline - 14
                body.append(
                    f'<path d="M {left:g} {baseline:g} L {left + cw / 2:g} {apex:g} '
                    f'L {left + cw:g} {baseline:g}" fill="none" stroke="{ink}" '
                    f'stroke-width="{sep_w * 2:g}" stroke-linecap="round" stroke-linejoin="round"/>'
                )
                # the word sits **one space further right** than the gap alone would put it (founder,
                # 8 Dec), and the chevron does not move — the space is measured off the type, so it is
                # the same space the rest of the app uses at this size
                space_w = size * 0.28
                texts.append(
                    f'<div class="copy" style="top:{baseline - size * 1.41 * 0.78:g}px;'
                    f' left:{left + cw + gap + space_w:g}px; width:{tw + 20:g}px; font-size:{size:g}px;'
                    f' line-height:{size * 1.41:g}px; color:{ink}; text-align:left">{html.escape(word)}</div>'
                )
                act(150, 14, 112, 52, "goto:5A")
                notes.append("the upward mark and `gen` — centred on 201, feet on the 20.5 line")

            elif kind == "tabbar":
                # **The five tabs of D-24**, drawn to the app's own language: a hairline the width of the
                # screen, no material, no blur, no glass — the bar is a rule and five marks, and the
                # marks are the founder's to design (S14). Everything is on the grid: the bar's height
                # is a token, its five columns divide the screen exactly, and each glyph sits on its
                # column's centre.
                bar_h = token(tokens, "chrome.tabBar.height", 84)
                glyph = token(tokens, "chrome.tabGlyph", 22)
                sep_w = token(tokens, "chrome.separator.width", 0.5)
                ink = token(tokens, "color.sheetInk", "#5E6B77")
                # the bar sits on the foot band, so its bottom edge is the top of that band
                foot = canvas["foot"]
                bar_top = canvas["height"] - foot - bar_h
                cols = 5
                col_w = canvas["width"] / cols
                cy = bar_top + bar_h / 2

                body.append(
                    f'<rect x="0" y="{bar_top:g}" width="{canvas["width"]}" height="{sep_w:g}" '
                    f'fill="{ink}" opacity="0.55"/>'
                )

                def glyph_at(cx, kind, active):
                    g = glyph
                    op = 1 if active else 0.45
                    stroke = f'stroke="{ink}" stroke-width="{sep_w * 2:g}" fill="none" opacity="{op}"'
                    if kind == "calendar":
                        body.append(f'<rect x="{cx - g / 2:g}" y="{cy - g / 2:g}" width="{g:g}" '
                                    f'height="{g * 0.86:g}" rx="2" {stroke}/>'
                                    f'<line x1="{cx - g / 2:g}" y1="{cy - g / 2 + 5:g}" '
                                    f'x2="{cx + g / 2:g}" y2="{cy - g / 2 + 5:g}" '
                                    f'stroke="{ink}" stroke-width="{sep_w * 2:g}" opacity="{op}"/>')
                    elif kind == "plans":
                        body.append(f'<rect x="{cx - g / 2:g}" y="{cy - g / 2 + 3:g}" width="{g:g}" '
                                    f'height="{g * 0.7:g}" rx="3" {stroke}/>'
                                    f'<rect x="{cx - g / 2 + 3:g}" y="{cy - g / 2:g}" '
                                    f'width="{g:g}" height="{g * 0.7:g}" rx="3" {stroke}/>')
                    elif kind == "system":
                        body.append(f'<circle cx="{cx:g}" cy="{cy:g}" r="{g / 2:g}" {stroke}/>'
                                    f'<circle cx="{cx:g}" cy="{cy:g}" r="{g / 6:g}" fill="{ink}" '
                                    f'opacity="{op}"/>')
                    elif kind == "shop":
                        body.append(f'<rect x="{cx - g / 2 + 1:g}" y="{cy - g / 2 + 5:g}" '
                                    f'width="{g - 2:g}" height="{g * 0.65:g}" rx="2" {stroke}/>'
                                    f'<path d="M {cx - g / 5:g} {cy - g / 2 + 5:g} '
                                    f'Q {cx:g} {cy - g / 2 - 3:g} {cx + g / 5:g} {cy - g / 2 + 5:g}" '
                                    f'{stroke}/>')
                    else:
                        body.append(f'<circle cx="{cx:g}" cy="{cy - g / 5:g}" r="{g / 5:g}" {stroke}/>'
                                    f'<path d="M {cx - g / 2 + 2:g} {cy + g / 2:g} '
                                    f'Q {cx:g} {cy + 1:g} {cx + g / 2 - 2:g} {cy + g / 2:g}" {stroke}/>')

                # left to right: Calendar, Plans, **System**, Shop, Profile (D-24, D-89)
                live = (item[1] if len(item) > 1 and item[1] else "system")
                for i, kind in enumerate(("calendar", "plans", "system", "shop", "profile")):
                    glyph_at(col_w * (i + 0.5), kind, active=(kind == live))
                    act(col_w * i, bar_top, col_w, canvas["height"] - bar_top, f"tab:{kind}")
                notes.append(f"the bar: five columns dividing 402 exactly, glyphs on their centres, "
                             f"{live.capitalize()} live — the marks are S14's to design")

            elif kind == "plans":
                # **The Plans tab** (founder, 15 Dec): a messaging-shaped screen. `14A` is the list —
                # full-width rows separated by hairlines, no bubbles; `14B` is the screen a tap leads
                # to: the swatch top left, the planet's name top middle, and a `details` capsule top
                # right. Same language as the rest: black ground, 22 pt statement, the swatch's own
                # colour, the `W` badge, the gate marks.
                _, _, which = item[:3]
                ink = token(tokens, "color.text", "#C9C9D2")
                muted = token(tokens, "color.text.muted", "#9C9CA8")
                faint = token(tokens, "color.text.faint", "#5F5F6C")
                sep_w = token(tokens, "chrome.separator.width", 0.5)
                size = token(tokens, "type.size.statement.size", 22)
                bsize = token(tokens, "type.size.body.size", 17)
                wmsize = token(tokens, "type.size.wordmark.size", 28)
                pill_h = token(tokens, "chrome.button.height", 44)
                pad_x = 18
                W_ = words
                base_col = token(tokens, "color.base", "#000000")
                line_ink = "#2A2A33"          # the list's own hairline, neutral on black

                def ptext(top, left, width, text, fs=size, colour=None, weight=400, align="left"):
                    texts.append(
                        f'<div class="copy" style="top:{top:g}px; left:{left:g}px; width:{width:g}px;'
                        f' font-size:{fs:g}px; line-height:{fs * 1.41:g}px; font-weight:{weight};'
                        f' color:{ink if colour is None else colour}; text-align:{align}">'
                        f'{html.escape(text)}</div>')

                def capsule(right_x, cy, label, fs=size, colour=None, action=None):
                    w = len(label) * fs * 0.42 + 2 * pad_x
                    x = right_x - w
                    body.append(
                        f'<rect x="{x:g}" y="{cy - pill_h / 2:g}" width="{w:g}" height="{pill_h:g}" '
                        f'rx="{pill_h / 2:g}" fill="none" stroke="{faint}" stroke-width="{sep_w:g}"/>')
                    ptext(cy - fs * 0.7, x, w, label, fs=fs, colour=ink, align="center")
                    if action:
                        act(x, cy - pill_h / 2, w, pill_h, action)
                    return x

                def gate_mark(kind, mx, cy, stroke):
                    if kind == "camera":
                        body.append(
                            f'<rect x="{mx:g}" y="{cy - 7:g}" width="20" height="14" rx="3" '
                            f'fill="none" stroke="{stroke}" stroke-width="{sep_w:g}"/>'
                            f'<circle cx="{mx + 10:g}" cy="{cy:g}" r="3.5" fill="none" '
                            f'stroke="{stroke}" stroke-width="{sep_w:g}"/>')
                    elif kind == "score":
                        for k in range(3):
                            body.append(
                                f'<rect x="{mx + k * 6:g}" y="{cy - 7:g}" width="{sep_w * 3:g}" '
                                f'height="14" fill="{stroke}"/>')
                    return 32

                def charge_badge(right_x, base_y, plan):
                    side = token(tokens, "chrome.badge.size", 20)
                    radius = token(tokens, "chrome.badge.radius", 4)
                    tile = token(tokens, "color.text.faint", "#5F5F6C")
                    digit = size * 0.6
                    num_x = right_x
                    bx = num_x - digit - 6 - side
                    by = base_y - size * 0.714 / 2 - side / 2
                    body.append(f'<rect x="{bx:g}" y="{by:g}" width="{side:g}" height="{side:g}" '
                                f'rx="{radius:g}" fill="{tile}"/>')
                    body.append(svg_text("W", bx + side / 2, by + side / 2 + side * 0.58 * 0.36,
                                         side * 0.58, 700, base_col, "middle"))
                    body.append(svg_text(plan["charge"], num_x, base_y, size, 400, ink, "end"))

                plans = [
                    dict(title=W_.get("C-071", "study"), desc=W_.get("C-072", "math"),
                         colour=token(tokens, "color.sheetPlan", "#DBAD8B"), charge="1",
                         line=(W_.get("C-099", "Due:"), "Dec 8 · 11:59 pm"), gates=("camera",)),
                    dict(title=W_.get("C-072", "math"), desc=W_.get("C-071", "study"),
                         colour=token(tokens, "color.swatch.2", "#6196BD"), charge="7",
                         line=(W_.get("C-100", "Goal:"), "1 time per day"), gates=("score",)),
                ]

                # **the left and right elements sit on the name's own centre line** (founder, 15 Dec):
                # the middle of the wordmark's line box, so swatch, name and capsule agree
                head_cy = 54 + wmsize * 1.41 / 2
                if which == "details":
                    # **14C — the details screen behind `details`** (founder, 15 Dec): the same header
                    # (swatch left, name centred), and the planet's fields as full-width rows
                    plan = plans[0]
                    body.append(f'<circle cx="54" cy="{head_cy:g}" r="14" fill="{plan["colour"]}"/>')
                    act(30, 48, 60, 60, "goto:14B")
                    ptext(54, 0, canvas["width"], plan["title"], fs=wmsize, align="center")
                    rows = [(W_.get("C-066", "Gate?"), "camera"),
                            (W_.get("C-068", "Time?"), "Dec 8 · 11:59 pm"),
                            ("Duration", "30 min"),
                            (W_.get("C-089", "charge"), plan["charge"]),
                            ("score history", "›")]
                    top = 152.0
                    rowh = 80.0
                    for i, (label, value) in enumerate(rows):
                        ptext(top + 24, 40, 130, label, fs=size, colour=muted)
                        ptext(top + 24, 168, 192, value, fs=size, colour=ink, align="right")
                        if label == "score history":
                            act(0, top, canvas["width"], rowh, "goto:18A")
                        if i < len(rows) - 1:
                            body.append(f'<rect x="0" y="{top + rowh:g}" width="{canvas["width"]:g}" '
                                        f'height="{sep_w:g}" fill="{line_ink}"/>')
                        top += rowh
                    notes.append("the details screen — every field of the planet as a full-width row; `score history` opens the history sheet")
                elif which == "list":
                    # header: title left, `new plan` capsule right
                    ptext(54, 40, 220, "Plans", fs=wmsize)
                    capsule(360, head_cy, W_.get("C-012", "new plan"), action="new-plan")
                    # **the list starts on y = 740** (founder, 15 Dec): 134 px down from the top edge
                    top = down(740.0)
                    rowh = 80.0
                    for idx, plan in enumerate(plans):
                        colour = plan["colour"]
                        cy = top + rowh / 2
                        body.append(f'<circle cx="54" cy="{cy:g}" r="14" fill="{colour}"/>')
                        ptext(top + 13, 88, 190, plan["title"], fs=size)
                        ptext(top + 45, 88, 190, plan["desc"], fs=bsize, colour=muted)
                        charge_badge(360, cy + size * 0.35, plan)
                        mx = 360 - 64 - 32 * len(plan["gates"])
                        for gk in plan["gates"]:
                            mx += gate_mark(gk, mx, cy, muted)
                        act(0, top, canvas["width"], rowh, "plan-row")
                        notes.append(f"`{plan['title']}` — a full-width row, disc, preview, gate, charge")
                        if idx < len(plans) - 1:
                            body.append(f'<rect x="0" y="{top + rowh:g}" width="{canvas["width"]:g}" '
                                        f'height="{sep_w:g}" fill="{line_ink}"/>')
                        top += rowh
                    notes.append("the Plans tab — full-width rows separated by hairlines; `new plan` top right")
                elif which == "detail":
                    # **14B — the planet's own screen** (founder, 15 Dec): the swatch top left, its name
                    # top middle, a `details` capsule top right; the rest of the ground is empty until
                    # the details screen is described
                    plan = plans[0]
                    colour = plan["colour"]
                    body.append(f'<circle cx="54" cy="{head_cy:g}" r="14" fill="{colour}"/>')
                    ptext(54, 0, canvas["width"], plan["title"], fs=wmsize, align="center")
                    capsule(360, head_cy, "details", action="details")
                    act(30, 48, 60, 60, "goto:14A")
                    notes.append("the planet's own screen — swatch top left, title top middle, `details` top right")
            elif kind == "calendar":
                # **The Calendar tab** (founder, 15 Dec; D-401): Apple Calendar as the structural
                # parent, surface discipline from Notion Calendar, evidence marks from streak grids.
                # `15A` month — full-width 7 × 6 grid, Monday first, marks under each date (pending
                # dot, hit dot + tick, missed ring, overflow `+N`). `15B` day — a 15:00–midnight
                # timeline, occurrences drawn as blocks by their duration, the now line.
                # `15C` drag-create — the ghost of a 17:00 · 30 min drag before release.
                _, _, which = item[:3]
                ink = token(tokens, "color.text", "#C9C9D2")
                muted = token(tokens, "color.text.muted", "#9C9CA8")
                faint = token(tokens, "color.text.faint", "#5F5F6C")
                sep_w = token(tokens, "chrome.separator.width", 0.5)
                size = token(tokens, "type.size.statement.size", 22)
                bsize = token(tokens, "type.size.body.size", 17)
                wmsize = token(tokens, "type.size.wordmark.size", 28)
                pill_h = token(tokens, "chrome.button.height", 44)
                base_col = token(tokens, "color.base", "#000000")
                line_ink = "#2A2A33"
                W_ = words
                warm = token(tokens, "color.sheetPlan", "#DBAD8B")
                blue = token(tokens, "color.swatch.2", "#6196BD")
                teal = token(tokens, "color.swatch.3", "#4C9690")
                green = token(tokens, "color.swatch.4", "#50976F")
                violet = token(tokens, "color.swatch.6", "#8F75B6")
                rose = token(tokens, "color.swatch.8", "#B9687B")

                def ctext(top, left, width, text, fs=size, colour=None, weight=400, align="left"):
                    texts.append(
                        f'<div class="copy" style="top:{top:g}px; left:{left:g}px; width:{width:g}px;'
                        f' font-size:{fs:g}px; line-height:{fs * 1.41:g}px; font-weight:{weight};'
                        f' color:{ink if colour is None else colour}; text-align:{align}">'
                        f'{html.escape(text)}</div>')

                def ctoday(right_x, cy):
                    w = len("Today") * size * 0.42 + 2 * 18
                    x = right_x - w
                    body.append(
                        f'<rect x="{x:g}" y="{cy - pill_h / 2:g}" width="{w:g}" height="{pill_h:g}" '
                        f'rx="{pill_h / 2:g}" fill="none" stroke="{faint}" stroke-width="{sep_w:g}"/>')
                    ctext(cy - size * 0.7, x, w, "Today", colour=ink, align="center")
                    act(x, cy - pill_h / 2, w, pill_h, "today")

                head_cy = 54 + wmsize * 1.41 / 2
                is_prompt = which in ("promptTime", "promptDuration", "promptDate")
                base_view = ("month" if which in ("month", "monthEmpty", "promptDate")
                             else "day")
                base_text_mark = len(texts)

                if base_view == "month":
                    ctext(54, 40, 220, "December", fs=wmsize)
                    ctoday(360, head_cy)
                    # weekday initials, Monday first (Q-19): the register's C-104 rotated
                    initials = W_.get("C-104", "S M T W T F S").split()
                    initials = initials[1:] + initials[:1]
                    left, right = 12.0, canvas["width"] - 12.0
                    cw = (right - left) / 7
                    top = 116.0
                    for i, ch in enumerate(initials):
                        ctext(top, left + cw * i, cw, ch, fs=bsize, colour=muted, align="center")
                    gtop, gcell = 160.0, cw
                    # marks: (day → list of (colour, state)); state pending / hit / missed; day 15
                    # carries an overflow count
                    marks = {
                        7: [(blue, "hit")],
                        8: [(warm, "hit"), (blue, "hit")],
                        9: [(blue, "pending")],
                        10: [(blue, "missed")],
                        11: [(blue, "pending")],
                        12: [(blue, "pending")],
                        13: [(blue, "pending")],
                        15: [(green, "pending"), (violet, "pending")],
                        20: [(rose, "pending")],
                    }
                    overflow = {15: 3}
                    if which == "monthEmpty":
                        marks, overflow = {}, {}
                    # December 2026 starts on a Tuesday (Monday-first column 1)
                    first_col, days = 1, 31
                    for d in range(1, days + 1):
                        idx = first_col + d - 1
                        r, c = divmod(idx, 7)
                        cx = left + cw * (c + 0.5)
                        ctop = gtop + gcell * r
                        num_cy = ctop + 23
                        if d == 8:   # today
                            body.append(f'<circle cx="{cx:g}" cy="{num_cy:g}" r="15.5" fill="none" '
                                        f'stroke="{ink}" stroke-width="{sep_w:g}"/>')
                        ctext(ctop + 8, left + cw * c, cw, str(d), fs=size,
                              colour=muted if c >= 5 else ink, align="center")
                        act(left + cw * c, ctop, cw, gcell, "goto:15B")
                        ms = marks.get(d, [])
                        over = overflow.get(d)
                        dots = ms[:2] if over else ms
                        my = ctop + 47
                        slots = len(dots) + (1 if over else 0)
                        mx = cx - (slots - 1) * 5.0
                        for colour, st in dots:
                            if st == "missed":
                                body.append(f'<circle cx="{mx:g}" cy="{my:g}" r="3.5" '
                                            f'fill="none" stroke="{colour}" stroke-width="1.2"/>')
                            else:
                                body.append(f'<circle cx="{mx:g}" cy="{my:g}" r="3.5" '
                                            f'fill="{colour}"/>')
                                if st == "hit":
                                    body.append(
                                        f'<path d="M {mx - 2:g} {my:g} L {mx - 0.5:g} '
                                        f'{my + 1.5:g} L {mx + 2.2:g} {my - 2:g}" fill="none" '
                                        f'stroke="{base_col}" stroke-width="1.1" stroke-linecap="round" '
                                        f'stroke-linejoin="round"/>')
                            mx += 10
                        if over:
                            ctext(my - bsize * 0.7, mx - 7, 26, f"+{over}", fs=bsize,
                                  colour=muted, align="left")
                    notes.append("the month grid — Monday first, today ringed, per-day marks: pending dot, hit dot with a tick, missed ring, `+N` overflow")
                    notes.append("the Calendar tab: December 2026 · sample: study and math as in frame 6")

                else:
                    # ---- day timeline ----
                    ctext(54, 40, 220, W_.get("C-053", "Dec 8"), fs=wmsize)
                    act(40, 46, 180, 50, "goto:15A")
                    ctoday(360, head_cy)
                    act(0, 600, canvas["width"], 150, "goto:15C")
                    top, hour_h = 140.0, 56.0
                    gutter_r, line_x0, line_x1 = 56.0, 64.0, 360.0
                    for h in range(15, 25):
                        yy = top + (h - 15) * hour_h
                        label = f"{h % 24:02d}:00"
                        ctext(yy - bsize * 0.7, 0, 56, label, fs=bsize, colour=muted, align="right")
                        body.append(f'<rect x="{line_x0:g}" y="{yy:g}" width="{line_x1 - line_x0:g}" '
                                    f'height="{sep_w:g}" fill="{line_ink}"/>')
                    if which in ("day", "drag", "promptTime", "promptDuration", "dayEmpty"):
                        blocks = [] if which == "dayEmpty" else [
                                  ("math", blue, 19.5, 60, "pending"),
                                  ("study", warm, 21.25, 45, "hit")]
                        bx, bw = 70.0, 286.0
                        for label, colour, start, dur, st in blocks:
                            by = top + (start - 15) * hour_h
                            bh = dur / 60 * hour_h
                            fill = _mix(colour, base_col, 0.78)
                            body.append(
                                f'<rect x="{bx:g}" y="{by:g}" width="{bw:g}" height="{bh:g}" rx="8" '
                                f'fill="{fill}" stroke="{colour}" stroke-width="{sep_w:g}"/>'
                                f'<rect x="{bx:g}" y="{by:g}" width="3" height="{bh:g}" '
                                f'fill="{colour}"/>')
                            ctext(by + 2, bx + 14, bw - 50, label, fs=bsize)
                            if st == "hit":
                                tx, ty = bx + bw - 20, by + bh / 2
                                body.append(
                                    f'<path d="M {tx - 5:g} {ty:g} L {tx - 1.5:g} {ty + 3.5:g} '
                                    f'L {tx + 5:g} {ty - 4:g}" fill="none" stroke="{ink}" '
                                    f'stroke-width="1.4" stroke-linecap="round" '
                                    f'stroke-linejoin="round"/>')
                        # the now line — 20:00 on 8 Dec
                        ny = top + (20 - 15) * hour_h
                        body.append(f'<rect x="{line_x0:g}" y="{ny:g}" width="{line_x1 - line_x0:g}" '
                                    f'height="1.2" fill="{ink}" opacity="0.85"/>'
                                    f'<circle cx="{line_x0:g}" cy="{ny + 0.6:g}" r="3" fill="{ink}"/>')
                    if which == "drag":
                        act(0, 0, canvas["width"], canvas["height"], "goto:6A")
                        # the ghost of a create-drag: 17:00 · 30 min, dashed, with its time above it
                        gy = top + (17 - 15) * hour_h
                        gh = 30 / 60 * hour_h
                        body.append(
                            f'<rect x="70" y="{gy:g}" width="286" height="{gh:g}" rx="8" fill="none" '
                            f'stroke="{warm}" stroke-width="{sep_w * 2:g}" stroke-dasharray="4 4"/>')
                        ctext(gy - 26, 70, 200, "17:00 · 30 min", fs=bsize, colour=warm)
                        notes.append("drag-create ghost — 17:00 · 30 min, release opens the create screen (6A) with the date and time filled")
                    notes.append("the day view — 15:00 to midnight, blocks by duration (`math` 60 min pending, `study` 45 min hit), the now line at 20:00")
                if is_prompt:
                    q = {"promptTime": "Change time for all events\nin the series?",
                         "promptDuration": "Change duration for all events\nin the series?",
                         "promptDate": "Change date for all events\nin the series?"}[which]
                    bx, btop, bw, bh = 40.0, 328.0, 320.0, 220.0
                    # the same look as the frame-6 box containers: the flat panel box fill, a 0.5 pt
                    # outline in the unmixed swatch colour, radius 20; words in the app's own ink
                    box_fill = _mix(warm, base_col, 0.955)
                    ink_theme = "#C9C9D2"
                    # dim the underlying SVG with a scrim and the HTML words with one wrapper
                    body.append(f'<rect x="0" y="0" width="{canvas["width"]:g}" '
                                f'height="{canvas["height"]:g}" fill="{base_col}" opacity="0.55"/>')
                    texts[base_text_mark:] = [
                        '<div style="position:absolute; inset:0; opacity:0.28">'
                        + "".join(texts[base_text_mark:]) + '</div>']
                    # the prompt box and its capsules are HTML on top, so no base word can bleed over
                    capw, caph, gap = 128.0, pill_h, 16.0
                    # an inline SVG overlay so the box and capsule outlines are the same 0.5 pt
                    # strokes as the frame-6 box containers (a CSS border snapped to 1 px)
                    svg_bits = (
                        f'<svg style="position:absolute; left:0; top:0" width="{canvas["width"]:g}" '
                        f'height="{canvas["height"]:g}" viewBox="0 0 {canvas["width"]:g} '
                        f'{canvas["height"]:g}">'
                        f'<rect x="{bx:g}" y="{btop:g}" width="{bw:g}" height="{bh:g}" rx="20" '
                        f'fill="{box_fill}" stroke="{warm}" stroke-width="{sep_w:g}"/>')
                    for i, word in enumerate(("yes", "no")):
                        cx0 = bx + 24 + i * (capw + gap)
                        cy0 = btop + bh - 24 - caph
                        svg_bits += (
                            f'<rect x="{cx0:g}" y="{cy0:g}" width="{capw:g}" height="{caph:g}" '
                            f'rx="{caph / 2:g}" fill="none" stroke="{warm}" '
                            f'stroke-width="{sep_w:g}"/>')
                    svg_bits += '</svg>'
                    texts.append(svg_bits)
                    ctext(btop + 30, bx, bw, q, fs=size, colour=ink_theme, align="center")
                    for i, word in enumerate(("yes", "no")):
                        cx0 = bx + 24 + i * (capw + gap)
                        cy0 = btop + bh - 24 - caph
                        ctext(cy0 + caph / 2 - size * 0.7, cx0, capw, word, fs=size,
                              colour=ink_theme, align="center")
                        act(cx0, cy0, capw, caph, "prompt:" + word)
                    notes.append(f"the prompt — `{q}` with yes / no capsules over the dimmed {base_view}")
            elif kind == "spent":
                # **16B — a spent planet on the System** (D-49, D-86): the sun as always, the orbit
                # and the planet dimmed to 35 % because it has already paid today; the counter above
                # and the tab bar below.
                planet = token(tokens, "color.planet.1", "#5B8DEF")
                cx = layout["elements"]["sun"]["x"]["centre"]
                cy = down(layout["elements"]["sun"]["y"]["centre"])
                # the System's sun is the avatar's 1.35 × diameter, not the token's 132 (D-200)
                r_sun = token(tokens, "avatar.diameter", 56) * 1.35 / 2
                r_pl = token(tokens, "planet.born", 50) / 2
                orbit = token(tokens, "planet.orbit.radius", 80)
                angle = float(token(tokens, "planet.orbit.angle", 35)) * math.pi / 180
                aspect = float(token(tokens, "orbit.aspect", 0.42))
                tilt = float(token(tokens, "orbit.tilt", 18)) * math.pi / 180
                ox = orbit * math.cos(angle)
                oy = -orbit * aspect * math.sin(angle)
                px = cx + ox * math.cos(tilt) - oy * math.sin(tilt)
                py = cy + ox * math.sin(tilt) + oy * math.cos(tilt)
                uid = f"{beat_id}-spent"
                act(px - 30, py - 30, 60, 60, "goto:11A")
                body.append(_sun_orb(uid, planet, cx, cy, r_sun))
                grey_only = len(item) > 1 and item[1] == "grey"
                desat = "0" if grey_only else "0.22"
                dim_op = "0.5" if grey_only else "0.35"
                body.append(
                    f'<defs><filter id="spentdesat-{uid}" x="-20%" y="-20%" width="140%" height="140%">'
                    f'<feColorMatrix type="saturate" values="{desat}"/></filter></defs>'
                    f'<g opacity="{dim_op}" filter="url(#spentdesat-{uid})">'
                    f'<ellipse cx="{cx}" cy="{cy:g}" rx="{orbit:g}" ry="{orbit * aspect:g}" fill="none" '
                    f'stroke="{token(tokens, "color.text.faint", "#5F5F6C")}" stroke-opacity="0.16" '
                    f'stroke-width="1" transform="rotate({math.degrees(tilt):g} {cx} {cy:g})"/>'
                    + _orb(f"{uid}-planet", token(tokens, "color.sheetPlan", "#DBAD8B"), px, py, r_pl,
                           "planet", 0.15, 0.72, 0.94, (0.1, 0.55, 0.9),
                           [(_side_light(f"{uid}-planet", 0), 0.62),
                            (_side_light(f"{uid}-planet", 1), 0.34),
                            (_side_light(f"{uid}-planet", 2), 0.18)], fast=True, ring_a=0.33,
                           rim_target="#2A0A0D", body_at=(0.34, 0.86)) +
                    '</g>')
                notes.append("the planet spent — dimmed and desaturated (or fully greyed on 7C), the sun and counter untouched")
            elif kind == "shop":
                # **The Shop tab** (D-68, D-24): the total points at the top, the log at the bottom,
                # nothing in between. `17A` is populated; `17B` is the empty log.
                _, _, which = item[:3]
                ink = token(tokens, "color.text", "#C9C9D2")
                muted = token(tokens, "color.text.muted", "#9C9CA8")
                gold = token(tokens, "color.point", "#E9CD8F")
                faint = token(tokens, "color.text.faint", "#5F5F6C")
                sep_w = token(tokens, "chrome.separator.width", 0.5)
                size = token(tokens, "type.size.statement.size", 22)
                bsize = token(tokens, "type.size.body.size", 17)
                wmsize = token(tokens, "type.size.wordmark.size", 28)
                line_ink = "#2A2A33"
                W_ = words

                def stext(top, left, width, text, fs=size, colour=None, weight=400, align="left"):
                    texts.append(
                        f'<div class="copy" style="top:{top:g}px; left:{left:g}px; width:{width:g}px;'
                        f' font-size:{fs:g}px; line-height:{fs * 1.41:g}px; font-weight:{weight};'
                        f' color:{ink if colour is None else colour}; text-align:{align}">'
                        f'{html.escape(text)}</div>')

                stext(54, 40, 220, "Shop", fs=wmsize)
                # the total, centred: a W tile and the 64 pt gold numeral (type.size.counter)
                csize = token(tokens, "type.size.counter.size", 64)
                total = "0" if which == "empty" else "128"
                digit = csize * 0.6
                side = token(tokens, "chrome.badge.size", 20) * 1.6
                num_w = len(total) * digit
                block_w = side + 12 + num_w
                sx = (canvas["width"] - block_w) / 2
                sy = 198.0
                body.append(f'<rect x="{sx:g}" y="{sy - side / 2:g}" width="{side:g}" height="{side:g}" '
                            f'rx="{token(tokens, "chrome.badge.radius", 4) * 1.4:g}" fill="{faint}"/>')
                body.append(svg_text("W", sx + side / 2, sy + side * 0.58 * 0.36,
                                     side * 0.58, 700, token(tokens, "color.base", "#000000"), "middle"))
                body.append(svg_text(total, sx + side + 12, sy + csize * 0.35, csize, 400, gold, "start"))
                body.append(f'<rect x="40" y="268" width="320" height="{sep_w:g}" fill="{line_ink}"/>')
                top = 288.0
                if which == "empty":
                    stext(top + 12, 40, 320, W_.get("C-109", "no throws yet."), fs=bsize,
                          colour=muted, align="center")
                if which == "rows":
                    # **the four log-row content cases** (PLAN §5, undesigned #7): photo + score,
                    # score only, photo only, and neither — plus the planet/sun title.
                    rows = [("study", "2", True), ("math", "1", False),
                            ("photo", "", True), ("sun", "", False)]
                    rowh = 72.0
                else:
                    rows = [] if which == "empty" else [("study", "2", False), ("math", "1", False),
                                                        ("sun", "4", False)]
                    rowh = 64.0
                for i, (title, pts, photo) in enumerate(rows):
                    tx = 40.0
                    if photo:
                        # a photo thumbnail placeholder — the real photo is the render's
                        body.append(f'<rect x="40" y="{top + 12:g}" width="44" height="44" rx="8" '
                                    f'fill="none" stroke="{faint}" stroke-width="{sep_w:g}"/>'
                                    f'<circle cx="56" cy="{top + 28:g}" r="4" fill="none" stroke="{faint}" '
                                    f'stroke-width="{sep_w:g}"/>'
                                    f'<path d="M 44 {top + 52:g} L 58 {top + 38:g} L 68 {top + 46:g} '
                                    f'L 76 {top + 40:g} L 82 {top + 46:g}" fill="none" stroke="{faint}" '
                                    f'stroke-width="{sep_w:g}" stroke-linejoin="round"/>')
                        tx = 96.0
                    if title:
                        stext(top + (18 if photo else 12), tx, 200, title, fs=size)
                    if pts:
                        stext(top + (18 if photo else 12), 260, 100, pts, fs=size,
                              colour=gold, align="right")
                    if i < len(rows) - 1:
                        body.append(f'<rect x="0" y="{top + rowh:g}" width="{canvas["width"]:g}" '
                                    f'height="{sep_w:g}" fill="{line_ink}"/>')
                    top += rowh
                if which == "rows":
                    notes.append("log row content cases — photo + score, score only, photo only, neither; the thumbnail is a placeholder for the render")
                notes.append("the total at the top — a W tile and the 64 pt gold numeral; the log rows below, title left and points right")
                notes.append("the Shop sells nothing (D-68, D-90); the empty log is the first-launch state")
            elif kind == "history":
                # **the score history sheet** (PLAN §5 undesigned #8; opened from `14C`'s last row):
                # a planet's throws down the page, the date on the left and the points on the right.
                # The empty state is a planet with no throws yet.
                _, _, which = item[:3]
                ink = token(tokens, "color.text", "#C9C9D2")
                muted = token(tokens, "color.text.muted", "#9C9CA8")
                gold = token(tokens, "color.point", "#E9CD8F")
                faint = token(tokens, "color.text.faint", "#5F5F6C")
                sep_w = token(tokens, "chrome.separator.width", 0.5)
                size = token(tokens, "type.size.statement.size", 22)
                wmsize = token(tokens, "type.size.wordmark.size", 28)
                line_ink = "#2A2A33"
                warm = token(tokens, "color.sheetPlan", "#DBAD8B")
                W_ = words

                def htext(top, left, width, text, fs=size, colour=None, align="left"):
                    texts.append(
                        f'<div class="copy" style="top:{top:g}px; left:{left:g}px; width:{width:g}px;'
                        f' font-size:{fs:g}px; line-height:{fs * 1.41:g}px; font-weight:400;'
                        f' color:{ink if colour is None else colour}; text-align:{align}">'
                        f'{html.escape(text)}</div>')

                # header: the planet's disc left, the word "score history" centred (a sheet title)
                head_cy = 54 + wmsize * 1.41 / 2
                body.append(f'<circle cx="54" cy="{head_cy:g}" r="14" fill="{warm}"/>')
                act(30, 48, 60, 60, "goto:14C")
                htext(54, 0, canvas["width"], "score history", fs=wmsize, align="center")
                top = 152.0
                if which == "empty":
                    htext(top + 12, 40, 320, W_.get("C-110", "no scores yet."), fs=22,
                          colour=muted, align="center")
                rows = [] if which == "empty" else [("Dec 8", "2"), ("Dec 7", "2"), ("Dec 6", "1")]
                rowh = 72.0
                for i, (day, pts) in enumerate(rows):
                    htext(top + 14, 40, 180, day, fs=size)
                    htext(top + 14, 240, 120, pts, fs=size, colour=gold, align="right")
                    if i < len(rows) - 1:
                        body.append(f'<rect x="0" y="{top + rowh:g}" width="{canvas["width"]:g}" '
                                    f'height="{sep_w:g}" fill="{line_ink}"/>')
                    top += rowh
                notes.append("the score history — one row per throw of this planet, date left, points right in the gold")
                if which == "empty":
                    notes.append("the empty history — a planet with no throws yet: the header and nothing below it")
            elif kind == "kb":
                # **5B — Gen's text entry** (founder, 15 Dec): the bottom of Gen's screen opens a
                # text field with the keyboard up, the same measured keyboard 6C uses but in 5A's
                # language — its blue-to-purple rule and the muted prompt word. Everything drawn
                # before this (the whole Gen screen) goes out of focus as 6C's sheet does.
                body[:] = [
                    '<defs><filter id="softengen-' + beat_id + '" x="-10%" y="-10%" width="120%" '
                    'height="120%"><feGaussianBlur stdDeviation="26 16"/>'
                    '<feColorMatrix type="saturate" values="0.8"/></filter></defs>'
                    f'<g filter="url(#softengen-{beat_id})" '
                    f'transform="translate({canvas["width"] / 2:g} {canvas["height"] / 2:g}) '
                    f'scale(1.12 1.05) '
                    f'translate({-canvas["width"] / 2:g} {-canvas["height"] / 2:g})">'
                    + "".join(body) + '</g>'
                    f'<rect x="0" y="0" width="{canvas["width"]:g}" height="{canvas["height"]:g}" '
                    f'fill="{base}" opacity="0.18"/>'
                ]
                texts[:] = [
                    '<div style="position:absolute; inset:0; filter:blur(16px) saturate(0.8); '
                    'transform:scale(1.12, 1.05); transform-origin:50% 50%">'
                    + "".join(texts) + '</div>'
                ]
                kb_top = canvas["height"] - 328.0
                glyph = "#C9C9D2"
                body.append(f'<rect x="0" y="{kb_top:g}" width="{canvas["width"]:g}" height="328" '
                            f'fill="#222223"/>')
                body.append(f'<rect x="0" y="{kb_top:g}" width="{canvas["width"]:g}" height="0.5" '
                            f'fill="{token(tokens, "color.sheetInk", "#5E6B77")}" opacity="0.55"/>')
                key_fill, special_fill = "#6B6B6B", "#474747"
                rows_top = kb_top + 52.0
                key_w, key_h, pitch, margin = 33.5, 43.0, 39.5, 6.7
                for sx in (133.0, 268.0):
                    body.append(f'<rect x="{sx:g}" y="{kb_top + 13:g}" width="1" height="24" '
                                f'fill="{glyph}" opacity="0.25"/>')

                def kbkey(x, y, w, label, kind="letter", size=22.0):
                    body.append(f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{key_h:g}" '
                                f'rx="9.5" fill="{special_fill if kind == "special" else key_fill}"/>')
                    if label:
                        body.append(
                            f'<text x="{x + w / 2:g}" y="{y + key_h / 2 + size * 0.36:g}" '
                            f'text-anchor="middle" fill="{glyph}" font-family="-apple-system, '
                            f'system-ui, sans-serif" font-size="{size:g}" font-weight="300">'
                            f'{label}</text>')

                for j, letter in enumerate("qwertyuiop"):
                    kbkey(margin + j * pitch, rows_top, key_w, letter)
                r2 = (canvas["width"] - (8 * pitch + key_w)) / 2
                for j, letter in enumerate("asdfghjkl"):
                    kbkey(r2 + j * pitch, rows_top + 54, key_w, letter)
                kbkey(margin, rows_top + 108, 45.3, "⇧", "special", 16.0)
                for j, letter in enumerate("zxcvbnm"):
                    kbkey(margin + 45.3 + 6 + j * pitch, rows_top + 108, key_w, letter)
                kbkey(canvas["width"] - margin - 45.7, rows_top + 108, 45.7, "⌫", "special", 16.0)
                kbkey(margin, rows_top + 162, 92.7, "123", "special", 16.0)
                kbkey(margin + 92.7 + 6, rows_top + 162, 191.3, "space", "letter", 16.0)
                kbkey(margin + 92.7 + 6 + 191.3 + 6, rows_top + 162, 93.0, "return", "special", 15.0)
                chin_y = rows_top + 162 + key_h + 35
                body.append(f'<text x="30" y="{chin_y:g}" text-anchor="middle" fill="{glyph}" '
                            f'font-family="-apple-system, system-ui, sans-serif" font-size="20" '
                            f'opacity="0.8">🌐</text>')
                body.append(f'<text x="{canvas["width"] - 30:g}" y="{chin_y:g}" text-anchor="middle" '
                            f'fill="{glyph}" font-family="-apple-system, system-ui, sans-serif" '
                            f'font-size="20" opacity="0.8">🎙</text>')
                body.append(f'<rect x="{(canvas["width"] - 140) / 2:g}" y="{canvas["height"] - 22:g}" '
                            f'width="140" height="5" rx="2.5" fill="{glyph}" opacity="0.55"/>')
                # the prompt word and its rule, 80 pt above the keyboard
                rule_y = kb_top - 86
                word = words.get("C-107", "type something...")
                body.append(
                    f'<defs><linearGradient id="genrule-{beat_id}" x1="0" y1="0" x2="1" y2="0">'
                    f'<stop offset="0" stop-color="#5B8DEF" stop-opacity="0"/>'
                    f'<stop offset="0.3" stop-color="#5B8DEF" stop-opacity="0.5"/>'
                    f'<stop offset="0.7" stop-color="#A96BFF" stop-opacity="0.5"/>'
                    f'<stop offset="1" stop-color="#A96BFF" stop-opacity="0"/></linearGradient>'
                    f'<rect x="81" y="{rule_y:g}" width="240" height="1.5" rx="0.75" '
                    f'fill="url(#genrule-{beat_id})"/>')
                texts.append(
                    f'<div class="copy" style="top:{rule_y - 14 - 22 * 0.945:g}px; left:0; width:402px; '
                    f'font-size:22px; line-height:31.02px; font-weight:400; color:#9C9CA8; '
                    f'text-align:center">{html.escape(word)}</div>')
                notes.append("Gen's text entry — the prompt in focus over the measured keyboard, 5A's blue-to-purple rule")
            elif kind == "card":
                # **The planet card** (founder, 8 Dec): four left-justified lines — title, description,
                # the due date *or* the repeat goal, and the gates it demands — with the charge in the
                # upper right. The rows are shorter than a form's (chrome.card.row, 56) because a card
                # is read rather than filled in, but every margin is the form's: the same 32 and 40, the
                # same label-free left edge, the same right edge for anything right-aligned.
                _, element, copy_id, which = item
                row = layout["elements"][element]
                (xa, xv), = [(k, v) for k, v in row["x"].items()]
                (ya, yv), = [(k, v) for k, v in row["y"].items()]
                base_y = down(yv)
                uid = f"{beat_id}-card-{which}"
                inset = token(tokens, "chrome.field.margin", 32)
                margin_r = token(tokens, "chrome.field.marginRight", 40)
                row_h = token(tokens, "chrome.card.row", 56)
                sep_w = token(tokens, "chrome.separator.width", 0.5)
                ink = token(tokens, "color.sheetInk", "#5E6B77")
                typed = token(tokens, "color.sheetTyped", "#000000")
                body_size = token(tokens, "type.size.statement.size", 22)
                line_h = body_size * 1.41
                box_r = token(tokens, "chrome.field.boxRadius", 20)
                surf_near, surf_far = sheetth["surface_near"], sheetth["surface_far"]
                curve = (f'M 0 {base_y:g} Q {canvas["width"] / 2:g} {base_y + rise * 0.15:g} '
                         f'{canvas["width"]:g} {base_y - rise:g}')
                box_near, box_far = th["box_near"], th["box_far"]

                pw = token(tokens, "chrome.field.panelWidth", 320)
                px = (canvas["width"] - pw) / 2
                # **The four baselines sit on the 40 pt grid** (founder, 8 Dec), one per cell, and the
                # box is derived from them: the padding above the first ascender and below the last
                # descender is `chrome.card.padV`, so the borders follow the type instead of the type
                # being nudged to fit a box.
                line_h = body_size * 1.41
                asc = line_h * 0.78                      # where the baseline sits inside the line box
                pad_v = token(tokens, "chrome.card.padV", 20)
                first_base = canvas["height"] - 15 * 40  # gridline 15, counting up from the foot
                # **not `base`**: that is the page's own background colour, and rebinding it here
                # made every card screen paint its `fill` with a list of gridline numbers. The same
                # fault was found and fixed on the sheet branch as `base_y`; it survived here.
                card_bases = [first_base + 40 * i for i in range(4)]
                top = card_bases[0] - asc - pad_v
                ph = (card_bases[3] + line_h - asc + pad_v) - top
                rail_l = px + inset
                # **the card's right edge is the x = 8 gridline** (founder, 8 Dec), so everything
                # right-aligned on it nestles against 320 rather than stopping short of it
                rail_r = 8 * 40
                text_top = top + pad_v

                rise = canvas["width"] * 0.09
                path = (
                    f'M 0 0 L {canvas["width"]} 0 L {canvas["width"]} {base_y - rise:g} '
                    f'Q {canvas["width"] / 2:g} {base_y + rise * 0.15:g} 0 {base_y:g} Z'
                )
                body.append(
                    f'<defs><filter id="sheetglow-{uid}" x="-10%" y="-10%" width="120%" height="120%">'
                    f'<feGaussianBlur stdDeviation="{token(tokens, "chrome.sheet.glow", 24) / 3:g}"/></filter>'
                    f'<linearGradient id="cardsurf-{uid}" x1="0" y1="0" x2="0" y2="1">'
                    f'<stop offset="0" stop-color="{surf_far}"/><stop offset="1" stop-color="{surf_near}"/>'
                    f'</linearGradient>'
                    f'<linearGradient id="cardbox-{uid}" x1="0" y1="0" x2="0" y2="1">'
                    f'<stop offset="0" stop-color="{box_far}"/><stop offset="1" stop-color="{box_near}"/>'
                    f'</linearGradient></defs>'
                    # **No sheet on this screen** (founder, 8 Dec): the card floats on the System's
                    # own ground, darkened and blurred. The sheet draws no blur, so the darkening is
                    # drawn and the blur is the render's.
                    f'<rect width="100%" height="100%" fill="{token(tokens, "color.base", "#0B0B10")}" '
                    f'opacity="0.55"/>'
                    f'<rect x="{px:g}" y="{top:g}" width="{pw:g}" height="{ph:g}" rx="{box_r:g}" '
                    f'fill="url(#cardbox-{uid})" stroke="{ink}" stroke-width="{sep_w:g}"/>'
                )

                def card_line(i, text, colour, size=body_size, x=None, width=None, align="left"):
                    # the line box is placed so its **baseline** lands on gridline i, and spaces are
                    # preserved, because `Due:   ` carries three of them
                    xx = rail_l if x is None else x
                    ww = (rail_r - rail_l) if width is None else width
                    texts.append(
                        f'<div class="copy" style="top:{card_bases[i] - size * 1.41 * 0.78:g}px; left:{xx:g}px;'
                        f' width:{ww:g}px; font-size:{size:g}px; line-height:{size * 1.41:g}px;'
                        f' font-weight:400; color:{colour}; white-space:pre-wrap;'
                        f' text-align:{align}">{html.escape(text)}</div>'
                    )

                # line 1: the title, and the charge in the upper right of the same line
                card_line(0, W.get("C-071", "study"), typed)
                charge = "7" if which == "repeat" else "1"
                card_line(0, charge, ink, x=rail_r - 60, width=60, align="right")
                # **the `W` tile that the counter wears, to the left of the charge** (founder, 8 Dec):
                # the same size, radius and grey as the counter's, so the two read as one language
                # On a **light** card the counter's dark tile is the wrong way round: the grey must be
                # light and the letter dark, or the `W` disappears into its own square. The tile is
                # centred on the digit's **optical middle** — the baseline less half a cap height — so
                # the two sit on one line, which is what the founder asked for (8 Dec).
                side = token(tokens, "chrome.badge.size", 20)
                radius = token(tokens, "chrome.badge.radius", 4)
                digit = body_size * 0.6
                badge_x = rail_r - digit - 6 - side
                badge_y = card_bases[0] - body_size * 0.7 / 2 - side / 2
                # **The counter's grey, lightened, as a solid colour** (founder, 8 Dec): the same tile
                # the System wears, one step lighter so it belongs on a light card, and *not* an
                # opacity — a fill that borrowed the card behind it would change with the planet.
                body.append(
                    f'<rect x="{badge_x:g}" y="{badge_y:g}" width="{side:g}" height="{side:g}" '
                    f'rx="{radius:g}" fill="{token(tokens, "color.text.faintLight", "#9A9AA4")}"/>'
                )
                # and the letter is **centred on the tile's centre by the renderer** — cap-height
                # arithmetic cannot know the font's real metrics, which is why it never looked exact
                body.append(svg_text("W", badge_x + side / 2, badge_y + side / 2,
                                     side * 0.58, 700, ink, anchor="middle", baseline="central"))
                # line 2: the description, in the card's grey rather than the typed black
                card_line(1, W.get("C-072", "math"), ink)
                # line 3: the due date, or the repeat goal. **The label hangs on the left margin and
                # the value sits on the right edge** (founder, 8 Dec) — two elements on one baseline, so
                # the two columns line up with every other right-aligned thing on the card.
                if which == "due":
                    card_line(2, W.get("C-099", "Due:").rstrip(), ink)
                    card_line(2, "Dec 8 · 11:59 pm · 30 min", ink, x=rail_l,
                              width=rail_r - rail_l, align="right")
                else:
                    card_line(2, W.get("C-100", "Goal:").rstrip(), ink)
                    card_line(2, "1 time per day", ink, x=rail_l,
                              width=rail_r - rail_l, align="right")
                # line 4: `Gate:` first, then the marks
                # the marks are centred on the **word's optical middle**, which is the baseline less
                # half a cap height — not on the line box's middle. That is the difference the founder
                # could see against `Gate:` (8 Dec).
                cap = body_size * 0.7
                cy = card_bases[3] - cap / 2
                gate_lbl = W.get("C-101", "Gate:")
                texts.append(
                    f'<div class="copy" style="top:{cy - body_size * 0.7:g}px; left:{rail_l:g}px;'
                    f' width:120px; font-size:{body_size:g}px; line-height:{body_size * 1.41:g}px;'
                    f' color:{ink}; text-align:left">{html.escape(gate_lbl)}</div>'
                )
                marks = ("camera", "comment", "score") if which == "repeat" else ("camera",)
                mx = rail_l + 66 + 8                          # `Gate:` plus one space
                for m in marks:
                    if m == "camera":
                        body.append(
                            f'<rect x="{mx:g}" y="{cy - 7:g}" width="20" height="14" rx="3" '
                            f'fill="none" stroke="{ink}" stroke-width="{sep_w:g}"/>'
                            f'<circle cx="{mx + 10:g}" cy="{cy:g}" r="3.5" fill="none" '
                            f'stroke="{ink}" stroke-width="{sep_w:g}"/>'
                        )
                    elif m == "comment":
                        body.append(
                            f'<rect x="{mx:g}" y="{cy - 8:g}" width="20" height="13" rx="3" '
                            f'fill="none" stroke="{ink}" stroke-width="{sep_w:g}"/>'
                            f'<path d="M {mx + 5:g} {cy + 5:g} L {mx + 5:g} {cy + 10:g} '
                            f'L {mx + 11:g} {cy + 5:g}" fill="none" stroke="{ink}" '
                            f'stroke-width="{sep_w:g}" stroke-linejoin="round"/>'
                        )
                    else:
                        for k in range(3):
                            body.append(
                                f'<rect x="{mx + k * 6:g}" y="{cy - 7:g}" width="{sep_w * 3:g}" '
                                f'height="14" fill="{ink}"/>'
                            )
                    mx += 32
                notes.append(f"the planet card — {'a due planet' if which == 'due' else 'a repeat planet with its goal'}"
                             f" · four lines, charge upper right, gates as marks (S14 draws the real ones)")

            elif kind == "arc":
                # The arc is the two things it connects, in their own colours: `arc.sunShare` of it from
                # the left end over the top in the sun's, the rest in the planet's (D-208).
                # S7b draws the same span from `arc.radiusWide`, so the apex holds still and the ends
                # rise to a sagitta of 40, and lights the red from **inside** the cup (D-209).
                wide = item[1] == "wide"        # S7b is the only lit arc
                uid_arc = f"{beat_id}-arc"          # unique per screen, not per variant (D-271)
                span = token(tokens, "arc.span", 300)          # fixed horizontal space (D-211)
                radius = token(tokens, "arc.radius", 210)      # one shape, both beats (D-211)
                wide_width = token(tokens, "arc.segment.width", 22)
                share = float(token(tokens, "arc.sunShare", 0.6))
                half = math.asin(min(1, span / 2 / radius))
                sagitta = radius - math.sqrt(max(0, radius * radius - (span / 2) ** 2))

                # The apex is pinned by `chrome.arcApex` (D-211): the arc's frame is `2 × radius` tall and
                # its top is the apex, so the apex is the same on both beats however the radius moves.
                apex = canvas["height"] - token(tokens, "chrome.arcApex", 480)
                mid_x = canvas["width"] / 2

                def arc_point(t):
                    a = -math.pi / 2 - half + 2 * half * t
                    return (mid_x + radius * math.cos(a), apex + radius + radius * math.sin(a))

                def band_path(from_t, to_t, thickness):
                    # the outer arc, then the same arc `thickness` further in, closed: a band whose
                    # outer edge is the arc and whose inner edge blends away (D-220)
                    outer = [arc_point(from_t + (to_t - from_t) * i / 60) for i in range(61)]
                    centre = (mid_x, apex + radius)
                    inner = []
                    for x, y in reversed(outer):
                        dx, dy = x - centre[0], y - centre[1]
                        length = max(0.0001, math.hypot(dx, dy))
                        k = (length - thickness) / length
                        inner.append((centre[0] + dx * k, centre[1] + dy * k))
                    pts = outer + inner
                    return "M " + " L ".join(f"{x:g} {y:g}" for x, y in pts) + " Z"


                def arc_path(from_t, to_t):
                    pts = [arc_point(from_t + (to_t - from_t) * i / 96) for i in range(97)]
                    return "M " + " L ".join(f"{x:g} {y:g}" for x, y in pts)

                # **the plan's colour** — the one orange the plan, its sheet and its planet share (D-213)
                red = token(tokens, "color.sheetPlan", "#DBAD8B")
                sun_colour = planet
                if wide:
                    # a quarter of the saturation out of the sun's half
                    sat = float(token(tokens, "arc.sunSaturation", 0.75))
                    h = sun_colour.lstrip("#")
                    rr, gg, bb = (int(h[i:i+2], 16) / 255 for i in (0, 2, 4))
                    hh, ll, ss = colorsys.rgb_to_hls(rr, gg, bb)
                    rr, gg, bb = colorsys.hls_to_rgb(hh, ll, ss * sat)
                    sun_colour = '#%02X%02X%02X' % tuple(round(c * 255) for c in (rr, gg, bb))

                    # **Two shafts of light, each with a direction** (D-214). A blur spreads every way at
                    # once — which is how the earlier glow reached the side of the page — so the light is
                    # now a band extruded from the segment toward its target, filled with a gradient
                    # along that axis: one long, aimed at the `W`; one short and strong, aimed at the
                    # planet it is bound to.
                    top_air = token(tokens, "chrome.topAir", 64)
                    # the W's own centre, in the page's coordinates — not its distance below the apex,
                    # which is a *frame* measurement and stopped the light short of the dub (D-215)
                    dub_up = top_air + dub_h / 2
                    target_in = (mid_x, down(dub_up))

                    orbit = token(tokens, "planet.orbit.radius", 130)
                    angle = float(token(tokens, "planet.orbit.angle", 35)) * math.pi / 180
                    aspect = float(token(tokens, "orbit.aspect", 0.42))
                    tilt = float(token(tokens, "orbit.tilt", 18)) * math.pi / 180
                    lift = token(tokens, "chrome.systemLift", 120)
                    ox = orbit * math.cos(angle)
                    oy = -orbit * aspect * math.sin(angle)
                    sun_x = layout["elements"]["sun"]["x"]["centre"]
                    sun_y = down(layout["elements"]["sun"]["y"]["centre"]) - lift
                    target_out = (
                        sun_x + ox * math.cos(tilt) - oy * math.sin(tilt),
                        sun_y + ox * math.sin(tilt) + oy * math.cos(tilt),
                    )

                    seam_x = arc_point(share)[0]     # the one edge that stays sharp (D-216)

                    def shaft(target, reach, inset):
                        # `inset` moves the near edge to the band's own edge, so the band stays a band
                        pts = [(px, py + inset) for px, py in
                               (arc_point(share + (1 - share) * i / 24) for i in range(25))]
                        far = [(px + (target[0] - px) * reach, py + (target[1] - py) * reach)
                               for px, py in reversed(pts)]
                        poly = pts + far
                        return "M " + " L ".join(f"{x:g} {y:g}" for x, y in poly) + " Z"

                    reach_in = float(token(tokens, "arc.glow.reachIn", 0.92))
                    reach_out = float(token(tokens, "arc.glow.reachOut", 0.34))
                    a_in = float(token(tokens, "arc.glow.alphaIn", 0.95))
                    a_out = float(token(tokens, "arc.glow.alphaOut", 0.85))
                    body.append(
                        f'<defs>'
                        f'<linearGradient id="shaftin-{uid_arc}" gradientUnits="userSpaceOnUse" '
                        f'x1="{mid_x:g}" y1="{apex + radius + radius * math.sin(-math.pi / 2 + half):g}" '
                        f'x2="{target_in[0]:g}" y2="{target_in[1]:g}">'
                        + "".join(
                            f'<stop offset="{loc:g}" stop-color="{red}" stop-opacity="{a_in * share:g}"/>'
                            for loc, share in ((0, 1.0), (0.16, 0.78), (0.34, 0.56),
                                               (0.54, 0.34), (0.78, 0.14), (1, 0.0))
                        )
                        + '</linearGradient>'
                        f'<linearGradient id="shaftout-{uid_arc}" gradientUnits="userSpaceOnUse" '
                        f'x1="{target_out[0]:g}" y1="{target_out[1]:g}" '
                        f'x2="{mid_x:g}" y2="{apex + sagitta:g}">'
                        + "".join(
                            f'<stop offset="{1 - loc:g}" stop-color="{red}" stop-opacity="{a_out * share:g}"/>'
                            for loc, share in ((0, 1.0), (0.16, 0.78), (0.34, 0.56),
                                               (0.54, 0.34), (0.78, 0.14), (1, 0.0))
                        )
                        + '</linearGradient>'
                        # the band's own soft edge: no hard outline on the orange side (D-213)
                        f'<filter id="shaftsoft-{uid_arc}" x="-40%" y="-60%" width="180%" height="220%">'
                        f'<feGaussianBlur stdDeviation="{token(tokens, "arc.glow.outer", 6):g}"/></filter>'
                        f'<filter id="glowcore-{uid_arc}" x="-20%" y="-200%" width="140%" height="500%">'
                        f'<feGaussianBlur stdDeviation="{token(tokens, "arc.glow.outer", 6) / 2:g}"/></filter>'
                        f'<clipPath id="seamright-{uid_arc}"><rect x="{seam_x:g}" y="-1000" '
                        f'width="{canvas["width"] * 4:g}" height="{canvas["height"] * 4:g}"/></clipPath>'
                        f'</defs>'
                    )
                    body.append(
                        f'<path d="{shaft(target_in, reach_in, wide_width / 2)}" fill="url(#shaftin-{uid_arc})" '
                        f'filter="url(#shaftsoft-{uid_arc})" style="mix-blend-mode:screen" '
                        f'clip-path="url(#seamright-{uid_arc})"/>'
                        f'<path d="{shaft(target_out, reach_out, -wide_width / 2)}" fill="url(#shaftout-{uid_arc})" '
                        f'filter="url(#shaftsoft-{uid_arc})" style="mix-blend-mode:screen"/>'
                    )
                # the arc is a **band** on every screen that has one (D-220): hard at the outer edge,
                # blending away towards the inside, filled by a radial gradient centred on the arc's own
                # circle. One gradient per colour, in the page's coordinates.
                body.append(
                    f'<defs>'
                    f'<radialGradient id="bandblue-{uid_arc}" gradientUnits="userSpaceOnUse" '
                    f'cx="{mid_x:g}" cy="{apex + radius:g}" r="{radius:g}">'
                    f'<stop offset="{(radius - wide_width) / radius:g}" stop-color="{sun_colour}" stop-opacity="0"/>'
                    f'<stop offset="{(radius - wide_width * 0.55) / radius:g}" stop-color="{sun_colour}" stop-opacity="0.45"/>'
                    f'<stop offset="1" stop-color="{sun_colour}" stop-opacity="1"/></radialGradient>'
                    f'<radialGradient id="bandorange-{uid_arc}" gradientUnits="userSpaceOnUse" '
                    f'cx="{mid_x:g}" cy="{apex + radius:g}" r="{radius:g}">'
                    f'<stop offset="{(radius - wide_width) / radius:g}" stop-color="{red}" stop-opacity="0"/>'
                    f'<stop offset="{(radius - wide_width * 0.55) / radius:g}" stop-color="{red}" stop-opacity="0.45"/>'
                    f'<stop offset="1" stop-color="{red}" stop-opacity="1"/></radialGradient></defs>'
                )
                body.append(
                    f'<path d="{band_path(0, share, wide_width)}" '
                    f'fill="url(#bandblue-{uid_arc})"/>'
                )
                body.append(
                    f'<path d="{band_path(share, 1, wide_width)}" '
                    f'fill="url(#bandorange-{uid_arc})"/>'
                )
                notes.append(item[2] or "the arc · derived, not placed")
            elif kind == "born":
                # S6: the sun where it always is, and a planet orbiting it — near, never on top (D-169).
                # S7 draws the same thing **lifted** by `chrome.systemLift`, the sun, oval and planet
                # together, so the arc and the dub have room beneath (D-206).
                # The planet wears the System's own treatment: the same radial gradient every planet in
                # the System has, light from the upper left, falling to 55 % at the limb (D-200), and the
                # orbit it rides is drawn as the System draws its rings — a hairline in textFaint at 0.16.
                cx = layout["elements"]["sun"]["x"]["centre"]
                # **`lift` may carry an offset** (founder, 10 Dec): `lift` is the standard raise, and
                # `lift-40` puts the same System 40 pt lower — the whole group moves together, since the
                # sun, the orbit, the planet and everything hanging off them are placed from this one
                # number.
                raise_by = 0.0
                if item[1] and str(item[1]).startswith("lift"):
                    raise_by = token(tokens, "chrome.systemLift", 120)
                    tail = str(item[1])[4:]
                    if tail:
                        raise_by += float(tail)
                lift = raise_by
                cy = down(layout["elements"]["sun"]["y"]["centre"]) - lift
                born = token(tokens, "planet.born", 50)
                orbit = token(tokens, "planet.orbit.radius", 80)
                angle = float(token(tokens, "planet.orbit.angle", 35)) * math.pi / 180
                aspect = float(token(tokens, "orbit.aspect", 0.42))
                tilt = float(token(tokens, "orbit.tilt", 18)) * math.pi / 180
                # polar point on the oval, then the oval's own tilt — exactly what PlanetField does
                ox = orbit * math.cos(angle)
                oy = -orbit * aspect * math.sin(angle)
                px = cx + ox * math.cos(tilt) - oy * math.sin(tilt)
                py = cy + ox * math.sin(tilt) + oy * math.cos(tilt)
                # the planet is born in the colour S5b chose — the picker's red — so the plan that was
                # just made and the body that appears from it are visibly the same thing (D-203)
                born_colour = token(tokens, "color.sheetPlan", "#DBAD8B")   # the same orange as its sheet (D-213)
                # **the burst speaks in the planet's outline colour, not its body colour** (founder,
                # 10 Dec): the ring the body wears and the rays it throws are one colour, so a planet
                # coming apart reads as the same object in two states
                burst_colour = _mix(born_colour, "#2A0A0D", 0.33)
                uid = f"{beat_id}-born"             # unique per screen, as above (D-271)
                if beat_id in ("7A", "7B", "8A", "8B"):
                    act(0, 520, canvas["width"], 354, "swipe-up")
                act(px - 30, py - 30, 60, 60, "goto:11A")
                # **the planet is made the way the star is, harder** (founder, 10 Dec): the same three
                # gradients — a body with its light in a corner, a diagonal shade, and a second light in
                # the colour arriving from the opposite one — but taken much further toward black
                # (0.35 · 0.68 · 0.94 against the sun's 0.22 · 0.58 · 0.90) with a deeper shade (0.45 and
                # 0.85 against 0.28 and 0.66) and a brighter second light. The planet is the object you
                # throw at, so it must read as a body at 50 pt across, not as a dot.
                body.append(_sun_orb(uid, planet, cx, cy, avatar * 1.35 / 2))
                body.append(
                    f'<ellipse cx="{cx}" cy="{cy:g}" rx="{orbit:g}" ry="{orbit * aspect:g}" fill="none" '
                    f'stroke="{faint}" stroke-opacity="0.16" stroke-width="1" '
                    f'transform="rotate({math.degrees(tilt):g} {cx} {cy:g})"/>'
                )
                if item[1] == "vanish":
                    # the planet is going: **straight rays pointing at the middle**, in its own orange
                    # (D-230) — the Walmart-spark arrangement, from a hole where the body was
                    rays = int(token(tokens, "vanish.rays", 6))
                    inner = born / 2 * float(token(tokens, "vanish.inner", 0.40))
                    length = born / 2 * float(token(tokens, "vanish.length", 0.80))
                    weight = token(tokens, "vanish.width", 2.5)
                    turn = float(token(tokens, "vanish.turn", 0))
                    # the middle keeps its rings, inside the rays (D-231)
                    rings = int(token(tokens, "vanish.rings", 2))
                    ring_inner = born / 2 * float(token(tokens, "vanish.ringInner", 0.16))
                    ring_step = born / 2 * float(token(tokens, "vanish.ringStep", 0.14))
                    ring_arc = float(token(tokens, "vanish.ringArc", 0.70))
                    ring_turn = float(token(tokens, "vanish.ringTurn", 52))
                    for i in range(rings):
                        rr = ring_inner + ring_step * i
                        dash = 2 * math.pi * rr * ring_arc
                        body.append(
                            f'<circle cx="{px:g}" cy="{py:g}" r="{rr:g}" fill="none" '
                            f'stroke="{burst_colour}" stroke-width="{weight:g}" stroke-linecap="round" '
                            f'stroke-dasharray="{dash:g} {2 * math.pi * rr * 2:g}" '
                            f'transform="rotate({ring_turn * i:g} {px:g} {py:g})"/>'
                        )
                    for i in range(rays):
                        body.append(
                            f'<line x1="{px:g}" y1="{py - inner:g}" x2="{px:g}" y2="{py - inner - length:g}" '
                            f'stroke="{burst_colour}" stroke-width="{weight:g}" stroke-linecap="round" '
                            f'transform="rotate({turn + 360 / rays * i:g} {px:g} {py:g})"/>'
                        )
                else:
                    # **darker again, and lit from three sides of its own** (founder, 10 Dec): each
                    # planet draws its angles from its own figure id, so no two are lit alike and none
                    # of them changes when the page is rebuilt
                    pkey = f"{uid}-planet"
                    body.append(_orb(pkey, born_colour, px, py, born / 2, "planet",
                                     0.15, 0.72, 0.94, (0.1, 0.55, 0.9),
                                     [(_side_light(pkey, 0), 0.62),
                                      (_side_light(pkey, 1), 0.34),
                                      (_side_light(pkey, 2), 0.18)], fast=True, ring_a=0.33,
                                     # **it fades to a very dark red, not to black** (founder, 10 Dec), and
                                     # the orange lasts longer on the way: the body holds its colour to 34 %
                                     # of the radius, then turns, reaching the dark end at 86 %
                                     rim_target="#2A0A0D", body_at=(0.34, 0.86)))
                # the note belongs to its own item. Appending a sentence here put "styled as the
                # System's planets are" on the one screen whose planet is not (11A).
                notes.append(item[2] or "")
            elif kind == "drop":
                # A teardrop on a body: a share of that body's diameter long, its centre `drop.inset` of
                # the radius out at `drop.angle`, turned `drop.turn` clockwise (D-217…D-219). The planet's
                # is maroon and the sun's dark blue.
                on_sun = item[1] == "sun"
                length = token(tokens, "planet.born", 50) * float(token(tokens, "drop.share", 0.40))
                width = length * float(token(tokens, "drop.aspect", 0.62))
                maroon = token(tokens, "color.drop", "#6E2F3D")
                cx = layout["elements"]["sun"]["x"]["centre"]
                # the body the drop sits on is in its **own** place: S7c is not lifted, so nothing here
                # subtracts the lift — the planet's centre is the sun's, and the oval's point off it
                cy = down(layout["elements"]["sun"]["y"]["centre"])
                if on_sun:
                    body_d = avatar * 1.35
                    # measured against the planet's diameter, so the same mark stays small on the sun
                    length = (token(tokens, "planet.born", 50)
                              * float(token(tokens, "drop.share", 0.40))
                              * float(token(tokens, "drop.sunScale", 0.70)))
                    width = length * float(token(tokens, "drop.aspect", 0.62))
                    maroon = token(tokens, "color.dropSun", "#2F3A66")
                    pcx, pcy = cx, down(layout["elements"]["sun"]["y"]["centre"])
                else:
                    orbit = token(tokens, "planet.orbit.radius", 130)
                    angle = float(token(tokens, "planet.orbit.angle", 35)) * math.pi / 180
                    aspect = float(token(tokens, "orbit.aspect", 0.42))
                    tilt = float(token(tokens, "orbit.tilt", 18)) * math.pi / 180
                    ox = orbit * math.cos(angle)
                    oy = -orbit * aspect * math.sin(angle)
                    # the planet's centre, then out along `drop.angle` by `drop.inset` of its radius — just
                    # inside the rim, at its top right (D-218)
                    pcx = cx + ox * math.cos(tilt) - oy * math.sin(tilt)
                    pcy = cy + ox * math.sin(tilt) + oy * math.cos(tilt)
                    body_d = token(tokens, "planet.born", 50)
                reach = body_d / 2 * float(token(tokens, "drop.inset", 0.88))
                heading = float(token(tokens, "drop.angle", 45)) * math.pi / 180
                px = pcx + reach * math.cos(heading)
                py = pcy - reach * math.sin(heading)
                half_w = width / 2
                top = py - length / 2
                belly = top + length - half_w
                turn = float(token(tokens, "drop.turn", 200))
                body.append(
                    f'<g transform="rotate({turn:g} {px:g} {py:g})">'
                    f'<path d="M {px:g} {top:g} '
                    f'C {px - half_w * 0.6:g} {top + length * 0.30:g} {px - half_w:g} {top + (belly - top) * 0.55:g} '
                    f'{px - half_w:g} {belly:g} '
                    f'A {half_w:g} {half_w:g} 0 0 0 {px + half_w:g} {belly:g} '
                    f'C {px + half_w:g} {top + (belly - top) * 0.55:g} {px + half_w * 0.6:g} {top + length * 0.30:g} '
                    f'{px:g} {top:g} Z" fill="{maroon}"/></g>'
                )
                notes.append(item[2] or "")
            elif kind == "marker":
                # nothing drawn: a beat that has no placed elements is simply the screen (D-160)
                notes.append(item[2] or "")

        # whole-screen gestures and simple hand-offs, attached by beat
        if beat_id == "0A":
            act(0, 0, 402, 874, "goto:1A")
        elif beat_id == "3A":
            act(0, 0, 402, 874, "goto:3B")
        elif beat_id == "3B":
            act(0, 0, 402, 874, "goto:3C")
        elif beat_id == "4A":
            act(0, 0, 402, 874, "goto:5A")
        elif beat_id == "5A":
            act(0, 0, 402, 520, "goto:6A")
            act(0, 520, 402, 354, "goto:5B")
        elif beat_id == "5B":
            act(0, 0, 402, 470, "goto:5A")
            act(0, 470, 402, 404, "goto:6A")
        elif beat_id == "6C":
            act(0, 0, 402, 874, "goto:6D")
        elif beat_id == "6E":
            act(0, 0, 402, 874, "goto:6F")
        elif beat_id == "7C":
            act(0, 0, 402, 874, "goto:12A")
        elif beat_id == "9A":
            act(0, 0, 402, 874, "goto:10A")
        elif beat_id == "10A":
            act(0, 0, 402, 874, "goto:12A")
        elif beat_id in ("11A", "11B"):
            act(0, 0, 402, 874, "goto:12A")
        elif beat_id == "13A":
            act(0, 0, 402, 260, "goto:12A")
            act(0, 520, 402, 354, "goto:6A")

        # the ruler cells are filled by the script, so one markup serves both grids
        panel = (
            f'<figure data-beat="{beat_id}">'
            f'<div class="shot">'
            f'<div class="rt"></div><div class="rl"></div>'
            f'<div class="panel"><svg width="{canvas["width"]}" height="{canvas["height"]}" '
            f'viewBox="0 0 {canvas["width"]} {canvas["height"]}">'
            f'<rect width="100%" height="100%" fill="{base}"/>'
            + "".join(body) +
            f'</svg><div class="grid"></div>'
            f'<div class="origin" style="top:{down(0)}px"></div>'
            + "".join(buttons) + "".join(acts) + "".join(texts) + '</div></div>'
            # the caption is the screen's name and where each part of it comes from — a copy slot or a
            # manifest element — and nothing else. The internal beat names (`premise`, `dubFirst`) and
            # the frame notes (`the star`) were invented summaries that added no fact to the drawing.
            f'<figcaption><b>Screen {beat_id}</b>'
            f'{"<br>" if notes else ""}{"<br>".join(html.escape(n) for n in notes)}</figcaption>'
            f'</figure>'
        )
        figures[beat_id] = panel
        # **a row is a frame, not list order** (founder, 15 Dec): a variant joins the row of its own
        # number wherever it sits in `BEATS`. It used to join whatever sat last, so the frame-6 panels
        # appended after `13A` were swallowed by `13A`'s row and vanished from beside `6A` — the
        # "variants on s6 disappear" fault.
        m = re.match(r"(\d+)([A-Z])", beat_id)
        frame, letter = m.group(1), m.group(2)
        if letter == "A" or frame not in rows_by_frame:
            row = {"id": beat_id if letter == "A" else None, "panels": []}
            rows_by_frame[frame] = row
            panels.append(row)
        rows_by_frame[frame]["panels"].append(panel)

    unstaged = (
        "Not drawn, by design: the star field, the sheet's stack, and every blur. "
        "They are derived or chrome, and the render is their truth."
        if not missing else
        "Missing from the data: " + html.escape(", ".join(missing))
    )

    OUT.parent.mkdir(parents=True, exist_ok=True)
    page = PAGE.format(
            tint=tint,
            ctrl=ctrl,
            ctrl_on=ctrl_on,
            ctrlfill=ctrl_fill,
            stroke=stroke,
            base=base,
            panels="\n".join(_row_html(row) for row in panels),
            unstaged=unstaged,
            w=int(canvas["width"]),
            h=int(canvas["height"]),
            foot=int(canvas["foot"]),
            # one set of metrics for every pill and every cluster in the document
            pillh=token(tokens, "chrome.button.height", 44),
            pillpad=token(tokens, "chrome.pill.padX", 18),
            pillgap=token(tokens, "chrome.swatch.gap", 16),
            bodypx=token(tokens, "type.size.statement.size", 22),
            bodylead=token(tokens, "type.size.statement.size", 22) * 1.41,
            inkcol=token(tokens, "color.sheetInk", "#5E6B77"),
            # derived, not a token: the control is the box's content width, so it cannot drift from
            # the margin it is meant to match
            # the rail's width: the box less both margins, which are no longer equal
            segw=token(tokens, "chrome.field.panelWidth", 320)
                 - token(tokens, "chrome.field.margin", 32)
                 - token(tokens, "chrome.field.marginRight", 40),
            pillr=token(tokens, "chrome.button.height", 44) / 2,
            halfsep=token(tokens, "chrome.separator.width", 0.5) / 2,
            sep=token(tokens, "chrome.separator.width", 0.5),
        )

    # **the canvas and the rows are two views of one manifest** (D-251). The figures are already
    # built above; the graph only places them and draws the links, so the two views cannot disagree
    # about what a screen contains — and `V` switches between them.
    if GRAPH.exists():
        graph = json.loads(GRAPH.read_text())
        gbody, gcss, gjs = graphview.layer(figures, canvas, graph)
        page = (page
                .replace("<!--GRAPHSTYLE-->", gcss)
                .replace("<!--GRAPHBODY-->", gbody)
                .replace("<!--GRAPHJS-->", gjs)
                .replace('<body data-grid="off">',
                         '<body data-grid="off" data-view="graph">'))
    OUT.write_text(page)

    # ---- the interactive prototype: samples/ghost/move.html -------------------------------------
    # **the sheet as the app would move** (founder, 15 Dec): one 402 × 874 screen at a time, and the
    # controls that change screen carry you to the right one, following `design/graph.json`'s edges.
    # Scrollers, sliders and toggles stay static — this is a skeleton of the way the app moves, not
    # a working app. Hotspots are transparent; hover shows a faint outline so a route can be found.
    move_css = re.search(r"<style>(.*?)</style>", page, re.S).group(1)
    # **the tab bar's targets come from the graph's own `tabbar` map** — one home for them, so the
    # canvas and the moving view cannot disagree about where a tab leads
    tabmap = (graph.get("tabbar") if GRAPH.exists() else None) or {
        "calendar": "15A", "plans": "14A", "system": "12A", "shop": "17A"}
    def tabs():
        out = []
        for name, i in (("calendar", 0), ("plans", 1), ("system", 2), ("shop", 3)):
            if tabmap.get(name):
                out.append((int(i * 80.4), 756, 81, 118, tabmap[name]))
        return out
    def pan(pairs):
        return [(40, y, 322, h, to) for (y, h, to) in pairs]
    unk = "0A"
    hot = {
        "0A": [(0, 0, 402, 874, "1A")],
        "1A": [(230, 628, 132, 64, "2A")],
        "2A": [(230, 628, 132, 64, "3A")],
        "3A": [(0, 0, 402, 874, "3B")],
        "3B": [(0, 0, 402, 874, "3C")],
        "3C": [(230, 628, 132, 64, "4A")],
        "4A": [(0, 0, 402, 874, "5A")],
        # 5A: the top of Gen's screen -> the plan sheet; the bottom (the prompt) -> text entry 5B
        "5A": [(0, 0, 402, 520, "6A"), (0, 520, 402, 354, "5B")],
        "5B": [(0, 0, 402, 470, "5A"), (0, 470, 402, 404, "6A")],
        # **the sheet's Time? row opens whichever time panel the current choice calls for**:
        # the three entries over the same row are the one-time, due-off and repeat panels; the
        # click handler normalises the target from the chosen mode and due toggle (a repeat goal,
        # a due date left off), so the edge is recorded for each state (D-422).
        "6A": [(0, 650, 402, 150, "7A"), (40, 194, 322, 80, "6Q"),
               (40, 274, 322, 80, "6I"), (40, 274, 322, 80, "6H"), (40, 274, 322, 80, "6M"),
               (40, 354, 322, 80, "6G"), (40, 450, 322, 60, "6E"),
               (40, 515, 322, 70, "6C")],
        "6B": [(0, 650, 402, 150, "7A"), (40, 194, 322, 80, "6Q"),
               (40, 274, 322, 80, "6I"), (40, 274, 322, 80, "6H"), (40, 274, 322, 80, "6M"),
               (40, 354, 322, 80, "6G"), (40, 450, 322, 60, "6E"),
               (40, 515, 322, 70, "6C")],
        "6C": [(0, 0, 402, 874, "6D")],
        "6D": [(0, 650, 402, 150, "7A"), (40, 450, 322, 60, "6E")],
        "6E": [(0, 0, 402, 874, "6F")],
        "6F": [(0, 650, 402, 150, "7A")],
        "6G": [(0, 0, 402, 874, "6A")],
        "6H": [(0, 0, 402, 130, "6A"), (0, 540, 402, 334, "6A"), (200, 214, 124, 80, "6M"),
               (40, 294, 322, 80, "6T"), (60, 374, 280, 60, "6I"), (72, 434, 150, 60, "6J")],
        "6I": [(0, 0, 402, 130, "6A"), (0, 540, 402, 334, "6A"), (200, 214, 124, 80, "6M"),
               (40, 294, 322, 80, "6T"), (60, 374, 280, 60, "6H"), (72, 434, 130, 60, "6J"),
               (205, 434, 120, 60, "6K")],
        "6J": [(0, 520, 402, 354, "6A")],
        "6K": [(0, 560, 402, 314, "6A"), (0, 0, 402, 250, "6A")],
        # the one-time segment is the **left** half of the pill (one time | repeat), so its hotspot
        # sits on the left half; the two entries record both the due-on (6I) and due-off (6H) panels
        "6L": [(0, 0, 402, 130, "6A"), (0, 540, 402, 334, "6A"),
               (76, 214, 124, 80, "6I"), (76, 214, 124, 80, "6H"),
               (60, 294, 280, 80, "6M")],
        "6M": [(0, 0, 402, 130, "6A"), (0, 540, 402, 334, "6A"),
               (76, 214, 124, 80, "6I"), (76, 214, 124, 80, "6H"),
               (200, 294, 120, 80, "6L"), (60, 374, 280, 80, "6O"), (60, 454, 280, 80, "6N")],
        "6N": [(0, 0, 402, 250, "6A"), (0, 420, 402, 454, "6A"), (40, 254, 322, 80, "6M"),
               (40, 334, 322, 80, "6S")],
        "6O": [(0, 0, 402, 330, "6A"), (0, 420, 402, 454, "6A"), (225, 350, 95, 55, "6P")],
        "6P": [(0, 0, 402, 180, "6A"), (0, 520, 402, 354, "6A"),
               (40, 194, 322, 80, "6M"), (40, 274, 322, 80, "6M"), (40, 354, 322, 80, "6M"),
               (40, 434, 322, 80, "6M")],
        "6Q": [(0, 0, 402, 250, "6A"), (0, 430, 402, 444, "6A"), (40, 334, 322, 80, "6R")],
        "6R": [(0, 0, 402, 230, "6A"), (0, 480, 402, 394, "6A"),
               (40, 234, 322, 80, "6U"), (40, 314, 322, 80, "6U"), (40, 394, 322, 80, "6U")],
        "6U": [(0, 0, 402, 230, "6A"), (0, 480, 402, 394, "6A"), (40, 394, 322, 80, "6W"),
               (60, 314, 240, 80, "6Q")],
        "6V": [(0, 0, 402, 190, "6A"), (0, 520, 402, 354, "6A"), (40, 434, 322, 80, "6X"),
               (60, 354, 240, 80, "6U")],
        "6Y": [(0, 0, 402, 190, "6A"), (0, 520, 402, 354, "6A"), (60, 434, 240, 80, "6V")],
        "6W": [(0, 0, 402, 230, "6A"), (0, 480, 402, 394, "6A"),
               (40, 234, 322, 80, "6V"), (40, 314, 322, 80, "6V"), (40, 394, 322, 80, "6V")],
        "6X": [(0, 0, 402, 230, "6A"), (0, 480, 402, 394, "6A"),
               (40, 234, 322, 80, "6Y"), (40, 314, 322, 80, "6Y"), (40, 394, 322, 80, "6Y")],
        "6S": [(0, 0, 402, 874, "6M")],
        # duration options return to the time panel they were opened from: due-off (`6H`) or
        # due-on (`6I`); both edges are recorded and the JS chooses from the history
        "6T": [(0, 0, 402, 130, "6A"), (0, 540, 402, 334, "6A"),
               (40, 134, 322, 80, "6H"), (40, 214, 322, 80, "6I"), (40, 294, 322, 80, "6I"),
               (40, 374, 322, 80, "6I"), (40, 454, 322, 80, "6I")],
        # the System screens: only a swipe up from the bottom advances; the planet opens the card;
        # the sun does nothing (D-88); the gen mark at the top opens 5A
        "7A": [(0, 520, 402, 354, "8A"), (278, 266, 68, 68, "11A")],
        "7B": [(0, 520, 402, 354, "8A"), (278, 226, 68, 68, "11A")],
        "8A": [(0, 520, 402, 354, "8B"), (278, 146, 68, 68, "11A")],
        "8B": [(0, 520, 402, 354, "8C"), (278, 146, 68, 68, "11A")],
        "8C": [(230, 628, 132, 64, "7C"), (278, 146, 68, 68, "11A")],
        "7C": [(0, 0, 402, 874, "12A")],
        "9A": [(0, 0, 402, 874, "10A")],
        "10A": [(0, 0, 402, 874, "12A")],
        "11A": [(0, 0, 402, 874, "12A")],
        "11B": [(0, 0, 402, 874, "12A")],
        "12A": tabs() + [(150, 16, 112, 48, "5A"), (278, 266, 68, 68, "11A")],
        "13A": tabs() + [(0, 520, 402, 354, "6A"), (0, 0, 402, 260, "12A")],
        "14A": tabs() + [(246, 46, 118, 50, "6A"), (0, 134, 402, 80, "14B"), (0, 214, 402, 80, "14B")],
        "14B": tabs() + [(255, 48, 106, 48, "14C"), (30, 48, 60, 60, "14A")],
        "14C": tabs() + [(30, 48, 60, 60, "14B"), (0, 472, 402, 80, "18A")],
        "15A": tabs() + [(0, 150, 402, 340, "15B")],
        "15B": tabs() + [(40, 46, 180, 50, "15A"), (0, 600, 402, 150, "15C")],
        "15C": tabs() + [(0, 0, 402, 700, "6A"), (40, 46, 180, 50, "15A")],
        "15D": tabs() + [(64, 480, 128, 44, "15B"), (208, 480, 128, 44, "15B")],
        "15E": tabs() + [(64, 480, 128, 44, "15B"), (208, 480, 128, 44, "15B")],
        "15F": tabs() + [(64, 480, 128, 44, "15A"), (208, 480, 128, 44, "15A")],
        "16A": tabs(),
        "16B": tabs() + [(278, 266, 68, 68, "11A")],
        "16C": tabs() + [(0, 150, 402, 340, "15B")],
        "16D": tabs() + [(40, 46, 180, 50, "15A")],
        "17A": tabs(),
        "17B": tabs(),
        "17C": tabs(),
        "18A": [(30, 48, 60, 60, "14C")],
        "18B": [(30, 48, 60, 60, "14C")],
    }
    import json as _json
    move_sections, move_names = [], []
    for beat_id, fig in figures.items():
        move_sections.append(f'<section class="screen" data-id="{beat_id}">{fig}</section>')
        move_names.append(beat_id)
    MOVE_JS = r'''
const HOT = __HOT__;
const stage = document.getElementById("stage");
const nameEl = document.getElementById("hname");
const SWATCHES = ["#DBAD8B","#6196BD","#4C9690","#50976F","#88A85D","#8F75B6","#B0739E","#B9687B","#CE956C","#C38A50"];
const SWATCH_POS = [[162,127],[194,127],[226,127],[258,127],[290,127],[146,161],[178,161],[210,161],[242,161],[274,161]];
const PANELS = ["6G","6H","6I","6J","6K","6L","6M","6N","6O","6P","6Q","6R","6S","6T","6U","6V","6Y","6W","6X"];
let stack = [];
let current = "0A";
const GORDER = ["camera", "comment", "score"];
// **one declarative home for every choice the flow remembers** (D-422): the colour, gates,
// penalty, goal unit, duration, time mode, due-date toggle and custom-penalty switches. Every
// screen's controls are derived from this object by `applyChoices()`, so an option chosen in a
// sub-sub-menu is shown on whichever button or section it belongs to.
const DEFAULTS = {
  colour: null,               // the chosen swatch colour, null until a swatch is picked
  gates: [],                  // the gates chosen so far, in order
  penalty: "all lost",
  goalUnit: "week",
  duration: "30 min",
  timeMode: "one time",       // "one time" | "repeat"
  dueOn: true,                // the one-time panel's due-date toggle
  customDay: false,           // 6S: day(s) missed lost
  customPct: true,            // 6S: % points lost
};
let state = {...DEFAULTS, gates: []};
function resetChoices(){ state = {...DEFAULTS, gates: []}; }

// ---- colour: the chosen swatch replaces the orange the frame-6 drawings were made in ----
const ORG = [0xDB, 0xAD, 0x8B];
const TARGETS = [[0, 0, 0], [0x2A, 0x0A, 0x0D], [0x30, 0x26, 0x1F]];
const hex2 = h => [parseInt(h.slice(1,3),16), parseInt(h.slice(3,5),16), parseInt(h.slice(5,7),16)];
const toHex = (r,g,b) => "#" + [r,g,b].map(v => Math.max(0, Math.min(255, Math.round(v))).toString(16).padStart(2,"0")).join("").toUpperCase();
function mapColour(hex){
  if (!state.colour) return hex;
  const c = hex2(hex), ch = hex2(state.colour);
  const rr = [c[0]/ORG[0], c[1]/ORG[1], c[2]/ORG[2]];
  const spread = Math.max(...rr) - Math.min(...rr);
  if (spread < 0.055 && Math.max(...rr) <= 1.06) {
    const s = (rr[0]+rr[1]+rr[2]) / 3;
    return toHex(ch[0]*s, ch[1]*s, ch[2]*s);
  }
  for (const T of TARGETS) {
    const d = [T[0]-ORG[0], T[1]-ORG[1], T[2]-ORG[2]];
    const den = d[0]*d[0] + d[1]*d[1] + d[2]*d[2];
    let a = ((c[0]-ORG[0])*d[0] + (c[1]-ORG[1])*d[1] + (c[2]-ORG[2])*d[2]) / den;
    a = Math.max(0, Math.min(1, a));
    const p = [ORG[0]+d[0]*a, ORG[1]+d[1]*a, ORG[2]+d[2]*a];
    if (Math.max(Math.abs(p[0]-c[0]), Math.abs(p[1]-c[1]), Math.abs(p[2]-c[2])) <= 2.5) {
      return toHex(ch[0] + (T[0]-ch[0])*a, ch[1] + (T[1]-ch[1])*a, ch[2] + (T[2]-ch[2])*a);
    }
  }
  return hex;
}
// store each element's original colour values once, then re-derive from them on every change
function recolourNode(el){
  if (!el.getAttribute) return;
  if (el.tagName === "circle" && el.getAttribute("r") === "14") return;  // the swatch discs keep their colours
  for (const attr of ["fill", "stroke", "stop-color"]) {
    const v = el.getAttribute(attr);
    if (v && /^#[0-9a-fA-F]{6}$/.test(v)) {
      const key = "data-orig-" + attr;
      if (!el.getAttribute(key)) el.setAttribute(key, v);
      el.setAttribute(attr, mapColour(el.getAttribute(key)));
    }
  }
  const st = el.getAttribute("style");
  if (st && st.includes("#")) {
    if (!el.getAttribute("data-orig-style")) el.setAttribute("data-orig-style", st);
    el.setAttribute("style", el.getAttribute("data-orig-style").replace(/#[0-9a-fA-F]{6}/g, c => mapColour(c)));
  }
}
function chooseColour(c){
  state.colour = c;
  applyChoices();
  if (current === "6A") show("6B", true);
}
// **the single sync**: every state value is written back to every control that displays it.
function applyChoices(){
  // ---- colour: the chosen swatch replaces the orange the frame-6 drawings were made in ----
  stage.querySelectorAll("svg *, .panel *").forEach(recolourNode);
  // the selection ring follows the chosen swatch on 6A and 6B
  const idx = state.colour ? SWATCHES.indexOf(state.colour) : (current === "6A" ? 0 : 8);
  for (const sid of ["6A", "6B"]) {
    const sc = document.querySelector(`.screen[data-id="${sid}"]`);
    if (!sc) continue;
    const ring = sc.querySelector('circle[r="18"]');
    if (ring && idx >= 0) { ring.setAttribute("cx", SWATCH_POS[idx][0]); ring.setAttribute("cy", SWATCH_POS[idx][1]); }
  }
  // ---- repeat panel 6M: Penalty and Goal rows carry the chosen values ----
  const s6M = document.querySelector('.screen[data-id="6M"]');
  if (s6M) {
    s6M.querySelectorAll(".prow").forEach(row => {
      const lab = row.querySelector(".lab, .lab-left");
      if (!lab) return;
      const t = lab.textContent.trim();
      if (t.startsWith("Penalty")) {
        const v = row.querySelector(".pills .muted");
        if (v) v.textContent = state.penalty + " ▾";
      }
      if (t.startsWith("Goal")) {
        const u = row.querySelector('[data-role="goal-unit"]');
        if (u) u.textContent = state.goalUnit;
      }
    });
  }
  // ---- goal panel 6O: its period button shows the chosen unit ----
  const s6O = document.querySelector('.screen[data-id="6O"]');
  if (s6O) {
    const u = s6O.querySelector('[data-role="goal-unit-btn"]');
    if (u) u.textContent = state.goalUnit + " ▾";
  }
  // ---- option menus mark the value in force dark: 6P units, 6T durations, 6N penalties ----
  for (const [sid, chosen] of [["6P", state.goalUnit], ["6T", state.duration], ["6N", state.penalty]]) {
    const sc = document.querySelector(`.screen[data-id="${sid}"]`);
    if (!sc) continue;
    sc.querySelectorAll(".prow .opt-centre").forEach(sp => {
      sp.classList.toggle("off", sp.textContent.trim() === chosen);
    });
  }
  // ---- the Duration row on both time panels reflects the chosen duration ----
  document.querySelectorAll('.screen [data-role="duration"]').forEach(sp => {
    sp.textContent = state.duration;
  });
  // ---- custom penalty 6S: its two switches reflect their own state ----
  const s6S = document.querySelector('.screen[data-id="6S"]');
  if (s6S) {
    const sws = [...s6S.querySelectorAll(".prow")]
      .filter(r => r.querySelector(".lab-left") && r.querySelector(".sw"))
      .map(r => r.querySelector(".sw"));
    if (sws[0]) sws[0].classList.toggle("on", state.customDay);
    if (sws[1]) sws[1].classList.toggle("on", state.customPct);
  }
  // ---- gate panel: chosen words on 6U/6V/6Y, darkened used options on 6R/6W/6X ----
  for (const [sid, n] of [["6U", 1], ["6V", 2], ["6Y", 3]]) {
    const sc = document.querySelector(`.screen[data-id="${sid}"]`);
    if (!sc) continue;
    sc.querySelectorAll(".pill.fill:not(.muted) span").forEach((sp, i) => { sp.textContent = state.gates[i] || GORDER[i]; });
  }
  for (const sid of ["6R", "6W", "6X"]) {
    const sc = document.querySelector(`.screen[data-id="${sid}"]`);
    if (!sc) continue;
    const spans = [...sc.querySelectorAll(".prow span")].filter(sp => sp.className.includes("opt-line"));
    spans.forEach((sp, i) => {
      const w = GORDER[i];
      sp.textContent = w;
      sp.className = state.gates.includes(w) ? "opt-line off" : "opt-line";
    });
  }
  // ---- the sheet itself (6A…6F) and its blurred copy behind every panel: Gate? carries the
  // chosen gate word(s), Time? the chosen mode ----
  for (const sc of stage.querySelectorAll(".screen")) {
    sc.querySelectorAll(".prow").forEach(row => {
      const lab = row.querySelector(".lab");
      if (!lab) return;
      const t = lab.textContent.trim();
      if (t === "Gate?") {
        const val = row.querySelector(".muted");
        if (val) {
          val.textContent = state.gates.length ? state.gates.join(" ") : "select";
          // three gate words need the smaller type to sit inside the row's 80 pt
          val.style.fontSize = state.gates.length >= 3 ? "17px" : "";
          val.style.lineHeight = state.gates.length >= 3 ? "23px" : "";
        }
      } else if (t === "Time?") {
        const val = row.querySelector(".muted");
        if (val) val.textContent = state.timeMode;
      }
    });
  }
}

function show(id, push){
  if (!document.querySelector(`.screen[data-id="${id}"]`)) return;
  const cur = document.querySelector(".screen.on");
  if (push && cur) stack.push(cur.dataset.id);
  document.querySelectorAll(".screen").forEach(s => s.classList.toggle("on", s.dataset.id === id));
  current = id;
  nameEl.textContent = id;
  paintHot(id); syncBack(); applyChoices();
}
function hot(x, y, w, h, title, fn){
  const sc = document.querySelector(".screen.on");
  const d = document.createElement("div");
  d.className = "hot";
  d.style.left = x + "px"; d.style.top = y + "px";
  d.style.width = w + "px"; d.style.height = h + "px";
  d.title = title;
  d.addEventListener("click", ev => { ev.stopPropagation(); fn(); });
  sc.appendChild(d);
}
function paintHot(id){
  stage.querySelectorAll(".hot").forEach(h => h.remove());
  const sc = document.querySelector(`.screen[data-id="${id}"]`);
  if (!sc) return;
  (HOT[id] || []).forEach(([x,y,w,h,to]) => {
    const d = document.createElement("div");
    d.className = "hot";
    d.style.left = x + "px"; d.style.top = y + "px";
    d.style.width = w + "px"; d.style.height = h + "px";
    d.title = "→ " + to;
    d.addEventListener("click", ev => {
      ev.stopPropagation();
      let target = to;
      // ---- the time segment, the sheet's Time? row and the due-date toggle keep state in step ----
      // repeat half of the segment (6H/6I) sets repeat and opens the repeat panel
      if (["6H","6I"].includes(current) && target === "6M") state.timeMode = "repeat";
      // one-time half (6L/6M) sets one time and returns to the one-time panel
      if (["6L","6M"].includes(current) && ["6H","6I"].includes(target)) state.timeMode = "one time";
      // the due-date toggle flips its state
      if (current === "6I" && target === "6H") state.dueOn = false;
      if (current === "6H" && target === "6I") state.dueOn = true;
      // the sheet's Time? row opens whichever time panel the remembered choices call for:
      // repeat -> 6M, one time with due off -> 6H, one time with due on -> 6I
      if (["6A","6B"].includes(current) && ["6H","6I","6M"].includes(target)) {
        target = state.timeMode === "repeat" ? "6M" : (state.dueOn ? "6I" : "6H");
      }
      // returning from the repeat panel to one time keeps the due-date toggle as it was
      if (["6L","6M"].includes(current) && ["6H","6I"].includes(target)) {
        target = state.timeMode === "repeat" ? "6M" : (state.dueOn ? "6I" : "6H");
      }
      // **the chosen colour stays durable through the creation flow**: once a swatch is picked,
      // closing a panel returns to 6B (the coloured sheet), never 6A
      if (state.colour && target === "6A" && PANELS.includes(current)) target = "6B";
      // starting afresh from outside the flow clears every choice
      if (!PANELS.includes(current) && target === "6A" && !["6A","6B"].includes(current)) resetChoices();
      // the ✕ on a chosen gate pill removes that gate and returns to the shorter panel
      if ((current === "6U" && target === "6Q") || (current === "6V" && target === "6U") ||
          (current === "6Y" && target === "6V")) {
        state.gates.pop();
      }
      if (current === "6N" && target === "6M") state.penalty = "all lost";
      if (current === "6S" && target === "6M") state.penalty = "custom";
      show(target, true);
    });
    sc.appendChild(d);
  });
  // **the unit options on 6P** choose the goal's unit and return to 6M (all four rows, including
  // the unit already in force, so choosing it still returns cleanly)
  if (id === "6P") {
    ["day", "week", "month", "year"].forEach((word, i) => {
      hot(40, 194 + i * 80, 322, 80, "choose unit " + word, () => {
        state.goalUnit = word; show("6M", true);
      });
    });
  }
  // **the duration options on 6T** set the Duration row and return to the panel they came from
  if (id === "6T") {
    const back = stack[stack.length - 1] === "6H" ? "6H" : "6I";   // 6H = due off, 6I = due on
    ["15 min", "30 min", "45 min", "1 hr", "2 hr"].forEach((word, i) => {
      hot(40, 134 + i * 80, 322, 80, "choose duration " + word, () => {
        state.duration = word; show(back, true);
      });
    });
  }
  // **the custom-penalty switches on 6S flip in place** (day(s) missed, % points lost)
  if (id === "6S") {
    const rows = [...sc.querySelectorAll(".prow")].filter(r => r.querySelector(".lab-left") && r.querySelector(".sw"));
    rows.forEach((row, i) => {
      const top = parseFloat(row.style.top) || (234 + i * 80);
      hot(40, top, 322, 80, i === 0 ? "toggle day(s) missed" : "toggle % points lost", () => {
        if (i === 0) state.customDay = !state.customDay; else state.customPct = !state.customPct;
        applyChoices();
      });
    });
  }
  // **the on-screen back chevron** at the top-left of every sub-menu returns to the previous screen
  if (PANELS.includes(id)) {
    hot(16, 22, 36, 48, "← back", goBack);
  }
  // the gate options: whichever is clicked goes into the panel and is marked dark on reopening
  const optTarget = { "6R": "6U", "6W": "6V", "6X": "6Y" }[id];
  if (optTarget) {
    GORDER.forEach((word, i) => {
      if (state.gates.includes(word)) return;
      hot(40, 234 + i * 80, 322, 80, "choose gate " + word, () => {
        state.gates.push(word);
        show(optTarget, true);
      });
    });
  }
  // the ten swatch discs are selectable on 6A and 6B
  if (id === "6A" || id === "6B") {
    SWATCHES.forEach((c, i) => {
      const [cx, cy] = SWATCH_POS[i];
      hot(cx - 17, cy - 17, 34, 34, "choose " + c, () => chooseColour(c));
    });
  }
}
const backBtn = document.getElementById("back");
function goBack(){ const prev = stack.pop(); if (prev) show(prev, false); syncBack(); }
function syncBack(){ backBtn.disabled = stack.length === 0; }
backBtn.addEventListener("click", goBack);
addEventListener("keydown", e => { if (e.key === "Escape" || e.key === "Backspace") { e.preventDefault(); goBack(); } });
show(new URLSearchParams(location.search).get("s") || "0A", false);
</script>'''
    move_html = (
        '<!doctype html><meta charset="utf-8"><title>planetc — moving view</title>'
        '<meta http-equiv="cache-control" content="no-store, no-cache, must-revalidate">'
        '<style>' + move_css +
        '\n body{margin:0;background:#08080C;color:#9C9CA8;'
        'font:13px/1.5 -apple-system,system-ui,"Segoe UI",sans-serif;'
        'display:flex;flex-direction:column;align-items:center;padding:16px 0 40px}'
        ' #hud{width:402px;display:flex;align-items:baseline;gap:12px;margin:0 0 12px;'
        'color:#6E6E7A} #hud b{color:#C9C9D2;font-weight:600}'
        ' #back,#home{position:fixed;top:68px;z-index:20;font:inherit;font-size:13px;'
        'color:#C9C9D2;background:#17171F;border:1px solid #2E2E3A;border-radius:16px;'
        'padding:8px 14px;cursor:pointer;text-decoration:none}'
        ' #back{right:calc(50% + 214px)} #home{right:calc(50% + 300px)}'
        ' #back:hover,#home:hover{background:#1F1F2A;border-color:#45455A}'
        ' #back:disabled{opacity:0.35;cursor:default}'
        ' #stage{position:relative;width:402px;height:874px;border-radius:11px;overflow:hidden;'
        'background:#000;box-shadow:0 0 0 1px #FFFFFF30,0 24px 80px #000}'
        ' .screen{display:none;position:absolute;inset:0;width:402px;height:874px}'
        ' .screen.on{display:block}'
        ' .screen figure{margin:0}'
        ' .screen .shot{display:block;position:relative;width:402px;height:874px}'
        ' .screen .rt,.screen .rl,.screen .grid,.screen .origin,.screen figcaption{display:none!important}'
        ' .screen .panel{position:relative;width:402px;height:874px;border-radius:0;overflow:hidden;'
        'background:#000;box-shadow:none}'
        ' .hot{position:absolute;z-index:5;cursor:pointer;border-radius:8px}'
        ' .hot:hover{background:transparent;outline:1px solid #FFFFFF26}'
        ' </style>'
        '<div id="hud"><b id="hname">0A</b><span id="hint">click through the app · hover shows the live areas</span></div>'
        '<div id="stage">' + "".join(move_sections) + '</div>'
        '<button id="back" title="back (Esc)">‹ back</button>' + \
        '<a id="home" href="/" title="the master sheet (localhost:8766)">⌂ base</a>'
        '<script>'
        + MOVE_JS.replace("__HOT__", _json.dumps(hot))
    )
    (OUT.parent / "move.html").write_text(move_html)
    # the figures for the semantic mockup generator (`scripts/mockup.py`, D-423)
    (OUT.parent / "figures.json").write_text(json.dumps(figures))

    if TOKEN_FALLBACKS:
        for path in dict.fromkeys(TOKEN_FALLBACKS):
            print(f"  TOKEN MISSING: {path} — fell back to a hard-coded value")

    print(f"paper: {len(panels)} beats → {OUT.relative_to(ROOT)}")
    if missing:
        for problem in missing:
            print(f"  note {problem}")
    print("open http://localhost:8766/samples/ghost/   (serve the repo root:)")
    print("  cd /home/jasper/projects/planetc && python3 -m http.server 8766 &")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
