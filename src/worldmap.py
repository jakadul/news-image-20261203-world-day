"""A small equirectangular world map with numbered pins for the panels."""

# Coarse continent outlines as (longitude, latitude) points.
LAND = [
    # North America
    [(-165, 66), (-140, 70), (-110, 72), (-85, 70), (-62, 60), (-55, 50), (-70, 43), (-76, 35), (-81, 25),
     (-90, 29), (-97, 26), (-97, 19), (-88, 15), (-80, 8), (-86, 13), (-105, 20), (-115, 31), (-124, 40),
     (-125, 49), (-135, 58), (-150, 60), (-165, 60)],
    # Greenland
    [(-55, 82), (-25, 83), (-20, 70), (-42, 60), (-52, 66)],
    # South America
    [(-80, 9), (-60, 11), (-50, 0), (-35, -6), (-40, -22), (-53, -34), (-65, -42), (-68, -55), (-74, -50),
     (-72, -30), (-70, -18), (-81, -5)],
    # Europe and Asia
    [(-10, 36), (-9, 43), (-2, 48), (4, 52), (10, 58), (5, 62), (18, 70), (30, 71), (60, 70), (80, 73),
     (105, 78), (140, 72), (175, 68), (178, 64), (160, 58), (142, 52), (140, 42), (128, 38), (121, 31),
     (121, 23), (108, 18), (105, 9), (100, 2), (98, 14), (92, 21), (80, 15), (77, 8), (72, 20), (66, 25),
     (57, 26), (52, 16), (44, 12), (35, 28), (34, 32), (28, 37), (26, 41), (22, 38), (16, 40), (12, 44),
     (3, 43)],
    # Africa
    [(-17, 21), (-16, 12), (-8, 5), (5, 5), (10, 2), (13, -10), (12, -18), (18, -34), (27, -34), (33, -26),
     (40, -15), (40, -3), (51, 11), (43, 12), (32, 30), (20, 32), (10, 37), (-6, 36), (-13, 28)],
    # Arabia (joined to Asia visually)
    [(35, 29), (44, 12), (52, 16), (57, 22), (56, 26), (48, 30)],
    # Australia
    [(114, -22), (122, -18), (131, -12), (137, -12), (142, -11), (146, -19), (153, -26), (150, -37),
     (141, -38), (131, -31), (116, -35), (114, -28)],
    # Japan, UK, Madagascar, Indonesia
    [(130, 31), (136, 34), (141, 38), (142, 45), (139, 40), (133, 34)],
    [(-5, 50), (1, 51), (-2, 56), (-5, 58), (-6, 54)],
    [(44, -25), (47, -24), (50, -15), (49, -12), (44, -17)],
    [(95, 5), (106, -6), (115, -8), (118, -3), (109, 2), (100, 2)],
]

W, H = 250, 115
LON0, LON1, LAT0, LAT1 = -170, 190, 82, -58


def _xy(lon, lat):
    return (lon - LON0) / (LON1 - LON0) * W, (LAT0 - lat) / (LAT0 - LAT1) * H


def world_map(pins):
    """pins: list of (number, lon, lat). Returns an <svg> string."""
    out = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg">',
           f'<rect width="{W}" height="{H}" rx="4" fill="#dbe8f0"/>']
    for poly in LAND:
        pts = " ".join("%.1f,%.1f" % _xy(lon, lat) for lon, lat in poly)
        out.append(f'<polygon points="{pts}" fill="#c9c29a" stroke="#a89f73" stroke-width=".6"/>')
    placed = []
    for n, lon, lat in pins:
        x, y = _xy(lon, lat)
        # nudge pins that would sit on top of one another
        while any(abs(x - px) < 9 and abs(y - py) < 9 for px, py in placed):
            y -= 9
        placed.append((x, y))
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="#b3261e" stroke="#fff" stroke-width="1.2"/>')
        out.append(f'<text x="{x:.1f}" y="{y + 3:.1f}" text-anchor="middle" font-size="8" font-weight="700" '
                   f'font-family="Inter, sans-serif" fill="#fff">{n}</text>')
    out.append('</svg>')
    return "".join(out)
