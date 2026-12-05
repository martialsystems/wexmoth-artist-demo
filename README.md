# Rory Wexmoth: paintings, prints and bad ideas

Fictional artist shop demo for [Martial Web Studios](https://martialwebstudios.com/). Rory Wexmoth, Kettle Junction, the bands, venues, prices, address and phone number are made up. This is not a real artist and not a copy of any real artist's or brewery's site.

Live: https://martialsystems.github.io/wexmoth-artist-demo/

## What it is

A loud, gig-poster style shop for an independent painter and printmaker: full-bleed psychedelic backgrounds, clashing inks, chunky display type and copy in the artist's own voice. The noise stays in the backgrounds. Every line of text sits on a solid panel, so it reads like a working store: prices, sizes, editions, shipping, returns, commission rates and dates are all on the page.

| Page | File | What's on it |
|---|---|---|
| Home | `index.html` | Hero with a featured original, new work, shop bins, commissions teaser, next shows, about |
| Shop | `shop.html` | All 12 pieces in four groups (originals, prints, gig posters, stickers and patches) with a type filter and a pretend bag |
| Product pages | `moth-pope.html`, `lake-effect-kraken.html`, `sludge-bingo.html` | One original, one screenprint, one gig poster: medium, size, edition, options, price, story, shipping |
| Commissions | `commissions.html` | Five-step process, rates table, turnaround, deposit, what the artist won't paint |
| Shows | `shows.html` | Upcoming markets and gallery dates, past shows |
| About | `about.html` | Bio, process, studio gear, art and font credits |
| Shipping & FAQ | `faq.html` | Shipping costs, returns, print and paper questions, framing |
| Contact | `contact.html` | Commission and order inquiry form, studio details |
| Not found | `404.html` | Exit 13½ |

## Design rules this demo follows

- Fonts: Shrikhand for headings, Bungee for labels, nav and prices, Archivo for body text at 17px. All three are self-hosted WOFF2 subsets under the SIL Open Font License. No Inter, Poppins, Montserrat or Space Grotesk.
- Palette: night `#140d1a`, bone `#fff4d6`, hazard yellow `#ffd60a`, red `#d3121d`, plus fluorescent pink, acid lime, ultraviolet and teal in the art.
- Square corners, 4px black borders and hard offset shadows. No gradients on UI, no glass, no rounded cards, no icon tiles, no carousels, no scroll animations.
- Left-aligned hero with the text on a solid panel next to a featured painting, not a centered headline over a gradient.
- One 1240px container for the header, every section and the footer, from the Martial Systems site template.
- Copy is first person, specific and a little rude.

## How the art was made

Every painting, print, poster, sticker sheet, patch, background and the self-portrait was drawn in code for this demo. Nothing is a photo, stock image or another artist's work.

- `tools/shapes.py` is the drawing vocabulary: moths, possums, skulls, eyes, tentacles, flames, rays, drips, checkerboards and hatching, all written as SVG.
- `tools/ink.py` is the print engine. It rasterises each ink layer and prints it onto procedural paper the way a risograph or screenprint would: multiply-blended spot inks, a few pixels of misregistration, halftone dots, grain and uneven ink density. The "painted" originals use opaque layers with wobbling edges, brush streaks and canvas weave instead.
- `tools/pieces.py` composes the 13 artworks; `tools/bgs.py` makes the seven full-bleed backgrounds and the self-portrait. Lettering inside the art is converted to outlines from OFL fonts (Shrikhand, Bungee, Rubik Wet Paint, Pirata One).

## Build

```bash
pip install numpy scipy pillow cairosvg fonttools brotli
python3 tools/render.py    # draws every artwork into img/art/ (WebP at 400, 600, 800, 1200 px)
python3 tools/bgs.py       # draws the backgrounds into img/bg/ and the self-portrait
python3 tools/build.py     # writes every .html file, sitemap.xml, robots.txt and favicon.svg
```

`tools/shots.mjs` takes full-page screenshots of every page at 1440 and 390 px (needs `puppeteer-core` and Chrome).

The shop is pretend. "Add to bag" only raises a counter kept in your browser. The inquiry form shows a notice that this is a demo; there is no network request and nothing is stored.

## Hosting

GitHub Pages serves the site from the root of `main`. The repository is public only because free GitHub Pages hosting needs a public repository; the code and art are still proprietary (see `LICENSE`).

## Font licences

| Font | Used for | Licence |
|---|---|---|
| Shrikhand, Jonny Pinhorn | Headings, art lettering | SIL OFL 1.1 (`fonts/Shrikhand-OFL.txt`) |
| Bungee, David Jonathan Ross | Labels, nav, prices, art lettering | SIL OFL 1.1 (`fonts/Bungee-OFL.txt`) |
| Archivo, Omnibus-Type | Body text | SIL OFL 1.1 (`fonts/Archivo-OFL.txt`) |
| Rubik Wet Paint, Rubik Filtered Project | Art lettering only | SIL OFL 1.1 (`tools/fonts/RubikWetPaint-OFL.txt`) |
| Pirata One, Rodrigo Fuenzalida and Nicolas Massi | Art lettering only | SIL OFL 1.1 (`tools/fonts/PirataOne-OFL.txt`) |

Copyright (c) 2026 Martial Systems LLC. All rights reserved. See `LICENSE`.
