"""The node canvas — screens as nodes on a left-to-right flow (D-251).

The figures are not redrawn: `paper.py` still builds one `<figure>` per beat, from `COPY.md`,
`design/layout.json` and `design/tokens.json`, and this module only decides **where each figure
sits** and **which links join them**. So the rows and the canvas are two views of one manifest,
and neither can disagree with the other about what a screen contains.

Three rules the drawing keeps, all of them so it can be read as evidence rather than as a picture:

- **A link is a transition, never a grouping.** `D-250` gives the founder every design value, so a
  line between two screens is only drawn where a document names the step and the gesture that
  makes it, and the label quotes that document's own word.
- **No trigger, no label.** A transition whose action nobody has named is drawn **dashed** with a
  dash for a label — the sheet's own convention for an unset value — so the drawing states exactly
  where `FLOWS.md` §4 is still empty instead of filling it in.
- **An unreachable node is a finding.** The plan sheet's panels sit in their column with no line
  touching them, because no narration has ever said how one is opened. The legend counts them from
  the edges themselves, so it cannot disagree with the drawing.

Placement is the assistant's: it is the environment, not a design value (`D-250`).
"""

import html
import math
import re


def _esc(value):
    return html.escape(str(value or ""), quote=True)


def _corners(x, y, w, h):
    """The four corners of a screen, top-left first, clockwise."""
    return [("tl", (x, y)), ("tr", (x + w, y)), ("bl", (x, y + h)), ("br", (x + w, y + h))]


def _curve(s, t, extra=0.0):
    """A cubic whose **bow is proportional to the distance it has to cover** — that is the curvature
    the sheet has always had, and a link between two corners that happen to line up must still curve,
    or the row reads as a rule rather than as a route.

    The bow is perpendicular to the travel: **up** for a link going across, **left** for one going
    down, which keeps every cable on the same side and lets the label sit on the outside of it. The
    control points sit at 40% and 60% of the span, so the curve leaves its corner in the direction it
    is travelling. `extra` shifts the bow when the default side turns out to be blocked."""
    dx, dy = t[0] - s[0], t[1] - s[1]
    bow = -max(12.0, min(62.0, math.hypot(dx, dy) * 0.24)) + extra
    if abs(dx) >= abs(dy):
        return (s[0] + dx * 0.4, s[1] + bow), (t[0] - dx * 0.4, t[1] + bow)
    return (s[0] + bow, s[1] + dy * 0.4), (t[0] + bow, t[1] - dy * 0.4)


def _pref(name_s, name_t, dx, dy):
    """The corners a link *should* use, given where it is going: down a page `bl → tl`, across a row
    `tr → tl`, back up `tl → bl`. A mismatched corner is legal and costs a little, so a clean pair
    always beats a tidy one but a tidy one beats nothing."""
    if abs(dy) >= abs(dx):
        ideal = ("bl", "tl") if dy > 0 else ("tl", "bl")
    else:
        ideal = ("tr", "tl") if dx > 0 else ("tl", "tr")
    return (0 if name_s == ideal[0] else 250) + (0 if name_t == ideal[1] else 250)


def _points(s, c1, c2, t, n=18):
    out = []
    for i in range(n + 1):
        u = i / n
        a, b, c, d = (1 - u) ** 3, 3 * (1 - u) ** 2 * u, 3 * (1 - u) * u ** 2, u ** 3
        out.append((a * s[0] + b * c1[0] + c * c2[0] + d * t[0],
                    a * s[1] + b * c1[1] + c * c2[1] + d * t[1]))
    return out


def _caption_h(figure_html):
    """The caption's height, estimated from its own words.

    **Every note starts its own line**, so counting the total characters and dividing badly
    underestimates: `7C` is 464 characters in seven pieces and is far taller than 464/34 lines. Each
    piece wraps on its own, and the height is the sum of its wrapped lines — which is what the first
    version of this missed, letting a six-note caption run into the frame's commentary section."""
    m = re.search(r"<figcaption>(.*?)</figcaption>", figure_html, re.S)
    if not m:
        return 40.0
    parts = [html.unescape(re.sub(r"<[^>]+>", "", p)).strip()
             for p in re.split(r"<br\s*/?>", m.group(1))]
    # 32 characters to the line and 11 pt of air: measured against all 31 captions, the tightest
    # (`11A`) then clears its own height by 44 pt, which is enough that a different system font on a
    # different machine cannot wrap a note into the commentary section below it.
    lines = sum(max(1, math.ceil(len(p) / 32.0)) for p in parts if p)
    return 44.0 + max(1, lines) * 33.0


def layer(figures, canvas, graph):
    """`figures` is `{beat_id: figure html}`. Returns `(body_html, css, js)`."""
    screen_w = float(canvas["width"])
    screen_h = float(canvas["height"])
    cfg = graph.get("canvas", {})
    gap_x = float(cfg.get("gapX", 130))
    gap_y = float(cfg.get("gapY", 90))
    margin = float(cfg.get("margin", 170))
    max_line = int(cfg.get("maxLine", 5))
    # an inch of empty frame under the screens, spanning the whole frame, kept for the founder's
    # commentary (founder, 10 Dec). It is inside the outline and holds nothing: a place to write,
    # not a thing to draw.
    band = float(cfg.get("commentBand", 72))
    step_gap = float(cfg.get("stepGap", 130))

    # **the flow reads downwards, like the lines of a book** (D-252). A step is one line; the line is
    # only as long as the step has screens, so a screen with no variants is one screen wide and a step
    # of fourteen is five lines long before it wraps. When a line would run past `maxLine` the rest of
    # the step starts a new line further down, and the frame around the step covers every line it
    # took — so a split step still reads as one step rather than as several.
    placed = {}
    frames = []                                  # one per step: number, box, and its own top
    y = margin

    # **a frame is just an index on its screens** — there is no separate list of steps to keep in
    # step with them. The number a frame is labelled with is read from its first screen's id.
    steps = sorted({n.get("step", 0) for n in graph.get("nodes", [])})
    for index in steps:
        ids = [n["id"] for n in graph.get("nodes", [])
               if n.get("step", 0) == index and n["id"] in figures]
        if not ids:
            continue
        lines = [ids[i:i + max_line] for i in range(0, len(ids), max_line)]
        top = y
        widest = 0.0
        for line in lines:
            for i, beat_id in enumerate(line):
                placed[beat_id] = (margin + i * (screen_w + gap_x), y)
            widest = max(widest, len(line) * screen_w + (len(line) - 1) * gap_x)
            # **each line is only as tall as its own captions** (founder, 10 Dec: "less useless space
            # below each screen within the frame"). One allowance sized for the longest note in the
            # drawing left 350 pt of nothing under a one-line caption; the line now pays for what it
            # prints and nothing else, so the frame hugs its content.
            y += screen_h + max(_caption_h(figures[b]) for b in line) + gap_y
        # **the frame carries the number; the screens inside carry the number and a letter** (D-264):
        # the frame holding `5A`…`5N` says `5`, because the number identifies the group and the letter
        # identifies the drawing. A frame is not a screen and no longer pretends to be one.
        frame_number = "".join(ch for ch in ids[0] if ch.isdigit())
        frames.append((frame_number, margin, top, widest, (y - gap_y) - top))
        y += step_gap

    world_w = max([margin + f[4] for f in frames] + [margin]) + margin
    world_h = y - step_gap + band + margin

    # ---- the world: frames, then links underneath, then the nodes themselves ----------------
    body = []
    for label, fx, fy, fw, fh in frames:
        body.append(
            f'<div class="rank" style="left:{fx - 56:g}px; top:{fy - 74:g}px;'
            f' width:{fw + 90:g}px; height:{fh + 108:g}px">'
            f'<span class="rankn">{_esc(label)}</span></div>'
        )
        # **the commentary section hangs off the foot of the frame** — same width, same edge, its own
        # box, so the reserved room is visible as a place to write rather than as empty space inside
        # an outline. It carries nothing yet: the founder fills these in as the work goes on.
        body.append(
            f'<div class="comms" style="left:{fx - 56:g}px; top:{fy + fh + 34:g}px;'
            f' width:{fw + 90:g}px; height:{band:g}px"></div>'
        )

    rects = {bid: (px, py, screen_w, screen_h) for bid, (px, py) in placed.items()}

    def crossings(points, skip):
        """How many of the curve's samples land inside some *other* screen. A link is picked to
        avoid this first and to be short second, because a line that runs through a screen is not
        a shorter line, it is a wrong one."""
        hits = 0
        for bid, (bx, by, bw, bh) in rects.items():
            if bid in skip:
                continue
            for px, py in points:
                if bx < px < bx + bw and by < py < by + bh:
                    hits += 1
                    break
        return hits

    links = []
    used_corners = {}          # beat id -> the corner names some link actually lands on
    for edge in graph.get("edges", []):
        src, dst = placed.get(edge.get("from")), placed.get(edge.get("to"))
        if not src or not dst:
            continue
        trigger = edge.get("trigger")
        title = edge.get("source") or ""
        where = f'{_esc(edge["from"])} → {_esc(edge["to"])}: {_esc(title)}'
        label = trigger if trigger else "—"
        label_class = "linkl" + (" v" if not trigger else "")

        # **every corner is a socket, and the pair is chosen rather than assumed** (D-258). Each of
        # the sixteen corner pairs is scored on what the line would have to do: pass through another
        # screen (fatal), then how far it travels. Two screens side by side therefore join
        # `tr → tl`; two stacked join `bl → tl`; a link that would have to travel back up the page
        # finds the corner nearest the thing it is going to.
        best = None
        for name_s, s_pt in _corners(*rects[edge["from"]]):
            for name_t, t_pt in _corners(*rects[edge["to"]]):
                dx_c, dy_c = t_pt[0] - s_pt[0], t_pt[1] - s_pt[1]
                # a straight run first, then the same pair bowed either way: the bow is what gets a
                # link round a screen standing in the gap
                # the natural bow first, then the same pair pushed the other way if a screen stands
                # in it — `extra` shifts the bow the curve already has, rather than replacing it
                for extra in (0.0, -38.0, 38.0):
                    c1, c2 = _curve(s_pt, t_pt, extra)
                    pts = _points(s_pt, c1, c2, t_pt)
                    hit = crossings(pts, {edge["from"], edge["to"]})
                    travel = math.hypot(dx_c, dy_c)
                    cost = (hit * 100000 + travel + _pref(name_s, name_t, dx_c, dy_c)
                            + abs(extra) * 2)
                    if best is None or cost < best[0]:
                        best = (cost, s_pt, t_pt, c1, c2, name_s, name_t, pts)
        _, s_pt, t_pt, c1, c2, name_s, name_t, pts = best

        used_corners.setdefault(edge["from"], set()).add(name_s)
        used_corners.setdefault(edge["to"], set()).add(name_t)
        path = (f"M {s_pt[0]:g} {s_pt[1]:g} C {c1[0]:g} {c1[1]:g} "
                f"{c2[0]:g} {c2[1]:g} {t_pt[0]:g} {t_pt[1]:g}")
        if edge.get("kind") == "variant":
            classes = "link branch"
            extra = ' marker-end="url(#variants)"'
            if "<defs><marker" not in "".join(links):
                links.append('<defs><marker id="variants" viewBox="0 0 8 8" refX="7" refY="4" '
                             'markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
                             '<path d="M 0 0 L 8 4 L 0 8 z" fill="#5A5A6E"/></marker></defs>')
        elif trigger:
            classes = "link"
            extra = ""
        else:
            classes = "link void"
            extra = ""
        links.append(f'<path class="{classes}" d="{path}"{extra}><title>{where}</title></path>')

        # the label sits just off the line, on the side the line is not using: above a horizontal
        # cable, turned with a vertical one — the same rule the spine always had
        mx, my = pts[len(pts) // 2]
        horizontal = abs(t_pt[0] - s_pt[0]) >= abs(t_pt[1] - s_pt[1])
        if horizontal:
            links.append(f'<text class="{label_class}" x="{mx:g}" y="{my - 9:g}">{_esc(label)}</text>')
        else:
            # **inside the curve, not outside it.** A vertical label sat to the left of its arc, which
            # put it within a few points of the frame's own edge — and a rotated 22 pt word is 26 pt
            # tall across the page, so it crossed the border of the frame it belongs to. It now sits
            # between its arc and the screen, where there is nothing but gutter. (D-270)
            links.append(f'<text class="{label_class} vert" x="{mx + 20:g}" y="{my:g}"'
                         f' transform="rotate(-90 {mx + 20:g} {my:g})">{_esc(label)}</text>')

    nodes = []
    for beat_id, html_text in figures.items():
        if beat_id not in placed:
            continue
        nx, ny = placed[beat_id]
        # the socket: one per screen, on the exact top-left corner, so a link begins and ends on
        # the screen's own edge and the direction is read from the flow rather than from a glyph
        # **only the corners with a line on them carry a socket** (D-260): an unconnected ring is a
        # promise of a connection, and a screen nothing reaches should look like one. The thirteen
        # unlinked panels of the plan sheet therefore show no rings at all, which is the same finding
        # the legend states in words.
        sockets = "".join(f'<i class="sock {c}"></i>'
                          for c in ("tl", "tr", "bl", "br") if c in used_corners.get(beat_id, ()))
        marked = html_text.replace('<div class="shot">', f'<div class="shot">{sockets}', 1)
        # **the page holds every figure twice** — once in the row drawing, once here — so ids and the
        # `url(#…)` references to them are suffixed for this copy. Without it the two copies shared a
        # document-wide id space: 65 of 147 ids were duplicated and `bornplanet-…` was defined six
        # times, so a gradient could be answered by another screen's (the fault D-207 records).
        marked = re.sub(r'id="([^"]+)"', lambda m: f'id="{m.group(1)}-g"', marked)
        marked = re.sub(r'url\(#([^)]+)\)', lambda m: f'url(#{m.group(1)}-g)', marked)
        nodes.append(
            f'<div class="node" data-beat="{_esc(beat_id)}" '
            f'style="left:{nx:g}px; top:{ny:g}px">{marked}</div>'
        )

    # **the unreachable set is computed, not asserted.** A screen is unreachable when no edge touches
    # it — which the edges already say, so a hand-kept list beside them could only drift from them.
    linked = {e["from"] for e in graph.get("edges", [])} | {e["to"] for e in graph.get("edges", [])}
    unlinked = [bid for bid in figures if bid not in linked]
    legend_rows = "".join(f"<tr><td>{_esc(b)}</td></tr>" for b in unlinked)

    body_html = f"""
<div id="graph" data-w="{world_w:g}" data-h="{world_h:g}">
  <div id="world" style="width:{world_w:g}px; height:{world_h:g}px">
    {''.join(body)}
    <svg class="links" width="{world_w:g}" height="{world_h:g}"
         viewBox="0 0 {world_w:g} {world_h:g}">{''.join(links)}</svg>
    {''.join(nodes)}
  </div>
  <div id="glegend">
    <b>the canvas</b>
    <span><em>scroll</em> pans, both ways · <em>drag</em> pans · <em>pinch</em> or <em>ctrl</em>+wheel
      zooms · <em>⌘/ctrl</em> <em>+</em> <em>−</em> jump a step · <em>F</em> fit · <em>1</em> one to one ·
      <em>0</em> reset · <em>V</em> rows</span>
    <span>A line is a transition; the label is the gesture that makes it. A <b>dashed</b> line has
      an action no document names — the dash is the label.</span>
    <details><summary>unreachable screens ({len(unlinked)}) — nothing points at them
      </summary><table>{legend_rows}</table></details>
  </div>
  <div id="zoom">
    <button id="zout" title="smaller (−)" aria-label="zoom out">−</button>
    <button id="zval" title="reset the view (0)">100%</button>
    <button id="zin" title="bigger (+)" aria-label="zoom in">+</button>
  </div>
</div>
"""

    css = """
  /* ---- the node canvas (D-251) --------------------------------------------------------------
     The rows and the canvas are two views of one manifest: the same <figure>, placed instead of
     stacked. Nothing about a screen changes between them, which is what makes the canvas safe to
     design on — it cannot state something the row drawing does not. */
  body[data-view="graph"] h1,
  body[data-view="graph"] p.sub,
  body[data-view="graph"] p.small,
  body[data-view="graph"] .bar,
  body[data-view="graph"] .wrap { display:none }
  #graph { position:fixed; inset:0; overflow:auto; background:#08080C; cursor:grab;
           touch-action:pan-x pan-y; overscroll-behavior:contain;
           scrollbar-width:thin; scrollbar-color:#26262F #08080C }
  #graph::-webkit-scrollbar { width:10px; height:10px }
  #graph::-webkit-scrollbar-thumb { background:#26262F; border-radius:6px }
  #graph::-webkit-scrollbar-track { background:#08080C }
  /* the canvas is a fixed layer, so it has to be taken out of the way for the row drawing rather
     than merely left underneath it */
  body[data-view="rows"] #graph, body[data-view="rows"] #glegend { display:none }
  #graph.drag { cursor:grabbing }
  #world { position:absolute; left:0; top:0; transform-origin:0 0; pointer-events:none;
           /* the box is the world **at this zoom**, set in JS, because a transformed element does
              not extend its parent's scroll range by itself — and the numbers must agree or the
              canvas can only be panned as far as its unscaled size. Nothing inside the world takes
              a pointer, so a drag anywhere on the canvas pans it, including over a screen. */
           width:100px; height:100px }
  .links { pointer-events:none }

  /* a column is a step, and the frame around it is the group — Blender's frame node, in this
     page's ink. The step number is the only thing in the canvas allowed to be that quiet. */
  /* **a step is a faint outline, not a filled box** (founder, 10 Dec): the screens are the only
     things on this canvas allowed to be solid, and a filled frame made fourteen boxes of one page.
     The label sits in a page-coloured chip, so the outline is broken — transparent — wherever a
     word crosses it, which is why the id and the note look painted over the edge rather than on it. */
  .rank { position:absolute; border:1px solid #FFFFFF3D; border-radius:18px 18px 0 0;
          background:transparent }
  /* the commentary section: the frame's foot, opened into a box. No top edge of its own, so the two
     read as one frame with a footer rather than as two stacked boxes. */
  .comms { position:absolute; border:1px solid #FFFFFF3D; border-top:none;
           border-radius:0 0 18px 18px; background:transparent }  .rankn { position:absolute; left:20px; top:-15px; padding:0 10px; background:#08080C;
           font:600 22px/34px ui-monospace,SFMono-Regular,Menlo,monospace; color:#C6C6D8 }

  /* the figures keep their own markup; only the rulers leave, because a ruler per node is noise on
     a canvas whose job is placement. Turn them back on and the canvas still works. */
  /* the two ruler tracks collapse to nothing, so the screen's own corner *is* the node's corner —
     and the socket is placed as a grid item in the screen's cell, which makes it exact rather than
     arithmetic. A figure's corner and its screen's corner being the same point is what lets every
     link endpoint in graph.json mean one thing. */
  body[data-view="graph"] .shot { grid-template-columns:0 402px; grid-template-rows:0 874px }
  body[data-view="graph"] .rt, body[data-view="graph"] .rl { display:none }
  .node { position:absolute; width:402px }
  /* a <figure> carries the browser's own margin (`1em 40px`), which is enough to put the socket
     off the screen's corner — so the canvas zeroes it and the corner is the corner */
  .node, .node figure { margin:0 }
  .node figcaption { margin:10px 0 0; max-width:402px }
  /* **the canvas chrome is one type size** (founder, 10 Dec): the id, the beat's name and its notes
     are all 12.5px, and only weight and ink separate them. The screens inside the nodes are
     untouched — their typography is judged and this change does not reopen it. */
  .node figcaption, .node figcaption b { font-size:22px; line-height:1.5 }
  .node figcaption b { font-weight:600; letter-spacing:0 }
  .node figcaption { color:#8D8D99 }

  /* the socket: transparent, so the screen shows through it, with a hairline so the corner reads as
     a jack. It is drawn above the links, so a cable looks plugged in rather than buried. */
  /* **every corner is a socket** (D-258), so a link can arrive at whichever corner it is coming
     from. They are placed as grid items in the screen's own cell, which is what makes a corner the
     corner rather than arithmetic that can drift. */
  /* **half the ring hangs outside its corner by a negative margin, not by a transform.** An
     `align-self:end` box already sits with its *edge* on the corner, so translating it back by half
     its own height moved it a further half above the corner — which is why the bottom-left rings sat
     13 pt high and a line ending on the corner missed them. The margin puts each centre exactly on
     the corner it names, in both axes, for all four. */
  .sock { grid-column:2; grid-row:2; position:relative; z-index:3;
          box-sizing:border-box; width:13px; height:13px;
          border:1px solid #3E3E4E; border-radius:50%; background:transparent }
  .sock.tl { justify-self:start; align-self:start; margin:-6.5px 0 0 -6.5px }
  .sock.tr { justify-self:end;   align-self:start; margin:-6.5px -6.5px 0 0 }
  .sock.bl { justify-self:start; align-self:end;   margin:0 0 -6.5px -6.5px }
  .sock.br { justify-self:end;   align-self:end;   margin:0 -6.5px -6.5px 0 }

  .links { position:absolute; left:0; top:0; overflow:visible; pointer-events:none }
  .link { fill:none; stroke:#4E6B8C; stroke-width:1.4 }
  .link.void { stroke:#33333F; stroke-dasharray:4 6 }
  /* a variant is a branch off its step's first screen: thinner, greyer, and arrowed, so the eye
     keeps the spine even when a line is four screens of variants wide */
  .link.branch { stroke-width:1; stroke:#5A5A6E }
  .linkl { font:500 22px -apple-system,system-ui,Segoe UI,sans-serif; fill:#9FB6CE;
           text-anchor:middle; paint-order:stroke; stroke:#08080C; stroke-width:4;
           stroke-linejoin:round }
  .linkl.v { fill:#4A4A57 }
  .linkl.vert { text-anchor:middle }

  #glegend { position:fixed; right:26px; top:22px; z-index:6;
             max-width:min(680px, calc(100vw - 60px));
             background:#0E0E15ED; border:1px solid #1D1D26; border-radius:12px;
             padding:14px 18px; color:#9A9AA8; font-size:18px; line-height:1.6 }
  /* **zoom has its own control** (D-254): the wheel is left to scroll, so the one thing it cannot
     do is decide how big the drawing is. The percentage doubles as the reset */
  #zoom { position:fixed; right:22px; bottom:22px; z-index:7; display:flex; align-items:stretch;
          background:#0E0E15ED; border:1px solid #1D1D26; border-radius:10px; overflow:hidden;
          font:500 13px/1 -apple-system,system-ui,Segoe UI,sans-serif }
  #zoom button { appearance:none; border:0; background:transparent; color:#C9C9D4; width:38px;
                 height:34px; font:500 17px/1 -apple-system,system-ui,sans-serif; cursor:pointer }
  #zoom button:hover { background:#1B1B24 }
  #zoom button:active { background:#26262F }
  #zoom #zval { border:0; background:transparent; color:#9A9AA8; width:56px; cursor:pointer;
                font:500 12px/1 ui-monospace,SFMono-Regular,Menlo,monospace;
                border-left:1px solid #1D1D26; border-right:1px solid #1D1D26 }
  #glegend b { color:#DCDCE4; font-weight:600 }
  #glegend em { color:#A9A9B6; font-style:normal; font-weight:500 }
  #glegend span { display:block }
  #glegend details { margin-top:6px }
  #glegend summary { cursor:pointer; color:#A9A9B6 }
  #glegend table { border-collapse:collapse; margin-top:8px; max-width:620px }
  #glegend td { padding:3px 12px 3px 0; vertical-align:top }
  #glegend td:first-child { color:#DCDCE4; font:500 15px ui-monospace,SFMono-Regular,Menlo,monospace;
                            white-space:nowrap }
"""

    js = """
<script>
/* the canvas is a viewer, not an editor: nothing here writes anything (D-251) */
(function () {
  const g = document.getElementById('graph');
  if (!g) return;
  const world = document.getElementById('world');
  const zoomIn = document.getElementById('zin');
  const zoomOut = document.getElementById('zout');
  const zoomVal = document.getElementById('zval');
  const W = +g.dataset.w, H = +g.dataset.h;
  // **pan is the scroll position, zoom is the scale** (D-254). The container scrolls natively, so a
  // wheel, a trackpad's two axes, shift+wheel, the keyboard's scroll keys, a fling and the scrollbars
  // all work and all agree. Only the scale is ours. An earlier version scrolled *and* translated the
  // content by the scroll offset: the translate moved the world out of its own scroll range, the
  // range collapsed, the scroll snapped to zero, and the canvas could not be panned at all.
  let z = 1;
  const MIN = 0.04, MAX = 3;
  const clamp = (v, lo, hi) => Math.min(hi, Math.max(lo, v));

  // the box is the world at this zoom, so `scrollLeft`/`scrollTop` can reach all of it
  function scale() {
    world.style.width = W * z + 'px';
    world.style.height = H * z + 'px';
    world.style.transform = `scale(${z})`;
    void world.offsetHeight;          // commit the new scroll range before anything reads it
    if (zoomVal) zoomVal.textContent = Math.round(z * 100) + '%';
  }
  const centre = () => ({
    x: (g.scrollLeft + g.clientWidth / 2) / z,
    y: (g.scrollTop + g.clientHeight / 2) / z,
  });
  // centre a world point in the view — for `fit`, `reset` and the zoom buttons, where "the middle"
  // is the right thing to hold still
  function centreOn(wx, wy) {
    g.scrollLeft = wx * z - g.clientWidth / 2;
    g.scrollTop = wy * z - g.clientHeight / 2;
  }
  /**
   * **Zoom holds a point still where it already is, and never centres it.** `vx`/`vy` are the point's
   * offset inside the viewport; a pinch or a ctrl+wheel passes the cursor's, so the drawing grows
   * around the cursor and the picture does not move. Leaving them out centres the point instead,
   * which is right for a button and wrong for a pinch: it drags the content toward the middle of the
   * window on every event, which reads exactly like the canvas scrolling while it zooms.
   */
  function zoomTo(next, wx, wy, vx, vy) {
    next = clamp(next, MIN, MAX);
    if (next === z) return;
    if (wx === undefined) { const c = centre(); wx = c.x; wy = c.y; }
    z = next;
    scale();
    if (vx === undefined) { vx = g.clientWidth / 2; vy = g.clientHeight / 2; }
    g.scrollLeft = wx * z - vx;
    g.scrollTop = wy * z - vy;
  }
  function reset() {
    // a book opens at a readable width: the whole canvas fitted across the window, at the top of
    // the page. `?z=` and `?x=`/`?y=` still pin a view so a place can be linked to instead of
    // described — there, x and y are world coordinates and that point is centred.
    const q = new URLSearchParams(location.search);
    z = clamp(+(q.get('z') || Math.min(0.72, (g.clientWidth - 60) / W)), MIN, MAX);
    scale();
    if (q.has('x') || q.has('y')) centreOn(+(q.get('x') || 0), +(q.get('y') || 0));
    else { g.scrollLeft = 0; g.scrollTop = 0; }
  }
  function fit() {
    z = clamp(Math.min((g.clientWidth - 80) / W, (g.clientHeight - 80) / H), MIN, MAX);
    scale();
    centreOn(W / 2, H / 2);
  }

  // **pinch and ctrl+wheel zoom; every other wheel scrolls.** A trackpad pinch arrives as a wheel
  // event with `ctrlKey` set, which is the case worth taking — and it is also what a mouse sends for
  // ctrl+wheel, so both gestures land here and both hold the point under the cursor still.
  g.addEventListener('wheel', e => {
    if (!e.ctrlKey) return;
    e.preventDefault();
    const r = g.getBoundingClientRect();
    const vx = e.clientX - r.left, vy = e.clientY - r.top;
    const wx = (g.scrollLeft + vx) / z;
    const wy = (g.scrollTop + vy) / z;
    // a third of the first rate: a pinch arrives as a stream of small deltas, so the exponent is
    // what decides whether the drawing creeps or leaps (founder, 10 Dec)
    zoomTo(z * Math.exp(-e.deltaY * (e.deltaMode === 1 ? 0.02 : 0.0032)), wx, wy, vx, vy);
  }, { passive: false });

  // dragging pans through the same scroll position, so a drag and a scrollbar cannot disagree
  let drag = null;
  g.addEventListener('pointerdown', e => {
    if (e.button !== 0) return;
    drag = { x: e.clientX, y: e.clientY, sl: g.scrollLeft, st: g.scrollTop };
    g.classList.add('drag');
    g.setPointerCapture(e.pointerId);
  });
  g.addEventListener('pointermove', e => {
    if (!drag) return;
    g.scrollLeft = drag.sl - (e.clientX - drag.x);
    g.scrollTop = drag.st - (e.clientY - drag.y);
  });
  const stopDrag = () => { drag = null; g.classList.remove('drag'); };
  g.addEventListener('pointerup', stopDrag);
  g.addEventListener('pointercancel', stopDrag);

  // the legend and the zoom box are fixed siblings of the canvas, not children of it, so a pinch
  // with the cursor over one of them never reaches the handler above and falls through to the
  // browser's own page zoom. This catches that case and nothing else.
  document.addEventListener('wheel', e => {
    if (e.ctrlKey && document.body.dataset.view === 'graph') e.preventDefault();
  }, { passive: false });

  zoomIn.addEventListener('click', () => zoomTo(z * 1.25));
  zoomOut.addEventListener('click', () => zoomTo(z / 1.25));
  zoomVal.addEventListener('click', () => zoomTo(1));

  const view = name => { document.body.dataset.view = name; if (name === 'graph') scale(); };
  document.addEventListener('keydown', e => {
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    const k = e.key;
    // ctrl/⌘ + or − or 0 are the browser's own zoom and are deliberately left alone
    if (k === '+' || k === '=') zoomTo(z * 1.25);
    else if (k === '-' || k === '_') zoomTo(z / 1.25);
    else if (k.toLowerCase() === 'f') fit();
    else if (k === '1') zoomTo(1);
    else if (k === '0') reset();
    else if (k.toLowerCase() === 'v') {
      const now = document.body.dataset.view === 'graph' ? 'rows' : 'graph';
      view(now);
    }
  });

  // `?view=rows` starts on the row drawing, so either view can be linked to
  const start = new URLSearchParams(location.search).get('view');
  view(start === 'rows' ? 'rows' : 'graph');
  reset();
})();
</script>
"""

    return body_html, css, js
