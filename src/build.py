"""Assemble the front page HTML from the stories, scenes and map. Usage: python3 src/build.py <out.html>"""
import html
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from stories import DATE, DEK, NUMBERS, LEAD, PANELS, ALSO, NOT_TODAY  # noqa: E402
from scenes import SCENES  # noqa: E402
from worldmap import world_map  # noqa: E402

e = html.escape


def panel(n, story):
    scene, tag, region, head, line, src, badge, _lon, _lat = story[:9]
    why = f'<div class="why"><b>WHY IT MATTERS</b> {e(story[9])}</div>' if len(story) > 9 else ''
    return (f'<div class="p"><div class="pic">{SCENES[scene]()}<div class="num">{n}</div>'
            f'<div class="tag">{e(tag)}</div></div><div class="body"><div class="reg">{e(region)}</div>'
            f'<h2>{e(head)}</h2><p>{e(line)}</p>{why}<div class="foot"><span class="src">{e(src)}</span>'
            f'<span class="badge {badge}">{badge}</span></div></div></div>')


def page():
    stories = LEAD + PANELS
    total = len(stories) + len(ALSO)
    pins = [(i + 1, s[7], s[8]) for i, s in enumerate(stories) if s[7] is not None]

    out = ['<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="style.css"></head><body>']
    out.append(f'<div class="mast"><div class="kick"><span>THE WORLD IN ONE DAY</span>'
               f'<span class="meta"><b>{total} STORIES · 20+ COUNTRIES</b> · EVERY STORY SOURCED · '
               f'TIMES UTC UNLESS MARKED</span></div><h1>{DATE}</h1>'
               f'<div class="dek">{e(DEK)}</div></div>')
    out.append('<div class="nums"><div class="lbl">THURSDAY<br>IN NUMBERS</div>'
               + "".join(f'<div class="n"><b>{e(v)}</b><span>{e(t)}</span></div>' for v, t in NUMBERS) + '</div>')
    out.append('<div class="row lead">' + "".join(panel(i + 1, s) for i, s in enumerate(LEAD)) + '</div>')
    first, second = PANELS[:5], PANELS[5:]
    out.append('<div class="row small">' + "".join(panel(i + 4, s) for i, s in enumerate(first)) + '</div>')
    out.append('<div class="row small">' + "".join(panel(i + 9, s) for i, s in enumerate(second)) + '</div>')
    out.append('<div class="bottom"><div class="box map"><h3>WHERE IT HAPPENED<span>PINS 1–13</span></h3>'
               + world_map(pins) + '</div>')
    out.append(f'<div class="box"><h3>ALSO ON THURSDAY 3 DECEMBER<span>{len(ALSO)} MORE</span></h3><div class="also">'
               + "".join(f'<div><b>{e(r)}</b> {e(t)} <i>{e(s)}</i></div>' for r, t, s in ALSO) + '</div></div></div>')
    out.append(f'<div class="notday"><b>NOT 3 DECEMBER, LEFT OUT:</b> {e(NOT_TODAY)}</div>')
    out.append('<div class="legend"><span>Every story above happened or was first reported on Thursday 3 December 2026 '
               '(any time zone). Scenes are drawn, not photographs.</span>'
               '<span>CONFIRMED 2+ outlets · REPORTED 1 · OFFICIAL · TODAY / FORECAST: scheduled</span></div>')
    out.append('</body></html>')
    return "".join(out)


if __name__ == "__main__":
    Path(sys.argv[1]).write_text(page())
