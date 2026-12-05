# Copyright (c) 2026 Martial Systems LLC. All rights reserved.
# Print engine for the Rory Wexmoth demo art. Every image on the site is drawn by this code:
# shapes are written as SVG, rasterised with CairoSVG, then printed onto procedural paper
# as riso / screenprint ink layers (multiply blend, misregistration, grain, halftone) or
# painted as opaque acrylic layers with brush texture.
import io, math
import numpy as np
import cairosvg
from PIL import Image
from scipy import ndimage as ndi
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import os

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "fonts")

INK = {  # riso-ish spot colours
    "black": (24, 22, 26), "fpink": (255, 72, 176), "yellow": (255, 226, 0), "blue": (0, 120, 191),
    "teal": (0, 157, 165), "red": (255, 50, 60), "green": (0, 169, 92), "purple": (118, 70, 190),
    "orange": (255, 108, 47), "lime": (190, 240, 0), "violet": (90, 30, 255), "cream": (255, 244, 214),
}

def rng(seed): return np.random.default_rng(seed)

# ---------- noise ----------
def vnoise(W, H, scale, seed, octaves=4, persist=0.5):
    r = rng(seed); out = np.zeros((H, W), np.float32); amp = 1.0; tot = 0.0
    for o in range(octaves):
        cell = max(2.0, scale / (2 ** o))
        gh, gw = int(H / cell) + 3, int(W / cell) + 3
        g = r.random((gh, gw)).astype(np.float32)
        z = ndi.zoom(g, cell, order=3, mode="nearest")
        out += amp * z[:H, :W]; tot += amp; amp *= persist
    out /= tot
    out = (out - out.min()) / (out.max() - out.min() + 1e-6)
    return out

def warp(field, dx, dy):
    H, W = field.shape
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    return ndi.map_coordinates(field, [yy + dy, xx + dx], order=1, mode="reflect")

def warped_noise(W, H, scale, seed, amt=120, octaves=4):
    base = vnoise(W, H, scale, seed, octaves)
    qx = vnoise(W, H, scale * 1.3, seed + 11, 3) - .5
    qy = vnoise(W, H, scale * 1.3, seed + 23, 3) - .5
    return warp(base, qx * amt, qy * amt)

# ---------- svg raster ----------
def raster(body, W, H, defs=""):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
           f'<defs>{defs}</defs><rect width="100%" height="100%" fill="#fff"/>{body}</svg>')
    png = cairosvg.svg2png(bytestring=svg.encode())
    a = np.asarray(Image.open(io.BytesIO(png)).convert("L"), dtype=np.float32) / 255.0
    return 1.0 - a  # coverage

# ---------- text as paths ----------
_fonts = {}
def text_path(font, text, x, y, size, anchor="start", track=0.0, sx=1.0):
    """Return an SVG path d for text. x,y = baseline position. track in em."""
    if font not in _fonts:
        f = TTFont(os.path.join(FONTS, font)); _fonts[font] = (f, f.getGlyphSet(), f["cmap"].getBestCmap(), f["head"].unitsPerEm, f["hmtx"])
    f, gs, cmap, upm, hmtx = _fonts[font]
    s = size / upm
    names = [cmap.get(ord(c), ".notdef") for c in text]
    adv = [hmtx[n][0] for n in names]
    total = (sum(adv) + track * upm * (len(text) - 1)) * s * sx
    ox = x - (total if anchor == "end" else total / 2 if anchor == "middle" else 0)
    d = []; pos = 0.0
    for n, a in zip(names, adv):
        pen = SVGPathPen(gs)
        tp = TransformPen(pen, (s * sx, 0, 0, -s, ox + pos * s * sx, y))
        gs[n].draw(tp); d.append(pen.getCommands()); pos += a + track * upm
    return " ".join(d), total

def text_width(font, text, size, track=0.0, sx=1.0):
    return text_path(font, text, 0, 0, size, track=track, sx=sx)[1]

# ---------- halftone ----------
def halftone(cov, cell=10, angle=15, soft=0.08):
    H, W = cov.shape
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    a = math.radians(angle)
    u = (xx * math.cos(a) + yy * math.sin(a)) * 2 * math.pi / cell
    v = (-xx * math.sin(a) + yy * math.cos(a)) * 2 * math.pi / cell
    screen = (np.cos(u) + np.cos(v)) * 0.25 + 0.5  # 0..1
    return np.clip((cov - (1 - screen)) / soft + 0.5, 0, 1)

# ---------- paper ----------
def paper(W, H, seed, tone=(246, 238, 220), fiber=0.05):
    n = vnoise(W, H, 6, seed, 2) - .5
    blot = vnoise(W, H, 300, seed + 1, 3) - .5
    base = np.array(tone, np.float32)[None, None, :] / 255.0
    img = base * (1 + n[..., None] * fiber + blot[..., None] * 0.04)
    return np.clip(img, 0, 1)

def grain(W, H, seed, amt):
    r = rng(seed)
    g = r.random((H, W)).astype(np.float32)
    g = ndi.gaussian_filter(g, 0.7)
    g = (g - g.mean()) / (g.std() + 1e-6)
    return np.clip(1 - amt * np.clip(g, 0, 3) * 0.5, 0, 1)

# ---------- riso composite ----------
def riso(layers, W, H, seed=1, paper_tone=(246, 238, 220), misreg=5, grain_amt=0.35):
    """layers: list of (ink, coverage array or svg body, opts dict)"""
    r = rng(seed)
    img = paper(W, H, seed, paper_tone)
    for i, (ink, src, *o) in enumerate(layers):
        o = o[0] if o else {}
        cov = raster(src, W, H) if isinstance(src, str) else src.astype(np.float32)
        if o.get("ht"):
            cov = halftone(cov, o.get("cell", 10), o.get("angle", 15 + 30 * i))
        m = o.get("misreg", misreg)
        if m:
            dx, dy = (r.integers(-m, m + 1) for _ in range(2))
            cov = np.roll(cov, (int(dy), int(dx)), (0, 1))
        cov = cov * o.get("density", 0.95) * grain(W, H, seed * 7 + i, o.get("grain", grain_amt))
        # slightly uneven ink density across the sheet
        cov *= (0.9 + 0.1 * vnoise(W, H, 400, seed + 50 + i, 2))
        c = np.array(INK[ink] if isinstance(ink, str) else ink, np.float32) / 255.0
        img *= 1 - np.clip(cov, 0, 1)[..., None] * (1 - c[None, None, :])
    return img

# ---------- opaque painting composite ----------
def paint(layers, W, H, seed=1, ground=(30, 26, 30), wobble=2.5, brush=0.05):
    """Opaque acrylic look: each layer is a solid colour, edges wobble, brush streaks."""
    r = rng(seed)
    img = np.ones((H, W, 3), np.float32) * np.array(ground, np.float32)[None, None, :] / 255
    wx = (vnoise(W, H, 18, seed + 3, 2) - .5) * 2 * wobble
    wy = (vnoise(W, H, 18, seed + 4, 2) - .5) * 2 * wobble
    for i, (col, src, *o) in enumerate(layers):
        o = o[0] if o else {}
        cov = raster(src, W, H) if isinstance(src, str) else src.astype(np.float32)
        cov = np.clip(warp(cov, wx, wy), 0, 1)
        c = np.array(INK[col] if isinstance(col, str) else col, np.float32) / 255.0
        ang = o.get("stroke", r.uniform(0, 180))
        st = streaks(W, H, seed + 100 + i, ang)
        layer = c[None, None, :] * (1 + (st[..., None] - .5) * o.get("brush", brush) * 2)
        if o.get("ht"):
            cov = cov * halftone(np.full_like(cov, o.get("tone", .5)), o.get("cell", 9), o.get("angle", 30))
        a = cov[..., None] * o.get("opacity", 1.0)
        img = img * (1 - a) + layer * a
    # canvas weave
    H_, W_ = img.shape[:2]
    yy, xx = np.mgrid[0:H_, 0:W_]
    weave = (np.sin(xx * 1.9) * np.sin(yy * 1.9)) * 0.018
    img *= (1 + weave[..., None])
    img *= (0.94 + 0.06 * vnoise(W, H, 500, seed + 9, 2))[..., None]
    return np.clip(img, 0, 1)

def streaks(W, H, seed, angle):
    big = int(math.hypot(W, H)) + 4
    r = rng(seed)
    g = r.random((big // 3 + 1, 8)).astype(np.float32)
    z = ndi.zoom(g, (3, big / 8), order=1)[:big, :big]
    z = ndi.gaussian_filter(z, (1.2, 6))
    z = ndi.rotate(z, angle, reshape=False, order=1, mode="reflect")
    cy, cx = big // 2, big // 2
    z = z[cy - H // 2: cy - H // 2 + H, cx - W // 2: cx - W // 2 + W]
    return (z - z.min()) / (z.max() - z.min() + 1e-6)

def to_image(arr): return Image.fromarray((np.clip(arr, 0, 1) * 255).astype(np.uint8))

def save_sizes(img, outdir, name, widths=(400, 600, 800, 1200), q=68):
    os.makedirs(outdir, exist_ok=True)
    from PIL import ImageFilter
    for w in widths:
        h = round(img.height * w / img.width)
        r = img.resize((w, h), Image.LANCZOS)
        if w < img.width:  # the paper grain is per-pixel; soften it a touch on smaller sizes so WebP stays light
            r = r.filter(ImageFilter.GaussianBlur(0.45))
        r.save(os.path.join(outdir, f"{name}-{w}.webp"), "WEBP", quality=q if w >= img.width else 62, method=6)
