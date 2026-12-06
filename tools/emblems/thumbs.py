"""Small pictures of the landmark drawings for the sheets in the list of countries (images/emblems/<code>.webp).
The drawings themselves (data/emblems/<code>.js) are SVG run through three filters; two hundred of those on one page
were slow to fetch (35 KB each) and slow to paint. Here each is painted once, in a real browser with the site's own
filters, and kept as a small transparent picture in the wash's own colour.
Run where a headless browser is at hand (not on the Mac): python3 thumbs.py <app_dir> [code ...]"""
import asyncio, os, re, sys, io
from playwright.async_api import async_playwright
from PIL import Image
APP = sys.argv[1]; only = sys.argv[2:]
BOX = (-70, -20, 290, 255)      # the part of the drawing's space kept: its 200 x 230 box and what runs past it
W = 290                          # css px for that width at twice the sheet's size (the sheet shows it 145 px wide)
html = open(os.path.join(APP, "index.html"), encoding="utf-8").read()
i = html.index('<svg width="0" height="0" style="position:absolute"'); filters = html[i:html.index("</svg>", i) + 6]
codes = sorted(f[:-3] for f in os.listdir(os.path.join(APP, "data/emblems")) if f.endswith(".js"))
if only: codes = [c for c in codes if c in only]
def drawing(c):
    s = open(os.path.join(APP, "data/emblems", c + ".js"), encoding="utf-8").read()
    return s[s.index("] = '") + 5:s.rindex("'")]
async def main():
    out = os.path.join(APP, "images/emblems"); os.makedirs(out, exist_ok=True); total = 0
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": W + 40, "height": 300}, device_scale_factor=1)
        for c in codes:
            h = round(W * BOX[3] / BOX[2])
            await pg.set_content(f'<!doctype html><style>:root{{--map-label:#64453f}}html,body{{margin:0;background:transparent}}svg.e{{display:block;width:{W}px;height:{h}px;fill:#7d5335}}</style>{filters}<svg class="e" viewBox="{BOX[0]} {BOX[1]} {BOX[2]} {BOX[3]}">{drawing(c)}</svg>')
            png = await pg.locator("svg.e").screenshot(omit_background=True)
            im = Image.open(io.BytesIO(png)).convert("RGBA")
            f = os.path.join(out, c + ".webp"); im.save(f, "WEBP", quality=72, method=6, alpha_quality=80); total += os.path.getsize(f)
        await b.close()
    print(len(codes), "pictures,", total // 1024, "KB in all")
asyncio.run(main())
