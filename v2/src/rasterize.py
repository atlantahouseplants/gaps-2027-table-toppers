"""Rasterize an SVG to PNG/JPG with headless Chromium. usage: rasterize.py in.svg out.png width height scale"""
import sys, asyncio, pathlib
from playwright.async_api import async_playwright
async def main(src, out, w, h, scale):
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width": w, "height": h}, device_scale_factor=scale)
        svg = pathlib.Path(src).read_text()
        await pg.set_content(f'<html><body style="margin:0">{svg.replace("<svg ", "<svg style=\'display:block;width:100vw;height:100vh\' ", 1)}</body></html>')
        await pg.screenshot(path=out, type="jpeg" if out.endswith(".jpg") else "png", **({"quality": 90} if out.endswith(".jpg") else {}))
        await b.close()
a = sys.argv
asyncio.run(main(a[1], a[2], int(a[3]), int(a[4]), float(a[5])))
