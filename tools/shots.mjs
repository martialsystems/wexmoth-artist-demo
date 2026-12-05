// Copyright (c) 2026 Martial Systems LLC. All rights reserved.
// node shots.mjs BASE OUTDIR  -> full-page screenshots of every page at 1440 and 390
import puppeteer from "puppeteer-core";
import fs from "fs";
const base = process.argv[2] || "https://martialsystems.github.io/wexmoth-artist-demo/"; const out = process.argv[3] || "screenshots";
fs.mkdirSync(out, { recursive: true });
const pages = ["index.html", "shop.html", "moth-pope.html", "lake-effect-kraken.html", "sludge-bingo.html", "commissions.html", "shows.html", "about.html", "faq.html", "contact.html", "404.html"];
const b = await puppeteer.launch({ executablePath: "/usr/bin/google-chrome", headless: "new", args: ["--no-sandbox"] });
for (const p of pages) for (const w of [1440, 390]) {
  const pg = await b.newPage(); await pg.setViewport({ width: w, height: 900, deviceScaleFactor: 1 });
  await pg.goto(base + p, { waitUntil: "networkidle0" });
  await pg.evaluate(async () => { for (let y = 0; y < document.documentElement.scrollHeight; y += 600) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 50)); }
    await Promise.all([...document.images].map(i => i.complete && i.naturalWidth ? 0 : new Promise(r => { i.onload = i.onerror = r; setTimeout(r, 5000) })));
    await document.fonts.ready; window.scrollTo(0, 0); await new Promise(r => setTimeout(r, 300)); });
  const info = await pg.evaluate(() => ({ sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth, broken: [...document.images].filter(i => i.complete && i.naturalWidth === 0).map(i => i.src) }));
  if (info.sw > info.cw || info.broken.length) console.log("ISSUE", p, w, JSON.stringify(info));
  await pg.screenshot({ path: `${out}/${p.replace(".html", "")}-${w}.png`, fullPage: true }); await pg.close();
}
await b.close(); console.log("shots done");
