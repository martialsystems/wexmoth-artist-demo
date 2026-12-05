# Copyright (c) 2026 Martial Systems LLC. All rights reserved.
# Full-bleed page backgrounds and the self-portrait, drawn in code like the artworks.
import math, os, sys
import numpy as np
import pieces
from ink import *
from shapes import *

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "img", "bg")
BGS = {}
def bg(fn): BGS[fn.__name__.replace("_", "-")] = fn; return fn

def setsize(w, h):
    pieces.W, pieces.H = w, h

def contour_bands(W, H, seed, cols, scale, amt, freq, line=(20, 14, 30), lw=2):
    f = warped_noise(W, H, scale, seed, amt)
    n = len(cols)
    idx = np.floor(f * freq * n) % n
    img = np.zeros((H, W, 3), np.float32)
    for k, c in enumerate(cols):
        img[idx == k] = np.array(c, np.float32) / 255
    e = (np.abs(np.diff(idx, axis=0, prepend=idx[:1])) + np.abs(np.diff(idx, axis=1, prepend=idx[:, :1]))) > 0
    e = ndi.binary_dilation(e, iterations=lw)
    img[e] = np.array(line, np.float32) / 255
    return img

@bg
def acid(W=1600, H=1000, seed=7):
    img = contour_bands(W, H, seed, [(255, 64, 160), (255, 214, 0), (0, 196, 186), (124, 58, 255), (190, 240, 0), (255, 108, 47)], 420, 300, 2.2, lw=2)
    # eyeballs floating in the soup
    r = np.random.default_rng(seed)
    body = ""
    for i in range(14):
        x, y, w = r.uniform(0, W), r.uniform(0, H), r.uniform(60, 130)
        e1, _ = eye(x, y, w, w * .6, look=(r.uniform(-1, 1), r.uniform(-1, 1)), lashes=4)
        body += e1
    eyes = raster(body.replace('fill="#fff"', 'fill="#000"'), W, H)
    lines = raster(body, W, H)
    img = img * (1 - eyes[..., None]) + np.array([1, .97, .9]) * eyes[..., None]
    img = img * (1 - lines[..., None] * .95)
    img *= grain(W, H, seed, .15)[..., None]
    return to_image(img)

@bg
def checkmelt(W=1600, H=1000, seed=17):
    setsize(W, H)
    xx, yy = np.mgrid[0:H, 0:W].astype(np.float32)[::-1]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    wob = (vnoise(W, H, 200, seed, 3) - .5) * 60
    u = (xx + wob) / 90; v = (yy + np.sin(xx / 70) * 30 + wob) / 90
    chk = ((np.floor(u) + np.floor(v)) % 2).astype(np.float32)
    img = np.zeros((H, W, 3), np.float32)
    a = np.array((20, 14, 30)) / 255; b = np.array((255, 72, 176)) / 255
    img[:] = a; img[chk > 0] = b
    # yellow drips from the top
    top = drips(0, W, 120, seed, 26, 80, 520, 30) + rect(0, -10, W, 130)
    m = raster(top, W, H)
    img = img * (1 - m[..., None]) + np.array((255, 214, 0)) / 255 * m[..., None]
    ol_ = raster(ol(top, 8), W, H)
    img = img * (1 - ol_[..., None])
    img *= grain(W, H, seed, .15)[..., None]
    return to_image(img)

@bg
def burst(W=1600, H=1000, seed=27):
    r = np.random.default_rng(seed)
    body = rays(W * .7, H * .45, 44, 0, 2000, seed, wob=.15)
    body2 = rays(W * .7, H * .45, 44, 0, 2000, seed + 1, wob=.15, phase=.5, duty=.22)
    stars = "".join(sparkle(r.uniform(0, W), r.uniform(0, H), r.uniform(14, 40)) for _ in range(30))
    layers = [("orange", body, {}), ("fpink", body2, {}), ("yellow", circle(W * .7, H * .45, 230), {}),
              ("black", ol(circle(W * .7, H * .45, 250), 14) + stars, {"misreg": 2})]
    return to_image(riso(layers, W, H, seed, paper_tone=(255, 244, 214)))

@bg
def tentacles(W=1600, H=1000, seed=37):
    t = ""; hi = ""
    for i in range(11):
        x = -100 + i * 170
        sp = wiggle_spine(x, H + 60, -1.57 + (i % 3 - 1) * .3, 900 + (i % 2) * 200, 70, seed + i, curl=3.4 * (1 if i % 2 else -1), wig=.6)
        t += tentacle(sp, 150, 8, suckers=5)
        hi += tentacle([(px - 30, py) for px, py in sp[:-8]], 30, 4)
    layers = [("purple", rect(0, 0, W, H) + knock(t), {"density": .85}), ("fpink", t, {}), ("yellow", hi, {"density": .8}),
              ("black", ol(t, 9), {"misreg": 3})]
    return to_image(riso(layers, W, H, seed))

@bg
def flames(W=1600, H=1000, seed=47):
    r = np.random.default_rng(seed)
    rows = [((255, 214, 0), 0), ((255, 108, 47), 1), ((255, 50, 60), 2)]
    layers = [((20, 14, 30), rect(0, 0, W, H), {})]
    for col, k in rows:
        fl = "".join(flame(x, H + 40, 260 - k * 40, r.uniform(520, 860) - k * 170, seed + k * 100 + j) for j, x in enumerate(np.arange(-60 + k * 50, W + 120, 170 - k * 20)))
        layers.append((col, fl, {"stroke": 90}))
    skulls = "".join(skull(x, y, s_, seed=j) for j, (x, y, s_) in enumerate([(200, 220, 140), (760, 160, 110), (1350, 260, 160), (1050, 420, 90), (450, 470, 80)]))
    layers.append(("cream", skulls.replace('fill="#fff"', 'fill="#000" opacity="0"'), {}))
    layers.append(((20, 14, 30), skulls.replace('fill="#000"', 'fill="none"').replace('fill="#fff"', 'fill="#000"'), {}))
    return to_image(paint(layers, W, H, seed, ground=(20, 14, 30), brush=.06))

@bg
def wormhole(W=1600, H=1000, seed=57):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    dx, dy = xx - W * .72, yy - H * .5
    rr = np.sqrt(dx * dx + dy * dy) + 1; th = np.arctan2(dy, dx); lr = np.log(rr)
    chk = ((np.floor(lr * 6 + np.sin(th * 3) * .3) + np.floor(th / (2 * np.pi) * 28 + lr * 3)) % 2).astype(np.float32)
    band = ((np.floor(lr * 3) % 2) == 0).astype(np.float32)
    layers = [("lime", band, {}), ("teal", 1 - band, {"density": .7}), ("black", chk, {"misreg": 0})]
    return to_image(riso(layers, W, H, seed, paper_tone=(250, 244, 230)))

@bg
def skulltile(W=1600, H=1000, seed=67):
    body = ""; red = ""
    k = 0
    for j, y in enumerate(range(-40, H + 120, 150)):
        for i, x in enumerate(range(-40 + (j % 2) * 90, W + 120, 180)):
            body += skull(x, y, 90, seed=k); k += 1
            red += star(x + 90, y + 10, 26, 10, 5)
    layers = [("red", rect(0, 0, W, H), {"density": .9}), ("yellow", red, {}), ("black", body, {"misreg": 2})]
    return to_image(riso(layers, W, H, seed))

def self_portrait(seed=141):
    setsize(1200, 1500); W, H = 1200, 1500
    cx = 600
    bgr = rays(cx, 560, 30, 0, 1200, seed, wob=.1)
    wings = (path(smooth([(cx - 60, 760), (cx - 330, 430), (cx - 560, 470), (cx - 540, 760), (cx - 330, 980)])) +
             path(smooth([(cx + 60, 760), (cx + 330, 430), (cx + 560, 470), (cx + 540, 760), (cx + 330, 980)])))
    spots = circle(cx - 380, 640, 70) + circle(cx + 380, 640, 70)
    spots_k = circle(cx - 380, 640, 38, "#fff") + circle(cx + 380, 640, 38, "#fff")
    torso = path(smooth([(cx - 300, 1500), (cx - 280, 1030), (cx - 160, 900), (cx, 880), (cx + 160, 900), (cx + 280, 1030), (cx + 300, 1500)]))
    bib = path(poly([(cx - 150, 1500), (cx - 140, 1080), (cx + 140, 1080), (cx + 150, 1500)]))
    straps = rect(cx - 150, 900, 36, 200) + rect(cx + 114, 900, 36, 200)
    pocket = rect(cx - 80, 1150, 160, 110)
    mask = path(smooth([(cx - 190, 840), (cx - 210, 560), (cx - 120, 420), (cx, 400), (cx + 120, 420), (cx + 210, 560), (cx + 190, 840), (cx, 900)]))
    visor = path(poly([(cx - 150, 600), (cx + 150, 600), (cx + 140, 690), (cx - 140, 690)]))
    ant = stroke(f"M{cx-60},{420} Q{cx-120},{260} {cx-260},{200}", 14) + stroke(f"M{cx+60},{420} Q{cx+120},{260} {cx+260},{200}", 14)
    feathers = ""
    for sx in (-1, 1):
        for t in np.linspace(.2, .95, 9):
            x = cx + sx * (60 + 200 * t); y = 420 - 220 * t + 40 * t * t
            feathers += stroke(f"M{x:.0f},{y:.0f} l{sx*24:.0f},-28", 7) + stroke(f"M{x:.0f},{y:.0f} l{-sx*8:.0f},-34", 7)
    brush = path(poly([(cx + 250, 1280), (cx + 270, 1270), (cx + 470, 900), (cx + 450, 890)])) + path(smooth([(cx + 450, 890), (cx + 500, 820), (cx + 520, 860), (cx + 470, 905)]))
    hand = circle(cx + 300, 1220, 56)
    rivets = "".join(circle(x, y, 9) for x, y in [(cx - 160, 560), (cx + 160, 560), (cx - 170, 760), (cx + 170, 760)])
    sparks = "".join(sparkle(cx + dx, 650 + dy, s_) for dx, dy, s_ in [(-260, -80, 26), (250, -120, 34), (300, 40, 18), (-300, 60, 20)])
    t, _ = text_path("PirataOne-Regular.ttf", "Self-portrait, no comment", 600, 1450, 64, "middle")
    layers = [
        ((255, 214, 0), rect(0, 0, W, H), {}),
        ((255, 72, 176), bgr, {"stroke": 0}),
        ((0, 157, 165), wings, {}),
        ((255, 108, 47), spots, {}), ((255, 244, 214), spots_k.replace("#fff", "#000"), {}),
        ((20, 14, 30), ol(wings, 8), {}),
        ((40, 70, 160), torso, {}),
        ((60, 100, 200), bib + pocket, {}),
        ((20, 14, 30), straps + ol(torso + bib + pocket, 7), {}),
        ((150, 150, 160), mask, {}),
        ((90, 90, 100), rivets, {}),
        ((20, 14, 30), visor + ol(mask, 8) + ant + feathers, {}),
        ((190, 240, 0), path(poly([(cx - 130, 615), (cx - 60, 615), (cx - 80, 640), (cx - 140, 640)])), {"opacity": .9}),
        ((150, 90, 50), brush, {}), ((255, 50, 60), path(smooth([(cx + 450, 890), (cx + 500, 820), (cx + 520, 860), (cx + 470, 905)])), {}),
        ((205, 200, 196), hand, {}), ((20, 14, 30), ol(hand + brush, 6), {}),
        ((255, 244, 214), sparks, {}),
        ((20, 14, 30), rect(0, 1380, W, 130), {}), ((255, 214, 0), path(t), {}),
    ]
    return to_image(paint(layers, W, H, seed, ground=(255, 214, 0)))

if __name__ == "__main__":
    names = sys.argv[1:] or list(BGS) + ["self-portrait"]
    prev = os.environ.get("PREVIEW", "")
    for n in names:
        if n == "self-portrait":
            im = self_portrait(); save_sizes(im.convert("RGB"), os.path.join(OUT, "..", "art"), "self-portrait")
        else:
            im = BGS[n]()
            os.makedirs(OUT, exist_ok=True)
            for w, q in ((1600, 55), (900, 55)):
                im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(f"{OUT}/{n}-{w}.webp", "WEBP", quality=q, method=6)
        if prev: im.convert("RGB").resize((600, round(im.height * 600 / im.width))).save(f"{prev}/bg-{n}.jpg", quality=85)
        print(n)
