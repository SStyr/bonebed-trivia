"""Draws the creature plates as SVG, in the same museum style as images/pterodactylus.svg.

Each creature is described in scripts/drawings/*.py as a function that uses the helpers below.
Animals face right; the ground line is at y = GROUND. Run:

    python3 scripts/draw.py              # draw every creature that has a spec
    python3 scripts/draw.py Stegosaurus  # draw just one
"""
import importlib.util
import math
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
GROUND = 380

INK = "#3b2f24"
SKIN = "#d6c6a6"
FAR = "#c2b08c"     # limbs on the far side
ACCENT = "#c9b48f"  # plates, frills, crests
MEMBRANE = "#e2d5bb"
FIBRE = "#b9a785"
PAPER = "#f4efe4"


def _fmt(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def _smooth(points, closed):
    """Catmull-Rom spline through the points, as SVG path data."""
    pts = list(points)
    n = len(pts)
    if n < 2:
        return ""
    d = [f"M{_fmt(pts[0][0])} {_fmt(pts[0][1])}"]
    rng = range(n) if closed else range(n - 1)
    for i in rng:
        p0 = pts[(i - 1) % n] if (closed or i > 0) else pts[i]
        p1 = pts[i]
        p2 = pts[(i + 1) % n]
        p3 = pts[(i + 2) % n] if (closed or i + 2 < n) else pts[(i + 1) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d.append(f"C{_fmt(c1[0])} {_fmt(c1[1])} {_fmt(c2[0])} {_fmt(c2[1])} {_fmt(p2[0])} {_fmt(p2[1])}")
    if closed:
        d.append("Z")
    return " ".join(d)


class Plate:
    def __init__(self):
        self.back, self.mid, self.front = [], [], []

    # --- primitives -------------------------------------------------------
    def blob(self, points, fill=ACCENT, layer="mid", width=2, stroke=INK):
        """A closed smooth shape through the points."""
        getattr(self, layer).append(
            f'<path d="{_smooth(points, True)}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" stroke-linejoin="round"/>')

    def poly(self, points, fill=ACCENT, layer="mid", width=2):
        """A closed shape with straight sides (spikes, horns, teeth)."""
        pts = " ".join(f"{_fmt(x)},{_fmt(y)}" for x, y in points)
        getattr(self, layer).append(
            f'<polygon points="{pts}" fill="{fill}" stroke="{INK}" stroke-width="{width}" stroke-linejoin="round"/>')

    def line(self, points, width=1.6, layer="front", color=INK, smooth=True):
        """An open line (mouth, skin folds, toes)."""
        if smooth:
            d = _smooth(points, False)
        else:
            d = "M" + " L".join(f"{_fmt(x)} {_fmt(y)}" for x, y in points)
        getattr(self, layer).append(
            f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>')

    def eye(self, x, y, r=3.2):
        self.front.append(f'<ellipse cx="{_fmt(x)}" cy="{_fmt(y)}" rx="{_fmt(r * 0.75)}" ry="{_fmt(r)}" fill="{INK}"/>')

    def body(self, spine, fill=SKIN, layer="mid"):
        """Body from tail tip to snout. spine: [(x, y, up, down)]: thickness above and below the line."""
        tops, bottoms = [], []
        for i, (x, y, up, down) in enumerate(spine):
            a = spine[max(i - 1, 0)]
            b = spine[min(i + 1, len(spine) - 1)]
            dx, dy = b[0] - a[0], b[1] - a[1]
            ln = math.hypot(dx, dy) or 1
            nx, ny = dy / ln, -dx / ln  # points "up" for an animal facing right
            tops.append((x + nx * up, y + ny * up))
            bottoms.append((x - nx * down, y - ny * down))
        self.blob(tops + bottoms[::-1], fill=fill, layer=layer)

    def limb(self, joints, widths, far=False, toes=(), toe_len=14, claws=False):
        """A leg or arm through the joints (hip, knee, ankle, foot...), drawn as an outlined tapering stroke."""
        # Near limbs: the outline goes behind the body and the fill in front, so the limb blends into the body.
        fill = FAR if far else SKIN
        segs = list(zip(joints, joints[1:], widths))
        back = self.back
        out = self.back if far else self.front
        for (a, b, w) in segs:
            back.append(f'<line x1="{_fmt(a[0])}" y1="{_fmt(a[1])}" x2="{_fmt(b[0])}" y2="{_fmt(b[1])}" '
                       f'stroke="{INK}" stroke-width="{_fmt(w + 4)}" stroke-linecap="round"/>')
        for (a, b, w) in segs:
            out.append(f'<line x1="{_fmt(a[0])}" y1="{_fmt(a[1])}" x2="{_fmt(b[0])}" y2="{_fmt(b[1])}" '
                       f'stroke="{fill}" stroke-width="{_fmt(w)}" stroke-linecap="round"/>')
        end = joints[-1]
        for ang in toes:  # degrees, 0 = pointing right
            r = math.radians(ang)
            tx, ty = end[0] + math.cos(r) * toe_len, end[1] + math.sin(r) * toe_len
            out.append(f'<line x1="{_fmt(end[0])}" y1="{_fmt(end[1])}" x2="{_fmt(tx)}" y2="{_fmt(ty)}" '
                       f'stroke="{INK}" stroke-width="{2.6 if claws else 2}" stroke-linecap="round"/>')

    def spikes(self, items, fill=ACCENT, layer="back"):
        """Triangular spikes: (base_x, base_y, tip_x, tip_y, half_width)."""
        for bx, by, tx, ty, hw in items:
            dx, dy = tx - bx, ty - by
            ln = math.hypot(dx, dy) or 1
            nx, ny = -dy / ln * hw, dx / ln * hw
            self.poly([(bx + nx, by + ny), (tx, ty), (bx - nx, by - ny)], fill=fill, layer=layer)

    def plates(self, items, fill=ACCENT, layer="back"):
        """Diamond-shaped plates: (base_x, base_y, tip_x, tip_y, half_width)."""
        for bx, by, tx, ty, hw in items:
            dx, dy = tx - bx, ty - by
            ln = math.hypot(dx, dy) or 1
            nx, ny = -dy / ln * hw, dx / ln * hw
            mx, my = bx + dx * 0.5, by + dy * 0.5
            self.poly([(bx + nx * 0.45, by + ny * 0.45), (mx + nx, my + ny), (tx, ty), (mx - nx, my - ny),
                       (bx - nx * 0.45, by - ny * 0.45)], fill=fill, layer=layer)
            self.line([(bx, by), (bx + dx * 0.8, by + dy * 0.8)], width=0.9, color="#a8946e", layer=layer)

    def dots(self, items, fill=ACCENT, layer="front"):
        """Bony studs: (x, y, r)."""
        for x, y, r in items:
            getattr(self, layer).append(
                f'<ellipse cx="{_fmt(x)}" cy="{_fmt(y)}" rx="{_fmt(r)}" ry="{_fmt(r * 0.8)}" fill="{fill}" stroke="{INK}" stroke-width="1.3"/>')

    def stripes(self, items, layer="front"):
        """Faint skin-fold lines: lists of points."""
        for pts in items:
            self.line(pts, width=1, color=FIBRE, layer=layer)

    def raw(self, svg, layer="front"):
        getattr(self, layer).append(svg)

    # --- output -----------------------------------------------------------
    def svg(self, name, sci, when, facts, scale=None, sea=False):
        parts = [
            '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 560" font-family="Georgia, \'Times New Roman\', serif">',
            f'  <rect width="800" height="560" fill="{PAPER}"/>',
            '  <rect x="14" y="14" width="772" height="532" fill="none" stroke="#c9bca3" stroke-width="1"/>',
        ]
        if sea:
            for y in (56, 72):
                parts.append(f'  <path d="M40 {y} q20 -8 40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0 t40 0" fill="none" stroke="#c9bca3" stroke-width="1.2"/>')
        else:
            parts.append(f'  <ellipse cx="400" cy="{GROUND + 4}" rx="300" ry="7" fill="#e6dcc8"/>')
        parts += ["  " + s for s in self.back + self.mid + self.front]
        if scale:  # (x, y, pixels, label)
            x, y, px, label = scale
            parts.append(f'  <g stroke="{INK}" stroke-width="1.5" fill="none"><path d="M{x} {y + 3} v-6 M{x} {y} H{x + px} M{x + px} {y + 3} v-6"/></g>')
            parts.append(f'  <text x="{x + px / 2}" y="{y + 21}" font-size="13" text-anchor="middle" fill="{INK}">{label}</text>')
        parts += [
            '  <line x1="120" y1="420" x2="680" y2="420" stroke="#c9bca3"/>',
            f'  <text x="400" y="456" font-size="24" letter-spacing="4" text-anchor="middle" fill="#2b221a">{name.upper()}</text>',
            f'  <text x="400" y="484" font-size="15" font-style="italic" text-anchor="middle" fill="#5a4a3a">{sci} · {when}</text>',
            f'  <text x="400" y="508" font-size="14" text-anchor="middle" fill="#5a4a3a">{facts}</text>',
            "</svg>",
        ]
        return "\n".join(parts) + "\n"


def load_specs():
    specs = {}
    for f in sorted((ROOT / "scripts" / "drawings").glob("*.py")):
        spec = importlib.util.spec_from_file_location(f.stem, f)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        specs.update(mod.SPECS)
    return specs


def filename(name):
    return name.lower() + ".svg"


def main(only):
    specs = load_specs()
    for name, fn in specs.items():
        if only and name not in only:
            continue
        p = Plate()
        meta = fn(p)
        (ROOT / "images" / filename(name)).write_text(p.svg(name, **meta))
        print("drew", name)


if __name__ == "__main__":
    main(sys.argv[1:])
