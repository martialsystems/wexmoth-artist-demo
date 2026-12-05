# Copyright (c) 2026 Martial Systems LLC. All rights reserved.
# python3 render.py [name ...]  -> previews in ../../work/ and WebP sizes in ../img/art/
import sys, os, time
from pieces import PIECES
from ink import save_sizes
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "img", "art")
PREV = os.environ.get("PREVIEW", "")
names = sys.argv[1:] or list(PIECES)
for n in names:
    t = time.time(); im = PIECES[n]()
    if PREV:
        os.makedirs(PREV, exist_ok=True); im.convert("RGB").resize((600, round(im.height * 600 / im.width))).save(f"{PREV}/{n}.jpg", quality=85)
    save_sizes(im.convert("RGB"), OUT, n)
    print(n, round(time.time() - t, 1), "s")
