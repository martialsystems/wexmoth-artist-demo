#!/usr/bin/env python3
# Copyright (c) 2026 Martial Systems LLC. All rights reserved.
# Writes every page of the Rory Wexmoth demo into the repo root.
# Run: python3 tools/build.py   (after tools/render.py and tools/bgs.py have drawn the art)
import html, os, random

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
BASE_URL = "https://martialsystems.github.io/wexmoth-artist-demo/"
NAME = "Rory Wexmoth"
PHONE = "(219) 555-0139"
TEL = "+12195550139"
EMAIL = "rory@wexmoth.example"
ADDR = "1414 Slagline Ave (back door), Kettle Junction, IN 46998"

def esc(s): return html.escape(s, quote=True)

# ---- the catalog ----
# slug, title, group, price, medium, size, edition, page, card line, alt
ITEMS = [
    ("moth-pope", "The Moth Pope of Kettle Junction", "originals", 1450, "Acrylic on birch panel", "24 × 30 in", "One of one", "moth-pope.html",
     "Acrylic on panel, 24 × 30 in", "A giant red and lime moth wearing a gold crown, in front of a yellow halo and orange sunburst, above a black steel mill skyline with lit windows."),
    ("coke-oven-lullaby", "Coke Oven Lullaby", "originals", 980, "Gouache and acrylic on panel", "16 × 20 in", "One of one", None,
     "Gouache on panel, 16 × 20 in", "Smokestacks pouring psychedelic pink, yellow, teal and purple smoke into a night sky with a melting moon, over a row of glowing coke ovens."),
    ("possum-saint", "Saint Possum of the Alley", "originals", 640, "Acrylic on panel", "16 × 20 in", "One of one", None,
     "Acrylic on panel, 16 × 20 in", "A grey possum with a yellow halo standing on a dented trash can, flies buzzing around, on a teal star wallpaper and checker floor."),
    ("melt-season", "Melt Season", "originals", 0, "Acrylic on canvas", "16 × 20 in", "One of one", None,
     "Acrylic on canvas, 16 × 20 in. Sold", "A smiling yellow sun melting into drips over neon stripes that run down into wavy pink, teal and lime hills."),
    ("lake-effect-kraken", "Lake Effect", "prints", 65, "4-colour screenprint on 100 lb French Paper cover stock", "16 × 20 in", "Edition of 75, signed and numbered", "lake-effect-kraken.html",
     "4-colour screenprint, 16 × 20 in, edition of 75", "Pink tentacles rising out of blue halftone waves around an ore boat, under a yellow moon and a lighthouse beam. Title LAKE EFFECT across the bottom."),
    ("eyeball-orchard", "Eyeball Orchard", "prints", 35, "3-colour risograph", "11 × 14 in", "Edition of 100", None,
     "3-colour riso, 11 × 14 in, edition of 100", "A purple tree with green leaf clumps, each hanging an eyeball on a stem, over orange and green striped hills and an orange sun."),
    ("hot-dog-eclipse", "Hot Dog Eclipse", "prints", 40, "4-colour risograph", "11 × 14 in", "Edition of 100", None,
     "4-colour riso, 11 × 14 in, edition of 100", "A hot dog crossing in front of a black sun with a yellow and red corona, above a warped green checkerboard desert with cactus silhouettes. TOTALITY at the bottom."),
    ("tollroad-wormhole", "Exit 13½", "prints", 45, "3-colour screenprint", "16 × 20 in", "Edition of 60", None,
     "3-colour screenprint, 16 × 20 in, edition of 60", "A pink road running into a spiralling black, white and pink checkerboard tunnel, with a small car and a sign reading EXIT 13 1/2, NO RETURN."),
    ("sludge-bingo", "Sludge Bingo", "posters", 30, "3-colour risograph gig poster", "16 × 20 in", "Edition of 80, about 20 left", "sludge-bingo.html",
     "3-colour riso gig poster, 16 × 20 in", "Gig poster with dripping pink SLUDGE BINGO lettering, a skull inside a pink and orange bingo ball, smaller bingo balls with numbers and eyes, and the band lineup at the bottom."),
    ("fen-witch", "Fen Witch, Bait Shop Annex", "posters", 30, "3-colour risograph gig poster", "16 × 20 in", "Edition of 60", None,
     "3-colour riso gig poster, 16 × 20 in", "Gig poster with lime blackletter FEN WITCH lettering above a lime crescent moon with a sleepy face, bats, cattails and purple swamp tentacles."),
    ("sticker-pack", "Bad Idea Sticker Pack", "stickers", 12, "Six die-cut vinyl stickers, matte laminate", "2.5 to 4 in each", "Open run", None,
     "Six die-cut vinyl stickers", "Six die-cut stickers on kraft paper: a skull, an eyeball, a moth, a hot dog, a possum, and a lime blob that says BAD IDEA CLUB MEMBER."),
    ("possum-patch", "Patron of Alleys Patch", "stickers", 10, "Embroidered patch, iron-on back, merrowed edge", "4 in round", "Open run", None,
     "Embroidered iron-on patch, 4 in", "A round embroidered patch with a yellow stitched edge, a possum in front of yellow rays, and a black banner reading PATRON OF ALLEYS."),
]
ITEM = {i[0]: i for i in ITEMS}
GROUPS = [
    ("originals", "Originals", "One of one. When it's gone, it's gone, and I cry a little in the parking lot."),
    ("prints", "Prints", "Screenprints and risos, pulled by hand in the back of a former tire shop. Signed and numbered."),
    ("posters", "Gig posters", "Leftovers from shows I made posters for. Some of these bands have broken up since. Not my fault."),
    ("stickers", "Stickers & patches", "Cheap, loud and weatherproof. Put them on a cooler, a toolbox or a parole officer."),
]

def money(v): return "Sold" if v == 0 else f"${v:,}"

def art(slug, sizes, eager=False, alt=None, high=False, w=800):
    a = ITEM[slug][9] if alt is None and slug in ITEM else (alt or "")
    srcset = ", ".join(f"img/art/{slug}-{x}.webp {x}w" for x in (400, 600, 800, 1200))
    load = 'loading="eager"' if eager else 'loading="lazy" decoding="async"'
    pr = ' fetchpriority="high"' if high else ""
    return (f'<img src="img/art/{slug}-{w}.webp" srcset="{srcset}" sizes="{sizes}" width="1200" height="1500" alt="{esc(a)}" {load}{pr}>')

MOTH_SVG = ('<svg viewBox="0 0 52 40" aria-hidden="true" focusable="false"><path fill="#ffd60a" stroke="#160f1c" stroke-width="2" d="M26 14C20 3 7 1 3 6s1 14 9 16c-6 3-7 12-2 14s12-4 16-11c4 7 11 13 16 11s4-11-2-14c8-2 13-11 9-16S32 3 26 14z"/>'
            '<circle cx="12" cy="11" r="3.6" fill="#d3121d"/><circle cx="40" cy="11" r="3.6" fill="#d3121d"/><path fill="#160f1c" d="M24 10h4v22h-4z"/>'
            '<path d="M25 10C22 5 19 3 15 2M27 10c3-5 6-7 10-8" stroke="#ffd60a" stroke-width="2" fill="none"/></svg>')

NAV = [("shop.html", "Shop"), ("commissions.html", "Commissions"), ("shows.html", "Shows"), ("about.html", "About"), ("faq.html", "Shipping & FAQ"), ("contact.html", "Contact")]

def header(cur):
    links = "\n".join(f'<a href="{h}"{" aria-current=\"page\"" if h == cur else ""}>{l.replace("&", "&amp;")}</a>' for h, l in NAV)
    home = ' aria-current="page"' if cur == "index.html" else ""
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-head" data-nav>
<div class="container">
<a class="brand" href="index.html"{home}>{MOTH_SVG}<div><strong>Rory Wexmoth</strong><span>Paintings, prints &amp; bad ideas. Kettle Junction, IN</span></div></a>
<div class="head-tools"><span class="bag" aria-live="polite">Bag: <span data-bag-count>0</span></span><button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-nav">Menu</button></div>
<nav class="nav" id="site-nav" aria-label="Main">
{links}
</nav>
</div>
</header>'''

FOOTER = f'''<footer class="site-foot">
<div class="container">
<div class="foot-cols">
<div>
<p class="foot-name">Rory Wexmoth</p>
<p>Paintings, screenprints, gig posters and stickers. Printed by hand in Kettle Junction, Indiana, about forty minutes from anywhere you have heard of.</p>
<p>Studio open first Saturdays, noon to 5<br>{ADDR}</p>
<p><a href="tel:{TEL}">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
</div>
<div>
<h2>Pages</h2>
<ul>
<li><a href="shop.html">Shop</a></li>
<li><a href="commissions.html">Commissions</a></li>
<li><a href="shows.html">Shows</a></li>
<li><a href="about.html">About</a></li>
<li><a href="faq.html">Shipping &amp; FAQ</a></li>
<li><a href="contact.html">Contact</a></li>
</ul>
</div>
<div>
<h2>Quick answers</h2>
<ul>
<li><a href="faq.html#shipping">Shipping</a></li>
<li><a href="faq.html#returns">Returns</a></li>
<li><a href="commissions.html#rates">Commission rates</a></li>
<li><a href="shows.html#upcoming">Upcoming shows</a></li>
<li><a href="about.html#credits">Art and font credits</a></li>
</ul>
</div>
</div>
<div class="foot-legal">
<p>Demo site by <a href="https://martialwebstudios.com/">Martial Web Studios</a>, a Martial Systems LLC studio. Rory Wexmoth is a fictional artist. Kettle Junction, the bands, the venues, the prices, the address and the phone number are made up too. Nothing here is for sale and the bag does not take payment.</p>
<p>All artwork and backgrounds on this site were drawn in code by Martial Web Studios for this demo. None of it is by, or copied from, a real artist.</p>
<p>&copy; 2026 Martial Systems LLC. All rights reserved.</p>
</div>
</div>
</footer>'''

PRELOAD = {
    "acid": '<link rel="preload" as="image" href="img/bg/acid-900.webp" media="(max-width: 800px)"><link rel="preload" as="image" href="img/bg/acid-1600.webp" media="(min-width: 801px)">',
}

def page(fname, title, desc, cur, body, head_extra="", scripts=""):
    full_title = title if fname == "index.html" else f"{title} | {NAME}"
    canon = BASE_URL + ("" if fname == "index.html" else fname)
    robots = '<meta name="robots" content="noindex">\n' if fname == "404.html" else ""
    doc = f'''<!doctype html>
<!-- Copyright (c) 2026 Martial Systems LLC. All rights reserved. Demo site by Martial Web Studios. -->
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{full_title}</title>
<meta name="description" content="{esc(desc)}">
{robots}<link rel="canonical" href="{canon}">
<meta name="theme-color" content="#160f1c">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preload" href="fonts/shrikhand.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>
{head_extra}<link rel="stylesheet" href="style.css">
</head>
<body>
{header(cur)}
<main id="main">
{body}
</main>
{FOOTER}
<script src="site.js" defer></script>
<script src="same-page.js" defer></script>
<script src="scroll-nav.js" defer></script>
{scripts}</body>
</html>
'''
    with open(os.path.join(ROOT, fname), "w") as f:
        f.write(doc)

_rip_n = [0]
def rip(cls="", top="var(--night)"):
    """A torn paper strip between bands. Purely decorative, so the layout check skips it."""
    r = random.Random(_rip_n[0]); _rip_n[0] += 1
    pts = ["0% 0%"]; x = 0.0
    while x < 100:
        x = min(100, x + r.uniform(1.2, 3.5)); pts.append(f"{x:.1f}% {r.uniform(0, 45):.0f}%")
    x = 100.0; pts.append("100% 100%")
    while x > 0:
        x = max(0, x - r.uniform(1.2, 3.5)); pts.append(f"{x:.1f}% {r.uniform(55, 100):.0f}%")
    return f'<div class="rip {cls}" style="clip-path: polygon({", ".join(pts)})" aria-hidden="true" data-layout-ignore></div>'

def card(slug, sizes="(max-width: 520px) 92vw, (max-width: 1000px) 46vw, 300px"):
    s, title, grp, price, medium, size, ed, pg, line, alt = ITEM[slug]
    t = f'<a href="{pg}">{esc(title)}</a>' if pg else esc(title)
    pr = f'<span class="price{" price--sold" if price == 0 else ""}">{money(price)}</span>'
    btn = (f'<p class="add"><button type="button" disabled>Sold, sorry</button></p>' if price == 0 else
           f'<p class="add"><button type="button" data-add="{esc(title)}">Add to bag</button></p>')
    return (f'<li class="card">{art(slug, sizes)}<div class="card__body"><div class="card__text"><h3>{t}</h3>'
            f'<p class="meta">{esc(line)}</p></div>{pr}</div>{btn}</li>')

def facts(rows):
    return '<dl class="facts">' + "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in rows) + "</dl>"

def table(head, rows, caption="", stack=True):
    th = "".join(f'<th scope="col"{" class=num" if h.startswith("~") else ""}>{h.lstrip("~")}</th>' for h in head)
    body = []
    for r_ in rows:
        cells = []
        for i, (h, v) in enumerate(zip(head, r_)):
            lab = esc(html.unescape(h.lstrip("~")))
            num = ' class="num"' if h.startswith("~") else ""
            cells.append(f'<th scope="row">{v}</th>' if i == 0 else f'<td data-th="{lab}"{num}>{v}</td>')
        body.append("<tr>" + "".join(cells) + "</tr>")
    cap = f"<caption>{caption}</caption>" if caption else ""
    return f'<div class="table-wrap"><table class="{"stack" if stack else ""}">{cap}<thead><tr>{th}</tr></thead><tbody>{"".join(body)}</tbody></table></div>'

def split(kicker, h2, intro, hid=None, tag="h2"):
    idattr = f' id="{hid}"' if hid else ""
    return (f'<div class="split-head" data-split-head><div class="split-head__title"><p class="kicker">{kicker}</p>'
            f'<{tag}{idattr}>{h2}</{tag}></div><p class="split-head__intro">{intro}</p></div>')

# ================= pages =================
def build_home():
    new4 = "".join(card(s) for s in ("lake-effect-kraken", "sludge-bingo", "hot-dog-eclipse", "possum-saint"))
    bins = ""
    for gid, label, sub, img in [("originals", "Originals", "Paintings, one of each", "coke-oven-lullaby"), ("prints", "Prints", "Screenprints and risos", "tollroad-wormhole"),
                                 ("posters", "Gig posters", "Leftovers from shows", "fen-witch"), ("stickers", "Stickers &amp; patches", "Pocket-sized bad ideas", "sticker-pack")]:
        bins += (f'<li class="bin"><a href="shop.html#{gid}">'
                 f'<img src="img/art/{img}-400.webp" width="400" height="500" alt="" loading="lazy" decoding="async">'
                 f'<span>{label}<small>{sub}</small></span></a></li>')
    body = f'''<section class="band band--acid hero" aria-labelledby="hero-h">
<div class="container grid">
<div class="span-7 panel panel--ink">
<p class="kicker">Paintings, prints and bad ideas</p>
<h1 id="hero-h">Weird art for walls that have seen things.</h1>
<p class="lede">I'm Rory Wexmoth. I paint moths with crowns, possums with halos and steel mills having feelings, then print them by hand in the back of a dead tire shop in Kettle Junction, Indiana.</p>
<div class="actions"><a class="button" href="shop.html">Dig through the shop</a><a class="button button--ghost" href="commissions.html">Commission a monster</a></div>
</div>
<figure class="span-5 hero-art rel" style="margin:0">
<!-- decorative sticker hangs off the frame corner on purpose --><span class="sticker sticker--tr" aria-hidden="true" data-layout-ignore>Still wet<br>(not really)</span>
<a href="moth-pope.html" aria-label="The Moth Pope of Kettle Junction, original painting">{art("moth-pope", "(max-width: 900px) 92vw, 480px", eager=True, high=True)}</a>
<figcaption>The Moth Pope of Kettle Junction. Acrylic, 24 × 30 in. $1,450</figcaption>
</figure>
</div>
</section>
{rip()}
<section class="band band--night" aria-labelledby="new-h">
<div class="container">
<div class="panel panel--yolk" style="margin-bottom:var(--space-6)">
{split("New this month", "Fresh off the drying rack", "Four things that came out of the studio since Halloween. The prints are signed in pencil, which I am told is the classy way.", "new-h")}
</div>
<ul class="cards">{new4}</ul>
</div>
</section>
{rip("rip--yolk")}
<section class="band band--checkmelt" aria-labelledby="bins-h">
<div class="container">
<div class="panel" style="margin-bottom:var(--space-6)">
{split("The shop", "Dig through the bins", "Everything is sorted the way it is at a record store: badly, but with love. Pick a bin.", "bins-h")}
</div>
<ul class="bins">{bins}</ul>
</div>
</section>
{rip()}
<section class="band band--tentacles" aria-labelledby="com-h">
<div class="container grid">
<figure class="span-5 framed">{art("good-boy-tarot", "(max-width: 900px) 92vw, 480px", alt="Commission sample: a basset hound in a teal wizard hat with yellow stars, painted as a tarot card titled XXI The Good Boy.")}<figcaption>Commission for a guy named Dale. His dog Biscuit, as the tarot card he deserves.</figcaption></figure>
<div class="span-7 panel">
<p class="kicker">Commissions</p>
<h2 id="com-h">Your dog, your band, your weird uncle, painted like a legend.</h2>
<p>I take about six commissions a season: pet portraits as tarot cards, gig posters, album covers, shop signs and the occasional cursed family crest. You get a sketch first. Nothing gets painted until you say it's right.</p>
<ul class="zap"><li>Tarot-card pet portraits from $450</li><li>Gig posters from $350, printing extra</li><li>50% deposit, sketch in about two weeks</li><li>Booking spring 2027 right now</li></ul>
<div class="actions"><a class="button" href="commissions.html">How commissions work</a><a class="button button--ghost" href="contact.html">Ask about yours</a></div>
</div>
</div>
</section>
{rip("rip--pink")}
<section class="band band--flames" aria-labelledby="shows-h">
<div class="container">
<div class="panel panel--ink" style="margin-bottom:var(--space-6)">
{split("Shows and markets", "Come see it in person", "I'm the table with the possum flag. Bring cash for stickers, cards are fine for the big stuff.", "shows-h")}
</div>
<ul class="shows">
{show_li("Dec", "12", "Sat", "Krampus Night Market", "VFW Post 6013 hall, Kettle Junction. 4 to 10 pm. Table 14, by the pierogi.", "Holiday prints, the new sticker pack, and one painting I'm nervous about.")}
{show_li("Jan", "23", "Sat", "Lake Effect: solo show opening", "The Bait Shop Annex, Kettle Junction. 6 to 10 pm. Free, all ages.", "Twelve new paintings and the full Lake Effect print run.")}
</ul>
<div class="actions"><a class="button" href="shows.html">All shows and markets</a></div>
</div>
</section>
{rip()}
<section class="band band--burst" aria-labelledby="about-h">
<div class="container grid">
<div class="span-7 panel">
<p class="kicker">About the artist</p>
<h2 id="about-h">Raised by the Region. Allergic to beige.</h2>
<p>I grew up between a refinery and a bowling alley, which explains most of this. I've been making posters for basement shows since I was fifteen and painting full time since 2019, when the tire shop closed and the landlord said I could keep the back room if I fixed the roof. I did not fix the roof.</p>
<div class="actions"><a class="button" href="about.html">The whole story</a></div>
</div>
<figure class="span-5 framed">{art("self-portrait", "(max-width: 900px) 92vw, 480px", alt="Self-portrait: a figure in blue overalls and a grey welding mask with moth antennae and teal moth wings, holding a paintbrush, on yellow and pink rays.")}<figcaption>Self-portrait. I don't do photos.</figcaption></figure>
</div>
</section>'''
    page("index.html", "Rory Wexmoth | Paintings, prints and bad ideas from Kettle Junction, Indiana",
         "Original paintings, hand-pulled screenprints, gig posters and stickers by Rory Wexmoth, a (fictional) artist in Kettle Junction, Indiana. Commissions open for spring 2027.",
         "index.html", body, PRELOAD["acid"])

def show_li(mon, day, dow, title, where, bring, hid=None):
    idattr = f' id="{hid}"' if hid else ""
    return (f'<li class="show"><p class="show__date">{dow}<b>{day}</b>{mon}</p><div class="show__body"><h3{idattr}>{title}</h3>'
            f'<p>{where}</p><p class="small"><strong>Bringing:</strong> {bring}</p></div></li>')

def build_shop():
    groups = ""
    for gid, label, blurb in GROUPS:
        items = "".join(card(i[0]) for i in ITEMS if i[2] == gid)
        groups += (f'<section class="shop-group" data-group="{gid}" aria-labelledby="{gid}"><div class="group-head"><h2 id="{gid}">{label}</h2><p>{blurb}</p></div>'
                   f'<ul class="cards">{items}</ul></section>')
    filt = '<li><button type="button" aria-pressed="true" data-filter="all">All of it</button></li>' + "".join(
        f'<li><button type="button" aria-pressed="false" data-filter="{g}">{l.replace("&", "&amp;")}</button></li>' for g, l, _ in GROUPS)
    body = f'''<section class="band band--checkmelt band--tall" aria-labelledby="shop-h">
<div class="container">
<div class="panel" style="margin-bottom:var(--space-6)">
<p class="kicker">The shop</p>
<h1 id="shop-h">The bins</h1>
<p class="lede">Twelve things, give or take. Originals are one of one. Prints are signed, numbered and pulled by me, usually while a podcast about shipwrecks plays too loud.</p>
<p class="small">Prices include the mailer. Shipping is a flat $8 in the US for prints, posters and stickers, and quoted for originals. <a href="faq.html#shipping">Shipping details</a>.</p>
</div>
<div class="panel panel--ink" style="margin-bottom:var(--space-6)">
<p class="kicker" id="filter-label">Only show me</p>
<ul class="filter" aria-labelledby="filter-label">{filt}</ul>
<p class="small" data-filter-status aria-live="polite">Showing all 12 pieces.</p>
</div>
{groups}
</div>
</section>'''
    page("shop.html", "Shop: originals, prints, gig posters and stickers",
         "Shop Rory Wexmoth's original paintings, screenprints, risograph prints, gig posters, stickers and patches. Demo store, nothing is charged.",
         "shop.html", body)

def product(slug, fname, crumb, story, rows, opts, more, extra=""):
    s, title, grp, price, medium, size, ed, pg, line, alt = ITEM[slug]
    gl = dict((g, l) for g, l, _ in GROUPS)[grp]
    opt_html = ""
    if opts:
        opt_html = '<fieldset class="opts"><legend>Pick one</legend>' + "".join(
            f'<label><input type="radio" name="opt" value="{esc(v)}"{" checked" if i == 0 else ""}> {v}</label>' for i, v in enumerate(opts)) + "</fieldset>"
    more_cards = "".join(card(m) for m in more)
    body = f'''<section class="band band--acid" aria-labelledby="piece-h">
<div class="container grid">
<div class="span-7"><div class="piece-img">{art(slug, "(max-width: 900px) 92vw, 700px", eager=True, high=True, w=1200)}</div></div>
<div class="span-5 panel">
<p class="crumbs"><a href="shop.html">Shop</a> / <a href="shop.html#{grp}">{gl.replace("&", "&amp;")}</a></p>
<h1 id="piece-h" style="font-size:clamp(2.2rem,4.4vw,3.6rem)">{esc(title)}</h1>
<p class="big-price">{money(price)}</p>
{facts(rows)}
<form class="buy" data-buy="{esc(title)}">
{opt_html}
<button class="button add-btn" type="submit">Add to bag</button>
<p class="status" role="status"></p>
<p class="note">Demo shop. The bag only counts; nothing is charged, saved or sent.</p>
</form>
</div>
</div>
</section>
{rip()}
<section class="band band--night" aria-labelledby="story-h">
<div class="container grid">
<div class="span-7 panel">
<p class="kicker">The story</p>
<h2 id="story-h">How this one happened</h2>
{story}
</div>
<div class="span-5 panel panel--ink">
<p class="kicker">Shipping</p>
<h2 id="ship-h" style="font-size:clamp(1.7rem,3vw,2.3rem)">Getting it to you</h2>
{extra}
<p><a href="faq.html#shipping">Shipping</a> · <a href="faq.html#returns">Returns</a></p>
</div>
</div>
</section>
{rip("rip--yolk")}
<section class="band band--skulls" aria-labelledby="more-h">
<div class="container">
<div class="group-head"><h2 id="more-h">More from the bins</h2><p>Things that hang out well with this one.</p></div>
<ul class="cards cards--3">{more_cards}</ul>
</div>
</section>'''
    page(fname, f"{title} ({crumb})", f"{title} by Rory Wexmoth: {line}. {money(price)}.", "", body)

def build_products():
    product("moth-pope", "moth-pope.html", "original painting",
        '''<p>There's a moth that lives on the porch light outside my studio. It's been there since August, which is not how moths work. I started calling it the Pope because it never moves and everyone else on the porch seems to answer to it.</p>
<p>This is him at full size, crowned, haloed, and blessing the coke plant across the tracks. The mill windows are each a single dab of cadmium yellow, 46 of them, I counted twice. The halo rings are masked and sprayed, the wings are brushed in about nine thin coats so the red glows instead of sitting there.</p>
<p>Painted on a cradled birch panel with a 1.5 in deep side, edges painted black, wired and ready to hang. You don't need a frame. You might need a priest.</p>''',
        [("Medium", "Acrylic on cradled birch panel"), ("Size", "24 × 30 × 1.5 in"), ("Edition", "Original, one of one"), ("Year", "2026"),
         ("Signed", "Front lower right and on the back, with the moth's name"), ("Hanging", "Wired, ready to hang. No frame needed"), ("Ships", "Crated, insured, in 5 to 7 business days")],
        ["Pick up at the studio in Kettle Junction (free)", "Ship crated in the US (quoted, usually $85 to $140)"],
        ["coke-oven-lullaby", "possum-saint", "sticker-pack"],
        '''<ul class="zap"><li>Crated in foam and corrugated, insured for the full price</li><li>Ships in 5 to 7 business days, tracking emailed</li><li>Free pickup at the studio on first Saturdays</li><li>14 days to change your mind once it arrives</li></ul>''')
    product("lake-effect-kraken", "lake-effect-kraken.html", "screenprint",
        '''<p>Every winter the lake dumps two feet of snow on us and acts like it didn't. I've always figured something under there is doing it on purpose. This is that something, grabbing at an ore boat while the lighthouse tries to look busy.</p>
<p>Four colours, four screens, pulled by hand one sheet at a time: halftone blue, yellow, fluorescent pink and black. The pink is a fluorescent ink, so it glows under a black light, which I discovered by accident at 2 am. Each sheet has small misregistration and ink shifts. That's the print, not a defect.</p>
<p>Printed on 100 lb cover stock with a deckled bottom edge. Signed, numbered and dated in pencil.</p>''',
        [("Medium", "4-colour screenprint, fluorescent pink"), ("Paper", "100 lb cover stock, bright white"), ("Size", "16 × 20 in, fits a standard frame"),
         ("Edition", "75, signed and numbered. 31 left"), ("Year", "2026"), ("Ships", "Flat between chipboard in 2 to 3 business days")],
        ["Unframed print, 16 × 20 in ($65)", "Framed in black wood, plexi front (+ $95)", "Artist proof with a test-print doodle on the back (+ $25)"],
        ["eyeball-orchard", "tollroad-wormhole", "hot-dog-eclipse"],
        '''<ul class="zap"><li>Ships flat between chipboard in a rigid mailer</li><li>Flat $8 shipping in the US, framed prints $24</li><li>Out the door in 2 to 3 business days</li><li>30-day returns if it's in the condition it left in</li></ul>''')
    product("sludge-bingo", "sludge-bingo.html", "gig poster",
        '''<p>Knotty Pine Lanes does a bingo night every second Saturday and in March they let three bands play during it. The bands were loud, the bingo caller was louder, and someone won $40 and a ham.</p>
<p>The poster is three riso drums: teal, fluorescent pink and black, plus a yellow pass for the ball. I hand-lettered the title with a drippy brush and then made it worse on purpose. We stapled about sixty around town. These are the twenty that didn't go on a telephone pole.</p>
<p>Unsigned unless you ask, then signed with a little skull. Ask.</p>''',
        [("Medium", "3-colour risograph, plus a yellow pass"), ("Paper", "70 lb uncoated, soy ink"), ("Size", "16 × 20 in"), ("Edition", "80 printed, about 20 left"),
         ("Show", "Sat March 13, Knotty Pine Lanes, Kettle Junction"), ("Ships", "Rolled in a tube or flat with other prints")],
        ["Unsigned poster ($30)", "Signed with a skull ($30, same price, I just like doing it)"],
        ["fen-witch", "sticker-pack", "possum-patch"],
        '''<ul class="zap"><li>Rolled in a sturdy tube, or flat if you order prints too</li><li>Flat $8 shipping in the US</li><li>Out the door in 2 to 3 business days</li><li>30-day returns, unhung and uncreased</li></ul>''')

def build_commissions():
    rows = [
        ["Tarot-card pet portrait", "Acrylic on panel, 11 × 14 in. Your animal as the card it was born to be", "$450", "6 to 8 weeks"],
        ["Human tarot card", "Same thing, but a person. Exes cost double", "$550", "6 to 8 weeks"],
        ["Gig poster design", "Lettering, art and a print-ready file. I can riso the run too", "$350", "3 to 4 weeks"],
        ["Album or demo cover", "Square art, 3000 px file plus a small print for you", "$600", "4 to 6 weeks"],
        ["Shop sign or patch design", "Logo-ish art for your bar, shop, team or bowling league", "$400", "4 weeks"],
        ["Big painting", "Up to 24 × 30 in, anything within reason", "$1,600", "10 to 12 weeks"],
    ]
    body = f'''<section class="band band--tentacles" aria-labelledby="com-h">
<div class="container grid">
<div class="span-7 panel">
<p class="kicker">Commissions</p>
<h1 id="com-h">Commissions</h1>
<p class="lede">I paint your thing in my style. Not in someone else's style, not "but make it look like a photo," not a logo for a coin with a dog on it. If that's a yes, keep reading.</p>
<p>I take about six commissions a season so the shop doesn't starve. Right now I'm booking work that starts in <strong>March 2027</strong>.</p>
<ul class="toc"><li><a href="#process">Process</a></li><li><a href="#rates">Rates</a></li><li><a href="#turnaround">Turnaround</a></li><li><a href="#deposit">Deposit</a></li></ul>
</div>
<figure class="span-5 framed">{art("good-boy-tarot", "(max-width: 900px) 92vw, 480px", eager=True, alt="Commission sample: a basset hound in a teal wizard hat with yellow stars, painted as a tarot card titled XXI The Good Boy.")}<figcaption>Biscuit the basset, commissioned by Dale. Acrylic, 11 × 14 in.</figcaption></figure>
</div>
</section>
{rip()}
<section class="band band--night">
<div class="container">
<div class="panel panel--yolk" style="margin-bottom:var(--space-6)">
{split("Step by step", "Process", "Five steps. You'll see a sketch before any paint goes down, and you can stop after the sketch if it's not for you.", "process")}
</div>
<ol class="steps">
<li><div><h3>You tell me about it</h3><p>Use the <a href="contact.html">inquiry form</a>. Send photos, the vibe, the size, the deadline, and how much you want to spend. Photos of pets from their eye level help a lot.</p></div></li>
<li><div><h3>I send a quote</h3><p>Within a week, a fixed price and a start date. No surprise fees. If I'm the wrong person for it I'll say so and try to point you at someone better.</p></div></li>
<li><div><h3>Deposit and sketch</h3><p>Half up front holds your spot. About two weeks later you get a pencil sketch and a colour rough. Two rounds of changes are included.</p></div></li>
<li><div><h3>I paint it</h3><p>I send one progress photo halfway. No more changes to the drawing at this point, but I'll take notes on colour.</p></div></li>
<li><div><h3>Final payment and delivery</h3><p>You see the finished piece before you pay the rest. Then it ships insured, or you pick it up and I'll show you the porch moth.</p></div></li>
</ol>
</div>
</section>
{rip("rip--yolk")}
<section class="band band--checkmelt">
<div class="container">
<div class="panel" style="margin-bottom:var(--space-6)">
{split("What it costs", "Rates", "Starting prices. Big, complicated or extremely haunted things cost more, and I'll tell you exactly how much before you pay anything.", "rates")}
</div>
<div class="panel" style="padding:0">{table(["Commission", "What you get", "~From", "Turnaround"], rows)}</div>
</div>
</section>
{rip()}
<section class="band band--night">
<div class="container grid">
<div class="span-6 panel panel--ink">
<p class="kicker">Timing</p>
<h2 id="turnaround">Turnaround</h2>
<p>Most pieces take 6 to 8 weeks from deposit to done. Gig posters are faster. If you have a hard date, like a birthday, a gig or a funeral, put it on the form and I'll tell you honestly if I can hit it.</p>
<p>Rush jobs under three weeks are +40%, and only if the schedule has a hole in it.</p>
</div>
<div class="span-6 panel">
<p class="kicker">Money</p>
<h2 id="deposit">Deposit</h2>
<p>50% to start, 50% when it's done and you've seen it. The deposit is refundable until you approve the sketch. After that it pays for the time I've already spent, so it isn't.</p>
<p>I take card, Venmo or cash at the studio. On a live site this would link to a secure invoice. On this demo it doesn't.</p>
</div>
<div class="span-12 panel panel--yolk">
<p class="kicker">Hard pass</p>
<h2 id="wont">What I won't paint</h2>
<ul class="zap"><li>Copies of another artist's work or style</li><li>Anything for crypto, NFTs or "brand ambassadors"</li><li>Real people who didn't agree to it</li><li>Clowns. I'm sorry. I have tried.</li></ul>
<div class="actions"><a class="button" href="contact.html">Start an inquiry</a></div>
</div>
</div>
</section>'''
    page("commissions.html", "Commissions: process, rates and turnaround",
         "Commission Rory Wexmoth: tarot-card pet portraits, gig posters, album covers and big paintings. Process, rates from $350, 6 to 8 week turnaround, 50% deposit.",
         "commissions.html", body)

def build_shows():
    body = f'''<section class="band band--flames" aria-labelledby="shows-h">
<div class="container grid">
<div class="span-7 panel panel--ink">
<p class="kicker">Shows and markets</p>
<h1 id="shows-h">Shows</h1>
<p class="lede">Where I'll be with a folding table, a possum flag and too many prints. Times are local, Central.</p>
</div>
</div>
</section>
{rip()}
<section class="band band--night" aria-label="Show dates">
<div class="container">
<div class="group-head"><h2 id="upcoming" data-link-target="Upcoming shows, Where I'll be next">Upcoming</h2><p>Winter and spring 2026 to 2027.</p></div>
<ul class="shows">
{show_li("Dec 2026", "12", "Sat", "Krampus Night Market", "VFW Post 6013 hall, 220 Depot St, Kettle Junction. 4 to 10 pm. Table 14, by the pierogi.", "Holiday prints, the new sticker pack, mini paintings under $100.")}
{show_li("Dec 2026", "19", "Sat", "Studio open house and print sale", "The studio, back door of 1414 Slagline Ave. Noon to 6 pm. Hot cider, cold studio.", "Seconds bin: misprints at $10. Also coffee.")}
{show_li("Jan 2027", "23", "Sat", "Lake Effect: solo show opening", "The Bait Shop Annex gallery, 9 Harbor Rd, Kettle Junction. 6 to 10 pm, free, all ages. Up through Feb 28.", "Twelve new paintings and the full Lake Effect print run.")}
{show_li("Feb 2027", "20", "Sat", "Smudge Fest zine and print fair", "The Old Armory, Port Gristle, IN. 11 am to 6 pm, both days. Table B9.", "Riso prints, zines, and a live poster pull at 2 pm.")}
{show_li("Mar 2027", "13", "Sat", "Sludge Bingo poster night", "Knotty Pine Lanes, Kettle Junction. Doors at 7. $8, bingo cards $1.", "Leftover Sludge Bingo posters, signed with a skull.")}
</ul>
<div class="group-head" style="margin-top:var(--space-8)"><h2 id="past">Past shows</h2><p>Proof I leave the house.</p></div>
<div class="panel">
{table(["Date", "Show", "Where"], [
    ["Oct 30, 2026", "Fen Witch record release, poster and merch table", "The Bait Shop Annex"],
    ["Sep 19, 2026", "Rust Moon Art Walk", "Downtown Kettle Junction"],
    ["Aug 8, 2026", "Group show: Things That Glow", "Lantern Room Gallery, Port Gristle"],
    ["May 2, 2026", "Spring Smudge Fest", "The Old Armory, Port Gristle"],
])}
<p class="small" style="margin-top:var(--space-4)">Want me at your market or in your bar? <a href="contact.html">Get in touch</a>.</p>
</div>
</div>
</section>'''
    page("shows.html", "Shows and markets", "Upcoming art markets, gallery shows and poster nights with Rory Wexmoth in and around Kettle Junction, Indiana.", "shows.html", body)

def build_about():
    body = f'''<section class="band band--burst" aria-labelledby="about-h">
<div class="container grid">
<div class="span-7 panel">
<p class="kicker">About</p>
<h1 id="about-h" data-link-target="About Rory, The whole story">About Rory</h1>
<p class="lede">Painter, printer, poster person. Kettle Junction, Indiana, a town that smells like toast when the wind comes off the cereal plant and like pennies when it doesn't.</p>
<p>I grew up between a refinery and a bowling alley, and I think you can see both in everything I make: the smokestacks, the neon, the guy at lane 9 who looked like a lizard. I started making flyers for basement shows at fifteen with a photocopier at the library that was not meant for that. I went to art school for a year and a half and left with a lot of debt and one good screen.</p>
<p>Since 2019 I've worked out of the back room of a closed tire shop on Slagline Avenue. There's a riso machine named Doris, a four-colour press I call the Octopus, a space heater that scares me, and a moth on the porch light who I'm fairly sure is in charge.</p>
</div>
<figure class="span-5 framed">{art("self-portrait", "(max-width: 900px) 92vw, 480px", eager=True, high=True, alt="Self-portrait: a figure in blue overalls and a grey welding mask with moth antennae and teal moth wings, holding a paintbrush, on yellow and pink rays.")}<figcaption>Self-portrait, acrylic, 2025. Yes, the mask stays on.</figcaption></figure>
</div>
</section>
{rip()}
<section class="band band--night">
<div class="container grid">
<div class="span-6 panel panel--ink">
<p class="kicker">How I work</p>
<h2 id="process">The process</h2>
<p>Everything starts as a pencil drawing on cheap paper. Paintings go onto birch panel in thin layers of acrylic and gouache, flat colour first, linework last. Prints get separated by hand into one layer per ink, then pulled one colour at a time.</p>
<p>The misregistration, the grain and the ink that doesn't quite cover are on purpose. If you want something perfect, a printer at an office store will make you one for $4.</p>
</div>
<div class="span-6 panel">
<p class="kicker">Stuff</p>
<h2 id="tools">What's in the studio</h2>
<ul class="zap"><li>Doris, a second-hand risograph with a fluorescent pink drum and opinions</li><li>The Octopus, a 4-station screenprinting press bought from a closing T-shirt shop</li><li>Acrylics, gouache, too many brushes called "the good one"</li><li>A flat file full of misprints that become sticker backs</li><li>One shop vac, haunted</li></ul>
</div>
</div>
</section>
{rip("rip--yolk")}
<section class="band band--wormhole">
<div class="container">
<div class="panel">
<p class="kicker">The fine print</p>
<h2 id="credits">Art and font credits</h2>
<p>Rory Wexmoth is a fictional artist made up for a <a href="https://martialwebstudios.com/">Martial Web Studios</a> demo. Every painting, print, poster, sticker, background and the self-portrait on this site was drawn in code by Martial Web Studios: shapes written by hand, then printed onto digital paper with ink layers, halftone dots, grain and a little misregistration. No photos, no stock art, and nothing copied from a real artist.</p>
<p>Fonts: <strong>Shrikhand</strong> by Jonny Pinhorn, <strong>Bungee</strong> by David Jonathan Ross and <strong>Archivo</strong> by Omnibus-Type, all under the SIL Open Font License 1.1 and served from this site. Some artwork lettering also uses <strong>Rubik Wet Paint</strong> (Rubik Filtered Project) and <strong>Pirata One</strong> (Rodrigo Fuenzalida and Nicolas Massi), also OFL 1.1.</p>
<p>The bands, venues, towns and prices are made up. If one turns out to be real, that's a coincidence, and they should call me.</p>
</div>
</div>
</section>'''
    page("about.html", "About the artist", "About Rory Wexmoth, a (fictional) painter and printmaker working out of an old tire shop in Kettle Junction, Indiana.", "about.html", body)

def build_faq():
    body = f'''<section class="band band--wormhole band--tall" aria-labelledby="faq-h">
<div class="container">
<div class="panel" style="margin-bottom:var(--space-6)">
<p class="kicker">Shipping and FAQ</p>
<h1 id="faq-h">Shipping &amp; FAQ</h1>
<p class="lede">How stuff gets to you, how it comes back if it has to, and the questions people ask at my table.</p>
<ul class="toc"><li><a href="#shipping">Shipping</a></li><li><a href="#returns">Returns</a></li><li><a href="#paper">Prints and paper</a></li><li><a href="#framing">Originals and framing</a></li><li><a href="#questions">Other questions</a></li></ul>
</div>
<div class="grid">
<div class="span-6 panel">
<h2 id="shipping">Shipping</h2>
{table(["What", "How it ships", "~US cost"], [
    ["Stickers and patches", "Rigid envelope, USPS First-Class", "$4"],
    ["Prints and posters", "Flat between chipboard, or rolled in a tube", "$8"],
    ["Framed prints", "Boxed with corner guards", "$24"],
    ["Originals", "Crated, insured, signature on delivery", "Quoted"],
])}
<p style="margin-top:var(--space-4)">Orders go out Tuesdays and Fridays. You get tracking by email. Canada and the UK are $22 for prints; elsewhere, ask first. Customs fees are on the buyer, sorry, I don't make the rules.</p>
</div>
<div class="span-6 panel panel--ink">
<h2 id="returns">Returns</h2>
<ul class="zap"><li><strong>Prints, posters, stickers:</strong> 30 days. Send it back unhung and uncreased and I refund the price. Return postage is on you.</li><li><strong>Originals:</strong> 14 days from delivery. Same deal, and it has to come back in the crate it came in.</li><li><strong>Damaged in the mail:</strong> send a photo within 3 days and I'll reprint or refund, your choice. Keep the box.</li><li><strong>Commissions:</strong> no returns once you approve the sketch. See <a href="commissions.html#deposit">deposits</a>.</li></ul>
</div>
<div class="span-6 panel panel--yolk">
<h2 id="paper">Prints and paper</h2>
<div class="qa"><h3>Screenprint or riso?</h3><p>Screenprints are thick ink pushed through a mesh screen; they're bold and slightly raised. Risos come off Doris, a stencil duplicator with soy ink; they're softer and grainier. Both are pulled by hand, one colour per pass.</p></div>
<div class="qa"><h3>Why doesn't every print line up perfectly?</h3><p>Because each colour goes through separately and paper moves. A hair of misregistration is how you know a person made it.</p></div>
<div class="qa"><h3>Will the colours fade?</h3><p>Not for a long time if it's out of direct sun. The fluorescent pinks fade first. Frame behind UV glass if it hangs near a window.</p></div>
</div>
<div class="span-6 panel">
<h2 id="framing">Originals and framing</h2>
<div class="qa"><h3>Do paintings come framed?</h3><p>Panels come with painted edges and a hanging wire, so they're ready as is. Canvas pieces too. If you want a frame, I use a shop two towns over and can quote it.</p></div>
<div class="qa"><h3>Can I see an original first?</h3><p>Yes. Come to a first-Saturday open studio or one of the <a href="shows.html#upcoming">upcoming shows</a>, or email and we'll find a time.</p></div>
<div class="qa"><h3>Payment plans?</h3><p>For originals over $500, three monthly payments, no interest. The piece ships after the last one.</p></div>
</div>
<div class="span-12 panel panel--ink">
<h2 id="questions">Other questions</h2>
<div class="grid">
<div class="span-6"><div class="qa"><h3>Do you do wholesale?</h3><p>Stickers and patches, yes, to shops I've actually been in. Prints, not really.</p></div></div>
<div class="span-6"><div class="qa"><h3>Can I use your art for my band, shirt or tattoo?</h3><p>Ask first. Usually yes for a tattoo of something you bought. A shirt is a license, and we talk money. <a href="contact.html">Contact me</a>.</p></div></div>
</div>
</div>
</div>
</div>
</section>'''
    page("faq.html", "Shipping, returns and FAQ", "Shipping costs, returns, print and paper questions, and framing for Rory Wexmoth's paintings, prints, posters and stickers.", "faq.html", body)

def build_contact():
    body = f'''<section class="band band--skulls" aria-labelledby="contact-h">
<div class="container grid">
<div class="span-7 panel">
<p class="kicker">Contact</p>
<h1 id="contact-h" data-link-target="Write to Rory, Contact, Inquiry form, Start an inquiry, Get in touch, Ask about yours">Write to Rory</h1>
<p class="lede">Commission ideas, order questions, show invites, complaints about the moth. I answer within three business days, usually at night.</p>
<form id="inquiry-form" class="form" novalidate>
<div><label for="f-name">Your name</label><input id="f-name" name="name" autocomplete="name" required></div>
<div><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
<div><label for="f-about">What's it about</label><select id="f-about" name="about"><option>A commission</option><option>An order I placed</option><option>A show or market</option><option>Something else</option></select></div>
<div><label for="f-budget">Budget (for commissions)</label><select id="f-budget" name="budget"><option>Not sure yet</option><option>Under $400</option><option>$400 to $800</option><option>$800 to $1,500</option><option>Over $1,500</option></select></div>
<div><label for="f-date">Need it by</label><input id="f-date" name="date" type="date"></div>
<div><label for="f-size">Size, if you know</label><input id="f-size" name="size" placeholder="11 × 14 in, poster, square..."></div>
<div class="full"><label for="f-msg">Tell me everything</label><textarea id="f-msg" name="message" placeholder="Who or what, the vibe, colours you love or hate, links to photos."></textarea></div>
<div class="full"><button class="button" type="submit">Send it</button><p id="form-status" class="status" role="status" aria-live="polite"></p>
<p class="note">Demo form. Pressing send does not send, store or upload anything.</p></div>
</form>
</div>
<div class="span-5">
<div class="panel panel--ink">
<p class="kicker">Studio</p>
<h2 id="studio" style="font-size:clamp(1.7rem,3vw,2.3rem)">Come by the studio</h2>
<p>{ADDR}</p>
<p>Open first Saturdays, noon to 5, or by appointment. Park by the dumpster, not in front of the barber.</p>
<p><a href="tel:{TEL}">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
</div>
<div class="panel panel--yolk">
<p class="kicker">Before you write</p>
<h2 id="before" style="font-size:clamp(1.7rem,3vw,2.3rem)">Quick answers</h2>
<ul class="zap"><li><a href="commissions.html#rates">Commission rates</a></li><li><a href="faq.html#shipping">Shipping costs</a></li><li><a href="faq.html#returns">Returns</a></li><li><a href="shows.html#upcoming">Where I'll be next</a></li></ul>
</div>
</div>
</div>
</section>'''
    page("contact.html", "Contact and commission inquiries", "Ask Rory Wexmoth about a commission, an order or a show. Demo inquiry form, nothing is sent.", "contact.html", body)

def build_404():
    body = '''<section class="band band--wormhole" aria-labelledby="nf-h">
<div class="container">
<div class="panel panel--ink" style="max-width:44rem">
<p class="kicker">Error 404</p>
<h1 id="nf-h" style="color:var(--yolk)">You took Exit 13½.</h1>
<p class="lede">There's nothing at this address. Maybe there never was. Maybe it got sold at a market.</p>
<div class="actions"><a class="button" href="index.html">Back to the start</a><a class="button button--ghost" href="shop.html">Go to the shop</a></div>
</div>
</div>
</section>'''
    page("404.html", "Page not found", "This page does not exist.", "", body)

def build_misc():
    urls = ["", "shop.html", "moth-pope.html", "lake-effect-kraken.html", "sludge-bingo.html", "commissions.html", "shows.html", "about.html", "faq.html", "contact.html"]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{BASE_URL}{u}</loc></url>\n" for u in urls) + "</urlset>\n"
    open(os.path.join(ROOT, "sitemap.xml"), "w").write(sm)
    open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE_URL}sitemap.xml\n")
    fav = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 52 52"><rect width="52" height="52" fill="#160f1c"/>'
           '<g transform="translate(0 6)">' + MOTH_SVG.split(">", 1)[1].replace("</svg>", "") + "</g></svg>")
    open(os.path.join(ROOT, "favicon.svg"), "w").write(fav)

if __name__ == "__main__":
    build_home(); build_shop(); build_products(); build_commissions(); build_shows(); build_about(); build_faq(); build_contact(); build_404(); build_misc()
    print("built")
