"""Render the print PDF and preview screenshots (web mobile/desktop, PDF pages)."""
import asyncio, pathlib, sys
from playwright.async_api import async_playwright
V2 = pathlib.Path("v2").resolve()
PDF = V2 / "print/gaps-2027-table-centerpieces-v2.pdf"

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page()
        await pg.goto((V2 / "print/print.html").as_uri(), wait_until="networkidle")
        await pg.evaluate("document.fonts.ready")
        await pg.pdf(path=str(PDF), prefer_css_page_size=True, print_background=True)
        print("pdf", PDF)
        if "--shots" in sys.argv:
            out = V2 / "previews"; out.mkdir(exist_ok=True)
            for name, vp in [("web-mobile", {"width": 390, "height": 844}), ("web-desktop", {"width": 1366, "height": 900})]:
                ctx = await b.new_context(viewport=vp, device_scale_factor=1)
                q = await ctx.new_page()
                await q.goto((V2 / "web/index.html").as_uri(), wait_until="networkidle")
                await q.evaluate("document.fonts.ready")
                await q.wait_for_timeout(300)
                await q.screenshot(path=str(out / f"{name}.jpg"), full_page=True, type="jpeg", quality=70)
                await ctx.close()
        await b.close()
asyncio.run(main())
