#!/usr/bin/env python3
"""Generate the semantic interactive mockup (`samples/mockup/index.html`, D-423).

Reads the figures `scripts/paper.py` has just generated (`samples/ghost/figures.json`), the CSS
from the sheet, `design/graph.json` and `scripts/mockup.js`. No coordinate map exists: every
control in a figure is a `data-act` element and the runtime attaches one delegated listener.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GHOST = ROOT / "samples" / "ghost"
OUT = ROOT / "samples" / "mockup" / "index.html"


def main():
    figures = json.loads((GHOST / "figures.json").read_text())
    page = (GHOST / "index.html").read_text()
    css = re.search(r"<style>(.*?)</style>", page, re.S).group(1)
    graph = json.loads((ROOT / "design" / "graph.json").read_text())
    js = (ROOT / "scripts" / "mockup.js").read_text()
    js = js.replace("/*__GRAPH__*/{ edges: [], tabbar: {} }",
                    json.dumps({"edges": [{"from": e["from"], "to": e["to"],
                                            "trigger": e.get("trigger"), "kind": e.get("kind")}
                                           for e in graph.get("edges", [])],
                                "tabbar": graph.get("tabbar", {})}))

    sections = "".join(
        f'<section class="screen" data-id="{bid}">{fig}</section>'
        for bid, fig in figures.items()
    )
    extra_css = """
    body{margin:0;background:#08080C;color:#9C9CA8;
         font:13px/1.5 -apple-system,system-ui,"Segoe UI",sans-serif;
         display:flex;flex-direction:column;align-items:center;padding:16px 0 40px}
    #hud{width:402px;display:flex;align-items:baseline;gap:12px;margin:0 0 12px;color:#6E6E7A}
    #hud b{color:#C9C9D2;font-weight:600}
    #back,#home{position:fixed;top:68px;z-index:20;font:inherit;font-size:13px;color:#C9C9D2;
      background:#17171F;border:1px solid #2E2E3A;border-radius:16px;padding:8px 14px;
      cursor:pointer;text-decoration:none}
    #back{right:calc(50% + 214px)} #home{right:calc(50% + 300px)}
    #back:hover,#home:hover{background:#1F1F2A;border-color:#45455A}
    #back:disabled{opacity:0.35;cursor:default}
    #stage{position:relative;width:402px;height:874px;border-radius:11px;overflow:hidden;
           background:#000;box-shadow:0 0 0 1px #FFFFFF30,0 24px 80px #000}
    .screen{display:none;position:absolute;inset:0;width:402px;height:874px}
    .screen.on{display:block}
    .screen figure{margin:0}
    .screen .shot{display:block;position:relative;width:402px;height:874px}
    .screen .rt,.screen .rl,.screen .grid,.screen .origin,.screen figcaption{display:none!important}
    .screen .panel{position:relative;width:402px;height:874px;border-radius:0;overflow:hidden;
                   background:#000;box-shadow:none}
    /* words and SVG are not click targets: the semantic action regions underneath are */
    .screen .copy,.screen .prow,.screen .cap,.screen svg{pointer-events:none}
    .screen .act{display:block!important;position:absolute;z-index:6;background:transparent;
                 cursor:pointer;border-radius:8px}
    /* explicit layering for the regions that must win: the tab bar, and a prompt over its scrim */
    .screen .act[data-act^="tab:"]{z-index:7}
    .screen .act[data-act="prompt:outside"]{z-index:8}
    .screen .act[data-act^="prompt:yes"],.screen .act[data-act^="prompt:no"]{z-index:9}
    .screen .act:hover{outline:1px solid #FFFFFF24}
    """
    html = (
        '<!doctype html><meta charset="utf-8"><title>planetc — mockup</title>'
        '<meta http-equiv="cache-control" content="no-store, no-cache, must-revalidate">'
        '<style>' + css + extra_css + '</style>'
        '<div id="hud"><b id="hname">0A</b>'
        '<span id="hint">semantic mockup — click controls, hover shows live areas</span></div>'
        '<div id="stage">' + sections + '</div>'
        '<button id="back" title="back (Esc)">‹ back</button>'
        '<a id="home" href="/" title="the master sheet (localhost:8766)">⌂ base</a>'
        '<script>' + js + '</script>'
    )
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(html)
    print(f"mockup: {len(figures)} screens → {OUT.relative_to(ROOT)}")
    print("  open http://localhost:8766/samples/mockup/   (or ?s=6A)")


if __name__ == "__main__":
    main()
