"""Overhead table-round diagrams, line art in forest on ivory, drawn to scale.

Scale: 4 px per inch. Table: 60" round (radius 120 px). Vessels at their nominal diameter;
a dashed halo marks approximate foliage spread (1.5x vessel for dishes, 1.6x for 4" pots).
Eight place settings sit at the rim.
"""
import math

PX = 4.0          # px per inch
R_TABLE = 30 * PX
VB = 300          # viewBox size
C = VB / 2
FOREST = "#1B3A2F"
GOLD = "#B08D57"
CLAY = "#B07A55"

LAYOUTS = {
    # tier id: list of (x_in, y_in, diameter_in, kind)
    "a": [(0, -2.5, 8, "tropical"), (-8.2, 4.2, 6, "succulent"), (8.2, 4.2, 6, "succulent")],
    "b": [(0, -5.2, 6, "green"), (-6.0, 3.6, 6, "green"), (6.0, 3.6, 6, "green")],
    "c": [(0, -4.0, 4, "terracotta"), (-4.6, 3.0, 4, "terracotta"), (4.6, 3.0, 4, "terracotta")],
}


def _vessel(x, y, d, kind):
    cx, cy = C + x * PX, C + y * PX
    r = d / 2 * PX
    spread = r * (1.6 if kind == "terracotta" else 1.5)
    out = [f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{spread:.1f}" class="dg-halo"/>']
    fill = {"tropical": FOREST, "succulent": "none", "green": "none", "terracotta": "none"}[kind]
    stroke = CLAY if kind == "terracotta" else FOREST
    out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>')
    if kind == "succulent":   # rosette marks
        for i in range(5):
            a = math.radians(90 + i * 72)
            out.append(f'<circle cx="{cx + math.cos(a)*r*0.5:.1f}" cy="{cy + math.sin(a)*r*0.5:.1f}" r="{r*0.28:.1f}" fill="none" stroke="{FOREST}" stroke-width=".9"/>')
    elif kind == "green":     # leaf strokes
        for i in range(6):
            a = math.radians(i * 60 + 15)
            out.append(f'<path d="M{cx:.1f},{cy:.1f} l{math.cos(a)*r*0.8:.1f},{math.sin(a)*r*0.8:.1f}" stroke="{FOREST}" stroke-width="1" stroke-linecap="round"/>')
    elif kind == "terracotta":
        out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r*0.45:.1f}" fill="none" stroke="{FOREST}" stroke-width="1"/>')
    return "".join(out), (cx, cy, r)


def table_svg(tier_id, title=None, labels=False):
    parts = [f'<svg viewBox="0 0 {VB} {VB}" class="dg" role="img" aria-label="{title or "Overhead layout"}">']
    parts.append(f'<circle cx="{C}" cy="{C}" r="{R_TABLE}" class="dg-table"/>')
    parts.append(f'<circle cx="{C}" cy="{C}" r="{R_TABLE-6}" class="dg-inner"/>')
    for i in range(8):  # place settings
        a = math.radians(i * 45 + 22.5)
        x, y = C + math.cos(a) * (R_TABLE - 17), C + math.sin(a) * (R_TABLE - 17)
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="10" class="dg-plate"/>')
        x2, y2 = C + math.cos(a) * (R_TABLE + 13), C + math.sin(a) * (R_TABLE + 13)
        parts.append(f'<circle cx="{x2:.1f}" cy="{y2:.1f}" r="7" class="dg-chair"/>')
    pts = []
    for x, y, d, k in LAYOUTS[tier_id]:
        s, p = _vessel(x, y, d, k)
        parts.append(s)
        pts.append((p, d))
    if labels:
        seen = set()
        for (cx, cy, r), d in pts:
            key = (d, cy > C)
            parts.append(f'<text x="{cx:.1f}" y="{cy + r*1.5 + 11:.1f}" class="dg-lbl" text-anchor="middle">{d}"</text>')
    parts.append("</svg>")
    return "".join(parts)


DIAGRAM_CSS = f"""
.dg{{display:block;width:100%;height:auto}}
.dg-table{{fill:none;stroke:{FOREST};stroke-width:1.4}}
.dg-inner{{fill:none;stroke:{FOREST};stroke-width:.5;stroke-opacity:.35}}
.dg-plate{{fill:none;stroke:{FOREST};stroke-width:.8;stroke-opacity:.45}}
.dg-chair{{fill:none;stroke:{FOREST};stroke-width:.6;stroke-opacity:.3}}
.dg-halo{{fill:none;stroke:{GOLD};stroke-width:.9;stroke-dasharray:2.5 2.5}}
.dg-lbl{{font:600 9.5px/1 var(--sans);letter-spacing:.08em;fill:{FOREST};font-variant-numeric:tabular-nums}}
"""
