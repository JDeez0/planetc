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


def _note_w(margin, count, screen_w, gap_x, note_w):
    """A commentary box's width, from the row it sits beside and no second table.

    Its left edge is one gutter after the row's last screen, so a note is always beside its subject;
    its right edge is a slot's own right edge — the fourth slot's for a row of three or fewer, so every
    short row's notes agree on where they end, and **one slot further out when the row is three wide**
    (founder, 10 Dec), because the longest content on the canvas was paying for the narrowest note."""
    base = max(3, count) + (1 if count == 3 else 0)
    return (base - count) * (screen_w + gap_x) + note_w


def _note_h(text, width):
    """The commentary box's height, estimated from its own words.

    **A box is a minimum height, not a height** (founder, 10 Dec): the rule still says half a screen
    beside a narrow row and a third beside a wide one, but prose longer than that grows the box and
    pushes the rows below it down. So the row is measured before it is placed — overestimate the
    wrap and the canvas pays a few points of air; underestimate it and the note runs into the row
    underneath. 12.2 px to the character is measured against the captions' own 22 pt face, and the
    line box is the 33 pt they use."""
    if not text:
        return 0.0
    inner = max(120.0, width - 48.0)
    per_line = inner / 12.2
    lines = 0
    for para in text.split("\n"):
        lines += max(1, math.ceil(len(para) / per_line))
    # 20 above the label, the label's own line, its gap, then the prose, then 24 below
    return 20.0 + 33.0 + 12.0 + lines * 33.0 + 24.0


def _note_html(text):
    """Backticks become emphasis, everything else is escaped: a note is data, never markup."""
    parts = text.split("`")
    out = "".join(f"<em>{_esc(p)}</em>" if i % 2 else _esc(p) for i, p in enumerate(parts))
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
    # the commentary box is a screen's width and a third of its height, so it reads as a footnote to
    # the row rather than as another screen (founder, 10 Dec). Both come from the screen itself, so
    # there is no second pair of numbers to keep in step with the canvas.
    note_w, note_h = screen_w, screen_h / 3

    # **the flow reads downwards, like the lines of a book** (D-252), and **nothing is boxed**. A step
    # is one line, only as long as the step has screens; past `maxLine` the rest of the step starts a
    # new line further down. Each line ends in a **commentary box** at its own right edge, so a note
    # always sits beside the row it is about — which is what the frame and its foot were for, without
    # a box around every group (founder, 10 Dec).
    placed = {}
    rows = []                                    # (how many screens, y, row height)
    y = margin
    notes = graph.get("notes", {}) or {}

    steps = sorted({n.get("step", 0) for n in graph.get("nodes", [])})
    for index in steps:
        ids = [n["id"] for n in graph.get("nodes", [])
               if n.get("step", 0) == index and n["id"] in figures]
        if not ids:
            continue
        for start_i in range(0, len(ids), max_line):
            line = ids[start_i:start_i + max_line]
            for i, beat_id in enumerate(line):
                placed[beat_id] = (margin + i * (screen_w + gap_x), y)
            # a line is only as tall as its own captions, so a short row does not pay for a long note
            row_h = screen_h + max(_caption_h(figures[b]) for b in line)
            # **and no row is shorter than the commentary beside it** (founder, 10 Dec): the box is
            # sized from its own prose first, so growing words push the next row down instead of
            # overflowing into it.
            note_w_here = _note_w(margin, len(line), screen_w, gap_x, note_w)
            row_h = max(row_h, _note_h(notes.get(line[0], ""), note_w_here))
            rows.append((len(line), y, row_h, line[0]))
            y += row_h + gap_y

    world_h = y - gap_y + margin

    body = []
    if rows:
        # **a box grows leftwards, never rightwards.** Its right edge is where it always was — the
        # fourth screen's slot for a row of three or fewer, the row's own next slot for a wider one —
        # and only the empty space *between* a short row and its notes is taken up, so a one-screen
        # row's box runs from its screen to that same right edge and fills the two slots beside it
        # (founder, 10 Dec). Nothing that had no hole gets wider.
        rightmost = 0.0
        for count, ny, nh, anchor in rows:
            nx = margin + count * (screen_w + gap_x)
            width = _note_w(margin, count, screen_w, gap_x, note_w)
            right = nx + width
            # **the world box is the content's box** (founder, 15 Dec): `rightmost` was never updated,
            # so `world_w` stayed at the margin (170) and the canvas's scroll range came only from
            # children overflowing a 170 px box — which broke panning/zooming in browsers that compute
            # scrollable overflow from the box. The widest row's right edge ends the world.
            rightmost = max(rightmost, right)
            # **a box that needed filling is a third of a screen tall; a box that is already a
            # screen wide gets half.** The narrow ones therefore have room for real prose without the
            # wide ones (which swallowed two slots) growing into their row (founder, 10 Dec).
            height = screen_h / 2 if width <= note_w + 0.5 else note_h
            height = max(height, _note_h(notes.get(anchor, ""), width))
            prose = notes.get(anchor, "")
            body.append(
                f'<div class="note" style="left:{nx:g}px; top:{ny:g}px;'
                f' width:{width:g}px; height:{height:g}px">'
                f'<span class="nl">comments:</span>'
                + (f'<div class="nb">{_note_html(prose)}</div>' if prose else "")
                + '</div>'
            )
        world_w = rightmost + margin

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
  <details id="glegend" open>
    <summary><b>the canvas</b><i class="chev" aria-hidden="true">▾</i></summary>
    <div class="gbody">
      <span><em>scroll</em> pans, both ways · <em>drag</em> pans · <em>pinch</em> or <em>ctrl</em>+wheel
        zooms · <em>⌘/ctrl</em> <em>+</em> <em>−</em> jump a step · <em>F</em> fit · <em>1</em> one to one ·
        <em>0</em> reset · <em>V</em> rows · <em>I</em> this box · <em>G</em> grid · <em>U</em> units ·
        <em>B</em> baselines</span>
      <span>A line is a transition; the label is the gesture that makes it. A <b>dashed</b> line has
        an action no document names — the dash is the label.</span>
      <div class="gctl" id="gcontrols" aria-label="view controls">
        <span class="gl">grid</span>
        <button type="button" data-cell-control="off" class="on">off</button>
        <button type="button" data-cell-control="40">40 pt</button>
        <button type="button" data-cell-control="20">20 pt</button>
        <span class="gl">ruler</span>
        <button type="button" data-unit-control class="on">units</button>
        <span class="gl">baselines</span>
        <button type="button" data-base-control title="a hairline at every text baseline — off by default">B</button>
      </div>
      <details class="unreach"><summary>unreachable screens ({len(unlinked)}) — nothing points at them
        </summary><table>{legend_rows}</table></details>
    </div>
  </details>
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

  /* **a commentary box at the end of each line** (founder, 10 Dec). The frame that held a group of
     screens, and the section at its foot, are both gone: a row ends in the place its notes go, and a
     group is read from the screen ids rather than from a box drawn round them. The box is empty and
     always in the same ink as the screens' own edge. */
  .note { position:absolute; border:1px solid #FFFFFF3D; border-radius:18px;
          background:transparent }
  /* the box says what it is, where the writing begins, in the same ink the screens' captions use */
  .note .nl { position:absolute; left:24px; top:20px; color:#8D8D99;
              font:400 22px/1.3 -apple-system,system-ui,Segoe UI,sans-serif }
  /* **the note itself** (founder, 10 Dec): the founder's own words, one type size under the label's
     and in a brighter ink, measured by the box's own height so it never runs past the foot */
  .note .nb { position:absolute; left:24px; right:24px; top:65px; color:#C4C4D0;
              font:400 22px/1.5 -apple-system,system-ui,Segoe UI,sans-serif;
              letter-spacing:-0.1px }
  .note .nb em { font-style:italic; color:#DCDCE4 }

  /* the figures keep their own markup; only the rulers leave, because a ruler per node is noise on
     a canvas whose job is placement. Turn them back on and the canvas still works. */
  /* the two ruler tracks collapse to nothing, so the screen's own corner *is* the node's corner —
     and the socket is placed as a grid item in the screen's cell, which makes it exact rather than
     arithmetic. A figure's corner and its screen's corner being the same point is what lets every
     link endpoint in graph.json mean one thing. */
  body[data-view="graph"] .shot { grid-template-columns:0 402px; grid-template-rows:0 874px;
                                  position:relative }
  /* **the rulers stay on the canvas too** (founder, 15 Dec): they sit outside the screen in the
     gutters a node's 130 px gap leaves, absolutely positioned so the screen's corner is still the
     node's corner and every link endpoint keeps meaning the same point. They scale with the drawing
     like every other part of it — fixing their size against the zoom made them enormous in world
     coordinates when zoomed out and spilled the canvas's scroll box, so they keep the sheet's own
     9.5 px in world units and the world transform does the rest (founder, 15 Dec). */
  body[data-view="graph"] .rt { display:block; position:absolute; left:0; top:-16px;
                                width:402px; height:16px }
  body[data-view="graph"] .rl { display:block; position:absolute; left:-22px; top:0;
                                width:22px; height:874px }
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

  /* **the box folds** (founder, 10 Dec): it is a reference, not something to read every session, so
     it is a <details> whose summary is the chip that stays. Collapsed it is one line in the corner
     and the canvas underneath is unobstructed; the state is remembered, so a session sets it once.
     `I` does the same from the keyboard. */
  #glegend { position:fixed; right:26px; top:22px; z-index:6;
             max-width:min(680px, calc(100vw - 60px));
             background:#0E0E15ED; border:1px solid #1D1D26; border-radius:12px;
             color:#9A9AA8; font-size:18px; line-height:1.6 }
  #glegend > summary { list-style:none; display:flex; align-items:center; gap:10px;
                       padding:11px 16px; cursor:pointer; border-radius:12px;
                       user-select:none }
  #glegend > summary::-webkit-details-marker { display:none }
  #glegend > summary:hover { background:#16161F }
  #glegend[open] > summary { border-bottom:1px solid #1A1A22; border-radius:12px 12px 0 0 }
  #glegend .chev { margin-left:auto; font-style:normal; color:#6E6E7C; font-size:15px;
                   transition:transform .15s }
  #glegend[open] .chev { transform:rotate(180deg) }
  #glegend .gbody { padding:10px 16px 14px }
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
  #glegend .unreach { margin-top:8px }
  /* **the view controls live in the card too** (founder, 15 Dec): the grid, the labels and the
     baseline guides used to be reachable only by leaving the canvas for the row drawing, which is
     where the half-applied state bit. One control set, the same state, both views. */
  #glegend .gctl { display:flex; flex-wrap:wrap; align-items:center; gap:6px 8px;
                   margin-top:12px; padding-top:10px; border-top:1px solid #1A1A22 }
  #glegend .gctl .gl { display:inline; color:#6E6E7C; font-size:14px; letter-spacing:.07em;
                       text-transform:uppercase; margin-left:8px }
  #glegend .gctl .gl:first-child { margin-left:0 }
  #glegend .gctl button { font:inherit; font-size:15px; line-height:1.2; color:#9C9CA8;
                          background:#17171F; border:1px solid #26262F; border-radius:6px;
                          padding:2px 10px; cursor:pointer }
  #glegend .gctl button:hover { border-color:#3A3A48; color:#C9C9D4 }
  #glegend .gctl button.on { color:#0B0B10; background:#DCEBFF; border-color:#DCEBFF }
  #glegend .unreach > summary { cursor:pointer; color:#A9A9B6 }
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

  // **the world box is the world at 1:1; the transform is the zoom.** It used to set the box to
  // `W * z` and *then* scale it, so the box rendered at `W * z²` — bigger than the drawing when
  // zoomed in (thousands of px of empty scroll to the right and below) and smaller when zoomed out,
  // where the scroll range fell back to overflowing children. The unscaled box plus the transform
  // makes the scroll range exactly the drawing's own extent at every zoom.
  function scale() {
    world.style.width = W + 'px';
    world.style.height = H + 'px';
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
    // the opening zoom is the same 72 % it has always been; `F` fits the whole world
    z = clamp(+(q.get('z') || 0.72), MIN, MAX);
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
    // the legend and the zoom box sit inside the canvas element but are not the drawing: a drag
    // begun on either should not pan, and pointer capture on the canvas would swallow their clicks
    if (e.target.closest('#glegend, #zoom')) return;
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

  // **the reference box folds and remembers** — it is a fixed layer over the canvas, so at full height
  // it covers the top-right of the drawing; a session that does not need it collapses it once and the
  // choice survives the reload. `I` toggles it from the keyboard, beside `V`, which changes the view.
  const legend = document.getElementById('glegend');
  try {
    if (localStorage.getItem('planetc.legend') === 'closed') legend.open = false;
  } catch (_) { /* storage denied: the box simply starts open */ }
  legend.addEventListener('toggle', () => {
    try { localStorage.setItem('planetc.legend', legend.open ? 'open' : 'closed'); } catch (_) {}
  });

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
    else if (k.toLowerCase() === 'i') legend.open = !legend.open;
  });

  // `?view=rows` starts on the row drawing, so either view can be linked to
  const start = new URLSearchParams(location.search).get('view');
  view(start === 'rows' ? 'rows' : 'graph');
  reset();
})();
</script>
"""

    return body_html, css, js
