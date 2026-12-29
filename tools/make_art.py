"""Малює всі ілюстрації для демо-вітрин (SVG). Запуск: python tools/make_art.py
Це власні малюнки, а не фото товарів закладів."""
import math
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / "demos"
R = random.Random(7)
f = lambda n: f"{n:.1f}".rstrip("0").rstrip(".")


def save(demo, name, body, w=600, h=480, defs=""):
    p = ROOT / demo / "assets" / f"{name}.svg"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
        f"<defs>{defs}</defs>{body}</svg>\n", encoding="utf-8", newline="\n")


def lin(i, stops, x2=0, y2=1):
    s = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<linearGradient id="{i}" x1="0" y1="0" x2="{x2}" y2="{y2}">{s}</linearGradient>'


def rad(i, stops, cx=.5, cy=.5, r=.6):
    s = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<radialGradient id="{i}" cx="{cx}" cy="{cy}" r="{r}">{s}</radialGradient>'


BLUR = '<filter id="bl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="12"/></filter>'


def shadow(cx, cy, rx, ry, o=.45):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#000" opacity="{o}" filter="url(#bl)"/>'


# ---------------------------------------------------------------- Ювелір
METAL = {
    "gold": [(0, "#fff3c4"), (.22, "#e9b949"), (.48, "#8d5d14"), (.62, "#f6d57c"), (.82, "#c08a2a"), (1, "#6f4710")],
    "rose": [(0, "#ffe6da"), (.22, "#e8a88c"), (.48, "#8f4f3a"), (.62, "#f7cbb6"), (.82, "#c47c62"), (1, "#703a2a")],
    "silver": [(0, "#ffffff"), (.22, "#c9d2da"), (.48, "#66727d"), (.62, "#f1f5f8"), (.82, "#98a5b0"), (1, "#4a545e")],
    "dull": [(0, "#a89a78"), (.22, "#80704d"), (.48, "#4a3f2a"), (.62, "#92835f"), (.82, "#655739"), (1, "#352c1c")],
}
GEM = {
    "diamond": ("#ffffff", "#dcecf7", "#9dbdd4", "#6f93ad"),
    "sapphire": ("#a9c8ff", "#3f74e0", "#1c3f9e", "#0f2361"),
    "emerald": ("#a8f3cd", "#25a06c", "#0c6341", "#053824"),
    "ruby": ("#ffb3bd", "#db2f4b", "#8e1029", "#4d0615"),
    "dirty": ("#b7b6a8", "#8f8f82", "#6a6a5f", "#4b4b42"),
}


def jdefs(metal="gold", glow="#3d4f49"):
    return (lin("m", METAL[metal], .9, 1) + lin("m2", METAL[metal][::-1] and [(1 - o, c) for o, c in METAL[metal][::-1]], .7, 1)
            + rad("bg", [(0, glow), (.55, "#1b2824"), (1, "#0c1311")], .5, .42, .75)
            + rad("pearl", [(0, "#ffffff"), (.35, "#f7efe4"), (.75, "#cfc0b0"), (1, "#8f8174")], .36, .3, .75) + BLUR)


JBG = '<rect width="600" height="480" fill="url(#bg)"/>'


def brilliant(cx, cy, r, kind="diamond", sides=8):
    """Камінь згори: майданчик і грані різної яскравості."""
    c = GEM[kind]
    out = [(cx + r * math.cos(a), cy + r * math.sin(a)) for a in [math.pi / sides + 2 * math.pi * i / sides for i in range(sides)]]
    mid = [(cx + r * .56 * math.cos(a), cy + r * .56 * math.sin(a)) for a in [2 * math.pi * i / sides for i in range(sides)]]
    P = lambda pts: " ".join(f"{f(x)},{f(y)}" for x, y in pts)
    s = f'<polygon points="{P(out)}" fill="{c[2]}"/>'
    tone = [c[1], c[3], c[2], c[0], c[1], c[2], c[3], c[0]]
    for i in range(sides):
        a, b, m, n = out[i - 1], out[i], mid[i], mid[(i + 1) % sides]
        s += f'<polygon points="{P([a, b, m])}" fill="{tone[i % 8]}"/><polygon points="{P([b, m, n])}" fill="{tone[(i + 3) % 8]}"/>'
    s += f'<polygon points="{P(mid)}" fill="{c[1]}"/>'
    s += f'<polygon points="{P([mid[0], mid[3], mid[5]])}" fill="{c[0]}" opacity=".45"/><polygon points="{P([mid[4], mid[5], mid[6], (cx, cy)])}" fill="#fff" opacity=".55"/>'
    return s


def spark(x, y, r):
    k = r * .12
    return f'<path d="M{x} {y-r}L{x+k} {y-k}L{x+r} {y}L{x+k} {y+k}L{x} {y+r}L{x-k} {y+k}L{x-r} {y}L{x-k} {y-k}Z" fill="#fff" opacity=".95"/>'


def band(cx, cy, r, w, sq=1.0):
    """Обідок каблучки: зовнішня й внутрішня грань."""
    return (f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r*sq}" fill="none" stroke="url(#m)" stroke-width="{w}"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{r-w*.5}" ry="{r*sq-w*.5}" fill="none" stroke="url(#m2)" stroke-width="{w*.3}"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{r+w*.22}" ry="{r*sq+w*.22}" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="{w*.08}"/>')


def prongs(cx, cy, r):
    s = ""
    for a in (45, 135, 225, 315):
        x, y = cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))
        s += f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r*.15)}" fill="url(#m)"/>'
    return s


def setting(cx, cy, r, kind):
    return (f'<path d="M{cx-r*.8} {cy+r*.3}L{cx-r*.32} {cy+r*1.5}H{cx+r*.32}L{cx+r*.8} {cy+r*.3}Z" fill="url(#m)"/>'
            + brilliant(cx, cy, r, kind) + prongs(cx, cy, r * .95))


def ring_solitaire(kind="diamond", sp=True):
    s = JBG + shadow(300, 436, 130, 14) + band(300, 292, 122, 24) + setting(300, 132, 50, kind)
    return s + (spark(338, 98, 24) + spark(196, 236, 13) if sp else "")


def ring_halo():
    s = JBG + shadow(300, 436, 130, 14) + band(300, 296, 118, 20)
    for i in range(-3, 4):
        if i:
            a = math.radians(-90 + i * 13 + (12 if i > 0 else -12))
            s += brilliant(300 + 118 * math.cos(a), 296 + 118 * math.sin(a), 9)
    s += '<path d="M262 168L286 198H314L338 168Z" fill="url(#m)"/>'
    for i in range(16):
        a = 2 * math.pi * i / 16
        x, y = 300 + 57 * math.cos(a), 136 + 57 * math.sin(a)
        s += f'<circle cx="{f(x)}" cy="{f(y)}" r="12" fill="url(#m)"/>' + brilliant(x, y, 8.5)
    return s + brilliant(300, 136, 44, "sapphire") + spark(342, 96, 20)


def rings_pair():
    s = JBG + shadow(300, 402, 190, 16)
    s += band(232, 262, 112, 32) + band(372, 276, 98, 26)
    # ліва каблучка заходить на праву
    s += ('<path d="M338.500 220A112 112 0 0 1 336 303" fill="none" stroke="url(#m)" stroke-width="32"/>')
    s += brilliant(372, 178, 10) + brilliant(346, 181.500, 8) + brilliant(398, 181.500, 8)
    return s + spark(156, 168, 20) + spark(440, 204, 12)


def hook(x, y):
    return f'<path d="M{x} {y}c0-34 4-58 22-58 17 0 20 20 17 46" fill="none" stroke="url(#m)" stroke-width="6" stroke-linecap="round"/><circle cx="{x}" cy="{y+4}" r="7" fill="url(#m)"/>'


def ear_drops():
    s = JBG
    for x in (210, 390):
        s += shadow(x + 14, 330, 46, 60, .4) + hook(x, 128)
        s += brilliant(x, 158, 18) + f'<rect x="{x-3}" y="176" width="6" height="34" fill="url(#m)"/>'
        s += f'<path d="M{x} 204C{x+22} 246 {x+56} 282 {x+56} 322A56 56 0 0 1 {x-56} 322C{x-56} 282 {x-22} 246 {x} 204Z" fill="url(#m)"/>'
        c = GEM["emerald"]
        s += f'<path d="M{x} 226C{x+18} 258 {x+44} 288 {x+44} 322A44 44 0 0 1 {x-44} 322C{x-44} 288 {x-18} 258 {x} 226Z" fill="{c[2]}"/>'
        s += f'<path d="M{x} 226L{x+20} 306L{x} 366L{x-20} 306Z" fill="{c[1]}"/><path d="M{x} 226L{x-20} 306L{x-44} 322C{x-44} 288 {x-18} 258 {x} 226Z" fill="{c[0]}" opacity=".6"/><path d="M{x+20} 306L{x+44} 322A44 44 0 0 1 {x} 366Z" fill="{c[3]}"/><path d="M{x-14} 290L{x} 258L{x+4} 300Z" fill="#fff" opacity=".6"/>'
    return s + spark(236, 268, 16) + spark(416, 160, 12)


def ear_pearls():
    s = JBG
    for x, y in ((208, 268), (392, 232)):
        s += shadow(x + 10, y + 74, 72, 18) + f'<circle cx="{x}" cy="{y}" r="74" fill="url(#pearl)"/>'
        s += f'<ellipse cx="{x-24}" cy="{y-32}" rx="18" ry="12" fill="#fff" opacity=".9" transform="rotate(-35 {x-24} {y-32})"/>'
        s += f'<circle cx="{x+4}" cy="{y-82}" r="21" fill="url(#m)"/>' + brilliant(x + 4, y - 82, 15)
    return s + spark(222, 176, 14)


def chain(cx, y, spread=210):
    s = ""
    for sg in (-1, 1):
        n = 26
        for i in range(n):
            t = i / n
            x = cx + sg * (12 + (spread - 12) * t ** .82)
            yy = y - (y + 10) * t ** 1.25
            ang = math.degrees(math.atan2(-(y + 10) * 1.25 * max(t, .02) ** .25, sg * spread * .82 * max(t, .02) ** -.18))
            s += f'<ellipse cx="{f(x)}" cy="{f(yy)}" rx="9" ry="{5 if i % 2 else 2.600}" fill="none" stroke="url(#m)" stroke-width="3" transform="rotate({f(ang)} {f(x)} {f(yy)})"/>'
    return s


def pend_round():
    s = JBG + chain(300, 176) + shadow(310, 392, 90, 16)
    s += '<ellipse cx="300" cy="186" rx="11" ry="17" fill="none" stroke="url(#m)" stroke-width="7"/>'
    s += '<circle cx="300" cy="292" r="90" fill="url(#m)"/><circle cx="300" cy="292" r="78" fill="url(#m2)"/><circle cx="300" cy="292" r="70" fill="url(#m)"/>'
    # гілочка-гравіювання
    s += '<g fill="none" stroke="#5c3a0c" stroke-width="4" stroke-linecap="round" opacity=".8"><path d="M264 344C286 312 304 282 330 240"/>'
    for x, y, d in ((282, 318, -1), (282, 318, 1), (298, 294, -1), (298, 294, 1), (313, 268, -1), (313, 268, 1)):
        s += f'<path d="M{x} {y}q{-14 if d<0 else 24} {-24 if d<0 else -8} {-6 if d<0 else 34} {-32 if d<0 else 4}" fill="#5c3a0c" fill-opacity=".25"/>'
    return s + "</g>" + spark(238, 232, 18)


def pend_drop():
    s = JBG + chain(300, 158) + shadow(306, 420, 60, 14)
    s += '<ellipse cx="300" cy="170" rx="10" ry="15" fill="none" stroke="url(#m)" stroke-width="6"/>' + brilliant(300, 200, 17)
    s += '<circle cx="300" cy="300" r="82" fill="url(#m)"/>'
    for i in range(20):
        a = 2 * math.pi * i / 20
        s += brilliant(300 + 71 * math.cos(a), 300 + 71 * math.sin(a), 8.5)
    return s + brilliant(300, 300, 57, "ruby") + spark(262, 256, 20)


def bench(kind):
    """Ремонт: інструменти на верстаку."""
    s = '<rect width="600" height="480" fill="url(#bg)"/><rect y="350" width="600" height="130" fill="#4a3220"/>'
    for i in range(6):
        y = 364 + i * 20
        s += f'<path d="M0 {y}Q150 {y-7} 300 {y}T600 {y}" fill="none" stroke="#2f1f13" stroke-width="2" opacity=".6"/>'
    if kind == "size":
        s += shadow(300, 360, 210, 12) + '<path d="M60 344L540 318V336L60 362Z" fill="url(#m2)"/>'
        s += '<path d="M150 296L500 314V342L150 360Z" fill="url(#steel)"/>'
        for i in range(12):
            x = 178 + i * 26
            s += f'<path d="M{x} 304V350" stroke="#3a444c" stroke-width="2" opacity=".55"/>'
        s += '<ellipse cx="292" cy="326" rx="24" ry="66" fill="none" stroke="url(#m)" stroke-width="17"/><path d="M268 306L316 309V346L268 349Z" fill="url(#steel)"/><path d="M314 288A24 66 0 0 1 314 366" fill="none" stroke="url(#m)" stroke-width="17"/>'
        s += spark(318, 278, 18)
    elif kind == "stone":
        s += shadow(300, 372, 130, 14) + band(300, 298, 78, 17) + '<path d="M268 206L288 226H312L332 206L322 184H278Z" fill="url(#m)"/>'
        s += brilliant(300, 128, 36, "emerald") + '<path d="M20 60L262 112L264 122L14 92Z" fill="url(#steel)"/><path d="M580 60L338 112L336 122L586 92Z" fill="url(#steel)"/>'
        s += '<path d="M300 172V196M282 170V186M318 170V186" stroke="#fff" stroke-width="3" stroke-dasharray="4 6" opacity=".7"/>' + spark(326, 96, 18)
    else:
        s += shadow(300, 392, 180, 14)
        for i in range(9):
            if i == 4:
                continue
            x = 100 + i * 50
            y = 300 + 26 * math.sin(i * .8)
            s += f'<ellipse cx="{x}" cy="{f(y)}" rx="34" ry="{20 if i % 2 else 11}" fill="none" stroke="url(#m)" stroke-width="10" transform="rotate({-14 if i % 2 else 10} {x} {f(y)})"/>'
        s += '<path d="M300 292L356 120L372 128L312 300Z" fill="url(#steel)"/><circle cx="303" cy="296" r="30" fill="#ffb347" opacity=".35" filter="url(#bl)"/><circle cx="303" cy="296" r="8" fill="#fff3c4"/>'
        for i in range(12):
            a = R.uniform(0, 6.28); r = R.uniform(24, 62)
            s += f'<circle cx="{f(303+r*math.cos(a))}" cy="{f(296+r*math.sin(a))}" r="{f(R.uniform(1.5,3.5))}" fill="#ffd27a"/>'
    return s


STEEL = lin("steel", [(0, "#eef2f5"), (.4, "#aab4bc"), (.7, "#6d7881"), (1, "#c5cdd3")])


def old_ring(clean):
    s = ring_solitaire("sapphire" if clean else "dirty", clean)
    if clean:
        return s
    r = random.Random(3)
    for _ in range(46):
        a = r.uniform(0, 6.28); q = 122 + r.uniform(-11, 11)
        x, y = 300 + q * math.cos(a), 292 + q * math.sin(a)
        if r.random() < .5:
            s += f'<path d="M{f(x)} {f(y)}l{f(r.uniform(-14,14))} {f(r.uniform(-8,8))}" stroke="#d8cba6" stroke-width="1.2" opacity=".55"/>'
        else:
            s += f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r.uniform(1.5,5))}" fill="#241d10" opacity=".55"/>'
    return s


def dudych():
    d = "example-dudich"
    save(d, "ring-solitaire", ring_solitaire(), defs=jdefs())
    save(d, "ring-halo", ring_halo(), defs=jdefs("silver", "#34456b"))
    save(d, "rings-pair", rings_pair(), defs=jdefs("rose", "#4f3f3c"))
    save(d, "earrings-emerald", ear_drops(), defs=jdefs())
    save(d, "earrings-pearl", ear_pearls(), defs=jdefs("rose", "#4a4347"))
    save(d, "pendant-leaf", pend_round(), defs=jdefs())
    save(d, "pendant-ruby", pend_drop(), defs=jdefs("silver", "#4d3440"))
    for k in ("size", "stone", "chain"):
        save(d, f"repair-{k}", bench(k), defs=jdefs() + STEEL)
    save(d, "before", old_ring(False), defs=jdefs("dull"))
    save(d, "after", old_ring(True), defs=jdefs())
    save(d, "fallback", JBG + band(300, 240, 80, 14), defs=jdefs())


# ---------------------------------------------------------------- Квіти
def petals(n, r, w, h, col, rot=0, op=1):
    return "".join(f'<ellipse cx="0" cy="{f(-r)}" rx="{f(w)}" ry="{f(h)}" fill="{col}" opacity="{op}" transform="rotate({f(rot+360*i/n)})"/>' for i in range(n))


def shade(c, k):
    v = [int(c[i:i + 2], 16) for i in (1, 3, 5)]
    v = [min(255, max(0, int(x + (255 - x) * k if k > 0 else x * (1 + k)))) for x in v]
    return "#%02x%02x%02x" % tuple(v)


def rose(r, c):
    s = petals(6, r * .55, r * .5, r * .5, shade(c, -.16), 0) + petals(5, r * .42, r * .45, r * .44, c, 20)
    s += petals(5, r * .27, r * .36, r * .34, shade(c, .16), 50) + f'<circle r="{f(r*.36)}" fill="{c}"/>'
    s += f'<path d="M{f(-r*.24)} 0A{f(r*.24)} {f(r*.24)} 0 1 1 {f(r*.1)} {f(r*.2)}M{f(-r*.1)} {f(r*.03)}A{f(r*.12)} {f(r*.12)} 0 1 1 {f(r*.08)} {f(r*.08)}" fill="none" stroke="{shade(c,-.38)}" stroke-width="{f(r*.06)}" stroke-linecap="round"/>'
    return s


def peony(r, c):
    s = ""
    for k, (n, q, t) in enumerate(((9, .62, -.12), (8, .46, .05), (7, .3, .2), (5, .15, .36))):
        s += petals(n, r * q, r * .26, r * .36, shade(c, t), k * 17)
    return s + f'<circle r="{f(r*.11)}" fill="{shade(c,-.2)}"/>'


def daisy(r, c):
    return petals(13, r * .6, r * .14, r * .4, shade(c, -.08), 9) + petals(13, r * .56, r * .14, r * .4, c) + f'<circle r="{f(r*.28)}" fill="#e6a51f"/><circle r="{f(r*.17)}" fill="#b87712"/>'


def tulip(r, c):
    return (f'<path d="M0 {f(r)}C{f(-r)} {f(r*.8)} {f(-r*.8)} {f(-r*.4)} {f(-r*.55)} {f(-r)}Q{f(-r*.2)} {f(-r*.7)} 0 {f(-r*.4)}Q{f(r*.2)} {f(-r*.7)} {f(r*.55)} {f(-r)}C{f(r*.8)} {f(-r*.4)} {f(r)} {f(r*.8)} 0 {f(r)}Z" fill="{shade(c,-.14)}"/>'
            f'<path d="M0 {f(r)}C{f(-r*.62)} {f(r*.5)} {f(-r*.45)} {f(-r*.5)} 0 {f(-r*1.05)}C{f(r*.45)} {f(-r*.5)} {f(r*.62)} {f(r*.5)} 0 {f(r)}Z" fill="{shade(c,.14)}"/>')


def berries(r, c):
    s = ""
    for i in range(9):
        a = i * 2.4
        q = r * .22 * math.sqrt(i)
        s += f'<circle cx="{f(q*math.cos(a))}" cy="{f(q*math.sin(a))}" r="{f(r*.2)}" fill="{c}"/><circle cx="{f(q*math.cos(a)-r*.06)}" cy="{f(q*math.sin(a)-r*.06)}" r="{f(r*.06)}" fill="#fff" opacity=".7"/>'
    return s


KIND = {"rose": rose, "peony": peony, "daisy": daisy, "tulip": tulip, "berry": berries}


def leaf(x, y, a, l, c):
    return f'<g transform="translate({f(x)} {f(y)}) rotate({f(a)})"><path d="M0 0C{f(l*.32)} {f(-l*.3)} {f(l*.26)} {f(-l*.8)} 0 {f(-l)}C{f(-l*.26)} {f(-l*.8)} {f(-l*.32)} {f(-l*.3)} 0 0Z" fill="{c}"/><path d="M0 0V{f(-l*.86)}" stroke="{shade(c,-.3)}" stroke-width="1.6"/></g>'


def sprig(x, y, a, l, c):
    s = f'<g transform="translate({f(x)} {f(y)}) rotate({f(a)})"><path d="M0 0V{-l}" stroke="{shade(c,-.3)}" stroke-width="3"/>'
    for i in range(1, 7):
        q = -l * i / 6.3
        k = l * .13 * (1.25 - i / 11)
        s += f'<ellipse cx="{f(-k)}" cy="{f(q)}" rx="{f(k)}" ry="{f(k*.72)}" fill="{c}"/><ellipse cx="{f(k)}" cy="{f(q-5)}" rx="{f(k)}" ry="{f(k*.72)}" fill="{shade(c,.14)}"/>'
    return s + "</g>"


def dome(seed, cx, cy, rx, ry, mix, greens, rmin=26, rmax=44):
    """Розкладає квіти куполом без сильних накладань."""
    r = random.Random(seed)
    s = ""
    for i in range(15):
        a = -100 + 200 * i / 14 + r.uniform(-6, 6)
        x, y = cx + rx * .7 * math.sin(math.radians(a)), cy - ry * .6 * math.cos(math.radians(a))
        s += (sprig if i % 2 else leaf)(x, y, a, r.uniform(66, 100), r.choice(greens))
    pts = []
    for _ in range(4000):
        a, q = r.uniform(0, 6.283), math.sqrt(r.random())
        x, y, z = cx + rx * q * math.cos(a), cy + ry * q * math.sin(a), r.uniform(rmin, rmax)
        if all((x - u) ** 2 + (y - v) ** 2 > (.74 * (z + w)) ** 2 for u, v, w in pts):
            pts.append((x, y, z))
    pts.sort(key=lambda p: -((p[0] - cx) ** 2 / rx ** 2 + (p[1] - cy) ** 2 / ry ** 2))
    for x, y, z in pts:
        k, c = r.choice(mix)
        if k in ("daisy", "berry"):
            z *= .84
        s += f'<g transform="translate({f(x)} {f(y)}) rotate({f(r.uniform(-25,25))})"><circle r="{f(z*.98)}" cy="4" fill="#26361f" opacity=".32"/>{KIND[k](z, c)}</g>'
    return s


def bouquet(seed, mix, greens, paper, ribbon, bg, box=None):
    p2, p3 = shade(paper, -.12), shade(paper, .3)
    defs = rad("bg", [(0, shade(bg, .35)), (1, bg)], .5, .4, .8) + BLUR
    s = '<rect width="600" height="480" fill="url(#bg)"/>'
    if box:
        s += shadow(300, 440, 170, 14, .3) + dome(seed, 300, 200, 166, 98, mix, greens)
        s += f'<path d="M160 268Q300 318 440 268L424 440H176Z" fill="{box}"/><path d="M160 268Q300 318 440 268L437 300Q300 348 163 300Z" fill="{shade(box,.18)}"/>'
        s += f'<path d="M285 301H315V440H285Z" fill="{ribbon}"/><path d="M300 352c-46-34-72-6-56 10s40 4 56-10c46-34 72-6 56 10s-40 4-56-10Z" fill="{shade(ribbon,-.14)}"/>'
        return s, defs
    s += shadow(300, 452, 110, 12, .3)
    s += f'<path d="M110 176L300 118L490 176L346 440H254Z" fill="{p2}"/>'
    s += dome(seed, 300, 186, 158, 104, mix, greens)
    s += f'<path d="M106 190Q196 306 306 306L330 446H252Z" fill="{paper}"/><path d="M494 190Q424 300 288 312L268 446H348Z" fill="{p3}"/><path d="M494 190Q424 300 288 312L300 330Q430 306 494 190Z" fill="{p2}" opacity=".6"/>'
    s += f'<path d="M243 372Q300 392 357 372L352 396Q300 414 248 396Z" fill="{ribbon}"/><path d="M300 390c-54-40-84-8-66 10s48 6 66-10c54-40 84-8 66 10s-48 6-66-10Z" fill="{shade(ribbon,-.12)}"/><path d="M296 394L272 456M304 394L332 456" stroke="{ribbon}" stroke-width="9"/>'
    return s, defs


G1, G2, G3 = ["#5f8a58", "#7fa776", "#45704a"], ["#8fae9b", "#a9c2b0", "#6d9079"], ["#3f6b45", "#588a4f", "#799f4a"]


def mirabell():
    d = "example-mirabell"
    B = {
        "tulips": (3, [("tulip", "#f2b632"), ("tulip", "#ee7f5a"), ("tulip", "#f7d977")], G3, "#f3ead8", "#d9743f", "#f5dcc2"),
        "daisies": (11, [("daisy", "#ffffff"), ("daisy", "#fff6df"), ("berry", "#e8c23a")], G1, "#c9b08c", "#4d7a55", "#d5e3cf"),
        "roses-red": (5, [("rose", "#b9152f"), ("rose", "#d02a40"), ("rose", "#98102a")], G3, "#2b2a2e", "#d8b25c", "#e9c9c5"),
        "blush": (8, [("rose", "#f0b7b4"), ("peony", "#f6cfd2"), ("daisy", "#ffffff"), ("berry", "#d98a94")], G2, "#fbeeea", "#c77780", "#f1d5d6"),
        "peonies": (14, [("peony", "#e986a4"), ("peony", "#f4b3c6"), ("peony", "#fbe3ea")], G1, "#f7dfe6", "#a93d63", "#e7cfe0"),
        "white": (21, [("rose", "#fbf6ea"), ("peony", "#ffffff"), ("berry", "#dfe6cf")], G2, "#ffffff", "#b9c9b4", "#cfdcd3"),
        "field": (26, [("daisy", "#ffffff"), ("berry", "#5b74c9"), ("tulip", "#c86bb0"), ("daisy", "#f3b7d4"), ("berry", "#e0a52b")], G1, "#d8c3a0", "#5d6fb3", "#cfd9ee"),
    }
    for n, a in B.items():
        s, df = bouquet(*a)
        save(d, n, s, defs=df)
    s, df = bouquet(31, [("rose", "#e98a5b"), ("peony", "#f7c79c"), ("berry", "#b8324b"), ("rose", "#f3dcc0")], G3, "#ffffff", "#f4d9a8", "#ead6c4", box="#7c2f45")
    save(d, "box-warm", s, defs=df)
    s, df = bouquet(44, [("peony", "#c84a7a"), ("rose", "#8f1f4c"), ("rose", "#f1b3c4"), ("berry", "#5a1b36")], G1, "#ffffff", "#f5d6de", "#dcc6d8", box="#2c3f39")
    save(d, "box-berry", s, defs=df)
    save(d, "fallback", '<rect width="600" height="480" fill="#d9e4d5"/><g transform="translate(300 230)">' + rose(80, "#d98a94") + "</g>")


# ---------------------------------------------------------------- Кондитерська
def cbg(c):
    return rad("bg", [(0, shade(c, .4)), (1, c)], .5, .4, .8) + BLUR


CB = '<rect width="600" height="480" fill="url(#bg)"/>'


def plate(y=404):
    return shadow(300, y + 18, 200, 14, .28) + f'<ellipse cx="300" cy="{y}" rx="226" ry="34" fill="#fff"/><ellipse cx="300" cy="{y-5}" rx="180" ry="23" fill="#e9e2dc"/>'


def slice_(sponge, cream, fill, top, seed, garnish):
    """Шматок торта: видно всі шари збоку."""
    r = random.Random(seed)
    s = CB + plate()
    x0, x1, y0, y1 = 146, 440, 156, 392
    s += f'<path d="M{x1} {y0}L{x1+44} {y0-52}V{y1-62}L{x1} {y1}Z" fill="{shade(cream,-.16)}"/>'
    s += f'<path d="M{x0} {y0}L{x1} {y0}L{x1+44} {y0-52}Z" fill="{shade(top,.12)}"/>'
    s += f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="{cream}"/>'
    y = y0 + 14
    for i in range(3):
        s += f'<rect x="{x0}" y="{y}" width="{x1-x0}" height="46" fill="{sponge}"/>'
        for _ in range(80):
            s += f'<ellipse cx="{f(r.uniform(x0+5,x1-5))}" cy="{f(r.uniform(y+4,y+42))}" rx="{f(r.uniform(1.2,3.6))}" ry="{f(r.uniform(1,2.4))}" fill="{shade(sponge,r.choice((-.24,-.14,.2)))}"/>'
        y += 46
        if i < 2:
            w = f'M{x0} {y+11}'
            for k in range(7):
                w += f'q{f((x1-x0)/14)} {r.choice((-7,6,-4))} {f((x1-x0)/7)} 0'
            s += f'<path d="{w}V{y+25}H{x0}Z" fill="{fill}"/>'
            for _ in range(11):
                s += f'<circle cx="{f(r.uniform(x0+10,x1-10))}" cy="{f(y+17+r.uniform(-3,4))}" r="{f(r.uniform(3,6))}" fill="{shade(fill,r.choice((.2,-.22)))}"/>'
            y += 36
    drip = f'M{x0} {y0-1}H{x1}V{y0+16}'
    n = 9
    for k in range(n):
        q = (x1 - x0) / n
        h = r.choice((10, 26, 40, 18))
        drip += f'q0 {h} {f(-q*.36)} {h}t{f(-q*.36)} {-h}h{f(-q*.28)}'
    s += f'<path d="{drip}Z" fill="{top}"/>'
    return s + garnish(r)


def g_berries(c):
    def g(r):
        s = ""
        for x, y, q in ((250, 138, 25), (300, 128, 29), (348, 134, 24), (284, 104, 21)):
            s += f'<circle cx="{x}" cy="{y}" r="{q}" fill="{c}"/><circle cx="{x-q*.3}" cy="{y-q*.35}" r="{q*.22}" fill="#fff" opacity=".7"/>'
        return s + leaf(328, 112, 48, 50, "#5f9a55") + leaf(236, 124, -56, 42, "#77ad63")
    return g


def g_nuts(r):
    s = ""
    for i in range(15):
        s += f'<ellipse cx="{f(r.uniform(210,400))}" cy="{f(r.uniform(118,150))}" rx="15" ry="10" fill="{r.choice(("#b9793f","#8f5527","#d9a566"))}" transform="rotate({r.randint(-40,40)} 300 134)"/>'
    return s


def g_lemon(r):
    s = '<g transform="translate(300 112)"><circle r="44" fill="#f0c22c"/><circle r="38" fill="#fff6cf"/>'
    s += "".join(f'<path d="M0 0L{f(33*math.cos(a-.33))} {f(33*math.sin(a-.33))}A34 34 0 0 1 {f(33*math.cos(a+.33))} {f(33*math.sin(a+.33))}Z" fill="#f7d44c"/>' for a in [i * math.pi / 4 for i in range(8)])
    return s + "</g>" + leaf(346, 136, 60, 44, "#5f9a55")


def g_choc(r):
    return ('<g><rect x="236" y="78" width="62" height="74" rx="4" fill="#3a1d10" transform="rotate(-14 267 115)"/><rect x="292" y="66" width="62" height="84" rx="4" fill="#532c19" transform="rotate(10 323 108)"/>'
            '<circle cx="372" cy="136" r="20" fill="#6d3a20"/><circle cx="222" cy="140" r="17" fill="#6d3a20"/></g>')


def cupcakes():
    s = CB + plate()
    for x, y, c, b in ((190, 322, "#f3b9c4", "#c0465e"), (410, 322, "#f7e3bd", "#7a4a2a"), (300, 344, "#fff5ee", "#d9354e")):
        s += f'<path d="M{x-62} {y}H{x+62}L{x+44} {y+68}H{x-44}Z" fill="{b}"/>'
        for i in range(-4, 5):
            s += f'<path d="M{x+i*14} {y}L{x+i*10} {y+68}" stroke="{shade(b,-.28)}" stroke-width="3"/>'
        for q, dy in ((70, 0), (54, -34), (36, -64), (18, -88)):
            s += f'<ellipse cx="{x}" cy="{y+dy-8}" rx="{q}" ry="25" fill="{shade(c,-.09)}"/><ellipse cx="{x-3}" cy="{y+dy-14}" rx="{q*.94}" ry="20" fill="{c}"/>'
        s += f'<circle cx="{x}" cy="{y-118}" r="17" fill="#c11f3a"/><circle cx="{x-6}" cy="{y-124}" r="4" fill="#fff" opacity=".8"/>'
    return s


def eclairs():
    s = CB + plate()
    r = random.Random(4)
    for y, c in ((248, "#4a2514"), (306, "#e9a9b5"), (366, "#c98a3c")):
        s += f'<rect x="{142+(366-y)//6}" y="{y-34}" width="316" height="62" rx="31" fill="#d79a55"/><rect x="{142+(366-y)//6}" y="{y-8}" width="316" height="36" rx="18" fill="#b8763a"/>'
        x = 160 + (366 - y) // 6
        s += f'<path d="M{x} {y-14}q0-26 28-26h224q28 0 28 26q-16 15-34 4t-40 4-42 0-44 3-40-3-44 2-36-10Z" fill="{c}"/><path d="M{x+28} {y-30}h190" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".4"/>'
        for _ in range(16):
            s += f'<circle cx="{f(x+r.uniform(24,256))}" cy="{f(y-r.uniform(18,32))}" r="3.4" fill="{r.choice(("#fff","#f5d76e","#8a4b2a"))}"/>'
    return s


def cheesecake():
    r = random.Random(9)
    s = CB + plate()
    s += '<path d="M440 214L484 168V342L440 392Z" fill="#e3c48c"/><path d="M146 214H440L484 168Z" fill="#fff4d6"/><rect x="146" y="214" width="294" height="140" fill="#fbe9bf"/><rect x="146" y="350" width="294" height="42" fill="#b57a3f"/>'
    for _ in range(90):
        s += f'<circle cx="{f(r.uniform(150,436))}" cy="{f(r.uniform(354,388))}" r="{f(r.uniform(1.5,4))}" fill="{r.choice(("#8d5826","#d59f5d"))}"/>'
    s += '<path d="M146 213H440V232q-6 34-24 20t-30 6-32-12-34 26-34-22-36 10-34-6-36 12-28-14Z" fill="#a3163a"/><path d="M146 214H440L470 183Z" fill="#c22750"/>'
    return s + '<g transform="translate(6 62)">' + g_berries("#7a1030")(r) + "</g>"


def cake(tiers, main, deco, seed=2):
    """Торт цілком: 1–3 яруси, для калькулятора й обкладинки."""
    r = random.Random(seed)
    s = CB + shadow(300, 448, 190, 14, .35)
    s += '<ellipse cx="300" cy="430" rx="204" ry="26" fill="#d9c4b4"/><ellipse cx="300" cy="424" rx="204" ry="24" fill="#fff"/>'
    sizes = {1: [(150, 150)], 2: [(156, 124), (104, 108)], 3: [(160, 110), (116, 96), (72, 84)]}[tiers]
    y = 420
    grads = ""
    for i, (w, h) in enumerate(sizes):
        e = w * .13
        s += f'<path d="M{300-w} {y-h}V{y}A{w} {f(e)} 0 0 0 {300+w} {y}V{y-h}Z" fill="url(#c)"/>'
        for k in range(int(w / 9)):  # бортик із крему
            a = math.pi * k / (int(w / 9) - 1)
            s += f'<circle cx="{f(300-w*math.cos(a)*.98)}" cy="{f(y+e*math.sin(a)*.98-5)}" r="8" fill="{shade(main,.45)}"/>'
        s += f'<ellipse cx="300" cy="{y-h}" rx="{w}" ry="{f(e)}" fill="{shade(main,.5)}"/>'
        y -= h
    top = y
    w = sizes[-1][0]
    for i in range(15):
        x = 300 + r.uniform(-w * .62, w * .62)
        k = r.choice(("rose", "berry", "peony"))
        z = r.uniform(18, 30)
        s += f'<g transform="translate({f(x)} {f(top - r.uniform(4, 30))})">{KIND[k](z, r.choice(deco))}</g>'
    yy = 420
    for i, (w, h) in enumerate(sizes):
        for k in range(5):
            x = 300 + w * (.38 + k * .1) * (1 if i % 2 == 0 else -1)
            s += leaf(x, yy - 24 - k * 7, r.uniform(-60, 60), 34, "#7fa776")
            s += f'<g transform="translate({f(x)} {f(yy-26-k*7+r.uniform(-9,9))})">{KIND[r.choice(("rose","peony"))](r.uniform(15,23), r.choice(deco))}</g>'
        yy -= h
    c = lin("c", [(0, shade(main, -.14)), (.3, shade(main, .5)), (.7, main), (1, shade(main, -.24))], 1, 0)
    return s, cbg("#e2c9bd") + c


def frankovs():
    d = "example-frankovs"
    save(d, "raspberry", slice_("#f1d9a6", "#fff7ee", "#c22750", "#fbe4e6", 1, g_berries("#c11f3a")), defs=cbg("#e9c6c9"))
    save(d, "chocolate", slice_("#5a2f1b", "#f3dfc8", "#8c1c33", "#3a1d10", 2, g_choc), defs=cbg("#d9bfa9"))
    save(d, "caramel", slice_("#e2b877", "#fdf1dc", "#b86a22", "#c98a3c", 3, g_nuts), defs=cbg("#ecd3aa"))
    save(d, "lemon", slice_("#f6e2a2", "#fffbe8", "#efc531", "#fff1b8", 4, g_lemon), defs=cbg("#d3dfc0"))
    save(d, "cupcakes", cupcakes(), defs=cbg("#dccbe0"))
    save(d, "eclairs", eclairs(), defs=cbg("#cddbe0"))
    save(d, "cheesecake", cheesecake(), defs=cbg("#e6cbb4"))
    deco = ["#d9566f", "#f3b0b8", "#fbe3d6", "#a3163a"]
    for t in (1, 2, 3):
        s, df = cake(t, "#f6dcd2", deco, t + 1)
        save(d, f"cake-{t}", s, defs=df)
    save(d, "fallback", CB + plate() + '<rect x="200" y="260" width="200" height="130" rx="10" fill="#c98a3c"/><rect x="200" y="250" width="200" height="34" rx="10" fill="#fff"/>', defs=cbg("#e6cbb4"))


if __name__ == "__main__":
    dudych(), mirabell(), frankovs()
    print(sum(1 for _ in ROOT.glob("*/assets/*.svg")), "svg")
