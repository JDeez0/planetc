#!/usr/bin/env python3
"""Draw a proposed move over the last render, so a number can be checked in a second.

    scripts/ghost.py wordmark 452              propose y = 452 for the wordmark
    scripts/ghost.py wordmark 452 190          …and x = 190
    scripts/ghost.py wordmark 452 --image system-02-six.png

Writes `samples/ghost/index.html` (gitignored, deleted when answered — WORKPLAN §2) and prints
the URL. The committed position comes from `design/layout.json`; the proposal is drawn beside it
in a second colour, with the delta in points. Nothing is re-rendered: the board only marks where
an anchor *would* land on the picture that already exists (D-43's rule — the grid is a locator).

y is the manifest's unit: points up from the origin at the top of the foot band. So y = 452 is
840 − 452 = 388 pt down from the top edge. x is points across from the left edge.
"""

import html
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LAYOUT = ROOT / "design/layout.json"
RENDERS = ROOT / "design-notes/renders"
OUT = ROOT / "samples/ghost/index.html"

PAGE = """<!doctype html>
<meta charset="utf-8">
<title>ghost · {element}</title>
<style>
  body {{ margin:0; background:#0B0B10; color:#F2F2F5;
         font:14px/1.6 -apple-system,system-ui,Segoe UI,sans-serif; padding:28px 34px 70px }}
  h1 {{ font-size:16px; font-weight:600; margin:0 0 4px }}
  p  {{ color:#9C9CA8; margin:0 0 18px; max-width:560px }}
  b  {{ color:#F2F2F5 }}
  .shot {{ position:relative; width:402px; height:874px; border-radius:11px; overflow:hidden;
          box-shadow:0 6px 28px #000a; background:#111 }}
  .shot img {{ width:402px; display:block }}
  .rule {{ position:absolute; left:0; right:0; height:1px }}
  .tick {{ position:absolute; width:1px; top:0; bottom:0 }}
  .tag {{ position:absolute; font:10.5px/1.4 ui-monospace,SFMono-Regular,Menlo,monospace;
         padding:1px 5px; border-radius:4px; white-space:nowrap }}
  .was  {{ background:#6FB6FF; opacity:.85 }}
  .will {{ background:#F5C26B; opacity:.95 }}
  .grid {{ position:absolute; inset:0; pointer-events:none;
          background-image:linear-gradient(to right,#6FB6FF26 1px,transparent 1px),
                           linear-gradient(to bottom,#6FB6FF26 1px,transparent 1px);
          background-size:40px 40px }}
  .readout {{ font:12px/1.7 ui-monospace,SFMono-Regular,Menlo,monospace; color:#9C9CA8; margin-top:12px }}
  .readout b {{ color:#F5C26B }}
</style>
<h1>ghost · <b>{element}</b></h1>
<p>{note} — over <b>{image}</b>. Blue is where the manifest puts it today; amber is the proposal.
Nothing has been re-rendered: this is the last picture with two anchors marked.</p>
<div class="shot">
  <img src="../../design-notes/renders/{stamp}/{image}" alt="{image}">
  <div class="grid"></div>
  <div class="rule was"  style="top:{was_top}px"></div>
  <div class="rule will" style="top:{will_top}px"></div>
  <div class="tick was"  style="left:{was_x}px"></div>
  <div class="tick will" style="left:{will_x}px"></div>
  <span class="tag was"  style="top:{was_tag}px;left:6px">was · y {was_y} · x {was_x} · {was_down} down</span>
  <span class="tag will" style="top:{will_tag}px;left:6px">now · y {will_y} · x {will_x} · {will_down} down</span>
</div>
<div class="readout">
  y <b>{delta}</b> pt &nbsp;·&nbsp; horizontal <b>{delta_x}</b> pt<br>
  commit in <code>design/layout.json</code>, then <code>scripts/gen-layout.py</code>
</div>
"""


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    image_arg = next((a.split("=", 1)[1] for a in argv[1:] if a.startswith("--image=")), None)
    if len(args) < 2:
        print(__doc__)
        return 2
    element, y = args[0], float(args[1])
    x = float(args[2]) if len(args) > 2 else None

    layout = json.loads(LAYOUT.read_text())
    rows = layout["elements"]
    if element not in rows:
        print(f"no element `{element}` — one of: {', '.join(rows)}")
        return 2
    row = rows[element]
    (ya, yv), = [(k, v) for k, v in row["y"].items()]
    (xa, xv), = [(k, v) for k, v in row["x"].items()]

    stamp = sorted(p.name for p in RENDERS.iterdir() if p.is_dir())[-1]
    image = image_arg or sorted(p.name for p in (RENDERS / stamp).glob("*.png"))[0]

    origin = layout["canvas"]["height"] - layout["canvas"]["foot"]
    top = lambda value: origin - value          # points above the origin → pt down from the top
    was_x = xv if x is None else xv
    will_x = xv if x is None else x
    delta = y - yv
    sign = lambda v: f"{v:+g}" if v else "0"

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(
        PAGE.format(
            element=html.escape(element),
            note=html.escape(row.get("note", "")),
            image=html.escape(image),
            stamp=html.escape(stamp),
            was_top=top(yv), will_top=top(y),
            was_x=was_x, will_x=will_x,
            was_tag=max(0, top(yv) - 18), will_tag=max(0, top(y) - 18),
            was_y=f"{yv:g}", will_y=f"{y:g}", was_x_label=f"{xv:g}",
            will_down=f"{top(y):g}", was_down=f"{top(yv):g}",
            delta=sign(delta), delta_x=sign(will_x - was_x),
        )
    )
    print(f"ghost: {element}  y {yv:g} → {y:g}  ({sign(delta)} pt), x {was_x:g} → {will_x:g}")
    print("open http://localhost:8766/samples/ghost/  (serve the repo root:)")
    print("  cd /home/jasper/projects/planetc && python3 -m http.server 8766 &")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
