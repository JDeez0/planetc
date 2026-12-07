#!/usr/bin/env python3
"""Generate the Swift token file and the values sheet from design/tokens.json.

    scripts/gen-tokens.py            write apps/ios/Sources/Design/Tokens.generated.swift
                                     and design-notes/values.md
    scripts/gen-tokens.py --check    verify design/tokens.md, the JSON and the generated
                                     Swift all agree; write nothing

The point of the indirection is that a value has exactly one machine home (the JSON) and one
human home (the Markdown table), and this script fails when they stop agreeing. Nothing in the
app may hard-code a number that is not generated here (design/tokens.md, rule 1).
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JSON_PATH = ROOT / "design/tokens.json"
MD_PATH = ROOT / "design/tokens.md"
SWIFT_PATH = ROOT / "apps/ios/Sources/Design/Tokens.generated.swift"
VALUES_PATH = ROOT / "design-notes/values.md"


# --- reading the JSON -------------------------------------------------------------------

def leaves(node, path=()):
    """Every token: (dotted path, $type, raw $value, status, session)."""
    out = []
    if isinstance(node, dict):
        if "$value" in node:
            ext = node.get("$extensions", {}).get("planetc", {})
            out.append(
                (
                    ".".join(path),
                    node.get("$type"),
                    node["$value"],
                    ext.get("status", "P"),
                    ext.get("session", "—"),
                )
            )
        for key, child in node.items():
            if key.startswith("$"):
                continue
            out.extend(leaves(child, path + (key,)))
    return out


def load():
    return json.loads(JSON_PATH.read_text())


def numbers(tokens, prefix):
    return {t[0][len(prefix):]: t[2] for t in tokens if t[0].startswith(prefix)}


def dimension(value):
    """A DTCG dimension or number to a bare CGFloat literal."""
    raw = value if not isinstance(value, dict) else value.get("value")
    text = f"{float(raw):.4f}".rstrip("0").rstrip(".")
    return "0" if text in ("-0", "") else text


def hex_of(value):
    text = value.lstrip("#")
    return int(text, 16)


def weight_literal(value):
    """A numeric weight to SwiftUI's named case, so the token never invents a weight."""
    names = {
        100: ".ultraLight",
        200: ".thin",
        300: ".light",
        400: ".regular",
        500: ".medium",
        600: ".semibold",
        700: ".bold",
        800: ".heavy",
        900: ".black",
    }
    weight = int(float(value))
    if weight not in names:
        raise SystemExit(
            f"tokens.json: weight {weight} is not one of SwiftUI's named weights "
            f"{sorted(names)} — pick the nearest rather than adding one"
        )
    return names[weight]


# --- emitting the Swift -----------------------------------------------------------------

def camel(key):
    """`button.height` -> `buttonHeight`, `topAir` -> `topAir`."""
    head, *rest = key.split(".")
    return head + "".join(word[:1].upper() + word[1:] for word in rest)


ENUMERATED = ("chrome.", "color.", "planet.")
NOT_ENUMERATED = ("color.sun.", "color.dim.")   # these belong to Sun and Dim


def planet_lines(tokens):
    """Every `planet.*` value, generated — the same rule as Chrome and Palette."""
    values = {key[len("planet."):]: value for key, _, value, _, _ in tokens if key.startswith("planet.")}
    lines = ["    enum Planet {"]
    for key in sorted(values):
        lines.append(f"        static let {camel(key)}: CGFloat = {dimension(values[key])}")
    lines.append("    }")
    return lines


def weight_lines(tokens):
    """Every `type.weight.*` value, generated — a weight added later cannot be dropped."""
    values = {key[len("type.weight."):]: value for key, _, value, _, _ in tokens
              if key.startswith("type.weight.")}
    return [f"            static let {camel(key)}: Font.Weight = {weight_literal(values[key])}"
            for key in sorted(values)]


def palette_values(tokens):
    """Every `color.*` value, except the sun's and the dim's, which have their own enums."""
    return {
        key[len("color."):]: value
        for key, _, value, _, _ in tokens
        if key.startswith("color.") and not key.startswith(NOT_ENUMERATED)
    }


def chrome_lines(tokens):
    """Every `chrome.*` value, generated — never a hand-written list.

    That list used to be written out by hand, and it silently dropped whatever came later:
    `chrome.button.height` was in the JSON, in the values sheet and in no Swift at all, so the app
    would have failed to compile and nothing here noticed. Enumerating the JSON cannot fall behind.
    `avatar.diameter` is chrome in use, so it rides along.
    """
    values = {key[len("chrome."):]: value for key, _, value, _, _ in tokens if key.startswith("chrome.")}
    values.update({key: value for key, _, value, _, _ in tokens if key.startswith("avatar.")})
    lines = ["    enum Chrome {"]
    for key in sorted(values):
        lines.append(f"        static let {camel(key)}: CGFloat = {dimension(values[key])}")
    lines.append("    }")
    return lines


def swift(tokens):
    by_path = {t[0]: t for t in tokens}

    steps = [
        ("body", "type.size.body"),
        ("statement", "type.size.statement"),
        ("wordmark", "type.size.wordmark"),
        ("counter", "type.size.counter"),
    ]

    lines = [
        "// Generated by scripts/gen-tokens.py from design/tokens.json.",
        "// Do not edit by hand. A value that is not here is not a token (design/tokens.md).",
        "import SwiftUI",
        "",
        "enum Tokens {",
        "    enum Palette {",
    ]
    for key, value in sorted(palette_values(tokens).items()):
        lines.append(f"        static let {camel(key)} = SwiftUI.Color(hex: 0x{hex_of(value):06X})")
    lines += [
        "        static let planets: [SwiftUI.Color] = [planet1, planet2, planet3, planet4, planet5]",
        "    }",
        "",
        "    /// The sun is the user's icon (D-119), so it has no colour of its own: it is drawn in",
        "    /// the colourway they picked. Only its geometry lives here.",
        "    enum Sun {",
        "        static let highlight = UnitPoint(",
        f"            x: {dimension(by_path['color.sun.highlight.x'][2])},",
        f"            y: {dimension(by_path['color.sun.highlight.y'][2])})",
        f"        static let diameter: CGFloat = {dimension(by_path['sun.diameter'][2])}",
        f"        /// the sun's centre, as a fraction of screen height: the upper third (DESCRIPTION §4b)",
        f"        static let y: CGFloat = {dimension(by_path['sun.y'][2])}",
        "    }",
        "",
        "    /// `saturate(s) brightness(b)`: SwiftUI's `.saturation()` matches the first;",
        "    /// the second is a multiply, so it is applied as `.colorMultiply(white: b)`.",
        "    enum Dim {",
        f"        static let saturation: Double = {dimension(by_path['color.dim.saturation'][2])}",
        f"        static let brightness: Double = {dimension(by_path['color.dim.brightness'][2])}",
        "    }",
        "",
        "    enum TypeScale {",
        "        struct Step: Sendable {",
        "            let size: CGFloat",
        "            let lineHeight: CGFloat",
        "            let tracking: CGFloat",
        "        }",
        "",
        f"        static let family = \"{by_path['type.family'][2]}\"",
        "",
        "        enum Weight {",
        *weight_lines(tokens),
        "        }",
        "",
    ]
    for name, path in steps:
        lines.append(
            f"        static let {name} = Step("
            f"size: {dimension(by_path[path + '.size'][2])}, "
            f"lineHeight: {dimension(by_path[path + '.lineHeight'][2])}, "
            f"tracking: {dimension(by_path[path + '.tracking'][2])})"
        )
    lines += [
        "    }",
        "",
            *planet_lines(tokens),
        "",
        "",
        "    enum Orbit {",
        f"        static let radiusInner: CGFloat = {dimension(by_path['orbit.radius.inner'][2])}",
        f"        static let radiusOuter: CGFloat = {dimension(by_path['orbit.radius.outer'][2])}",
        f"        static let scale: CGFloat = {dimension(by_path['orbit.scale'][2])}",
        f"        static let angleJitter: CGFloat = {dimension(by_path['orbit.angle.jitter'][2])}",
        f"        static let aspect: CGFloat = {dimension(by_path['orbit.aspect'][2])}",
        f"        static let tilt: CGFloat = {dimension(by_path['orbit.tilt'][2])}",
        "    }",
        "",
        "    enum Sky {",
        f"        static let stars: Int = {int(by_path['sky.stars'][2])}",
        "    }",
        "",
        "    enum Arc {",
        f"        static let radius: CGFloat = {dimension(by_path['arc.radius'][2])}",
        f"        static let sweep: CGFloat = {dimension(by_path['arc.sweep'][2])}",
        f"        static let width: CGFloat = {dimension(by_path['arc.segment.width'][2])}",
        # `arc` is still a hand-listed group: these four names are written out here rather than derived,
        # which is what D-145 meant to remove and did not finish. Adding a token to this group means
        # adding a line here — `sunShare` is the first one that caught that (D-208).
        f"        static let sunShare: CGFloat = {dimension(by_path['arc.sunShare'][2])}",
        f"        static let span: CGFloat = {dimension(by_path['arc.span'][2])}",
        f"        static let sunSaturation: CGFloat = {dimension(by_path['arc.sunSaturation'][2])}",
        f"        static let glowOuter: CGFloat = {dimension(by_path['arc.glow.outer'][2])}",
        f"        static let glowReachIn: CGFloat = {dimension(by_path['arc.glow.reachIn'][2])}",
        f"        static let glowReachOut: CGFloat = {dimension(by_path['arc.glow.reachOut'][2])}",
        f"        static let glowAlphaIn: CGFloat = {dimension(by_path['arc.glow.alphaIn'][2])}",
        f"        static let glowAlphaOut: CGFloat = {dimension(by_path['arc.glow.alphaOut'][2])}",
        "    }",
        "",
        *chrome_lines(tokens),
        "",
        "    enum Dub {",
        f"        static let width: CGFloat = {dimension(by_path['dub.width'][2])}",
        f"        static let height: CGFloat = {dimension(by_path['dub.height'][2])}",
        f"        static let tilt: CGFloat = {dimension(by_path['dub.tilt'][2])}",
        f"        static let shoulder: CGFloat = {dimension(by_path['dub.shoulder'][2])}",
        f"        static let rounding: CGFloat = {dimension(by_path['dub.rounding'][2])}",
        "    }",
        "",
        "    enum Score {",
        f"        static let rays: CGFloat = {dimension(by_path['score.rays'][2])}",
        f"        static let inner: CGFloat = {dimension(by_path['score.inner'][2])}",
        f"        static let length: CGFloat = {dimension(by_path['score.length'][2])}",
        f"        static let width: CGFloat = {dimension(by_path['score.width'][2])}",
        f"        static let opacity: CGFloat = {dimension(by_path['score.opacity'][2])}",
        "    }",
        "",
        "    enum Vanish {",
        f"        static let rays: CGFloat = {dimension(by_path['vanish.rays'][2])}",
        f"        static let inner: CGFloat = {dimension(by_path['vanish.inner'][2])}",
        f"        static let length: CGFloat = {dimension(by_path['vanish.length'][2])}",
        f"        static let width: CGFloat = {dimension(by_path['vanish.width'][2])}",
        f"        static let turn: CGFloat = {dimension(by_path['vanish.turn'][2])}",
        f"        static let rings: CGFloat = {dimension(by_path['vanish.rings'][2])}",
        f"        static let ringInner: CGFloat = {dimension(by_path['vanish.ringInner'][2])}",
        f"        static let ringStep: CGFloat = {dimension(by_path['vanish.ringStep'][2])}",
        f"        static let ringArc: CGFloat = {dimension(by_path['vanish.ringArc'][2])}",
        f"        static let ringTurn: CGFloat = {dimension(by_path['vanish.ringTurn'][2])}",
        "    }",
        "",
        "    enum Drop {",
        f"        static let share: CGFloat = {dimension(by_path['drop.share'][2])}",
        f"        static let aspect: CGFloat = {dimension(by_path['drop.aspect'][2])}",
        f"        static let inset: CGFloat = {dimension(by_path['drop.inset'][2])}",
        f"        static let angle: CGFloat = {dimension(by_path['drop.angle'][2])}",
        f"        static let turn: CGFloat = {dimension(by_path['drop.turn'][2])}",
        f"        static let sunScale: CGFloat = {dimension(by_path['drop.sunScale'][2])}",
        "    }",
        "",
        "    enum Grid {",
        f"        /// the cell the founder's page draws; every baseline sits inside one (D-118)",
        f"        static let cell: CGFloat = {dimension(by_path['grid.cell'][2])}",
        "    }",
        "",
        "    enum Motion {",
        f"        /// milliseconds (D-34)",
        f"        static let death: Double = {dimension(by_path['motion.duration.death'][2])}",
        "    }",
        "}",
        "",
    ]
    return "\n".join(lines)


# --- emitting the values sheet ----------------------------------------------------------

def missing_from_swift(tokens, generated):
    """Every leaf path must show up in the generated Swift under some name.

    The Chrome enum was hand-written and silently dropped `chrome.button.height`; the file compiled
    nowhere and nothing complained, because `check.sh` only parses. This is the cheap assertion that
    would have caught it, and it applies to every group, not just Chrome.
    """
    missing = []
    for path, _, _, _, _ in tokens:
        if not path.startswith(ENUMERATED) or path.startswith(NOT_ENUMERATED):
            continue
        group = next(g for g in ENUMERATED if path.startswith(g))
        tail = camel(path[len(group):])
        if tail not in generated:
            missing.append(path)
    return missing


def values_sheet(tokens):
    lines = [
        "# Values — the numbers in the render",
        "",
        "Generated by `scripts/gen-tokens.py` from `design/tokens.json`. Do not edit.",
        "Every element the render places, and the value it currently uses (`AGENTS.md` §2b:",
        "a numbered values sheet sits beside the render so feedback can be *located*).",
        "",
        "| Token | Value | Status | Session |",
        "|---|---|---|---|",
    ]
    for path, kind, value, status, session in tokens:
        if isinstance(value, dict):
            shown = f"{value.get('value')} {value.get('unit', '')}".strip()
        else:
            shown = str(value)
        lines.append(f"| `{path}` | `{shown}` | {status} | {session} |")
    lines += [
        "",
        "**Not tokens, held in the render code until S2/S3 name them** — an inset, a star's",
        "opacity ramp, a planet's inner shading: each is a value the render invents, and each is",
        "reported rather than pretended to be locked.",
        "",
    ]
    return "\n".join(lines)


# --- checking the Markdown against the JSON ---------------------------------------------

def md_rows():
    """(token name, type, status) per row of the design/tokens.md tables."""
    rows = []
    for line in MD_PATH.read_text().splitlines():
        if not line.startswith("| `"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 4:
            continue
        name = cells[0].strip("`").strip()
        rows.append((name, cells[1], cells[3]))
    return rows


def covered(path, names):
    for name in names:
        if name.endswith(".*"):
            base = name[:-2]
            if path == base or path.startswith(base + "."):
                return True
        if path == name or path.startswith(name + "."):
            return True
    return False


def check(tokens):
    problems = []
    rows = md_rows()
    names = [r[0] for r in rows]

    if not rows:
        problems.append("design/tokens.md: no token rows found — the table is unreadable")

    for path, kind, value, status, session in tokens:
        if not covered(path, names):
            problems.append(f"tokens.json:   `{path}` has no row in design/tokens.md")

    by_path = {t[0]: t for t in tokens}
    for name, kind, status in rows:
        if status != "P" or kind.startswith("(") or name.endswith(".*"):
            continue
        if not covered(name, [p for p in by_path]) and not any(
            p == name or p.startswith(name + ".") for p in by_path
        ):
            problems.append(
                f"tokens.md:     `{name}` is proposed but has no value in tokens.json"
            )

    expected = swift(tokens)
    if not SWIFT_PATH.exists():
        problems.append(f"missing {SWIFT_PATH.relative_to(ROOT)} — run scripts/gen-tokens.py")
    elif SWIFT_PATH.read_text() != expected:
        problems.append(
            f"{SWIFT_PATH.relative_to(ROOT)} is out of date — run scripts/gen-tokens.py"
        )

    counts = {}
    for _path, _kind, _value, status, _session in tokens:
        counts[status] = counts.get(status, 0) + 1
    summary = " · ".join(f"{k} {v}" for k, v in sorted(counts.items()))
    return problems, f"tokens: {len(tokens)} in the JSON ({summary})"


def main(argv):
    tokens = leaves(load())
    if "--check" in argv:
        problems, summary = check(tokens)
        problems += [f"{path} is in tokens.json and not in the generated Swift"
                     for path in missing_from_swift(tokens, SWIFT_PATH.read_text())]
        print(f"  ok   {summary}" if not problems else f"  ..   {summary}")
        for problem in problems:
            print(f"  FAIL {problem}")
        return 1 if problems else 0

    generated = swift(tokens)
    lost = missing_from_swift(tokens, generated)
    if lost:
        for path in lost:
            print(f"  FAIL {path} is in tokens.json and not in the generated Swift")
        return 1

    SWIFT_PATH.parent.mkdir(parents=True, exist_ok=True)
    SWIFT_PATH.write_text(generated)
    VALUES_PATH.parent.mkdir(parents=True, exist_ok=True)
    VALUES_PATH.write_text(values_sheet(tokens))
    print(f"wrote {SWIFT_PATH.relative_to(ROOT)}")
    print(f"wrote {VALUES_PATH.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
