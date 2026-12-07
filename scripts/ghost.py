#!/usr/bin/env python3
"""Check a proposed move without a render.

    scripts/ghost.py wordmark 452                       move the anchor, see where it lands
    scripts/ghost.py wordmark 452 --says="planetc."     …and draw the words at that baseline
    scripts/ghost.py wordmark 452 --says="planetc." --step=wordmark --weight=600
    scripts/ghost.py left.line1 640 --image=onboarding-02-premise.png

Two layers, one page (`samples/ghost/move.html`, gitignored, deleted when answered; the
sheet of every beat is `samples/ghost/index.html`, from `scripts/paper.py`):

- **paper** (default when `--says` is given) — the screen's own colour with the words drawn at the
  manifest's anchor, in an SVG `<text>` whose baseline sits exactly where `Placed` puts it, using
  the type step from `design/tokens.json`. This is how a *layout* change is seen with **no CI run**.
  It is a mock in the browser's font, not SF Pro: positions and baselines are exact, glyph widths
  and line wrapping are not.
- **render** (default otherwise) — the last PNG with both anchors marked, so the move is read
  against the picture that exists.

Either way the committed position comes from `design/layout.json` and the proposal is drawn beside
it, with the delta in points. Nothing is re-rendered (D-43: the grid is a locator).

y is the manifest's unit: points up from the origin at the top of the foot band, so y = 452 is
840 − 452 = 388 pt down from the top. x is points across from the left edge.
"""

import html
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LAYOUT = ROOT / "design/layout.json"
TOKENS = ROOT / "design/tokens.json"
RENDERS = ROOT / "design-notes/renders"
OUT = ROOT / "samples/ghost/move.html"

PAGE = """<!doctype html>
<meta charset="utf-8">
<title>ghost · {element}</title>
<style>
  body {{ margin:0; background:#0B0B10; color:#F2F2F5;
         font:14px/1.6 -apple-system,system-ui,Segoe UI,sans-serif; padding:26px 34px 70px }}
  h1 {{ font-size:15px; font-weight:600; margin:0 0 2px }}
  p.sub {{ color:#9C9CA8; margin:0 0 14px; max-width:600px }}
  .bar {{ margin:0 0 16px; display:flex; gap:6px; align-items:center; color:#6E6E7A }}
  .bar button {{ font:inherit; color:#9C9CA8; background:#17171F; border:1px solid #26262F;
                border-radius:6px; padding:3px 10px; cursor:pointer }}
  .bar button.on {{ color:#0B0B10; background:#DCEBFF; border-color:#DCEBFF }}
  /* the same hairline outline as the sheet, so the screen's edge is visible with the grid off */
  .shot {{ position:relative; width:402px; height:874px; border-radius:11px; overflow:hidden;
          box-shadow:0 6px 28px #000a, 0 0 0 1px #FFFFFF3D; background:{base} }}
  .shot img {{ width:402px; display:block }}
  .paper, .pngwrap {{ position:absolute; inset:0 }}
  .paper {{ background:{base} }}
  body[data-mode="paper"] .pngwrap {{ display:none }}
  body[data-mode="render"] .paper {{ display:none }}

  .grid {{ position:absolute; inset:0; pointer-events:none; opacity:0;
          background-image:linear-gradient(to right,#6FB6FF33 1px,transparent 1px),
                           linear-gradient(to bottom,#6FB6FF33 1px,transparent 1px);
          background-size:40px 40px }}
  body[data-grid="on"] .grid {{ opacity:1 }}
  .origin {{ position:absolute; left:0; right:0; height:1px; background:#6FB6FF55 }}

  /* the anchors: a small card you can hover, never a label across the picture */
  .card {{ position:absolute; width:17px; height:17px; border-radius:5px; cursor:default;
          display:flex; align-items:center; justify-content:center;
          font:600 10.5px/1 ui-monospace,SFMono-Regular,Menlo,monospace; color:#0B0B10;
          box-shadow:0 1px 6px #0008 }}
  .card.was  {{ background:#6FB6FF }}
  .card.will {{ background:#F5C26B }}
  .card .detail {{ display:none; position:absolute; left:22px; top:-4px; z-index:9;
                  background:#15151C; border:1px solid #2B2B36; border-radius:7px;
                  padding:7px 10px; white-space:nowrap; color:#DCEBFF;
                  font:11.5px/1.65 ui-monospace,SFMono-Regular,Menlo,monospace;
                  box-shadow:0 8px 26px #000b }}
  .card .detail b {{ color:#F5C26B }}
  .card:hover {{ outline:1px solid #fff6 }}
  .card:hover .detail {{ display:block }}
  .rule {{ position:absolute; left:0; right:0; height:1px; pointer-events:none }}
  .rule.was {{ background:#6FB6FF66 }}
  .rule.will {{ background:#F5C26B99 }}
  .tick {{ position:absolute; width:1px; top:0; bottom:0; pointer-events:none }}
  .tick.was {{ background:#6FB6FF33 }}
  .tick.will {{ background:#F5C26B55 }}

  .readout {{ font:12px/1.8 ui-monospace,SFMono-Regular,Menlo,monospace; color:#9C9CA8;
             margin-top:14px }}
  .readout b {{ color:#F5C26B }}
  .note {{ color:#6E6E7A; font-size:12px; margin-top:10px; max-width:600px }}
</style>

<h1>ghost · <b>{element}</b> · <a href="index.html" style="color:#6FB6FF;text-decoration:none">every beat →</a></h1>
<p class="sub">{note}{says_note}</p>

<div class="bar">
  <button data-mode="paper">paper</button><button data-mode="render">render</button>
  <span style="margin-left:10px">grid</span><button id="gridBtn">G</button>
  <span style="margin-left:10px">over {stamp} · {image}</span>
</div>

<div class="shot">
  <div class="paper">
    {svg}
  </div>
  <div class="pngwrap">
    <img src="../../design-notes/renders/{stamp}/{image}" alt="{image}">
  </div>
  <div class="grid"></div>
  <div class="origin" style="top:{origin_px}px"></div>

  <div class="rule was"  style="top:{was_top}px"></div>
  <div class="rule will" style="top:{will_top}px"></div>
  <div class="tick was"  style="left:{was_x}px"></div>
  <div class="tick will" style="left:{will_x}px"></div>

  <div class="card was"  style="top:{was_top}px; left:{was_card}px">w
    <span class="detail">w · committed<br>y {was_y} · x {was_x_label} · {was_down} pt down</span>
  </div>
  <div class="card will" style="top:{will_top}px; left:{will_card}px">n
    <span class="detail">n · proposed<br>y <b>{will_y}</b> · x <b>{will_x_label}</b> · {will_down} pt down</span>
  </div>
</div>

<div class="readout">
  y <b>{delta}</b> pt &nbsp;·&nbsp; x <b>{delta_x}</b> pt
</div>
<p class="note">Edit <code>design/layout.json</code>, then <code>scripts/gen-layout.py</code>.
`paper` is drawn in the browser's font: baselines and anchors are exact, glyph widths are not.</p>

<script>
  const body = document.body;
  const params = new URLSearchParams(location.search);
  const setMode = m => {{
    body.dataset.mode = m;
    document.querySelectorAll('.bar button[data-mode]').forEach(b =>
      b.classList.toggle('on', b.dataset.mode === m));
  }};
  setMode(params.get('mode') || '{mode}');
  const toggleGrid = () => {{
    body.dataset.grid = body.dataset.grid === 'on' ? 'off' : 'on';
    document.getElementById('gridBtn').classList.toggle('on', body.dataset.grid === 'on');
  }};
  document.querySelectorAll('.bar button[data-mode]').forEach(b =>
    b.addEventListener('click', () => setMode(b.dataset.mode)));
  document.getElementById('gridBtn').addEventListener('click', toggleGrid);
  addEventListener('keydown', e => {{
    if (e.key === 'p' || e.key === 'P') setMode('paper');
    if (e.key === 'r' || e.key === 'R') setMode('render');
    if (e.key === 'g' || e.key === 'G') toggleGrid();
  }});
</script>
"""


def token_path(node, path):
    for part in path.split("."):
        node = node.get(part, {})
    return node.get("$value")


def pt(value):
    return value["value"] if isinstance(value, dict) else value


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    opts = dict(
        a.split("=", 1) for a in argv[1:] if a.startswith("--") and "=" in a
    )
    if len(args) < 2:
        print(__doc__)
        return 2
    element, y = args[0], float(args[1])
    x = float(args[2]) if len(args) > 2 else None

    layout = json.loads(LAYOUT.read_text())
    tokens = json.loads(TOKENS.read_text())
    rows = layout["elements"]
    if element not in rows:
        print(f"no element `{element}` — one of: {', '.join(rows)}")
        return 2
    row = rows[element]
    (ya, yv), = [(k, v) for k, v in row["y"].items()]
    (xa, xv), = [(k, v) for k, v in row["x"].items()]

    stamp = sorted(p.name for p in RENDERS.iterdir() if p.is_dir())[-1]
    image = opts.get("--image") or sorted(p.name for p in (RENDERS / stamp).glob("*.png"))[0]

    origin = layout["canvas"]["height"] - layout["canvas"]["foot"]
    down = lambda value: origin - value          # points above the origin → pt down from the top
    will_x = xv if x is None else x
    says = opts.get("--says")
    step = opts.get("--step", "wordmark")
    weight = int(opts.get("--weight", 600))
    size = float(opts.get("--size") or pt(token_path(tokens, f"type.size.{step}.size")) or 28)
    tracking = pt(token_path(tokens, f"type.size.{step}.tracking")) or 0
    base = token_path(tokens, "color.base") or "#0B0B10"
    ink = token_path(tokens, "color.text") or "#F2F2F5"

    # The paper layer: an SVG text at the anchor the manifest names, so the baseline is exact.
    svg = ""
    if says:
        anchor = {"left": "start", "centre": "middle", "right": "end"}[xa]
        tx = {"left": 0, "centre": xv, "right": xv}[xa]
        ty = {"baseline": down(y), "top": down(y) + size * 0.75,
              "centre": down(y) + size * 0.35, "bottom": down(y) - size * 0.25}[ya]
        svg = (
            f'<svg width="402" height="874" viewBox="0 0 402 874" '
            f'style="position:absolute;inset:0">'
            f'<text x="{tx:g}" y="{ty:g}" text-anchor="{anchor}" fill="{ink}" '
            f'font-family="-apple-system, system-ui, Segoe UI, sans-serif" '
            f'font-size="{size:g}" font-weight="{weight}" '
            f'letter-spacing="{tracking:g}">{html.escape(says)}</text></svg>'
        )

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(
        PAGE.format(
            element=html.escape(element),
            note=html.escape(row.get("note", "")),
            says_note="" if says else " — pass <code>--says=\"…\"</code> to draw the words too",
            stamp=html.escape(stamp),
            image=html.escape(image),
            base=base,
            svg=svg,
            mode="paper" if says else "render",
            origin_px=down(0),
            was_top=down(yv), will_top=down(y),
            was_x=xv if xa != "right" else xv, will_x=will_x if xa != "right" else will_x,
            was_card=(xv if xa != "left" else xv) - 8 if xa != "left" else xv,
            will_card=(will_x if xa != "left" else will_x) - 8 if xa != "left" else will_x,
            was_y=f"{yv:g}", will_y=f"{y:g}",
            was_x_label=f"{xv:g}", will_x_label=f"{will_x:g}",
            was_down=f"{down(yv):g}", will_down=f"{down(y):g}",
            delta=f"{(y - yv):+g}" if y != yv else "0",
            delta_x=f"{(will_x - xv):+g}" if will_x != xv else "0",
        )
    )
    print(f"ghost: {element}  y {yv:g} → {y:g}  ({(y - yv):+g} pt), x {xv:g} → {will_x:g}")
    print("open http://localhost:8766/samples/ghost/move.html   (serve the repo root:)")
    print("  cd /home/jasper/projects/planetc && python3 -m http.server 8766 &")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
