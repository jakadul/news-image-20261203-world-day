"""Text-free vector scenes, one per story. Each returns an <svg> drawn on a 320x120 canvas."""

import random


def _svg(body, defs=""):
    return ('<svg viewBox="0 0 320 120" preserveAspectRatio="xMidYMid slice" '
            'xmlns="http://www.w3.org/2000/svg"><defs>' + defs + '</defs>' + body + '</svg>')


def _sky(id_, top, bottom):
    return (f'<linearGradient id="{id_}" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/></linearGradient>')


def _windows(x, y, w, h, lit="#ffd98a", dark="#3b4660", seed=1):
    rnd = random.Random(seed)
    out = []
    for yy in range(y + 5, y + h - 6, 9):
        for xx in range(x + 4, x + w - 5, 8):
            out.append(f'<rect x="{xx}" y="{yy}" width="4" height="5" fill="{lit if rnd.random() < .45 else dark}"/>')
    return "".join(out)


def _smoke(x, y, n=5, seed=3):
    rnd = random.Random(seed)
    return "".join(
        f'<circle cx="{x + rnd.uniform(-4, 10) + i * 4}" cy="{y - i * 11}" r="{6 + i * 2.2}" '
        f'fill="#4a4a52" opacity="{0.85 - i * 0.12:.2f}"/>' for i in range(n))


def _fire(x, y, s=1.0):
    return (f'<path d="M{x} {y} q{-8*s} {-10*s} {-2*s} {-22*s} q{3*s} {9*s} {8*s} {6*s} q{-1*s} {-9*s} {6*s} {-14*s} '
            f'q{4*s} {14*s} {-1*s} {30*s} z" fill="#f2672a"/>'
            f'<path d="M{x+2*s} {y} q{-4*s} {-6*s} {0} {-12*s} q{4*s} {5*s} {4*s} {12*s} z" fill="#ffd34d"/>')


def war():
    d = _sky("wsky", "#25304a", "#d9875a")
    b = '<rect width="320" height="120" fill="url(#wsky)"/>'
    b += '<circle cx="270" cy="34" r="13" fill="#f6c56b" opacity=".8"/>'
    for i, (x, w, h) in enumerate([(0, 34, 62), (36, 28, 80), (238, 30, 74), (270, 50, 58)]):
        b += f'<rect x="{x}" y="{120-h}" width="{w}" height="{h}" fill="#3a4258"/>' + _windows(x, 120 - h, w, h, seed=i)
    # National Opera: columned facade with pediment
    b += '<rect x="78" y="58" width="150" height="62" fill="#e9dcc0"/>'
    b += '<polygon points="70,58 153,30 236,58" fill="#d8c8a6"/>'
    b += "".join(f'<rect x="{88 + i * 17}" y="64" width="7" height="50" fill="#c9b68f"/>' for i in range(8))
    b += '<rect x="70" y="112" width="166" height="8" fill="#b9a780"/>'
    # broken windows, fire, smoke
    b += '<rect x="196" y="70" width="18" height="16" fill="#1d1d24"/>' + _fire(205, 86, 0.9)
    b += _smoke(204, 52, 6, 4) + _smoke(48, 50, 5, 9)
    # drone swarm with trails
    for (x, y) in [(110, 16), (138, 24), (170, 12), (60, 20)]:
        b += f'<line x1="{x-26}" y1="{y-4}" x2="{x}" y2="{y}" stroke="#fff" stroke-width="1" stroke-dasharray="3 3" opacity=".6"/>'
        b += f'<polygon points="{x},{y} {x-9},{y-4} {x-7},{y} {x-9},{y+4}" fill="#14161c"/>'
    return _svg(b, d)


def train():
    d = _sky("tsky", "#a9d3ee", "#eaf4f8")
    b = '<rect width="320" height="120" fill="url(#tsky)"/>'
    b += '<polygon points="0,78 50,40 95,70 150,32 210,72 260,44 320,74 320,120 0,120" fill="#8fae86"/>'
    b += '<polygon points="0,90 70,66 140,88 220,62 320,88 320,120 0,120" fill="#6c8f63"/>'
    # bridge truss
    b += '<rect x="0" y="96" width="320" height="6" fill="#55595f"/>'
    b += "".join(f'<polyline points="{x},102 {x+16},112 {x+32},102" fill="none" stroke="#55595f" stroke-width="2"/>' for x in range(0, 320, 32))
    b += '<rect x="0" y="112" width="320" height="8" fill="#4a6f8f"/>'
    # green armoured train, three cars
    for i, x in enumerate([40, 120, 200]):
        b += f'<rect x="{x}" y="66" width="76" height="28" rx="3" fill="#2f5a3a"/>'
        b += f'<rect x="{x}" y="66" width="76" height="5" fill="#c9a640"/>'
        b += "".join(f'<rect x="{x + 8 + k * 17}" y="75" width="11" height="9" fill="#e6f0d8"/>' for k in range(4))
        b += f'<circle cx="{x+14}" cy="95" r="3" fill="#222"/><circle cx="{x+62}" cy="95" r="3" fill="#222"/>'
    b += '<path d="M276 66 h10 q10 0 12 14 v14 h-22 z" fill="#2f5a3a"/>'
    # flags: China (left) and North Korea (right)
    b += '<line x1="18" y1="20" x2="18" y2="64" stroke="#555" stroke-width="2"/><rect x="19" y="20" width="30" height="20" fill="#de2910"/>'
    b += '<polygon points="25,24 26.5,28 30.5,28 27.3,30.4 28.5,34.4 25,32 21.5,34.4 22.7,30.4 19.5,28 23.5,28" fill="#ffde00"/>'
    b += '<line x1="300" y1="20" x2="300" y2="64" stroke="#555" stroke-width="2"/>'
    b += '<rect x="270" y="20" width="30" height="20" fill="#024fa2"/><rect x="270" y="23.5" width="30" height="13" fill="#fff"/>'
    b += '<rect x="270" y="24.5" width="30" height="11" fill="#ed1c27"/><circle cx="279" cy="30" r="4" fill="#fff"/>'
    return _svg(b, d)


def climate():
    b = '<rect width="320" height="120" fill="#16213a"/>'
    vals = [1.30, 1.38, 1.45, 1.42, 1.52, 1.58, 1.55, 1.63, 1.70, 1.75, 1.80, 2.05]
    for i, v in enumerate(vals):
        h = (v - 1.0) * 80
        col = "#f24d3a" if v > 2 else ("#f59e42" if v > 1.5 else "#f3c55c")
        b += f'<rect x="{30 + i * 20}" y="{110 - h}" width="14" height="{h}" fill="{col}"/>'
    b += '<line x1="22" y1="30" x2="272" y2="30" stroke="#fff" stroke-width="1.5" stroke-dasharray="5 4"/>'
    b += '<line x1="22" y1="70" x2="272" y2="70" stroke="#8aa0c8" stroke-width="1" stroke-dasharray="2 4"/>'
    # thermometer
    b += '<rect x="288" y="14" width="14" height="78" rx="7" fill="#e9edf5"/>'
    b += '<rect x="292" y="26" width="6" height="66" fill="#f24d3a"/><circle cx="295" cy="98" r="12" fill="#f24d3a"/>'
    return _svg(b)


def boat():
    d = _sky("bsky", "#f0a35e", "#fbe2b8")
    b = '<rect width="320" height="120" fill="url(#bsky)"/><circle cx="240" cy="50" r="18" fill="#fff1c9"/>'
    b += '<rect y="70" width="320" height="50" fill="#1f5f7a"/>'
    # long painted pirogue, listing
    b += '<g transform="rotate(-6 160 80)">'
    b += '<path d="M40 74 Q160 96 290 70 L278 86 Q160 104 54 88 z" fill="#d93a2b"/>'
    b += '<path d="M47 80 Q160 99 284 77 L281 81 Q160 102 50 84 z" fill="#ffd23f"/>'
    b += '<path d="M52 85 Q160 104 279 82 L277 85 Q160 106 54 88 z" fill="#2a9d4b"/>'
    b += "".join(f'<circle cx="{70 + i * 11}" cy="{72 + (i % 3)}" r="4" fill="#3a2a22"/>' for i in range(19))
    b += '</g>'
    for x in range(-10, 330, 26):
        b += f'<path d="M{x} 100 q7 -6 13 0 t13 0" fill="none" stroke="#9fd3e6" stroke-width="2"/>'
    b += '<circle cx="34" cy="104" r="7" fill="none" stroke="#ff7b2e" stroke-width="4"/>'
    return _svg(b, d)


def riyadh():
    d = _sky("rsky", "#0d1530", "#33406b")
    b = '<rect width="320" height="120" fill="url(#rsky)"/>'
    b += "".join(f'<circle cx="{x}" cy="{y}" r="1" fill="#fff" opacity=".7"/>' for x, y in [(20, 12), (60, 30), (240, 14), (300, 34), (150, 8)])
    for i, (x, w, h) in enumerate([(0, 40, 50), (44, 26, 66), (200, 34, 60), (238, 30, 44), (272, 48, 70)]):
        b += f'<rect x="{x}" y="{120-h}" width="{w}" height="{h}" fill="#222b45"/>' + _windows(x, 120 - h, w, h, seed=10 + i)
    # Kingdom Centre-style tower with its arch, hit near the top
    b += '<path d="M122 120 L138 22 Q150 8 162 22 L178 120 z" fill="#3c4a72"/>'
    b += '<path d="M140 30 Q150 16 160 30 L157 44 Q150 36 143 44 z" fill="#0d1530"/>'
    b += _smoke(170, 46, 4, 2) + _fire(166, 64, 0.7)
    # interceptor trail and burst
    b += '<path d="M10 110 Q90 30 210 18" fill="none" stroke="#ffcf6b" stroke-width="1.5" stroke-dasharray="4 3"/>'
    b += "".join(f'<line x1="210" y1="18" x2="{210 + dx}" y2="{18 + dy}" stroke="#ffcf6b" stroke-width="1.5"/>' for dx, dy in [(10, -6), (12, 4), (-2, 12), (6, 10), (-8, -8)])
    return _svg(b, d)


def _capitol(x, base):
    return (f'<rect x="{x-60}" y="{base-26}" width="120" height="26" fill="#eef0f3"/>'
            f'<rect x="{x-22}" y="{base-44}" width="44" height="18" fill="#e3e6ea"/>'
            f'<path d="M{x-24} {base-44} Q{x} {base-84} {x+24} {base-44} z" fill="#f5f6f8"/>'
            f'<rect x="{x-2}" y="{base-94}" width="4" height="12" fill="#d8dce2"/>'
            + "".join(f'<rect x="{x-54 + i * 9}" y="{base-22}" width="4" height="22" fill="#cdd2d9"/>' for i in range(13)))


def chip():
    d = _sky("csky", "#7fb3dd", "#d6e8f5")
    b = '<rect width="320" height="120" fill="url(#csky)"/><rect y="104" width="320" height="16" fill="#7c9a6a"/>'
    b += _capitol(100, 108)
    # AI chip
    b += '<rect x="200" y="30" width="70" height="70" rx="6" fill="#1d2a24"/>'
    b += '<rect x="214" y="44" width="42" height="42" fill="#76b900"/>'
    b += "".join(f'<rect x="{206 + i * 12}" y="22" width="4" height="8" fill="#c0c6c2"/><rect x="{206 + i * 12}" y="100" width="4" height="8" fill="#c0c6c2"/>' for i in range(6))
    b += "".join(f'<rect x="192" y="{36 + i * 12}" width="8" height="4" fill="#c0c6c2"/><rect x="270" y="{36 + i * 12}" width="8" height="4" fill="#c0c6c2"/>' for i in range(6))
    b += '<path d="M282 60 h26 l-8 -8 m8 8 l-8 8" stroke="#c0392b" stroke-width="3" fill="none"/>'
    return _svg(b, d)


def files():
    d = _sky("fsky", "#8db8d8", "#e2eef6")
    b = '<rect width="320" height="120" fill="url(#fsky)"/><rect y="104" width="320" height="16" fill="#7c9a6a"/>'
    b += _capitol(92, 108)
    for i in range(5):
        y = 94 - i * 13
        b += f'<rect x="{186 + (i % 2) * 6}" y="{y}" width="96" height="14" rx="2" fill="{["#e7c27a", "#d8b066", "#efcf8c"][i % 3]}" stroke="#9c7a3a"/>'
    b += '<rect x="196" y="24" width="72" height="20" rx="3" fill="none" stroke="#b3261e" stroke-width="3" transform="rotate(-8 232 34)"/>'
    b += '<path d="M290 40 l8 10 l16 -22" stroke="#1d7a3d" stroke-width="5" fill="none"/>'
    return _svg(b, d)


def church():
    d = _sky("chsky", "#a7cbe6", "#f3e6c8")
    b = '<rect width="320" height="120" fill="url(#chsky)"/>'
    b += '<polygon points="0,90 80,62 170,88 260,60 320,84 320,120 0,120" fill="#b9a46b"/>'
    for x in [30, 60, 250, 286]:
        b += f'<rect x="{x}" y="86" width="3" height="12" fill="#6b5233"/><ellipse cx="{x+1}" cy="82" rx="11" ry="8" fill="#7d8c4c"/>'
    b += '<rect x="120" y="58" width="90" height="56" fill="#efe3c8"/><polygon points="114,58 165,30 216,58" fill="#d8c59e"/>'
    b += '<rect x="153" y="10" width="24" height="48" fill="#efe3c8"/><rect x="163" y="0" width="4" height="14" fill="#7a5b2e"/><rect x="158" y="4" width="14" height="3" fill="#7a5b2e"/>'
    b += '<path d="M150 114 v-22 q15 -14 30 0 v22 z" fill="#5b4632"/>'
    b += '<rect x="128" y="70" width="14" height="18" fill="#222"/>' + _fire(135, 88, 0.8) + _smoke(140, 52, 4, 6)
    b += '<path d="M188 76 l14 -6 m-12 12 l12 -4" stroke="#333" stroke-width="2"/>'
    return _svg(b, d)


def haiti():
    d = _sky("hsky", "#9ccbe8", "#e8f2f6")
    b = '<rect width="320" height="120" fill="url(#hsky)"/>'
    b += '<polygon points="0,70 60,34 120,62 190,28 260,58 320,36 320,120 0,120" fill="#4f8a4b"/>'
    b += '<rect y="96" width="320" height="24" fill="#b99a6a"/>'
    for x, c in [(16, "#e07a5f"), (44, "#81b29a"), (250, "#f2cc8f"), (282, "#3d85c6")]:
        b += f'<rect x="{x}" y="72" width="22" height="18" fill="{c}"/><polygon points="{x-2},72 {x+11},62 {x+24},72" fill="#7a3b2e"/>'
    # armoured vehicle
    b += '<rect x="96" y="72" width="120" height="26" rx="4" fill="#4b5a3a"/><rect x="132" y="58" width="44" height="16" rx="3" fill="#56663f"/>'
    b += '<rect x="176" y="62" width="52" height="5" fill="#3a4630"/>'
    b += "".join(f'<circle cx="{x}" cy="100" r="9" fill="#222"/><circle cx="{x}" cy="100" r="4" fill="#666"/>' for x in (114, 146, 178, 204))
    b += '<line x1="90" y1="40" x2="90" y2="72" stroke="#555" stroke-width="2"/>'
    b += '<rect x="91" y="40" width="24" height="15" fill="#0047ab"/><rect x="91" y="45" width="24" height="5" fill="#fff"/>'
    return _svg(b, d)


def space():
    b = '<rect width="320" height="120" fill="#05070f"/>'
    rnd = random.Random(7)
    b += "".join(f'<circle cx="{rnd.uniform(0, 320):.1f}" cy="{rnd.uniform(0, 120):.1f}" r="{rnd.choice([.6, .9, 1.2])}" fill="#fff" opacity=".8"/>' for _ in range(45))
    b += '<defs><radialGradient id="earth" cx=".4" cy=".35"><stop offset="0" stop-color="#4fa3e0"/><stop offset="1" stop-color="#123c78"/></radialGradient></defs>'
    b += '<circle cx="60" cy="150" r="110" fill="url(#earth)"/>'
    b += '<path d="M10 70 q20 -14 40 -4 q16 10 30 0 q12 -8 26 4 l-8 18 q-30 8 -50 -2 q-24 8 -38 -6z" fill="#5fae5a"/>'
    b += '<circle cx="60" cy="150" r="113" fill="none" stroke="#9fd0ff" stroke-width="3" opacity=".5"/>'
    b += '<path d="M150 112 Q200 60 316 30" fill="none" stroke="#ffd166" stroke-width="1.5" stroke-dasharray="5 4"/>'
    # spacecraft with long solar arrays
    b += '<g transform="translate(222 52) rotate(-20)"><rect x="-6" y="-8" width="12" height="16" fill="#d9d9d9"/>'
    b += '<rect x="-62" y="-4" width="54" height="8" fill="#2c4f9e" stroke="#9fb4e8" stroke-width=".6"/>'
    b += '<rect x="8" y="-4" width="54" height="8" fill="#2c4f9e" stroke="#9fb4e8" stroke-width=".6"/>'
    b += '<circle cx="0" cy="-12" r="6" fill="#eee"/></g>'
    return _svg(b)


def famine():
    d = _sky("fmsky", "#f5c26b", "#fbe8c4")
    b = '<rect width="320" height="120" fill="url(#fmsky)"/><circle cx="260" cy="30" r="16" fill="#fff4d0"/>'
    b += '<rect y="76" width="320" height="44" fill="#c98b4a"/>'
    b += "".join(f'<path d="M{x} {y} l12 6 l-4 8 l14 4" stroke="#8a5a2b" stroke-width="1.5" fill="none"/>' for x, y in [(20, 86), (90, 96), (170, 84), (240, 100), (280, 82)])
    # acacia
    b += '<rect x="58" y="44" width="5" height="34" fill="#5b3a1e"/><ellipse cx="60" cy="42" rx="34" ry="8" fill="#6b7a35"/>'
    # empty bowl and sack
    b += '<path d="M140 92 q30 26 60 0 z" fill="#8c4a2f"/><ellipse cx="170" cy="92" rx="30" ry="5" fill="#5e2f1c"/>'
    b += '<path d="M228 104 q-6 -34 12 -40 q18 6 12 40 z" fill="#e8dcc0" stroke="#a8946a"/>'
    return _svg(b, d)


def jets():
    d = _sky("jsky", "#5c97cf", "#cfe4f4")
    b = '<rect width="320" height="120" fill="url(#jsky)"/><rect y="84" width="320" height="36" fill="#2b5f8a"/>'
    b += '<path d="M200 86 q14 -16 30 -10 q10 -10 22 0 q8 4 10 10 z" fill="#6f8a55"/>'
    b += '<path d="M262 86 q8 -6 16 0 z" fill="#6f8a55"/>'
    for (x, y, s) in [(70, 30, 1.0), (130, 46, .8)]:
        b += (f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 0 L20 -3 L30 0 L20 3 z" fill="#3c4250"/>'
              f'<path d="M-4 0 L-16 -16 L-8 -16 L8 0 L-8 16 L-16 16 z" fill="#3c4250"/>'
              f'<path d="M-30 0 L-36 -8 L-28 -8 L-22 0 z" fill="#3c4250"/></g>')
        b += f'<line x1="{x-70}" y1="{y+2}" x2="{x-34}" y2="{y}" stroke="#fff" stroke-width="2" opacity=".6"/>'
    # coastguard cutter
    b += '<path d="M40 92 h70 l-8 10 h-58 z" fill="#f2f2f2"/><rect x="62" y="82" width="22" height="10" fill="#e6e6e6"/>'
    b += '<rect x="44" y="94" width="30" height="3" fill="#c0392b"/>'
    return _svg(b, d)


def market():
    b = '<rect width="320" height="120" fill="#111827"/>'
    b += "".join(f'<line x1="0" y1="{y}" x2="320" y2="{y}" stroke="#263247" stroke-width="1"/>' for y in range(15, 120, 20))
    pts = [(0, 70), (30, 62), (60, 58), (90, 48), (120, 44), (150, 36), (180, 30), (210, 34), (240, 52), (270, 66), (300, 84)]
    b += '<polyline points="' + " ".join(f"{x},{y}" for x, y in pts[:7]) + '" fill="none" stroke="#22c55e" stroke-width="3"/>'
    b += '<polyline points="' + " ".join(f"{x},{y}" for x, y in pts[6:]) + '" fill="none" stroke="#ef4444" stroke-width="3"/>'
    b += '<path d="M300 84 l-12 -2 l8 -9 z" fill="#ef4444"/>'
    for i, (x, w, h) in enumerate([(10, 26, 30), (40, 18, 42), (230, 30, 36), (264, 22, 48), (290, 30, 28)]):
        b += f'<rect x="{x}" y="{120-h}" width="{w}" height="{h}" fill="#1f2a3d"/>'
    return _svg(b)


def blockade():
    d = _sky("gsky", "#e9b872", "#f7e3bd")
    b = '<rect width="320" height="120" fill="url(#gsky)"/><circle cx="60" cy="34" r="14" fill="#fff3cf"/>'
    # Iranian coast with mountains, Gulf water
    b += '<polygon points="0,62 40,40 80,56 130,34 180,58 220,44 320,60 320,70 0,70" fill="#b88a5a"/>'
    b += '<rect y="68" width="320" height="52" fill="#1e6f8c"/>'
    for x in range(-10, 330, 30):
        b += f'<path d="M{x} 108 q8 -5 15 0 t15 0" fill="none" stroke="#8fd0e4" stroke-width="1.5"/>'
    # tanker
    b += '<path d="M24 84 h120 l-10 16 h-104 z" fill="#8b2e2e"/><rect x="30" y="80" width="100" height="5" fill="#3a3a3a"/>'
    b += '<rect x="116" y="68" width="18" height="13" fill="#f0f0f0"/><rect x="122" y="60" width="4" height="9" fill="#333"/>'
    # warship with gun
    b += '<path d="M190 88 h104 l-12 12 h-84 z" fill="#6b7480"/><rect x="226" y="76" width="30" height="13" fill="#7d8692"/>'
    b += '<rect x="238" y="64" width="4" height="13" fill="#5a626d"/><rect x="204" y="82" width="16" height="6" fill="#5a626d"/>'
    b += '<line x1="204" y1="84" x2="186" y2="80" stroke="#5a626d" stroke-width="2.5"/>'
    # dashed line between them: the blockade
    b += '<line x1="160" y1="72" x2="160" y2="118" stroke="#b3261e" stroke-width="2.5" stroke-dasharray="6 4"/>'
    return _svg(b, d)


SCENES = {f.__name__: f for f in (war, train, climate, boat, riyadh, chip, files, church, haiti, space, famine, jets, market, blockade)}
