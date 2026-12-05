# Copyright (c) 2026 Martial Systems LLC. All rights reserved.
# Hand-built shape vocabulary for the Rory Wexmoth demo art. Everything returns SVG markup.
# Draw with fill="#000" for ink and fill="#fff" to knock ink back out.
import math
import numpy as np

def f(v): return f"{v:.1f}"

def smooth(pts, closed=True, t=0.5):
    """Catmull-Rom spline through pts -> SVG path d."""
    n = len(pts)
    if n < 3:
        return "M" + " L".join(f"{f(x)},{f(y)}" for x, y in pts)
    d = f"M{f(pts[0][0])},{f(pts[0][1])}"
    rng_ = range(n) if closed else range(n - 1)
    for i in rng_:
        p0 = pts[(i - 1) % n] if closed or i > 0 else pts[0]
        p1 = pts[i]; p2 = pts[(i + 1) % n]
        p3 = pts[(i + 2) % n] if closed or i + 2 < n else pts[-1]
        c1 = (p1[0] + (p2[0] - p0[0]) * t / 3, p1[1] + (p2[1] - p0[1]) * t / 3)
        c2 = (p2[0] - (p3[0] - p1[0]) * t / 3, p2[1] - (p3[1] - p1[1]) * t / 3)
        d += f" C{f(c1[0])},{f(c1[1])} {f(c2[0])},{f(c2[1])} {f(p2[0])},{f(p2[1])}"
    return d + (" Z" if closed else "")

def poly(pts):
    return "M" + " L".join(f"{f(x)},{f(y)}" for x, y in pts) + " Z"

def path(d, fill="#000", extra=""):
    return f'<path d="{d}" fill="{fill}" {extra}/>'

def stroke(d, w, col="#000", cap="round"):
    return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{f(w)}" stroke-linecap="{cap}" stroke-linejoin="round"/>'

def circle(cx, cy, r, fill="#000"):
    return f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="{fill}"/>'

def ellipse(cx, cy, rx, ry, fill="#000", rot=0):
    return f'<ellipse cx="{f(cx)}" cy="{f(cy)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}" transform="rotate({f(rot)} {f(cx)} {f(cy)})"/>'

def rect(x, y, w, h, fill="#000"):
    return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="{fill}"/>'

def blob_pts(cx, cy, rx, ry, seed, amp=0.15, n=14, rot=0):
    r = np.random.default_rng(seed)
    ph = r.uniform(0, 6.28, 3); fr = [2, 3, 5]
    pts = []
    for i in range(n):
        a = i / n * 2 * math.pi
        k = 1 + amp * sum(math.sin(a * fr[j] + ph[j]) / (j + 1) for j in range(3)) + r.uniform(-amp, amp) * .3
        x, y = math.cos(a) * rx * k, math.sin(a) * ry * k
        c, s = math.cos(rot), math.sin(rot)
        pts.append((cx + x * c - y * s, cy + x * s + y * c))
    return pts

def blob(cx, cy, rx, ry, seed, amp=0.15, n=14, fill="#000", rot=0):
    return path(smooth(blob_pts(cx, cy, rx, ry, seed, amp, n, rot)), fill)

def rays(cx, cy, n, r0, r1, seed=0, wob=0.0, phase=0.0, duty=0.5, fill="#000"):
    r = np.random.default_rng(seed); out = []
    for i in range(n):
        a0 = (i + phase) / n * 2 * math.pi; a1 = (i + phase + duty) / n * 2 * math.pi
        rr = r1 * (1 + r.uniform(-wob, wob))
        am = (a0 + a1) / 2 + r.uniform(-wob, wob) * .2
        pts = [(cx + math.cos(a0) * r0, cy + math.sin(a0) * r0),
               (cx + math.cos(am - (a1 - a0) * .7) * rr, cy + math.sin(am - (a1 - a0) * .7) * rr),
               (cx + math.cos(am + (a1 - a0) * .7) * rr, cy + math.sin(am + (a1 - a0) * .7) * rr),
               (cx + math.cos(a1) * r0, cy + math.sin(a1) * r0)]
        out.append(poly(pts))
    return path(" ".join(out), fill)

def wave_band(W, y, h, amp, freq, phase, step=8, x0=-20, x1=None):
    x1 = W + 20 if x1 is None else x1
    top = [(x, y + amp * math.sin(x * freq + phase)) for x in np.arange(x0, x1 + step, step)]
    bot = [(x, y + h + amp * math.sin(x * freq + phase + 0.9)) for x in np.arange(x1, x0 - step, -step)]
    return poly(top + bot)

def drips(x0, x1, y, seed, n=9, minl=30, maxl=220, w=None, fill="#000"):
    """Paint dripping down from the line y between x0 and x1."""
    r = np.random.default_rng(seed)
    xs = np.sort(r.uniform(x0, x1, n)); out = []
    for x in xs:
        ww = w or r.uniform(10, 34); L = r.uniform(minl, maxl)
        d = (f"M{f(x-ww)},{f(y-4)} C{f(x-ww)},{f(y+L*.5)} {f(x-ww*.55)},{f(y+L*.75)} {f(x-ww*.55)},{f(y+L)} "
             f"A{f(ww*.55)},{f(ww*.55)} 0 0 0 {f(x+ww*.55)},{f(y+L)} C{f(x+ww*.55)},{f(y+L*.75)} {f(x+ww)},{f(y+L*.5)} {f(x+ww)},{f(y-4)} Z")
        out.append(d)
    return path(" ".join(out), fill)

def tentacle(spine, w0, w1, fill="#000", suckers=0, sucker_fill="#fff"):
    pts = np.array(spine, float); n = len(pts)
    left, right, sk = [], [], []
    for i in range(n):
        p = pts[i]; q = pts[min(i + 1, n - 1)] - pts[max(i - 1, 0)]
        nn = np.array([-q[1], q[0]]); nn /= (np.linalg.norm(nn) + 1e-6)
        w = w0 + (w1 - w0) * (i / (n - 1))
        left.append(tuple(p + nn * w / 2)); right.append(tuple(p - nn * w / 2))
        if suckers and i % suckers == 0 and 0 < i < n - 2:
            sk.append((tuple(p - nn * w * .28), w * .17))
    d = smooth(left + right[::-1], closed=True, t=0.4)
    s = path(d, fill)
    for (x, y), rr in sk:
        s += circle(x, y, rr, sucker_fill)
    return s

def curve(p0, c, p1, n=40):
    """quadratic bezier points"""
    out = []
    for i in range(n):
        t = i / (n - 1)
        out.append(((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * c[0] + t * t * p1[0],
                    (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * c[1] + t * t * p1[1]))
    return out

def wiggle_spine(x, y, ang, L, n, seed, curl=0.0, wig=0.4):
    """curl = total turn in radians, concentrated toward the tip."""
    r = np.random.default_rng(seed); pts = [(x, y)]; a = ang
    ph = r.uniform(0, 6.28)
    for i in range(1, n):
        a += curl * 3 * (i / n) ** 2 / n + math.sin(i * 12 / n + ph) * wig * 2 / n
        x += math.cos(a) * L / n; y += math.sin(a) * L / n; pts.append((x, y))
    return pts

def star(cx, cy, r0, r1, n=5, rot=-90, fill="#000"):
    pts = []
    for i in range(n * 2):
        a = math.radians(rot) + i * math.pi / n
        rr = r0 if i % 2 == 0 else r1
        pts.append((cx + math.cos(a) * rr, cy + math.sin(a) * rr))
    return path(poly(pts), fill)

def sparkle(cx, cy, r, fill="#000"):
    k = r * .18
    d = (f"M{f(cx)},{f(cy-r)} Q{f(cx+k)},{f(cy-k)} {f(cx+r)},{f(cy)} Q{f(cx+k)},{f(cy+k)} {f(cx)},{f(cy+r)} "
         f"Q{f(cx-k)},{f(cy+k)} {f(cx-r)},{f(cy)} Q{f(cx-k)},{f(cy-k)} {f(cx)},{f(cy-r)} Z")
    return path(d, fill)

def eye(cx, cy, w, h, look=(0, 0), lid=True, ink="#000", paper="#fff", iris_ink=None, lashes=0):
    """Almond eye. Returns (outline+pupil layer, iris layer)"""
    d = (f"M{f(cx-w/2)},{f(cy)} Q{f(cx)},{f(cy-h)} {f(cx+w/2)},{f(cy)} Q{f(cx)},{f(cy+h)} {f(cx-w/2)},{f(cy)} Z")
    ix, iy = cx + look[0] * w * .18, cy + look[1] * h * .2
    clip_id = f"e{int(cx)}_{int(cy)}_{int(w)}"
    lw = max(2, w * .06)
    line = (f'<clipPath id="{clip_id}"><path d="{d}"/></clipPath>' + path(d, ink) +
            path(f"M{f(cx-w/2+lw)},{f(cy)} Q{f(cx)},{f(cy-h+lw*1.6)} {f(cx+w/2-lw)},{f(cy)} Q{f(cx)},{f(cy+h-lw*1.6)} {f(cx-w/2+lw)},{f(cy)} Z", paper) +
            f'<g clip-path="url(#{clip_id})">{circle(ix, iy, h*.42, ink)}</g>' + circle(ix - h * .12, iy - h * .14, h * .1, paper))
    for i in range(lashes):
        a = math.pi + (i + 1) / (lashes + 1) * math.pi
        x0 = cx + math.cos(a) * w * .42; y0 = cy - abs(math.sin(a)) * h * .45
        line += stroke(f"M{f(x0)},{f(y0)} L{f(x0 + math.cos(a)*w*.12)},{f(y0 - h*.35)}", lw * .8, ink)
    iris = f'<g clip-path="url(#{clip_id}b)"><clipPath id="{clip_id}b"><path d="{d}"/></clipPath>{circle(ix, iy, h*.72)}</g>'
    return line, iris

def skull(cx, cy, s, ink="#000", paper="#fff", jaw=True, seed=0):
    """Solid skull with knocked-out features. s = width."""
    o = []
    o.append(path(smooth(blob_pts(cx, cy - s * .12, s * .5, s * .44, seed, .04, 16)), ink))
    o.append(path(poly([(cx - s * .3, cy + s * .1), (cx + s * .3, cy + s * .1), (cx + s * .24, cy + s * .42), (cx - s * .24, cy + s * .42)]), ink))
    o.append(blob(cx - s * .19, cy - s * .02, s * .13, s * .12, seed + 1, .1, fill=paper))
    o.append(blob(cx + s * .19, cy - s * .02, s * .13, s * .12, seed + 2, .1, fill=paper))
    o.append(path(poly([(cx, cy + s * .1), (cx - s * .06, cy + s * .22), (cx + s * .06, cy + s * .22)]), paper))
    for i in range(5):
        x = cx - s * .2 + i * s * .1
        o.append(rect(x + s * .012, cy + s * .29, s * .075, s * .1, paper))
    return "".join(o)

def crown(cx, by, w, h, n=3, fill="#000"):
    pts = [(cx - w / 2, by)]
    for i in range(n * 2 + 1):
        x = cx - w / 2 + i * w / (n * 2)
        y = by - h if i % 2 == 0 else by - h * .45
        pts.append((x, y))
    pts.append((cx + w / 2, by))
    s = path(poly(pts), fill)
    for i in range(n + 1):
        x = cx - w / 2 + i * w / n
        s += circle(x, by - h - w * .04, w * .045, fill)
    return s

def flame(x, by, w, h, seed, fill="#000"):
    r = np.random.default_rng(seed); pts = []
    k = 7
    for i in range(k + 1):
        t = i / k
        pts.append((x - w / 2 + t * w, by - (h * (0.35 + 0.65 * r.random()) if i % 2 else h * .12 * r.random())))
    pts += [(x + w / 2, by + h * .1), (x - w / 2, by + h * .1)]
    return path(smooth(pts, True, .6), fill)

def hatch(x, y, w, h, gap, ang, lw, clip_d, cid, col="#000"):
    L = int(math.hypot(w, h)) + 20
    lines = []
    cx, cy = x + w / 2, y + h / 2
    for k in np.arange(-L, L, gap):
        lines.append(f"M{f(cx - L)},{f(cy + k)} L{f(cx + L)},{f(cy + k)}")
    return (f'<clipPath id="{cid}"><path d="{clip_d}"/></clipPath><g clip-path="url(#{cid})">'
            f'<g transform="rotate({ang} {f(cx)} {f(cy)})">{stroke(" ".join(lines), lw, col, "butt")}</g></g>')

def checker(W, H, cell, fill="#000", ox=0, oy=0):
    out = []
    for j in range(int(H / cell) + 2):
        for i in range(int(W / cell) + 2):
            if (i + j) % 2 == 0:
                out.append(f"M{f(ox+i*cell)},{f(oy+j*cell)} h{f(cell)} v{f(cell)} h{f(-cell)} Z")
    return path(" ".join(out), fill)

def moth(cx, cy, s, ink="#000", paper="#fff", seed=0, spots=True):
    """Symmetric moth, wings as smooth blobs. Returns dict of parts for separate inks."""
    def wing(pts):
        L = smooth(pts); R = smooth([(2 * cx - x, y) for x, y in pts]); return L + " " + R
    fore = [(cx - s * .05, cy - s * .05), (cx - s * .35, cy - s * .42), (cx - s * .78, cy - s * .5), (cx - s * .95, cy - s * .32),
            (cx - s * .82, cy - s * .05), (cx - s * .45, cy + s * .08)]
    hind = [(cx - s * .05, cy + s * .02), (cx - s * .45, cy + s * .05), (cx - s * .72, cy + s * .28), (cx - s * .62, cy + s * .58),
            (cx - s * .32, cy + s * .62), (cx - s * .1, cy + s * .35)]
    inner = [(cx - s * .12, cy - s * .04), (cx - s * .38, cy - s * .32), (cx - s * .7, cy - s * .38), (cx - s * .78, cy - s * .22),
             (cx - s * .66, cy - s * .04), (cx - s * .4, cy + s * .03)]
    parts = {}
    parts["wings"] = path(wing(fore), ink) + path(wing(hind), ink)
    parts["inner"] = path(wing(inner), ink) + path(wing([(cx - s * .12, cy + s * .08), (cx - s * .42, cy + s * .12), (cx - s * .6, cy + s * .3),
                                                         (cx - s * .5, cy + s * .5), (cx - s * .3, cy + s * .5), (cx - s * .15, cy + s * .3)]), ink)
    sp = ""
    for sx in (-1, 1):
        ex, ey = cx + sx * s * .56, cy - s * .24
        sp += circle(ex, ey, s * .13, ink) + circle(ex, ey, s * .085, paper) + circle(ex + sx * s * .015, ey, s * .05, ink) + circle(ex - sx * .01 * s, ey - s * .025, s * .015, paper)
        hx, hy = cx + sx * s * .42, cy + s * .36
        sp += circle(hx, hy, s * .07, ink) + circle(hx, hy, s * .035, paper)
    parts["spots"] = sp
    body = path(smooth(blob_pts(cx, cy + s * .1, s * .075, s * .38, seed, .03, 12)), ink)
    body += circle(cx, cy - s * .3, s * .085, ink)
    for i in range(6):
        y = cy - s * .12 + i * s * .085
        body += path(f"M{f(cx - s*.075)},{f(y)} Q{f(cx)},{f(y + s*.03)} {f(cx + s*.075)},{f(y)}", "none", f'stroke="{paper}" stroke-width="{f(s*.012)}"')
    ant = ""
    for sx in (-1, 1):
        sp_ = curve((cx + sx * s * .03, cy - s * .36), (cx + sx * s * .1, cy - s * .62), (cx + sx * s * .3, cy - s * .7), 14)
        ant += stroke(smooth(sp_, False), s * .014, ink)
        for (x, y) in sp_[3::2]:
            ant += stroke(f"M{f(x)},{f(y)} l{f(sx*s*.04)},{f(-s*.03)} M{f(x)},{f(y)} l{f(-sx*s*.01)},{f(-s*.045)}", s * .008, ink)
    parts["body"] = body + ant
    parts["eyes"] = circle(cx - s * .04, cy - s * .32, s * .022, paper) + circle(cx + s * .04, cy - s * .32, s * .022, paper)
    return parts

def possum(cx, cy, s, ink="#000", paper="#fff"):
    """Upright possum saint, built from primitives. Returns parts dict."""
    p = {}
    body = smooth([(cx - s * .28, cy + s * .55), (cx - s * .34, cy + s * .1), (cx - s * .2, cy - s * .22), (cx, cy - s * .28),
                   (cx + s * .2, cy - s * .22), (cx + s * .34, cy + s * .1), (cx + s * .28, cy + s * .55)])
    head = smooth([(cx - s * .22, cy - s * .3), (cx - s * .2, cy - s * .55), (cx, cy - s * .62), (cx + s * .2, cy - s * .55),
                   (cx + s * .22, cy - s * .3), (cx + s * .06, cy - s * .1), (cx, cy - s * .02), (cx - s * .06, cy - s * .1)])
    p["fur"] = path(body) + path(head)
    p["ears"] = circle(cx - s * .2, cy - s * .6, s * .09) + circle(cx + s * .2, cy - s * .6, s * .09)
    p["inner_ears"] = circle(cx - s * .2, cy - s * .6, s * .05) + circle(cx + s * .2, cy - s * .6, s * .05)
    p["face"] = path(smooth([(cx - s * .1, cy - s * .48), (cx, cy - s * .55), (cx + s * .1, cy - s * .48), (cx + s * .05, cy - s * .16),
                             (cx, cy - s * .06), (cx - s * .05, cy - s * .16)]))
    p["nose"] = ellipse(cx, cy - s * .05, s * .045, s * .032)
    p["eyes"] = circle(cx - s * .095, cy - s * .38, s * .032) + circle(cx + s * .095, cy - s * .38, s * .032)
    p["belly"] = path(smooth(blob_pts(cx, cy + s * .2, s * .17, s * .26, 4, .05, 12)))
    p["hands"] = (path(smooth([(cx - s * .1, cy + s * .02), (cx - s * .02, cy - s * .02), (cx + s * .02, cy + s * .08), (cx - s * .08, cy + s * .1)])) +
                  path(smooth([(cx + s * .1, cy + s * .02), (cx + s * .02, cy - s * .02), (cx - s * .02, cy + s * .08), (cx + s * .08, cy + s * .1)])))
    tail = wiggle_spine(cx + s * .25, cy + s * .5, 0.2, s * .7, 30, 3, curl=-2.6, wig=0)
    p["tail"] = tentacle(tail, s * .07, s * .015)
    p["feet"] = ellipse(cx - s * .17, cy + s * .58, s * .11, s * .05) + ellipse(cx + s * .17, cy + s * .58, s * .11, s * .05)
    return p

def ol(svg, w, col="#000"):
    """Turn filled ink shapes into outlines of width w (comic linework)."""
    return svg.replace('fill="#000"', f'fill="none" stroke="{col}" stroke-width="{f(w)}" stroke-linejoin="round"')

def knock(svg):
    return svg.replace('fill="#000"', 'fill="#fff"')
