# Copyright (c) 2026 Martial Systems LLC. All rights reserved.
# The artworks of the fictional artist Rory Wexmoth, each one drawn in code.
import math
import numpy as np
from ink import *
from shapes import *

W, H = 1200, 1500
PIECES = {}
def piece(fn): PIECES[fn.__name__.replace("_", "-")] = fn; return fn

def skyline(by, seed, h=260, W=W, stacks=6):
    r = np.random.default_rng(seed); x = -10; pts = [(-10, by + 40)]
    while x < W + 10:
        w = r.uniform(50, 140); hh = r.uniform(.3, 1) * h
        pts += [(x, by - hh), (x + w, by - hh)]; x += w
    pts += [(W + 10, by + 40)]
    s = path(poly(pts))
    for i in range(stacks):
        sx = r.uniform(40, W - 40); sw = r.uniform(18, 34); sh = r.uniform(h * 1.1, h * 1.9)
        s += path(poly([(sx - sw / 2, by), (sx - sw * .4, by - sh), (sx + sw * .4, by - sh), (sx + sw / 2, by)]))
    return s

@piece
def moth_pope(seed=11):
    cx, cy = 600, 650
    S = 520
    m = moth(cx, cy, S, seed=seed)
    r = np.random.default_rng(seed)
    burst = rays(cx, cy - 60, 40, 0, 1150, seed, wob=.1)
    halo_c = (cx, cy - 70)
    halo = circle(*halo_c, 340)
    halo_rings = "".join(circle(*halo_c, 340 - k * 34) + circle(*halo_c, 340 - k * 34 - 12, "#fff") for k in range(1, 9))
    halo_line = ol(circle(*halo_c, 352), 10)
    mill = skyline(1330, seed + 4, 230)
    ground = rect(0, 1310, W, 220)
    smoke = "".join(blob(x, y, r_, r_ * .7, seed + i, .3) for i, (x, y, r_) in enumerate(
        [(110, 990, 95), (230, 905, 125), (360, 1010, 70), (990, 950, 115), (1100, 860, 85), (830, 1030, 80), (150, 800, 60), (1040, 760, 55)]))
    cr = crown(cx, cy - 340, 190, 130, 3)
    gems = circle(cx, cy - 400, 17) + circle(cx - 62, cy - 384, 12) + circle(cx + 62, cy - 384, 12)
    stars = "".join(sparkle(x, y, r_) for x, y, r_ in [(110, 160, 38), (1070, 210, 48), (170, 540, 22), (1020, 590, 28), (880, 110, 20), (300, 80, 18), (60, 380, 14), (1150, 420, 16)])
    # wing scallops: cream dots along the forewing edges
    scal = ""
    for sx in (-1, 1):
        for t in np.linspace(0, 1, 14):
            a = math.pi * (0.95 + 0.6 * t)
            x = cx + sx * (S * .5 + math.cos(a) * -S * .42); y = cy - S * .27 + math.sin(a) * S * .22
        pts = [(cx + sx * S * (.35 + .5 * t), cy - S * (.42 - .05 * t) - math.sin(t * math.pi) * S * .06) for t in np.linspace(.05, .95, 11)]
        scal += "".join(circle(x, y, 11) for x, y in pts)
    wing_clip = m["wings"].replace('<path', '<path', 2)
    hatch_w = hatch(0, cy, W, S * .7, 13, 35, 4, " ".join(seg.split('d="')[1].split('"')[0] for seg in m["wings"].split("<path")[1:]), "wh")
    flames = "".join(flame(x, 1312, 60, r.uniform(60, 120), seed + i) for i, x in enumerate(np.linspace(30, 1170, 14)))
    win = "".join(rect(r.uniform(0, W), r.uniform(1230, 1300), 10, 16) for _ in range(46))
    tag, _ = text_path("PirataOne-Regular.ttf", "Holy Father of the Porch Light", 600, 1440, 64, "middle")
    layers = [
        ((44, 18, 92), rect(0, 0, W, H), {}),
        ("orange", burst, {"stroke": 0, "opacity": .95}),
        ("fpink", rays(cx, cy - 60, 40, 0, 1150, seed + 1, wob=.1, phase=.5, duty=.25), {"stroke": 0, "opacity": .7}),
        ("yellow", halo, {}),
        ("orange", halo_rings, {"opacity": .8}),
        ("black", halo_line, {}),
        ((210, 196, 230), smoke, {"opacity": .92}),
        ("black", ol(smoke, 6), {}),
        ("red", flames, {}),
        ("black", mill + ground, {}),
        ("yellow", win, {"opacity": .9}),
        ("red", m["wings"], {"stroke": 60}),
        ((140, 0, 40), hatch_w, {"opacity": .6}),
        ("lime", m["inner"], {"stroke": 120}),
        ("cream", scal, {}),
        ("black", ol(m["wings"], 9) + ol(m["inner"], 6), {}),
        ("black", m["spots"], {}),
        ("black", m["body"], {}),
        ("yellow", cr, {}),
        ("black", ol(cr, 7), {}),
        ("teal", gems, {}),
        ("yellow", m["eyes"].replace('#fff', '#000'), {}),
        ("cream", stars, {}),
        ("black", rect(0, 1385, W, 115), {}),
        ("yellow", path(tag), {}),
    ]
    return to_image(paint(layers, W, H, seed, ground=(30, 10, 60)))

@piece
def lake_effect_kraken(seed=21):
    r = np.random.default_rng(seed)
    yy = np.linspace(1, 0.15, H)[:, None] * np.ones((1, W))
    sky_blue = np.clip(yy, 0, 1).astype(np.float32)
    snow = "".join(circle(r.uniform(0, W), r.uniform(0, 860), r.uniform(3, 7), "#fff") for _ in range(240))
    moon = circle(860, 300, 170)
    moon_k = circle(930, 255, 150, "#fff")
    waves_b = "".join(path(wave_band(W, 860 + i * 85, 46, 16 + i * 4, .012 + i * .0015, i * 1.7)) for i in range(8))
    waves_p = "".join(path(wave_band(W, 900 + i * 85, 26, 12 + i * 3, .014 + i * .002, i * 1.3 + 2)) for i in range(7))
    tents = ""; tents_hi = ""
    specs = [(140, 1480, -1.3, 900, 3.4), (450, 1500, -1.52, 1000, -3.0), (800, 1500, -1.66, 950, 3.6), (1080, 1480, -1.86, 820, -3.2)]
    for i, (x, y, a, L, c) in enumerate(specs):
        sp = wiggle_spine(x, y, a, L, 90, seed + i, curl=c, wig=.5)
        tents += tentacle(sp, 140, 6, suckers=5)
        tents_hi += tentacle([(px - 26, py + 4) for px, py in sp[:-10]], 30, 4)
    ship = (poly([(430, 820), (760, 820), (730, 870), (455, 870)]) + " " + poly([(490, 820), (490, 770), (580, 770), (580, 820)]) +
            " " + poly([(640, 820), (640, 720), (668, 720), (668, 820)]) + " " + poly([(680, 820), (680, 790), (720, 790), (720, 820)]))
    light = path(poly([(1060, 860), (1095, 600), (1125, 600), (1160, 860)])) + rect(1078, 560, 64, 40) + path(poly([(1070, 560), (1110, 520), (1150, 560)]))
    beam = path(poly([(1110, 580), (240, 400), (260, 520)]))
    title, _ = text_path("Shrikhand-Regular.ttf", "LAKE EFFECT", 600, 1462, 112, "middle")
    ko = raster(tents + moon + beam, W, H)
    layers = [
        ("blue", np.clip(sky_blue * .85 - ko * 2, 0, 1) * (np.arange(H) < 1330)[:, None], {"ht": True, "cell": 12, "angle": 45}),
        ("blue", snow + waves_b + knock(tents) + rect(0, 1335, W, 170, "#fff"), {}),
        ("yellow", moon + moon_k + beam, {}),
        ("fpink", waves_p + tents + rect(0, 1345, W, 160, "#fff"), {}),
        ("yellow", tents_hi + rect(0, 1345, W, 160, "#fff"), {"density": .85}),
        ("black", ol(tents, 8) + path(ship) + light + rect(0, 1335, W, 170, "#fff"), {"misreg": 3}),
        ("black", rect(0, 1340, W, 160) + path(title, "#fff"), {"misreg": 0}),
        ("yellow", path(title), {"misreg": 4}),
        ("fpink", path(title), {"misreg": 0, "density": .35}),
    ]
    return to_image(riso(layers, W, H, seed))


def ball(cx, cy, rr, label, font="Bungee-Regular.ttf"):
    d, _ = text_path(font, label, cx, cy + rr * .2, rr * .55, "middle")
    return d

@piece
def sludge_bingo(seed=31):
    r = np.random.default_rng(seed)
    t1, w1 = text_path("RubikWetPaint-Regular.ttf", "SLUDGE", 600, 250, 230, "middle")
    t2, _ = text_path("RubikWetPaint-Regular.ttf", "BINGO", 600, 470, 250, "middle")
    cx, cy, R = 600, 860, 300
    big = circle(cx, cy, R)
    inner = circle(cx, cy, R * .78, "#fff")
    sk = skull(cx, cy + 10, R * 1.05, seed=seed)
    stripes = "".join(path(wave_band(W, 560 + i * 70, 30, 10, .01, i)) for i in range(14))
    balls_t = ""; balls_k = ""; eyes = ""
    for i, (x, y, rr, lab) in enumerate([(170, 640, 95, "B7"), (1040, 650, 105, "O66"), (140, 1080, 80, "N31"), (1070, 1090, 88, "G52"), (300, 1250, 60, "I19"), (900, 1260, 66, "B2")]):
        balls_t += circle(x, y, rr); balls_k += circle(x, y, rr * .66, "#fff")
        if i in (1, 2):
            e1, _ = eye(x, y, rr * 1.15, rr * .7, look=(r.uniform(-1, 1), r.uniform(-1, 1)), lashes=4)
            eyes += e1
        else:
            eyes += path(ball(x, y - rr * .06, rr * .95, lab))
    lineup = [("POSSUM FUNERAL CHOIR", 66, 1330), ("THE LARD COMMANDMENTS  /  TOLLROAD GHOSTFOLK", 34, 1385)]
    tx = ""
    for txt, sz, y in lineup:
        tx += path(text_path("Bungee-Regular.ttf", txt, 600, y, sz, "middle")[0])
    info = path(text_path("Bungee-Regular.ttf", "SAT MARCH 13  KNOTTY PINE LANES  KETTLE JCT IN  $8  CARDS $1", 600, 1450, 25, "middle")[0])
    layers = [
        ("teal", stripes + knock(big) + rect(0, 1270, W, 240, "#fff") + balls_t + balls_k, {}),
        ("fpink", path(t1) + path(t2) + big + drips(400, 800, 1080, seed, 8, 60, 190), {}),
        ("yellow", inner.replace("#fff", "#000") + knock(sk) + balls_k.replace("#fff", "#000"), {"density": .9}),
        ("black", sk + ol(big, 8) + ol(path(t1) + path(t2), 6) + ol(balls_t, 5) + eyes + tx + info, {"misreg": 3}),
    ]
    return to_image(riso(layers, W, H, seed, paper_tone=(240, 236, 226)))

def tree(x, y, ang, L, w, depth, r, segs, tips):
    if depth == 0 or L < 20:
        tips.append((x, y)); return
    x2, y2 = x + math.cos(ang) * L, y + math.sin(ang) * L
    segs.append(poly([(x + math.cos(ang + 1.57) * w / 2, y + math.sin(ang + 1.57) * w / 2), (x2 + math.cos(ang + 1.57) * w * .35, y2 + math.sin(ang + 1.57) * w * .35),
                      (x2 - math.cos(ang + 1.57) * w * .35, y2 - math.sin(ang + 1.57) * w * .35), (x - math.cos(ang + 1.57) * w / 2, y - math.sin(ang + 1.57) * w / 2)]))
    segs.append(f"M{x2+w*.36:.1f},{y2:.1f} a{w*.36:.1f},{w*.36:.1f} 0 1 0 {-w*.72:.1f},0 a{w*.36:.1f},{w*.36:.1f} 0 1 0 {w*.72:.1f},0")
    n = 2 if depth > 1 else 3
    for k in range(n):
        da = (k - (n - 1) / 2) * r.uniform(.45, .7) + r.uniform(-.15, .15)
        tree(x2, y2, ang + da, L * r.uniform(.66, .8), w * .7, depth - 1, r, segs, tips)

@piece
def eyeball_orchard(seed=41):
    r = np.random.default_rng(seed)
    segs, tips = [], []
    def br(x, y, ang, L, w, depth):
        x2, y2 = x + math.cos(ang) * L, y + math.sin(ang) * L
        mx, my = (x + x2) / 2 + math.cos(ang + 1.57) * L * .12, (y + y2) / 2 + math.sin(ang + 1.57) * L * .12
        segs.append(tentacle(curve((x, y), (mx, my), (x2, y2), 12), w, w * .62))
        if depth == 0:
            tips.append((x2, y2)); return
        for k in (-1, 1):
            br(x2, y2, ang + k * r.uniform(.42, .72), L * r.uniform(.68, .8), w * .64, depth - 1)
    br(600, 1240, -math.pi / 2, 300, 120, 5)
    trunk = "".join(segs)
    hills_g = "".join(path(wave_band(W, 1100 + i * 58, 34, 34 - i * 3, .006 + i * .001, i * 1.1)) for i in range(8))
    hills_o = "".join(path(wave_band(W, 1128 + i * 58, 16, 34 - i * 3, .006 + i * .001, i * 1.1 + .4)) for i in range(7))
    sun = circle(200, 210, 110); sunr = rays(200, 210, 22, 130, 240, seed, wob=.12)
    eyes_l = ""; iris = ""; leaves = ""; stems = ""
    for i, (x, y) in enumerate(tips):
        leaves += blob(x, y - 10, 74, 58, seed + i, .28)
        for k in range(1 if r.random() < .6 else 0):
            ex = x + r.uniform(-60, 60); ey = y + r.uniform(70, 150)
            stems += stroke(f"M{x:.0f},{y:.0f} Q{(x+ex)/2+10:.0f},{(y+ey)/2:.0f} {ex:.0f},{ey-30:.0f}", 6)
            ww = r.uniform(92, 120)
            e1, ir = eye(ex, ey, ww, ww * .62, look=(r.uniform(-1, 1), r.uniform(-.3, 1)), lashes=4)
            eyes_l += e1; iris += ir
    birds = "".join(path(f"M{x:.0f},{y:.0f} q18,-16 36,0 q18,-16 36,0 q-18,-6 -36,8 q-18,-14 -36,-8 Z") for x, y in [(880, 170), (970, 240), (820, 260), (1040, 130)])
    sky = np.clip(np.linspace(.55, 0, H)[:, None] * np.ones((1, W)), 0, 1).astype(np.float32)
    ko = raster(leaves + trunk + sun, W, H)
    lens = raster(eyes_l.replace('fill="#fff"', 'fill="#000"'), W, H)
    layers = [
        ("purple", np.clip(sky - ko * 2, 0, 1), {"ht": True, "cell": 13, "angle": 20}),
        ("orange", sun + sunr + hills_o + iris, {}),
        ("green", hills_g + leaves, {}),
        ("purple", trunk + birds, {"density": 1}),
        ("black", ol(leaves, 11) + knock(leaves) + stems + eyes_l, {"misreg": 3}),
    ]
    img = riso(layers, W, H, seed)
    return to_image(img)


def grid_xy(W=W, H=H):
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); return xx, yy

def persp_checker(horizon, cx, k=900, cells=1.0, melt=0.0, seed=0):
    xx, yy = grid_xy()
    d = np.maximum(yy - horizon, 1.0)
    z = k / d
    u = (xx - cx) / d * 6 * cells
    v = z * 2.2 * cells
    if melt:
        u = u + np.sin(v * 1.3 + seed) * melt
        v = v + np.sin(u * .7) * melt * .4
    c = ((np.floor(u) + np.floor(v)) % 2).astype(np.float32)
    c[yy < horizon] = 0
    return c

def psy_bands(seed, n=4, scale=260, amt=220, freq=9):
    f = warped_noise(W, H, scale, seed, amt)
    idx = np.floor(f * freq * n) % n
    return [(idx == k).astype(np.float32) for k in range(n)], f

@piece
def coke_oven_lullaby(seed=51):
    r = np.random.default_rng(seed)
    bands, f = psy_bands(seed, 4, 300, 260, 3)
    plume_svg = path(smooth([(330, 720), (200, 520), (40, 260), (-60, -60), (1260, -60), (1180, 300), (1000, 520), (900, 720), (620, 660)]))
    xx, yy = grid_xy()
    plume = np.zeros((H, W), np.float32)
    for x, top in [(330, 730), (470, 650), (620, 690), (760, 610), (900, 750)]:
        wdt = 26 + np.maximum(top - yy, 0) * .75
        plume = np.maximum(plume, ((np.abs(xx - x) < wdt) & (yy < top)).astype(np.float32))
    plume = np.maximum(plume, (yy < 330).astype(np.float32))
    wn = (vnoise(W, H, 90, seed + 7, 3) - .5) * 80
    plume = np.clip(warp(plume, wn, wn * .5), 0, 1)
    plume = (ndi.gaussian_filter(plume, 2) > .5).astype(np.float32)
    cols = [(255, 64, 160), (255, 210, 0), (0, 200, 190), (130, 60, 255)]
    layers = [((20, 14, 40), rect(0, 0, W, H), {})]
    stars = "".join(sparkle(r.uniform(0, W), r.uniform(0, 600), r.uniform(6, 16)) for _ in range(40))
    layers.append(("cream", stars, {}))
    for c, b in zip(cols, bands):
        layers.append((c, b * plume, {"brush": .08}))
    # contour linework between bands
    edge = np.zeros_like(f); idx = np.floor(f * 12) % 4
    e = (np.abs(np.diff(idx, axis=0, prepend=idx[:1])) + np.abs(np.diff(idx, axis=1, prepend=idx[:, :1]))) > 0
    e = ndi.binary_dilation(e, iterations=2).astype(np.float32) * plume
    layers.append(((20, 14, 40), e, {}))
    moon = circle(980, 190, 110)
    mdrip = drips(890, 1070, 250, seed, 6, 40, 200, 16)
    layers += [("cream", moon + mdrip, {}), ((20, 14, 40), circle(1015, 165, 96) , {"opacity": .0})]
    mill = skyline(1250, seed + 2, 300, stacks=0)
    stacks = "".join(path(poly([(x - 30, 1250), (x - 22, 1250 - h), (x + 22, 1250 - h), (x + 30, 1250)])) for x, h in [(330, 520), (470, 600), (620, 560), (760, 640), (900, 500)])
    ovens = "".join(path(f"M{x},{1340} v-60 a40,40 0 0 1 80,0 v60 Z") for x in range(20, 1200, 100))
    glow = "".join(path(f"M{x+14},{1340} v-44 a26,26 0 0 1 52,0 v44 Z") for x in range(20, 1200, 100))
    win = "".join(rect(r.uniform(0, W), r.uniform(1060, 1230), 12, 18) for _ in range(60))
    bands_dark = "".join(rect(x - 22, 1250 - h + 40, 44, 14) for x, h in [(330, 520), (470, 600), (620, 560), (760, 640), (900, 500)])
    layers += [
        ((14, 10, 24), mill + stacks + rect(0, 1240, W, 300), {}),
        ("red", bands_dark, {}),
        ("orange", ovens, {}),
        ("yellow", glow + win, {}),
        ((14, 10, 24), rect(0, 1340, W, 200), {}),
    ]
    t, _ = text_path("PirataOne-Regular.ttf", "Coke Oven Lullaby", 600, 1450, 86, "middle")
    layers.append(("orange", path(t), {}))
    return to_image(paint(layers, W, H, seed, ground=(20, 14, 40)))

@piece
def possum_saint(seed=61):
    r = np.random.default_rng(seed)
    cx, cy, S = 600, 640, 640
    p = possum(cx, cy, S)
    wall = "".join(star(x, y, 18, 8, 4, 0) for x in range(40, 1200, 110) for y in range(40 + (x // 110 % 2) * 55, 1000, 110))
    halo_r = rays(cx, cy - S * .4, 30, 200, 520, seed, wob=.1)
    halo = circle(cx, cy - S * .4, 190)
    halo_k = circle(cx, cy - S * .4, 160, "#fff")
    can_d = poly([(cx - 230, 1030), (cx + 230, 1030), (cx + 200, 1450), (cx - 200, 1450)])
    ribs = "".join(rect(cx - 200 + i * 66, 1060, 22, 360) for i in range(7))
    lid = path(poly([(cx - 260, 990), (cx + 260, 990), (cx + 245, 1040), (cx - 245, 1040)])) + rect(cx - 50, 960, 100, 32)
    floor = checker(W, 300, 75, ox=0, oy=1100)
    flies = ""
    for i in range(9):
        x, y = r.uniform(120, 1080), r.uniform(120, 900)
        if abs(x - cx) < 260 and y > 300: x += 380 * (1 if x > cx else -1)
        flies += circle(x, y, 9) + ellipse(x - 9, y - 10, 9, 5, rot=-30) + ellipse(x + 9, y - 10, 9, 5, rot=30)
    trash = "".join(blob(x, 1010, 40, 26, seed + i, .3) for i, x in enumerate([cx - 190, cx + 180]))
    layers = [
        ((0, 120, 110), rect(0, 0, W, H), {}),
        ((0, 150, 140), wall, {}),
        ((25, 25, 30), floor + rect(0, 1100, W, 1), {}),
        ("yellow", halo_r, {"stroke": 0}),
        ("orange", halo, {}),
        ("yellow", halo_k.replace("#fff", "#000"), {}),
        ((150, 150, 160), path(can_d), {}),
        ((100, 100, 112), ribs, {}),
        ((170, 170, 180), lid, {}),
        ("black", ol(path(can_d) + lid, 6), {}),
        ((90, 90, 96), p["tail"], {}),
        ((205, 200, 196), p["fur"] + p["ears"], {}),
        ((255, 150, 180), p["inner_ears"] + p["nose"], {}),
        ((250, 248, 240), p["face"] + p["belly"], {}),
        ((205, 200, 196), p["hands"] + p["feet"], {}),
        ("black", ol(p["fur"] + p["ears"] + p["hands"] + p["feet"] + p["tail"], 7) + p["eyes"], {}),
        ((255, 150, 180), p["nose"], {}),
        ("lime", trash, {}),
        ("black", flies, {}),
    ]
    banner = path(poly([(140, 1230), (1060, 1230), (1010, 1290), (1060, 1350), (140, 1350), (190, 1290)]))
    t, _ = text_path("PirataOne-Regular.ttf", "Saint Possum of the Alley", 600, 1310, 64, "middle")
    layers += [("red", banner, {}), ("black", ol(banner, 6), {}), ("cream", path(t), {})]
    return to_image(paint(layers, W, H, seed, ground=(0, 120, 110)))

@piece
def hot_dog_eclipse(seed=71):
    cx, cy = 600, 470
    corona = rays(cx, cy, 48, 160, 560, seed, wob=.25)
    corona2 = rays(cx, cy, 48, 160, 430, seed + 1, wob=.25, phase=.5, duty=.3)
    disc = circle(cx, cy, 250)
    S2 = 1.25
    bun = path(smooth([(cx - 330, cy + 10), (cx - 300, cy - 70), (cx, cy - 95), (cx + 300, cy - 70), (cx + 330, cy + 10), (cx + 300, cy + 90), (cx, cy + 110), (cx - 300, cy + 90)]))
    dog = path(smooth([(cx - 390, cy - 10), (cx - 360, cy - 50), (cx, cy - 55), (cx + 360, cy - 50), (cx + 390, cy - 10), (cx + 360, cy + 32), (cx, cy + 36), (cx - 360, cy + 32)]))
    must = stroke("M" + " L".join(f"{cx - 330 + i * 30:.0f},{cy - 14 + (14 if i % 2 else -14):.0f}" for i in range(23)), 14)
    chk = persp_checker(860, 600, cells=1.2, melt=.5, seed=seed)
    chk[1300:] = 0
    cacti = ""
    for x, h in [(170, 260), (1010, 300), (380, 150), (840, 170)]:
        cacti += path(f"M{x-22},{1000+h*.0:.0f} v-{h} a22,22 0 0 1 44,0 v{h} Z")
        cacti += path(f"M{x-22},{1000-h*.45:.0f} h-40 v-{h*.3:.0f} a14,14 0 0 1 28,0 v{h*.12:.0f} h12 Z")
    horizon_band = rect(0, 840, W, 40)
    t, _ = text_path("Shrikhand-Regular.ttf", "TOTALITY", 600, 1440, 150, "middle")
    sky = np.clip(np.linspace(.0, .7, H)[:, None] * np.ones((1, W)), 0, 1).astype(np.float32)
    sky[860:] = 0
    ko = raster(corona + disc, W, H)
    T = f'transform="translate({cx} {cy}) rotate(-16) scale(1.2) translate({-cx} {-cy})"'
    g = lambda x: f"<g {T}>{x}</g>"
    layers = [
        ("blue", np.clip(sky - ko, 0, 1), {"ht": True, "cell": 12, "angle": 30}),
        ("yellow", corona + knock(disc), {}),
        ("red", corona2 + knock(disc) + horizon_band, {}),
        ("yellow", chk * .95, {}),
        ("blue", chk, {"misreg": 4}),
        ("black", disc + g(knock(bun)), {"density": .85, "misreg": 0}),
        ("yellow", g(bun), {"misreg": 0}),
        ("orange", g(bun), {"misreg": 0, "density": .45}),
        ("red", g(dog), {"misreg": 0}),
        ("black", g(ol(bun + dog, 7)) + cacti, {"misreg": 3}),
        ("yellow", g(must), {"misreg": 0}),
        ("black", rect(0, 1320, W, 180) + path(t, "#fff"), {"misreg": 0}),
        ("red", path(t), {"misreg": 3}),
        ("yellow", path(t), {"misreg": 0}),
    ]
    return to_image(riso(layers, W, H, seed))

@piece
def tollroad_wormhole(seed=81):
    xx, yy = grid_xy()
    cx, cy = 640, 640
    dx, dy = xx - cx, yy - cy
    rr = np.sqrt(dx * dx + dy * dy) + 1
    th = np.arctan2(dy, dx)
    lr = np.log(rr)
    ring = np.floor(lr * 7 + np.sin(th * 3) * .3)
    seg = np.floor((th / (2 * np.pi) * 24 + lr * 3.2))
    chk = ((ring + seg) % 2).astype(np.float32)
    pinkb = ((np.floor(lr * 3.5) % 2) == 0).astype(np.float32)
    glow = np.clip(1 - rr / 260, 0, 1).astype(np.float32)
    car = (path(smooth([(470, 1250), (480, 1190), (560, 1150), (700, 1150), (770, 1195), (800, 1250)], False) + " Z") +
           circle(530, 1260, 32) + circle(740, 1260, 32))
    sign = rect(780, 820, 400, 250) + rect(965, 1070, 26, 300)
    s1, _ = text_path("Bungee-Regular.ttf", "EXIT 13 1/2", 980, 920, 58, "middle")
    s2, _ = text_path("Bungee-Regular.ttf", "NO RETURN", 980, 1010, 52, "middle")
    road = poly([(560, 700), (720, 700), (1200, 1500), (0, 1500)])
    lines = "".join(path(poly([(632 - k * 2, 720 + k * 60), (648 + k * 2, 720 + k * 60), (650 + k * 4, 760 + k * 70), (630 - k * 4, 760 + k * 70)])) for k in range(1, 11, 2))
    signm = raster(sign, W, H)
    roadmask = raster(path(road), W, H) * (1 - signm)
    pinkb = pinkb * (1 - signm); chk = chk * (1 - signm)
    layers = [
        ("yellow", glow + raster(s1 and path(s1 + " " + s2), W, H) * 0, {}),
        ("fpink", np.clip(pinkb - roadmask, 0, 1), {}),
        ("black", np.clip(chk * (1 - roadmask) - glow * 1.5, 0, 1), {"misreg": 0}),
        ("fpink", roadmask * .55, {"ht": True, "cell": 10, "angle": 60}),
        ("yellow", lines, {}),
        ("black", car + ol(path(road), 6), {"misreg": 2}),
        ("black", sign + path(s1 + " " + s2, "#fff"), {"misreg": 0}),
        ("yellow", path(s1 + " " + s2), {"misreg": 2}),
    ]
    return to_image(riso(layers, W, H, seed, paper_tone=(250, 244, 230)))

@piece
def melt_season(seed=91):
    r = np.random.default_rng(seed)
    cols = [(255, 72, 176), (255, 226, 0), (0, 200, 190), (255, 108, 47), (130, 60, 255), (190, 240, 0)]
    layers = [((25, 15, 35), rect(0, 0, W, H), {})]
    # melting vertical stripes
    sw = 100
    for i in range(12):
        x = i * sw
        y0 = 520 + 60 * math.sin(i * 1.3)
        st = rect(x, -10, sw + 1, y0 + 10) + drips(x + 8, x + sw - 8, y0, seed + i, 2, 120, 520, 26)
        layers.append((cols[i % 6], st, {"stroke": 90, "opacity": 1}))
    # sun face
    cx, cy = 600, 420
    sun = circle(cx, cy, 250) + drips(cx - 200, cx + 200, cy + 180, seed + 40, 7, 80, 360, 30)
    layers.append(("yellow", sun, {"stroke": 0}))
    layers.append(("orange", circle(cx, cy, 250).replace('fill="#000"', 'fill="none" stroke="#000" stroke-width="28"'), {}))
    face = (stroke(f"M{cx-130},{cy-30} q40,-50 80,0", 16) + stroke(f"M{cx+50},{cy-30} q40,-50 80,0", 16) +
            path(f"M{cx-120},{cy+50} q120,150 240,0 q-120,60 -240,0 Z") + ellipse(cx - 150, cy + 50, 40, 22) + ellipse(cx + 150, cy + 50, 40, 22))
    layers.append(((25, 15, 35), face.replace('ellipse', 'ellipse opacity="0"'), {}))
    layers.append(("fpink", ellipse(cx - 160, cy + 60, 40, 22) + ellipse(cx + 160, cy + 60, 40, 22), {"opacity": .85}))
    # sweat drops
    for x, y in [(cx - 300, cy - 120), (cx + 300, cy - 90), (cx + 330, cy + 60)]:
        layers.append(("teal", path(f"M{x},{y-50} q34,60 0,80 q-34,-20 0,-80 Z"), {}))
    # ground: wobbly bands
    for i in range(9):
        layers.append((cols[(i + 2) % 6], path(wave_band(W, 1060 + i * 52, 60, 22, .01 + i * .002, i)), {"stroke": 0}))
    layers.append(((25, 15, 35), "".join(stroke(wave_band(W, 1060 + i * 52, 60, 22, .01 + i * .002, i).split(" L", 0)[0], 0) for i in range(1)), {}))
    lines = "".join(ol(path(wave_band(W, 1060 + i * 52, 60, 22, .01 + i * .002, i)), 6) for i in range(9))
    layers.append(((25, 15, 35), lines, {}))
    t, _ = text_path("Shrikhand-Regular.ttf", "MELT SEASON", 600, 1460, 104, "middle")
    layers += [((25, 15, 35), rect(0, 1350, W, 160), {}), ("cream", path(t), {})]
    return to_image(paint(layers, W, H, seed, ground=(25, 15, 35)))

@piece
def fen_witch(seed=101):
    r = np.random.default_rng(seed)
    sky = np.clip(np.linspace(.9, .35, H)[:, None] * np.ones((1, W)), 0, 1).astype(np.float32)
    mx, my = 600, 690
    moon = circle(mx, my, 300)
    bite = circle(mx + 170, my - 70, 270, "#fff")
    eye_d = path(f"M{mx-190},{my-90} q50,-44 100,0 q-50,30 -100,0 Z") + circle(mx - 140, my - 92, 14, "#fff")
    lash = "".join(stroke(f"M{mx-190+k*25},{my-104+abs(k-2)*4} l{-8+k*4},-26", 6) for k in range(5))
    lips = path(f"M{mx-150},{my+150} q30,-26 60,0 q-30,30 -60,0 Z")
    bats = ""
    for i in range(9):
        x, y, s_ = r.uniform(80, 1120), r.uniform(360, 950), r.uniform(.6, 1.2)
        if math.hypot(x - mx, y - my) < 360: continue
        bats += f'<g transform="translate({x:.0f} {y:.0f}) scale({s_:.2f})">' + path("M0,0 q-30,-30 -80,-20 q20,10 15,30 q-15,-10 -30,5 q20,5 25,25 q20,-25 70,-20 Z M0,0 q30,-30 80,-20 q-20,10 -15,30 q15,-10 30,5 q-20,5 -25,25 q-20,-25 -70,-20 Z") + circle(0, 4, 14) + "</g>"
    water = "".join(path(wave_band(W, 1060 + i * 36, 12, 6, .03, i * 2)) for i in range(8))
    reeds = ""; cats = ""
    for i in range(30):
        x = r.uniform(0, W); h = r.uniform(120, 300); lean = r.uniform(-40, 40)
        if 250 < x < 950: h *= .6
        reeds += stroke(f"M{x:.0f},1340 Q{x+lean*.3:.0f},{1340-h/2:.0f} {x+lean:.0f},{1340-h:.0f}", 8)
        if r.random() < .6:
            cats += ellipse(x + lean, 1340 - h + 26, 13, 42, rot=lean * .3)
    tents = ""
    for i, (x, a, c) in enumerate([(60, -1.2, 2.6), (1140, -1.9, -2.8)]):
        tents += tentacle(wiggle_spine(x, 1400, a, 560, 60, seed + i, curl=c, wig=.4), 80, 6, suckers=5)
    t, _ = text_path("PirataOne-Regular.ttf", "Fen Witch", 600, 300, 290, "middle")
    l1, _ = text_path("Bungee-Regular.ttf", "WITH GRISTLE CHOIR + SAINT PLYWOOD", 600, 1400, 38, "middle")
    l2, _ = text_path("Bungee-Regular.ttf", "FRI OCT 30  THE BAIT SHOP ANNEX  ALL AGES", 600, 1455, 30, "middle")
    tko = raster(path(t), W, H)
    layers = [
        ("purple", np.clip(sky - raster(moon, W, H) * 2 - ndi.maximum_filter(tko, 9) * 2, 0, 1), {"ht": True, "cell": 11, "angle": 15}),
        ("purple", water + tents, {}),
        ("lime", moon + bite, {}),
        ("lime", path(t) + cats, {"misreg": 0}),
        ("black", reeds + cats + bats + eye_d + lash + lips + ol(tents, 6) + ol(path(t), 8), {"misreg": 3}),
        ("black", rect(0, 1340, W, 170) + path(l1 + " " + l2, "#fff"), {"misreg": 0}),
        ("lime", path(l1 + " " + l2), {"misreg": 0}),
    ]
    return to_image(riso(layers, W, H, seed, paper_tone=(244, 238, 226)))

def sticker(body_layers, border=26):
    """Return layers for one die-cut sticker: white border + shadow behind."""
    sil = "".join(b for _, b, *_ in body_layers)
    sh = sil.replace('fill="#000"', 'fill="#000" stroke="#000" stroke-width="%d" stroke-linejoin="round"' % (border * 2))
    wb = sh
    return [((0, 0, 0), f'<g transform="translate(10 14)">{sh}</g>', {"opacity": .35}), ((252, 250, 244), wb, {"brush": .0})] + body_layers

@piece
def sticker_pack(seed=111):
    layers = [((196, 160, 112), rect(0, 0, W, H), {})]
    # 1 skull
    layers += sticker([("cream", blob(300, 300, 190, 175, 3, .06)), ("black", skull(300, 330, 300, seed=3))])
    # 2 eyeball
    e1, ir = eye(870, 290, 330, 190, look=(.6, .2), lashes=5)
    layers += sticker([("cream", ellipse(870, 290, 215, 150)), ("blue", ir.replace('<g clip', '<g clip')), ("black", e1)])
    # 3 moth
    m = moth(300, 760, 230, seed=4)
    layers += sticker([("red", m["wings"]), ("yellow", m["inner"]), ("black", ol(m["wings"], 6) + m["spots"] + m["body"])])
    # 4 hot dog
    hd = (path(smooth([(720, 760), (760, 700), (1000, 690), (1060, 740), (1020, 810), (760, 820)])))
    sg = path(smooth([(680, 740), (720, 715), (1050, 712), (1100, 742), (1060, 770), (720, 772)]))
    must = stroke("M" + " L".join(f"{720 + i * 30:.0f},{742 + (12 if i % 2 else -12):.0f}" for i in range(12)), 10)
    layers += sticker([("orange", hd), ("red", sg), ("black", ol(hd + sg, 6)), ("yellow", must)])
    # 5 possum head
    p = possum(310, 1180, 440)
    layers += sticker([((205, 200, 196), p["ears"] + p["fur"]), ((250, 248, 240), p["face"] + p["belly"]),
                       ((255, 150, 180), p["nose"] + p["inner_ears"]), ("black", p["eyes"] + ol(p["ears"] + p["fur"], 6))])
    # 6 text sticker
    bl = path(smooth(blob_pts(880, 1180, 270, 150, 9, .12, 16)))
    t1, _ = text_path("Shrikhand-Regular.ttf", "BAD IDEA", 880, 1175, 92, "middle")
    t2, _ = text_path("Bungee-Regular.ttf", "CLUB MEMBER", 880, 1250, 44, "middle")
    layers += sticker([("lime", bl), ("black", ol(bl, 8) + path(t1) + path(t2))])
    return to_image(paint(layers, W, H, seed, ground=(196, 160, 112), wobble=1.5))

@piece
def possum_patch(seed=121):
    cx, cy, R = 600, 720, 470
    layers = [((32, 48, 80), rect(0, 0, W, H), {"brush": .2, "stroke": 90})]
    layers.append(((0, 0, 0), circle(cx + 14, cy + 20, R + 10), {"opacity": .45}))
    # merrowed edge: dense radial stitches
    st = "".join(stroke(f"M{cx+math.cos(a)*(R-38):.1f},{cy+math.sin(a)*(R-38):.1f} L{cx+math.cos(a+.012)*(R+4):.1f},{cy+math.sin(a+.012)*(R+4):.1f}", 7, cap="butt") for a in np.linspace(0, 2 * math.pi, 360, endpoint=False))
    layers += [("red", circle(cx, cy, R), {"brush": .05}), ((255, 220, 40), st, {"brush": .0})]
    layers.append(((0, 140, 130), circle(cx, cy, R - 46), {"brush": .35, "stroke": 30}))
    layers.append(("yellow", rays(cx, cy - 120, 28, 120, 380, seed, wob=.05), {"brush": .35, "stroke": 0}))
    p = possum(cx, cy + 40, 520)
    layers += [((205, 200, 196), p["fur"] + p["ears"] + p["hands"] + p["feet"], {"brush": .4, "stroke": 80}),
               ((90, 90, 96), p["tail"], {"brush": .4}),
               ((250, 248, 240), p["face"] + p["belly"], {"brush": .4, "stroke": 100}),
               ((255, 150, 180), p["nose"] + p["inner_ears"], {"brush": .3}),
               ("black", ol(p["fur"] + p["ears"] + p["tail"], 9) + p["eyes"], {"brush": .1})]
    ban = path(poly([(cx - 330, cy + 300), (cx + 330, cy + 300), (cx + 300, cy + 380), (cx - 300, cy + 380)]))
    t, _ = text_path("Bungee-Regular.ttf", "PATRON OF ALLEYS", cx, cy + 358, 46, "middle")
    layers += [("black", ban, {"brush": .2}), ((255, 220, 40), path(t), {"brush": .2})]
    # stitch sheen: fine thread lines across everything inside the patch
    img = paint(layers, W, H, seed, ground=(32, 48, 80), wobble=1.2)
    yy, xx = np.mgrid[0:H, 0:W]
    inside = ((xx - cx) ** 2 + (yy - cy) ** 2 < (R - 40) ** 2)
    thread = (np.sin((xx * .7 + yy * .7) * 1.6) * .06)
    img[inside] *= (1 + thread[inside])[:, None]
    return to_image(np.clip(img, 0, 1))

@piece
def good_boy_tarot(seed=131):
    """Commission sample: a client's basset hound as a tarot card."""
    cx, cy = 600, 690
    card = rect(90, 70, 1020, 1360)
    inner = rect(130, 110, 940, 1280)
    sky = rays(cx, 520, 32, 0, 900, seed, wob=.05)
    head = path(smooth([(cx - 150, 520), (cx - 120, 420), (cx, 390), (cx + 120, 420), (cx + 150, 520), (cx + 120, 700), (cx + 60, 820), (cx - 60, 820), (cx - 120, 700)]))
    muzzle = path(smooth([(cx - 110, 700), (cx, 640), (cx + 110, 700), (cx + 90, 830), (cx, 870), (cx - 90, 830)]))
    earL = path(smooth([(cx - 130, 450), (cx - 230, 520), (cx - 260, 760), (cx - 210, 900), (cx - 150, 820), (cx - 130, 600)]))
    earR = path(smooth([(cx + 130, 450), (cx + 230, 520), (cx + 260, 760), (cx + 210, 900), (cx + 150, 820), (cx + 130, 600)]))
    nose = ellipse(cx, 700, 55, 38)
    eyes = ""
    for sx in (-1, 1):
        eyes += ellipse(cx + sx * 70, 570, 28, 22) + path(f"M{cx+sx*40},{600} q{sx*30},30 {sx*70},0 Z")
    hat = path(poly([(cx - 150, 430), (cx + 150, 430), (cx + 20, 80), (cx - 40, 140)]))
    hat_stars = "".join(star(cx + dx, dy, 22, 9) for dx, dy in [(-50, 360), (30, 290), (-10, 210), (50, 390)])
    body = path(smooth([(cx - 260, 1260), (cx - 220, 960), (cx, 880), (cx + 220, 960), (cx + 260, 1260)]))
    t, _ = text_path("PirataOne-Regular.ttf", "XXI  The Good Boy", 600, 1360, 74, "middle")
    layers = [
        ((20, 16, 30), rect(0, 0, W, H), {}),
        ((236, 222, 190), card, {}),
        ((60, 30, 120), inner, {}),
        ((90, 50, 170), sky, {"stroke": 0}),
        ("yellow", hat_stars.replace("star", "star") if False else "", {}),
        ((150, 90, 50), earL + earR + body, {}),
        ((205, 140, 80), head, {}),
        ((246, 236, 220), muzzle, {}),
        ((20, 16, 30), nose + eyes + ol(head + earL + earR + muzzle + body, 7), {}),
        ("teal", hat, {}),
        ("yellow", hat_stars, {}),
        ((20, 16, 30), ol(hat, 7), {}),
        ((236, 222, 190), rect(130, 1290, 940, 100), {}),
        ((20, 16, 30), path(t), {}),
        ((180, 140, 60), ol(inner, 10), {}),
    ]
    return to_image(paint(layers, W, H, seed, ground=(20, 16, 30)))
