#!/usr/bin/env python3
"""Generate Swift theme/typography and a preview board from design/tokens.json.

Usage:
  python3 scripts/gen-tokens.py design/tokens.json --swift App --html design/preview.html

No dependencies. Generated files carry a header; edit the tokens, not the output.
"""
import argparse, json, pathlib, sys

SWIFT_HEADER = "// GENERATED from design/tokens.json — do not edit by hand.\n\nimport SwiftUI\n\n"

def hex_color(value: str) -> str:
    v = value.strip().lstrip('#')
    if len(v) == 8:
        r, g, b, a = v[0:2], v[2:4], v[4:6], v[6:8]
    elif len(v) == 6:
        r, g, b = v[0:2], v[2:4], v[4:6]
        a = 'FF'
    else:
        raise ValueError(f'bad hex colour: {value}')
    return f'Color(hex: 0x{v.upper()})'

def swift_theme(t):
    lines = [SWIFT_HEADER, "// MARK: - Colours\n\npublic enum Theme {\n"]
    for name, value in t['color'].items():
        lines.append(f"    public static let {name} = {hex_color(value)}\n")
    lines.append("\n    // MARK: - Spacing\n\n")
    for name, value in t['space'].items():
        lines.append(f"    public static let {name}: CGFloat = {value}\n")
    lines.append("\n    // MARK: - Radii\n\n")
    for name, value in t['radius'].items():
        lines.append(f"    public static let radius{name[0].upper()}{name[1:]}: CGFloat = {value}\n")
    lines.append("\n    // MARK: - Lines\n\n")
    for name, value in t['line'].items():
        lines.append(f"    public static let {name}Width: CGFloat = {value}\n")
    lines.append("\n    // MARK: - Controls\n\n")
    for name, value in t['control'].items():
        lines.append(f"    public static let {name}: CGFloat = {value}\n")
    lines.append("\n    // MARK: - Chrome\n\n")
    for name, value in t['chrome'].items():
        lines.append(f"    public static let {name}: CGFloat = {value}\n")
    lines.append("\n    // MARK: - Motion\n\n")
    for name, value in t['motion'].items():
        lines.append(f"    public static let {name}: Double = {value}\n")
    lines.append("}\n\nextension Color {\n    init(hex: UInt32) {\n        self.init(\n            .sRGB,\n            red: Double((hex >> 16) & 0xFF) / 255,\n            green: Double((hex >> 8) & 0xFF) / 255,\n            blue: Double(hex & 0xFF) / 255,\n            opacity: 1\n        )\n    }\n}\n")
    return ''.join(lines)

WEIGHTS = {'ultralight': '.ultraLight', 'light': '.light', 'regular': '.regular',
           'medium': '.medium', 'semibold': '.semibold', 'bold': '.bold'}

def swift_type(t):
    lines = [SWIFT_HEADER, "// MARK: - Type scale\n\npublic struct TypeStyle {\n",
             "    public let size: CGFloat\n    public let line: CGFloat\n    public let weight: Font.Weight\n}\n\npublic enum TypeScale {\n"]
    for name, spec in t['type'].items():
        w = WEIGHTS.get(spec['weight'], '.regular')
        lines.append(f"    public static let {name} = TypeStyle(size: {spec['size']}, line: {spec['line']}, weight: {w})\n")
    lines.append("}\n")
    return ''.join(lines)

def preview(t):
    def swatches():
        return ''.join(
            f'<div class="swatch"><div class="chip" style="background:{v}"></div>'
            f'<code>{k}</code><span>{v}</span></div>' for k, v in t['color'].items())
    def type_rows():
        return ''.join(
            f'<div class="row"><span style="font-size:{s["size"]}px;line-height:{s["line"]}px;'
            f'font-weight:{s["weight"]}">{k} — The quick brown fox</span>'
            f'<code>{s["size"]}/{s["line"]} {s["weight"]}</code></div>'
            for k, s in t['type'].items())
    def spaces():
        return ''.join(
            f'<div class="sp"><div style="width:{v}px;height:12px;background:#A6CFDE"></div>'
            f'<code>{k} = {v}</code></div>' for k, v in t['space'].items())
    html = """<!doctype html><meta charset="utf-8">
<title>Preview — current build</title>
<style>
 body{margin:0;padding:32px;background:__BASE__;color:__INK__;
      font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}
 h1{font-size:24px;line-height:30px;margin:0 0 24px}
 h2{font-size:13px;line-height:18px;font-weight:500;color:__SECONDARY__;
    text-transform:uppercase;letter-spacing:.08em;margin:32px 0 12px}
 .swatches{display:flex;flex-wrap:wrap;gap:12px}
 .swatch{display:flex;flex-direction:column;gap:6px;width:140px}
 .chip{height:56px;border:1px solid __LINE__;border-radius:12px}
 code{font-size:11px;color:__SECONDARY__} span{font-size:11px;color:__MUTED__}
 .row{display:flex;justify-content:space-between;align-items:baseline;
      border-bottom:1px solid __LINE__;padding:8px 0}
 .sp{display:flex;align-items:center;gap:12px;margin:8px 0}
 .card{background:__SURFACE__;border:1px solid __LINE__;
       border-radius:20px;padding:20px;max-width:420px}
 .btn{height:52px;border-radius:999px;border:1px solid __LINE_STRONG__;
      background:transparent;color:__INK__;font-weight:600;
      display:flex;align-items:center;justify-content:center}
</style>
<h1>Preview — current build</h1>
<h2>Colour</h2><div class="swatches">__SWATCHES__</div>
<h2>Type</h2>__TYPE_ROWS__
<h2>Space</h2>__SPACES__
<h2>Components</h2>
<div class="card">
  <div class="row"><span>Fact label</span><span style="color:__INK__">Value</span></div>
  <div class="row"><span>Secondary</span><span style="color:__INK__">42</span></div>
  <div style="height:16px"></div>
  <div class="btn">Primary action</div>
</div>
"""
    c = t['color']
    for key, token in [('base','__BASE__'), ('ink','__INK__'), ('inkSecondary','__SECONDARY__'),
                       ('inkMuted','__MUTED__'), ('line','__LINE__'), ('surface','__SURFACE__'),
                       ('lineStrong','__LINE_STRONG__')]:
        html = html.replace(token, c[key])
    return (html.replace('__SWATCHES__', swatches())
                .replace('__TYPE_ROWS__', type_rows())
                .replace('__SPACES__', spaces()))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('tokens')
    ap.add_argument('--swift', default=None, help='directory for Theme.swift/Typography.swift')
    ap.add_argument('--html', default=None)
    a = ap.parse_args()
    t = json.loads(pathlib.Path(a.tokens).read_text())
    for key in ('color', 'space', 'radius', 'line', 'control', 'chrome', 'type', 'motion'):
        if key not in t:
            sys.exit(f'missing token group: {key}')
    if a.swift:
        out = pathlib.Path(a.swift); out.mkdir(parents=True, exist_ok=True)
        (out / 'Theme.swift').write_text(swift_theme(t))
        (out / 'Typography.swift').write_text(swift_type(t))
        print(f'wrote {out}/Theme.swift and Typography.swift')
    if a.html:
        out = pathlib.Path(a.html); out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(preview(t))
        print(f'wrote {out}')
    if not a.swift and not a.html:
        print('nothing to do; pass --swift and/or --html')

if __name__ == '__main__':
    main()
