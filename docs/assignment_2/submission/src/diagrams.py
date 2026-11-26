"""Small SVG helpers for the Assignment 2 report: user flows and HTA trees."""
import html

INK = "#1f2933"
MUTED = "#52606d"
LINE = "#3e4c59"
ACCENT = "#1d6fa5"
ACCENT_BG = "#e6f1f8"
PROPOSED = "#7b8794"
DECISION_BG = "#fff7e0"
DECISION_EDGE = "#b7791f"
ERROR = "#b42318"
OK = "#2f7d4f"
FONT = "Arial, Helvetica, sans-serif"


def esc(s):
    return html.escape(str(s), quote=True)


def wrap(text, n):
    out = []
    for para in str(text).split("\n"):
        cur = ""
        for w in para.split():
            if not cur:
                cur = w
            elif len(cur) + 1 + len(w) <= n:
                cur += " " + w
            else:
                out.append(cur)
                cur = w
        out.append(cur)
    return out


def mtext(x, y, text, n=20, size=11, anchor="middle", weight="normal",
          style="normal", fill=INK, lh=None):
    lines = wrap(text, n)
    lh = lh or size * 1.22
    y0 = y - (len(lines) - 1) * lh / 2 + size * 0.35
    spans = "".join(
        f'<tspan x="{x:.1f}" y="{y0 + i * lh:.1f}">{esc(l)}</tspan>'
        for i, l in enumerate(lines))
    return (f'<text font-family="{FONT}" font-size="{size}" text-anchor="{anchor}" '
            f'font-weight="{weight}" font-style="{style}" fill="{fill}">{spans}</text>')


def _marker(mid):
    return (f'<marker id="{mid}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
            f'markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" '
            f'fill="{LINE}"/></marker>')


class Flow:
    """User flow at interaction level: screens, decisions, terminals, labelled arrows."""

    _count = 0

    def __init__(self, w, h):
        Flow._count += 1
        self.mid = f"arr{Flow._count}"
        self.w, self.h = w, h
        self.nodes = {}
        self.back = []   # edges (drawn first)
        self.front = []  # nodes and labels

    # ---- nodes -------------------------------------------------------
    def screen(self, nid, x, y, title, proposed=False, status=None, w=132, h=84, sub=None):
        self.nodes[nid] = (x, y, w, h)
        dash = ' stroke-dasharray="5 4"' if proposed else ""
        edge = PROPOSED if proposed else LINE
        bar = "#cbd2d9" if proposed else ACCENT
        x0, y0 = x - w / 2, y - h / 2
        p = [f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="7" fill="#ffffff" '
             f'stroke="{edge}" stroke-width="1.4"{dash}/>',
             f'<rect x="{x0 + 1}" y="{y0 + 1}" width="{w - 2}" height="11" rx="6" fill="{bar}"/>',
             f'<rect x="{x0 + 1}" y="{y0 + 7}" width="{w - 2}" height="5" fill="{bar}"/>']
        ty = y + (2 if not sub else -6)
        p.append(mtext(x, ty, title, n=16, size=11, weight="bold"))
        if sub:
            p.append(mtext(x, y + h / 2 - 14, sub, n=24, size=9, fill=MUTED, style="italic"))
        if proposed:
            p.append(f'<text x="{x0 + w - 6}" y="{y0 + 9.5}" font-family="{FONT}" '
                     f'font-size="8" text-anchor="end" fill="{INK}">proposed</text>')
        if status:
            col = {"Shared": OK, "Draft": DECISION_EDGE, "Pending sync": ACCENT}.get(status, MUTED)
            sw = 8 + len(status) * 6.2
            p.append(f'<rect x="{x - sw / 2}" y="{y0 + h + 4}" width="{sw}" height="16" rx="8" '
                     f'fill="#ffffff" stroke="{col}" stroke-width="1.2"/>')
            p.append(mtext(x, y0 + h + 12, status, n=30, size=9.5, weight="bold", fill=col))
        self.front.append("".join(p))

    def decision(self, nid, x, y, text, w=136, h=78):
        self.nodes[nid] = (x, y, w, h)
        pts = f"{x},{y - h / 2} {x + w / 2},{y} {x},{y + h / 2} {x - w / 2},{y}"
        self.front.append(
            f'<polygon points="{pts}" fill="{DECISION_BG}" stroke="{DECISION_EDGE}" stroke-width="1.4"/>'
            + mtext(x, y, text, n=16, size=10))

    def term(self, nid, x, y, text, w=118, h=36, kind="end"):
        self.nodes[nid] = (x, y, w, h)
        fill = {"start": "#eef2f6", "end": "#e8f5ee", "error": "#fdecea", "link": "#ffffff"}[kind]
        stroke = {"start": LINE, "end": OK, "error": ERROR, "link": ACCENT}[kind]
        self.front.append(
            f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="{h / 2}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="1.4"/>'
            + mtext(x, y, text, n=20, size=10, weight="bold", fill=stroke if kind != "start" else INK))

    def note(self, x, y, text, n=26, anchor="middle", size=9.5, fill=MUTED):
        self.front.append(mtext(x, y, text, n=n, size=size, anchor=anchor, style="italic", fill=fill))

    # ---- edges -------------------------------------------------------
    def _anchor(self, nid, side):
        x, y, w, h = self.nodes[nid]
        return {"r": (x + w / 2, y), "l": (x - w / 2, y),
                "t": (x, y - h / 2), "b": (x, y + h / 2)}[side]

    def edge(self, a, b, sa="r", sb="l", label=None, at=None, via=None, dashed=False,
             color=None, lab_anchor="middle", lab_n=22):
        p1, p2 = self._anchor(a, sa), self._anchor(b, sb)
        pts = [p1]
        if via:
            pts += via
        else:
            horiz_a, horiz_b = sa in "rl", sb in "rl"
            if abs(p1[1] - p2[1]) < 0.5 or abs(p1[0] - p2[0]) < 0.5:
                pass
            elif horiz_a and horiz_b:
                mx = (p1[0] + p2[0]) / 2
                pts += [(mx, p1[1]), (mx, p2[1])]
            elif horiz_a and not horiz_b:
                pts += [(p2[0], p1[1])]
            elif not horiz_a and horiz_b:
                pts += [(p1[0], p2[1])]
            else:
                my = (p1[1] + p2[1]) / 2
                pts += [(p1[0], my), (p2[0], my)]
        pts.append(p2)
        d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        dash = ' stroke-dasharray="5 4"' if dashed else ""
        col = color or LINE
        self.back.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="1.4"{dash} '
                         f'marker-end="url(#{self.mid})"/>')
        if label:
            if at is None:
                (xa, ya), (xb, yb) = pts[0], pts[1]
                at = ((xa + xb) / 2, (ya + yb) / 2 - 9)
            lines = wrap(label, lab_n)
            bw = max(len(l) for l in lines) * 5.6 + 8
            bh = len(lines) * 11.5 + 4
            bx = at[0] - bw / 2 if lab_anchor == "middle" else (at[0] - 4 if lab_anchor == "start" else at[0] - bw + 4)
            self.front.append(
                f'<rect x="{bx:.1f}" y="{at[1] - bh / 2:.1f}" width="{bw:.1f}" height="{bh:.1f}" fill="#ffffff" opacity="0.92"/>'
                + mtext(at[0], at[1], label, n=lab_n, size=9.5, anchor=lab_anchor, style="italic", fill=MUTED))

    def svg(self):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" '
                f'width="100%" role="img"><defs>{_marker(self.mid)}</defs>'
                + "".join(self.back) + "".join(self.front) + "</svg>")


# ---------------------------------------------------------------------------
# HTA structure chart (Dix et al. notation as in lecture L07)

def hta_svg(tree, bw=120, bh=62, gap=10, vgap=108, plan_n=70):
    """tree = (num, label, plan_or_None, [children])."""

    def leaves(t):
        return 1 if not t[3] else sum(leaves(c) for c in t[3])

    total = leaves(tree)
    W = total * (bw + gap) + gap
    pos = {}

    def layout(t, left, depth):
        n = leaves(t)
        if not t[3]:
            x = left + bw / 2
        else:
            cl = left
            xs = []
            for c in t[3]:
                layout(c, cl, depth + 1)
                xs.append(pos[c[0]][0])
                cl += leaves(c) * (bw + gap)
            x = (xs[0] + xs[-1]) / 2
        pos[t[0]] = (x, 30 + depth * vgap + bh / 2)
        return n

    layout(tree, gap, 0)

    def depth(t):
        return 1 + (max(depth(c) for c in t[3]) if t[3] else 0)

    H = 30 + depth(tree) * vgap
    parts = []

    def draw(t):
        x, y = pos[t[0]]
        parts.append(f'<rect x="{x - bw / 2}" y="{y - bh / 2}" width="{bw}" height="{bh}" '
                     f'fill="#ffffff" stroke="{LINE}" stroke-width="1.3"/>')
        parts.append(f'<text x="{x - bw / 2 + 4}" y="{y - bh / 2 + 13}" font-family="{FONT}" '
                     f'font-size="11" fill="{MUTED}">{esc(t[0])}</text>')
        parts.append(mtext(x, y + 5, t[1], n=14, size=13.5))
        if not t[3]:
            parts.append(f'<line x1="{x - bw / 2}" y1="{y + bh / 2 + 3}" x2="{x + bw / 2}" '
                         f'y2="{y + bh / 2 + 3}" stroke="{LINE}" stroke-width="1.6"/>')
            return
        bus = y + bh / 2 + (vgap - bh) / 2
        parts.append(f'<line x1="{x}" y1="{y + bh / 2}" x2="{x}" y2="{bus}" stroke="{LINE}" stroke-width="1.6"/>')
        cx = [pos[c[0]][0] for c in t[3]]
        parts.append(f'<line x1="{min(cx)}" y1="{bus}" x2="{max(cx)}" y2="{bus}" stroke="{LINE}" stroke-width="1.6"/>')
        for c in t[3]:
            cxp, cyp = pos[c[0]]
            parts.append(f'<line x1="{cxp}" y1="{bus}" x2="{cxp}" y2="{cyp - bh / 2}" stroke="{LINE}" stroke-width="1.6"/>')
        if t[2]:
            parts.append(mtext(x + 6, (y + bh / 2 + bus) / 2, t[2], n=plan_n, size=12,
                               anchor="start", style="italic", fill=ACCENT))
        for c in t[3]:
            draw(c)

    draw(tree)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="100%" '
            f'role="img">' + "".join(parts) + "</svg>")


def legend_svg():
    f = Flow(980, 96)
    f.screen("s", 70, 44, "Screen in A0 wireframe", w=120, h=62)
    f.screen("p", 215, 44, "Proposed screen", proposed=True, w=120, h=62)
    f.decision("d", 365, 44, "Decision point", w=120, h=66)
    f.term("st", 505, 30, "Start", kind="start", w=96, h=28)
    f.term("en", 505, 66, "Goal reached", kind="end", w=96, h=28)
    f.term("er", 625, 30, "Error / stop", kind="error", w=96, h=28)
    f.term("ln", 625, 66, "Go to other flow", kind="link", w=96, h=28)
    f.front.append(
        f'<rect x="700" y="18" width="62" height="16" rx="8" fill="#fff" stroke="{OK}"/>'
        + mtext(731, 26, "Shared", size=9.5, weight="bold", fill=OK)
        + f'<rect x="700" y="40" width="88" height="16" rx="8" fill="#fff" stroke="{ACCENT}"/>'
        + mtext(744, 48, "Pending sync", size=9.5, weight="bold", fill=ACCENT)
        + f'<rect x="700" y="62" width="52" height="16" rx="8" fill="#fff" stroke="{DECISION_EDGE}"/>'
        + mtext(726, 70, "Draft", size=9.5, weight="bold", fill=DECISION_EDGE)
        + mtext(800, 48, "Record state shown to the user", n=18, size=9.5, anchor="start",
                style="italic", fill=MUTED))
    f.nodes["a1"] = (900, 30, 0, 0)
    f.nodes["a2"] = (975, 30, 0, 0)
    f.edge("a1", "a2", "r", "l")
    f.front.append(mtext(937, 52, "user action / condition", n=14, size=9.5, style="italic", fill=MUTED))
    return f.svg()
