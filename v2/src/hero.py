"""Generate the v2 hero: an illustrative render of a banquet round set with the Option A trio.

Pure vector (SVG). No people, no text, no logos, neutral vessels, spine-free succulents.
Composition follows IMAGE-BRIEF.md #1 and the height/vessel/plant language noted in
images/internal-portfolio/README.md (the photo itself is never used).

Scale: the 8" bowl is drawn at 190 px wide; the arrangement tops out ~13" above the table.
"""
import math
import random

W, H = 1200, 800
rng = random.Random(7)
FOREST = "#1B3A2F"
IVORY = "#F6F2E9"
CLAY = "#B07A55"
GOLD = "#B08D57"
CHAR = "#22201D"

out = []
a = out.append


def f(x):
    return f"{x:.1f}"


def leaf_path(x, y, length, width, ang, curve=0.0):
    """Lanceolate leaf from base (x,y) pointing at angle ang (deg, 0 = up)."""
    t = math.radians(ang)
    ux, uy = math.sin(t), -math.cos(t)          # along leaf
    px, py = -uy, ux                              # perpendicular
    tipx, tipy = x + ux * length + px * curve, y + uy * length + py * curve
    m1x, m1y = x + ux * length * 0.45 + px * (width + curve * 0.4), y + uy * length * 0.45 + py * (width + curve * 0.4)
    m2x, m2y = x + ux * length * 0.45 - px * (width - curve * 0.4), y + uy * length * 0.45 - py * (width - curve * 0.4)
    return (f"M{f(x)},{f(y)} Q{f(m1x)},{f(m1y)} {f(tipx)},{f(tipy)} "
            f"Q{f(m2x)},{f(m2y)} {f(x)},{f(y)}Z"), (tipx, tipy)


def heart_leaf(x, y, size, ang, fill, vein):
    """Anthurium-style heart leaf, base at (x,y) on its petiole end."""
    g = f'<g transform="translate({f(x)},{f(y)}) rotate({f(ang)})">'
    s = size
    d = (f"M0,0 C{f(-s*0.55)},{f(-s*0.15)} {f(-s*0.62)},{f(s*0.55)} 0,{f(s*1.05)} "
         f"C{f(s*0.62)},{f(s*0.55)} {f(s*0.55)},{f(-s*0.15)} 0,0Z")
    g += f'<path d="{d}" fill="{fill}"/>'
    g += f'<path d="M0,{f(s*0.05)} L0,{f(s*0.95)}" stroke="{vein}" stroke-width="1.1" fill="none" opacity=".55"/>'
    for k in range(3):
        yy = s * (0.25 + k * 0.22)
        g += (f'<path d="M0,{f(yy)} Q{f(-s*0.22)},{f(yy+s*0.05)} {f(-s*0.34)},{f(yy+s*0.18)} '
              f'M0,{f(yy)} Q{f(s*0.22)},{f(yy+s*0.05)} {f(s*0.34)},{f(yy+s*0.18)}" '
              f'stroke="{vein}" stroke-width=".8" fill="none" opacity=".35"/>')
    return g + "</g>"


def spathe(x, y, size, ang):
    """Anthurium bloom: restrained coral spathe with a short cream spadix."""
    s = size
    g = f'<g transform="translate({f(x)},{f(y)}) rotate({f(ang)})">'
    d = (f"M0,0 C{f(-s*0.75)},{f(-s*0.1)} {f(-s*0.7)},{f(s*0.8)} 0,{f(s*1.0)} "
         f"C{f(s*0.7)},{f(s*0.8)} {f(s*0.75)},{f(-s*0.1)} 0,0Z")
    g += f'<path d="{d}" fill="url(#spathe)"/>'
    g += f'<path d="M0,{f(s*0.18)} Q{f(-s*0.06)},{f(s*0.5)} {f(s*0.1)},{f(s*0.72)}" stroke="#E9D9A6" stroke-width="{f(s*0.13)}" stroke-linecap="round" fill="none"/>'
    return g + "</g>"


def rosette(cx, cy, r, base, tip, layers=4, petals=11, squash=0.62, rot=0):
    """Echeveria-like rosette seen at an angle (spineless)."""
    g = f'<g transform="translate({f(cx)},{f(cy)}) scale(1,{squash}) rotate({rot})">'
    for L in range(layers):
        rr = r * (1 - L / (layers + 0.6))
        n = max(5, petals - L * 2)
        off = (L * 17) % 360
        for i in range(n):
            ang = off + i * 360 / n
            pl = rr
            pw = rr * 0.42
            d = (f"M0,0 Q{f(pw)},{f(-pl*0.5)} 0,{f(-pl)} Q{f(-pw)},{f(-pl*0.5)} 0,0Z")
            col = base if L < layers - 1 else tip
            g += f'<path d="{d}" transform="rotate({f(ang)})" fill="{col}" stroke="{tip}" stroke-width=".9" stroke-opacity=".7"/>'
            g += f'<path d="M0,{f(-pl*0.15)} L0,{f(-pl*0.8)}" transform="rotate({f(ang)})" stroke="#FFFFFF" stroke-opacity=".18" stroke-width="{f(pw*0.35)}" stroke-linecap="round"/>'
    g += f'<circle r="{f(r*0.12)}" fill="{tip}"/>'
    return g + "</g>"


def bowl(cx, rim_y, w, h, depth_ry, texture=True):
    """Plain white textured ceramic bowl in 3/4 view. Returns (back, front) svg strings."""
    rx = w / 2
    ry = depth_ry
    base_rx = rx * 0.62
    by = rim_y + h
    body = (f"M{f(cx-rx)},{f(rim_y)} C{f(cx-rx)},{f(rim_y+h*0.7)} {f(cx-base_rx-6)},{f(by)} {f(cx-base_rx)},{f(by)} "
            f"L{f(cx+base_rx)},{f(by)} C{f(cx+base_rx+6)},{f(by)} {f(cx+rx)},{f(rim_y+h*0.7)} {f(cx+rx)},{f(rim_y)} "
            f"A{f(rx)},{f(ry)} 0 0 1 {f(cx-rx)},{f(rim_y)}Z")
    back = f'<ellipse cx="{f(cx)}" cy="{f(rim_y)}" rx="{f(rx)}" ry="{f(ry)}" fill="#E8E1D3"/>'
    back += f'<ellipse cx="{f(cx)}" cy="{f(rim_y+2)}" rx="{f(rx-5)}" ry="{f(ry-3)}" fill="#4D5134"/>'
    front = f'<path d="{body}" fill="url(#ceramic)"/>'
    if texture:
        # quiet horizontal ribbing — texture, not pattern
        for k in range(1, 5):
            yy = rim_y + h * k / 5.2
            sx = rx - (rx - base_rx) * (k / 5.2) ** 1.6
            front += (f'<path d="M{f(cx-sx+3)},{f(yy)} Q{f(cx)},{f(yy+ry*0.9)} {f(cx+sx-3)},{f(yy)}" '
                      f'stroke="#CFC6B4" stroke-width="1" fill="none" opacity=".55"/>')
    front += f'<path d="M{f(cx-rx)},{f(rim_y)} A{f(rx)},{f(ry)} 0 0 0 {f(cx+rx)},{f(rim_y)}" stroke="#FFFDF7" stroke-width="2.2" fill="none"/>'
    # contact shadow on linen
    shadow = f'<ellipse cx="{f(cx)}" cy="{f(by+2)}" rx="{f(base_rx*1.35)}" ry="{f(ry*0.55)}" fill="#6B5D48" opacity=".28" filter="url(#soft)"/>'
    return shadow + back, front


def glass(x, y, s):
    """Stemmed water glass, outline only (transparent)."""
    bw, bh = 15 * s, 30 * s
    return (f'<g opacity=".85">'
            f'<ellipse cx="{f(x)}" cy="{f(y+bh+20*s)}" rx="{f(11*s)}" ry="{f(3*s)}" fill="none" stroke="#FFFFFF" stroke-opacity=".55" stroke-width="1"/>'
            f'<path d="M{f(x)},{f(y+bh)} L{f(x)},{f(y+bh+20*s)}" stroke="#FFFFFF" stroke-opacity=".5" stroke-width="{f(1.6*s)}"/>'
            f'<path d="M{f(x-bw)},{f(y)} C{f(x-bw)},{f(y+bh*0.8)} {f(x-3)},{f(y+bh)} {f(x)},{f(y+bh)} C{f(x+3)},{f(y+bh)} {f(x+bw)},{f(y+bh*0.8)} {f(x+bw)},{f(y)}" '
            f'fill="#FFFFFF" fill-opacity=".09" stroke="#FFFFFF" stroke-opacity=".6" stroke-width="1.1"/>'
            f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(bw)}" ry="{f(3.2*s)}" fill="none" stroke="#FFFFFF" stroke-opacity=".7" stroke-width="1.1"/>'
            f'<path d="M{f(x-bw*0.6)},{f(y+4*s)} L{f(x-bw*0.5)},{f(y+bh*0.6)}" stroke="#FFF8E6" stroke-opacity=".5" stroke-width="{f(1.8*s)}" stroke-linecap="round"/>'
            f'</g>')


def setting(x, y, s, napkin=True):
    g = (f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(46*s)}" ry="{f(12*s)}" fill="#FBF8F1" stroke="#D9D0BF" stroke-width="1"/>'
         f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(32*s)}" ry="{f(8*s)}" fill="none" stroke="#E3DACA" stroke-width="1"/>')
    if napkin:
        g += (f'<path d="M{f(x-20*s)},{f(y-3*s)} L{f(x+20*s)},{f(y-3*s)} L{f(x+14*s)},{f(y+3*s)} L{f(x-14*s)},{f(y+3*s)}Z" fill="#EFE8DA" stroke="#D6CCB9" stroke-width=".8"/>')
    return g


# ---------------------------------------------------------------- defs
a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="210 290 780 520" width="1560" height="1040" preserveAspectRatio="xMidYMid slice" role="img" '
  f'aria-label="Illustrative render: a banquet round in ivory linen with a low trio of plain ceramic bowls — one tropical dish at the center, two succulent dishes beside it.">')
a('<defs>')
a(f'<linearGradient id="room" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1A1714"/>'
  f'<stop offset=".55" stop-color="#2B241D"/><stop offset="1" stop-color="#3A3027"/></linearGradient>')
a('<radialGradient id="glow" cx=".5" cy=".62" r=".62"><stop offset="0" stop-color="#F3D9A4" stop-opacity=".34"/>'
  '<stop offset=".6" stop-color="#B08D57" stop-opacity=".08"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>')
a(f'<radialGradient id="linen" cx=".5" cy=".35" r=".7"><stop offset="0" stop-color="#FBF7EE"/>'
  f'<stop offset=".7" stop-color="#EEE6D6"/><stop offset="1" stop-color="#D9CDB7"/></radialGradient>')
a('<linearGradient id="drape" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#E7DDCA"/>'
  '<stop offset="1" stop-color="#9E917B"/></linearGradient>')
a('<linearGradient id="ceramic" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#D8D0C1"/>'
  '<stop offset=".35" stop-color="#FBF8F1"/><stop offset=".6" stop-color="#F3EEE4"/><stop offset="1" stop-color="#BDB3A2"/></linearGradient>')
a('<linearGradient id="spathe" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#D98466"/>'
  '<stop offset="1" stop-color="#B85F48"/></linearGradient>')
a('<linearGradient id="blade" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#2E5A3C"/>'
  '<stop offset=".8" stop-color="#6E7D4E"/><stop offset="1" stop-color="#A9736A"/></linearGradient>')
a('<filter id="bokeh" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="9"/></filter>')
a('<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="5"/></filter>')
a('<filter id="haze" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2.2"/></filter>')
a('<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3"/>'
  '<feColorMatrix values="0 0 0 0 .5  0 0 0 0 .45  0 0 0 0 .4  0 0 0 .07 0"/></filter>')
a('</defs>')

# ---------------------------------------------------------------- room
a(f'<rect width="{W}" height="{H}" fill="url(#room)"/>')
# distant ballroom: soft warm bokeh and two rows of blurred far tables
for _ in range(46):
    x = rng.uniform(0, W)
    y = rng.uniform(40, 330)
    r = rng.uniform(6, 24)
    col = rng.choice(["#F2D49B", "#E9C27E", "#FFF1CF", "#C99A5B"])
    a(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{col}" opacity="{rng.uniform(.08,.3):.2f}" filter="url(#bokeh)"/>')
for k, (y, s) in enumerate([(300, 0.42), (340, 0.58)]):
    for i in range(6):
        x = (i + 0.5 + (0.5 if k else 0)) * W / 6 - (60 if k else 0)
        a(f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(120*s)}" ry="{f(22*s)}" fill="#8C7F69" opacity=".35" filter="url(#bokeh)"/>')
        a(f'<rect x="{f(x-120*s)}" y="{f(y)}" width="{f(240*s)}" height="{f(70*s)}" fill="#5E5345" opacity=".35" filter="url(#bokeh)"/>')
        a(f'<ellipse cx="{f(x)}" cy="{f(y-12*s)}" rx="{f(22*s)}" ry="{f(16*s)}" fill="#3E5A40" opacity=".35" filter="url(#bokeh)"/>')
a(f'<rect width="{W}" height="{H}" fill="url(#glow)"/>')

# ---------------------------------------------------------------- table
TCX, TCY, TRX, TRY = 600, 575, 560, 150
a(f'<path d="M{TCX-TRX},{TCY} C{TCX-TRX+6},{H-40} {TCX-TRX+30},{H+20} {TCX-TRX+40},{H+40} '
  f'L{TCX+TRX-40},{H+40} C{TCX+TRX-30},{H+20} {TCX+TRX-6},{H-40} {TCX+TRX},{TCY}Z" fill="url(#drape)"/>')
for i in range(14):  # linen folds
    x = TCX - TRX + 30 + i * (2 * TRX - 60) / 13
    a(f'<path d="M{f(x)},{TCY+TRY*0.9} Q{f(x+rng.uniform(-8,8))},{H-80} {f(x+rng.uniform(-14,14))},{H+20}" '
      f'stroke="#7E725F" stroke-opacity=".18" stroke-width="{rng.uniform(6,14):.1f}" fill="none" filter="url(#soft)"/>')
a(f'<ellipse cx="{TCX}" cy="{TCY}" rx="{TRX}" ry="{TRY}" fill="url(#linen)"/>')
a(f'<ellipse cx="{TCX}" cy="{TCY}" rx="{TRX}" ry="{TRY}" fill="none" stroke="#FFFDF8" stroke-opacity=".6" stroke-width="1.5"/>')

# place settings: back row (small, hazy) then front row (larger)
back = []
for k, ang in enumerate([200, 235, 270, 305, 340]):
    t = math.radians(ang)
    x = TCX + math.cos(t) * TRX * 0.8
    y = TCY + math.sin(t) * TRY * 0.72
    back.append((x, y))
    a(f'<g filter="url(#haze)">{setting(x, y, 0.72)}{glass(x + 30, y - 34, 0.72)}</g>')

# ---------------------------------------------------------------- centerpiece trio
# center bowl (8"): 190 px wide
CX, CY = 600, 505
sh, fr = bowl(CX, CY, 190, 74, 26)
a(sh)
a(fr)  # body first; foliage grows out of the rim

foliage = []
# spiked dracaena blades — restrained, behind
for i in range(28):
    ang = rng.uniform(-38, 38)
    x = CX + rng.uniform(-40, 40)
    ln = rng.uniform(170, 225) * (1 - abs(ang) / 120)
    d, _ = leaf_path(x, CY + 8, ln, 4.2, ang, curve=rng.uniform(-14, 14))
    foliage.append(f'<path d="{d}" fill="url(#blade)" opacity=".95"/>')
# broad light-green philodendron leaves at the sides
for side in (-1, 1):
    for j in range(4):
        ang = side * rng.uniform(40, 80)
        x = CX + side * rng.uniform(30, 70)
        d, _ = leaf_path(x, CY + 6, rng.uniform(95, 125), 30, ang, curve=side * 12)
        foliage.append(f'<path d="{d}" fill="{rng.choice(["#9DB45A","#8EAA4E","#A9BE66"])}"/>')
        foliage.append(f'<path d="{d}" fill="none" stroke="#5F7A33" stroke-opacity=".35" stroke-width="1"/>')
# fern fronds low at the front rim
for side in (-1, 1):
    for j in range(2):
        bx = CX + side * rng.uniform(25, 80)
        ang = side * rng.uniform(55, 95)
        t = math.radians(ang)
        ln = rng.uniform(70, 95)
        g = f'<g transform="translate({f(bx)},{f(CY+12)}) rotate({f(ang)})">'
        g += f'<path d="M0,0 Q4,{f(-ln*0.5)} 0,{f(-ln)}" stroke="#3F6B3A" stroke-width="1.3" fill="none"/>'
        for q in range(12):
            yy = -ln * (q + 1) / 13
            pl = 13 * (1 - q / 14)
            g += f'<path d="M0,{f(yy)} q{f(pl)},{f(-3)} {f(pl*1.2)},{f(-8)}" stroke="#4E7B45" stroke-width="2.6" stroke-linecap="round" fill="none"/>'
            g += f'<path d="M0,{f(yy)} q{f(-pl)},{f(-3)} {f(-pl*1.2)},{f(-8)}" stroke="#4E7B45" stroke-width="2.6" stroke-linecap="round" fill="none"/>'
        foliage.append(g + "</g>")
# anthurium: dark glossy heart leaves + two restrained blooms
for (dx, dy, s, ang) in [(-70, -30, 50, 150), (66, -40, 52, 208), (-20, -96, 46, 182), (40, -78, 44, 200), (-50, -64, 46, 168),
                         (30, -14, 44, 150), (-36, -6, 42, 215), (8, -48, 40, 176), (78, -6, 40, 228), (-84, -2, 40, 132)]:
    foliage.append(heart_leaf(CX + dx, CY + dy, s, ang, "#1F4A33", "#9FBF9A"))
foliage.append(spathe(CX - 26, CY - 84, 34, 172))
foliage.append(spathe(CX + 34, CY - 118, 30, 196))
a("".join(foliage))
# rim lip in front of stems
a(f'<path d="M{CX-95},{CY} A95,26 0 0 0 {CX+95},{CY}" stroke="#FFFDF7" stroke-width="3" fill="none"/>')
a(f'<path d="M{CX-95},{CY} A95,26 0 0 0 {CX+95},{CY} L{CX+92},{CY+8} A92,24 0 0 1 {CX-92},{CY+8}Z" fill="#F4EFE5"/>')


def succulent_bowl(cx, cy, w):
    s, fr = bowl(cx, cy, w, w * 0.32, w * 0.14)
    parts = [s, fr]
    rx, ry = w / 2 - 6, w * 0.14 - 4
    # pebble top-dress
    peb = []
    for _ in range(46):
        t = rng.uniform(0, 2 * math.pi)
        rr = math.sqrt(rng.uniform(0, 1))
        px, py = cx + math.cos(t) * rx * rr, cy + 2 + math.sin(t) * ry * rr
        peb.append(f'<ellipse cx="{f(px)}" cy="{f(py)}" rx="{f(rng.uniform(2.5,4.5))}" ry="{f(rng.uniform(1.8,3))}" '
                   f'fill="{rng.choice(["#EDE7DA","#DCD5C6","#C9C3B2","#F7F3EA","#BFC7B4"])}"/>')
    parts.append(f'<g>{"".join(peb)}</g>')
    # five rosettes, back to front
    pal = [("#9DB2A2", "#5F7D69"), ("#A9B9BE", "#6C8189"), ("#C9A49F", "#93635D"), ("#B7C28F", "#73844E"), ("#9FB4A8", "#C08D84")]
    spots = [(-0.32, -0.7, 0.27), (0.3, -0.75, 0.25), (0.0, -0.25, 0.33), (-0.4, 0.15, 0.24), (0.4, 0.1, 0.26)]
    rng.shuffle(pal)
    for (ox, oy, rf), (b, t) in sorted(zip(spots, pal), key=lambda z: z[0][1]):
        parts.append(rosette(cx + ox * rx, cy + oy * ry * 1.6 - 12, w * rf, b, t, layers=4, petals=12,
                             squash=0.74, rot=rng.uniform(0, 40)))
    # a little trailing sedum to soften
    parts.append(f'<path d="M{f(cx+rx*0.7)},{f(cy+2)} q12,8 18,22" stroke="#7E9A62" stroke-width="5" stroke-dasharray="1 5" stroke-linecap="round" fill="none"/>')
    parts.append(f'<path d="M{f(cx-rx)},{f(cy)} A{f(rx+6)},{f(ry+4)} 0 0 0 {f(cx+rx)},{f(cy)}" stroke="#FFFDF7" stroke-width="2.4" fill="none"/>')
    return "".join(parts)


# two 6" succulent bowls flanking, slightly forward (perspective: ~150 px)
a(succulent_bowl(418, 586, 148))
a(succulent_bowl(784, 590, 150))

# front place settings (largest, partly cropped by frame)
for ang in [128, 90, 52]:
    t = math.radians(ang)
    x = TCX + math.cos(t) * TRX * 0.86
    y = TCY + math.sin(t) * TRY * 0.86
    a(setting(x, y, 1.25))
    a(glass(x + (66 if ang <= 90 else -66), y - 70, 1.25))
# sides
for ang in [165, 15]:
    t = math.radians(ang)
    x = TCX + math.cos(t) * TRX * 0.88
    y = TCY + math.sin(t) * TRY * 0.8
    a(setting(x, y, 0.98))
    a(glass(x + (40 if ang < 90 else -40), y - 52, 0.98))

# ---------------------------------------------------------------- light + finish
a(f'<rect width="{W}" height="{H}" fill="url(#glow)" opacity=".55"/>')
a(f'<radialGradient id="vig" cx=".5" cy=".55" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/>'
  f'<stop offset="1" stop-color="#0B0907" stop-opacity=".55"/></radialGradient>')
a(f'<rect width="{W}" height="{H}" fill="url(#vig)"/>')
a(f'<rect width="{W}" height="{H}" filter="url(#grain)"/>')
a("</svg>")

if __name__ == "__main__":
    import sys
    path = sys.argv[1] if len(sys.argv) > 1 else "v2/hero/hero-illustrative.svg"
    open(path, "w").write("".join(out))
    print("wrote", path)
