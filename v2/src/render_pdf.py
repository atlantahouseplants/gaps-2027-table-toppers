"""Render v2/print/print.html to the PDF with headless Chrome."""
import asyncio, pathlib
from playwright.async_api import async_playwright
PDF = pathlib.Path("v2/print/gaps-2027-centerpiece-menu.pdf").resolve()
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page()
        await pg.goto(pathlib.Path("v2/print/print.html").resolve().as_uri(), wait_until="networkidle")
        await pg.evaluate("document.fonts.ready")
        await pg.pdf(path=str(PDF), prefer_css_page_size=True, print_background=True)
        await b.close()
    print("pdf", PDF)
asyncio.run(main())
