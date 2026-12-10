import math, re

INK = "#0F1B2D"; PANEL = "#16263D"; BORDER = "#2A3D5A"; GRID = "#1A2A42"
PAPER = "#F4F1EA"; SLATE = "#9FB0C8"; FOOT = "#5E7391"
AMBER = "#F2A93B"; TEAL = "#4FD1C5"; BLUE = "#7AA2F7"; VIOLET = "#B794F4"
GREEN = "#68D391"; RED = "#F56565"; PINK = "#F687B3"; ORANGE = "#F6AD55"
SANS = "Inter, 'Helvetica Neue', Arial, sans-serif"
MONO = "'JetBrains Mono', Menlo, monospace"
LANES = [("Core Engine", BLUE), ("Frontend UI", VIOLET), ("Platform Shell", PINK),
         ("Asset Pipeline", ORANGE), ("QA / Gatekeeper", GREEN), ("Chief of Staff / Router", TEAL)]


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def cw(c):
    if c in "ijl|!.,:;'`": return 0.25
    if c in "frt()[]/-\" ": return 0.33
    if c == "I": return 0.28
    if c in "MW": return 0.88
    if c in "mw": return 0.84
    if c.isupper(): return 0.68
    if c.isdigit(): return 0.56
    return 0.55


def tw(s, size, bold=False, mono=False):
    if mono:
        return len(s) * size * 0.602
    return sum(cw(c) for c in s) * size * (1.06 if bold else 1.0)


def wrap(s, size, maxw, bold=False, mono=False):
    out, cur = [], ""
    for word in s.split(" "):
        t = (cur + " " + word) if cur else word
        if tw(t, size, bold, mono) <= maxw or not cur:
            cur = t
        else:
            out.append(cur); cur = word
    if cur: out.append(cur)
    return out


def f(n):
    n = round(n, 1)
    return str(int(n)) if n == int(n) else str(n)


class Fig:
    def __init__(s, W, H, n, title, sub, desc, src=None, wire=False, tag=None):
        s.W, s.H, s.n, s.title, s.sub, s.desc, s.src, s.wire = W, H, n, title, sub, desc, src, wire
        s.tag = tag
        s.parts = []
        s.cid = 0

    def add(s, x):
        s.parts.append(x)

    # ---------- text ----------
    def text(s, x, y, txt, size=20, w=400, fill=PAPER, mono=False, anchor=None, box=None, ls=None,
             op=None, rot=None, italic=False):
        a = [f'x="{f(x)}"', f'y="{f(y)}"', f'class="{"m" if mono else "s"}"', f'font-size="{size}"']
        if w != 400: a.append(f'font-weight="{w}"')
        a.append(f'fill="{fill}"')
        if anchor: a.append(f'text-anchor="{anchor}"')
        if ls: a.append(f'letter-spacing="{ls}"')
        if op is not None: a.append(f'fill-opacity="{op}"')
        if italic: a.append('font-style="italic"')
        if rot is not None: a.append(f'transform="rotate({rot} {f(x)} {f(y)})"')
        if box: a.append('data-box="%s"' % " ".join(f(v) for v in box))
        if rot is not None: a.append('data-rot="1"')
        s.add(f'<text {" ".join(a)}>{esc(txt)}</text>')

    def lines(s, x, y, lines, size=16, lh=None, **kw):
        lh = lh or round(size * 1.4)
        for i, ln in enumerate(lines):
            s.text(x, y + i * lh, ln, size, **kw)
        return y + (len(lines) - 1) * lh

    def para(s, x, y, txt, maxw, size=16, lh=None, w=400, mono=False, **kw):
        ls = wrap(txt, size, maxw, w >= 600, mono)
        return s.lines(x, y, ls, size, lh, w=w, mono=mono, **kw), len(ls)

    # ---------- shapes ----------
    def rect(s, x, y, w, h, rx=12, fill=PANEL, stroke=BORDER, sw=2, dash=None, fop=None, sop=None, extra=""):
        a = f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}"'
        if rx: a += f' rx="{f(rx)}"'
        a += f' fill="{fill}"'
        if fop is not None: a += f' fill-opacity="{fop}"'
        if stroke: a += f' stroke="{stroke}" stroke-width="{f(sw)}"'
        if sop is not None: a += f' stroke-opacity="{sop}"'
        if dash: a += f' stroke-dasharray="{dash}"'
        s.add(a + extra + "/>")

    def line(s, x1, y1, x2, y2, color=SLATE, sw=2.5, dash=None, op=None):
        a = f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="{color}" stroke-width="{f(sw)}" stroke-linecap="round"'
        if dash: a += f' stroke-dasharray="{dash}"'
        if op is not None: a += f' stroke-opacity="{op}"'
        s.add(a + "/>")

    def circle(s, cx, cy, r, fill="none", stroke=None, sw=2, fop=None, dash=None):
        a = f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="{fill}"'
        if fop is not None: a += f' fill-opacity="{fop}"'
        if stroke: a += f' stroke="{stroke}" stroke-width="{f(sw)}"'
        if dash: a += f' stroke-dasharray="{dash}"'
        s.add(a + "/>")

    def path(s, d, stroke=SLATE, sw=2.5, fill="none", dash=None, op=None):
        a = f'<path d="{d}" fill="{fill}"'
        if stroke: a += f' stroke="{stroke}" stroke-width="{f(sw)}" stroke-linecap="round" stroke-linejoin="round"'
        if dash: a += f' stroke-dasharray="{dash}"'
        if op is not None: a += f' stroke-opacity="{op}"'
        s.add(a + "/>")

    def head(s, x, y, ang, color=SLATE, size=12):
        # triangle with tip at (x,y) pointing along ang
        bx, by = x - size * math.cos(ang), y - size * math.sin(ang)
        px, py = -math.sin(ang) * size * 0.5, math.cos(ang) * size * 0.5
        s.add(f'<path d="M{f(x)} {f(y)} L{f(bx+px)} {f(by+py)} L{f(bx-px)} {f(by-py)} Z" fill="{color}"/>')

    def arrow(s, pts, color=SLATE, dash=None, sw=2.5, both=False, size=12):
        pts = [list(p) for p in pts]
        (x1, y1), (x2, y2) = pts[-2], pts[-1]
        ang = math.atan2(y2 - y1, x2 - x1)
        tip = (x2, y2)
        pts[-1] = [x2 - (size - 3) * math.cos(ang), y2 - (size - 3) * math.sin(ang)]
        if both:
            (a1, b1), (a2, b2) = pts[1], pts[0]
            ang0 = math.atan2(b2 - b1, a2 - a1)
            tip0 = (a2, b2)
            pts[0] = [a2 - (size - 3) * math.cos(ang0), b2 - (size - 3) * math.sin(ang0)]
        d = "M" + " L".join(f"{f(px)} {f(py)}" for px, py in pts)
        s.path(d, color, sw, dash=dash)
        s.head(tip[0], tip[1], ang, color, size)
        if both:
            s.head(tip0[0], tip0[1], ang0, color, size)

    # ---------- brand components ----------
    def badge_num(s, cx, cy, n, r=16, color=AMBER):
        s.circle(cx, cy, r, fill=color)
        s.text(cx, cy + 6, str(n), 18, 700, INK, anchor="middle")

    def check(s, cx, cy, r=14):
        s.circle(cx, cy, r, fill=GREEN)
        k = r / 14
        s.path(f"M{f(cx-6*k)} {f(cy+0.5*k)} L{f(cx-1.5*k)} {f(cy+5*k)} L{f(cx+6.5*k)} {f(cy-5*k)}", INK, 3 * k)

    def xmark(s, cx, cy, r=14):
        s.circle(cx, cy, r, fill=RED)
        k = r / 14
        s.path(f"M{f(cx-5*k)} {f(cy-5*k)} L{f(cx+5*k)} {f(cy+5*k)} M{f(cx+5*k)} {f(cy-5*k)} L{f(cx-5*k)} {f(cy+5*k)}", INK, 3 * k)

    def robot(s, cx, cy, color, r=13):
        s.line(cx, cy - r, cx, cy - r - 5, color, 2)
        s.circle(cx, cy - r - 6, 2, fill=color)
        s.circle(cx, cy, r, stroke=color, sw=2)
        s.circle(cx - r * 0.38, cy - 1, r * 0.15, fill=color)
        s.circle(cx + r * 0.38, cy - 1, r * 0.15, fill=color)

    def human(s, cx, cy, r=34, color=AMBER, fill=PANEL):
        s.circle(cx, cy, r, fill=fill, stroke=color, sw=2.5)
        k = r / 34
        s.circle(cx, cy - 8 * k, 9 * k, stroke=color, sw=2.5)
        s.path(f"M{f(cx-17*k)} {f(cy+20*k)} C{f(cx-17*k)} {f(cy+6*k)} {f(cx+17*k)} {f(cy+6*k)} {f(cx+17*k)} {f(cy+20*k)}", color, 2.5)

    def agent(s, x, y, w, h, color, name, role, name_size=20, glyph=True):
        s.cid += 1
        cid = f"c{s.n}_{s.cid}"
        s.add(f'<clipPath id="{cid}"><rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="16"/></clipPath>')
        s.rect(x, y, w, h, rx=16)
        s.add(f'<rect x="{f(x)}" y="{f(y)}" width="6" height="{f(h)}" fill="{color}" clip-path="url(#{cid})"/>')
        tx = x + 22
        if glyph:
            s.robot(x + 38, y + h / 2 + 3, color)
            tx = x + 64
        box = (x, y, w, h)
        if role:
            s.text(tx, y + h / 2 - 4, name, name_size, 700, box=box)
            s.text(tx, y + h / 2 + 18, role, 16, fill=SLATE, box=box)
        else:
            s.text(tx, y + h / 2 + 7, name, name_size, 700, box=box)

    def doc(s, x, y, w, h, label=None, color=TEAL, fold=18, size=15, fill=PANEL, sw=2, lines_ph=0):
        s.path(f"M{f(x)} {f(y)} H{f(x+w-fold)} L{f(x+w)} {f(y+fold)} V{f(y+h)} H{f(x)} Z", color, sw, fill=fill)
        s.path(f"M{f(x+w-fold)} {f(y)} V{f(y+fold)} H{f(x+w)}", color, sw)
        for i in range(lines_ph):
            ww = (w - 24) * (0.9 if i % 2 == 0 else 0.65)
            s.rect(x + 12, y + fold + 10 + i * 12, ww, 5, rx=2.5, fill=color, stroke=None, fop=0.35)
        if label:
            s.text(x + w / 2, y + h - 14, label, size, mono=True, fill=PAPER, anchor="middle", box=(x, y, w, h))

    def chip(s, x, y, txt, color=SLATE, size=16, h=34, pad=14, mono=False, w=None, fill_op=0.14, txt_fill=PAPER, bold=False):
        ww = w or tw(txt, size, bold, mono) + pad * 2
        s.rect(x, y, ww, h, rx=h / 2 if h <= 40 else 10, fill=color, fop=fill_op, stroke=color, sw=1.5)
        s.text(x + ww / 2, y + h / 2 + size * 0.36, txt, size, 700 if bold else 400, txt_fill, mono=mono, anchor="middle",
               box=(x, y, ww, h))
        return ww

    def ph(s, x, y, w, h=10, color=BORDER, op=None):
        s.rect(x, y, w, h, rx=h / 2, fill=color, stroke=None, fop=op)

    # ---------- frame ----------
    def render(s):
        W, H = s.W, s.H
        head = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t{s.n} d{s.n}">',
                f'<title id="t{s.n}">{esc(s.title)}</title>',
                f'<desc id="d{s.n}">{esc(s.desc)}</desc>',
                '<defs>',
                f'<pattern id="grid{s.n}" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0 H0 V40" fill="none" stroke="{GRID}" stroke-width="1"/></pattern>',
                '<style>.s{font-family:Inter,"Helvetica Neue",Arial,sans-serif}.m{font-family:"JetBrains Mono",Menlo,monospace}</style>',
                '</defs>',
                f'<rect width="{W}" height="{H}" fill="{INK}"/>',
                f'<rect width="{W}" height="{H}" fill="url(#grid{s.n})"/>']
        hdr = []
        s2 = Fig(W, H, s.n, "", "", "")
        if s.n is not None and s.sub is not None:
            tag = s.tag or (f"DOSSIER · FIG {s.n:02d}" + (" · WIREFRAME" if s.wire else ""))
            s2.text(64, 90, tag, 16, mono=True, fill=AMBER, ls=2)
            s2.text(64, 146, s.title, 44, 700)
            s2.text(64, 184, s.sub, 22, fill=SLATE)
            s2.line(64, 212, W - 64, 212, BORDER, 1)
        s2.text(W - 64, H - 30, "engineering-agent-dossier · github.com/carter-hanford", 14, fill=FOOT, anchor="end")
        if s.src:
            s2.text(64, H - 30, f"Source: ENGINEERING-AGENT-DOSSIER.md {s.src}", 14, fill=FOOT)
        return "\n".join(head + s2.parts + s.parts + ["</svg>"]) + "\n"
