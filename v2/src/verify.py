"""Acceptance checks for the v2 menu (web + PDF). Run from the repo root; exits non-zero on failure."""
import asyncio, html, pathlib, re, subprocess, sys
from playwright.async_api import async_playwright
sys.path.insert(0, "v2/src")
from menu import PIECES, LOOKS, per_table, money

V2 = pathlib.Path("v2").resolve()
PDF = V2 / "print/gaps-2027-centerpiece-menu.pdf"
fails = []
def check(ok, msg):
    print(("PASS " if ok else "FAIL ") + msg)
    if not ok: fails.append(msg)

src = (V2 / "web/index.html").read_text()
web = html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<(script|style)[^>]*>.*?</\1>", "", src, flags=re.S)))
pdf = subprocess.run(["pdftotext", "-layout", str(PDF), "-"], capture_output=True, text=True).stdout

BANNED = ["wholesale", "margin", "gross profit", "southland", "chris", "by request", "awp", "workplace plants",
          "in stock", "ready to ship", "discount", "nonprofit rate", "donation", "elevate", "seamless", "curated",
          "unleash", "testimonial", "gt commercialization", "7-day", "cactus", "19.60", "14.40", "18.70", "30.50"]
for name, txt in [("web", web), ("pdf", pdf)]:
    low = txt.lower()
    for b in BANNED:
        check(b not in low, f"{name}: no '{b}'")
    check("!" not in txt, f"{name}: no exclamation marks")
    for p in PIECES:
        check(money(p["price"]) in txt, f"{name}: price {p['size']} {p['name']} {money(p['price'])}")
    for l in LOOKS:
        for n in (30, 40):
            check(money(per_table(l["items"]) * n) in txt, f"{name}: {l['name']} x{n} = {money(per_table(l['items'])*n)}")
    for s in ["$1,000", "50%", "7–14", "3-day", "late winter", "made to order"]:
        check(s.lower() in low, f"{name}: mentions {s}")

info = subprocess.run(["pdfinfo", str(PDF)], capture_output=True, text=True).stdout
check("Pages:           5" in info, "pdf: 5 pages (6 max)")
fonts = subprocess.run(["pdffonts", str(PDF)], capture_output=True, text=True).stdout
check("Type 3" not in fonts and "Instrument" in fonts and "Liberation" not in fonts, "pdf: vector text, Instrument fonts only")
check(not re.search(r'(src|href)="https?://(?!atlantahouseplants)', src), "web: no external assets")
for p in ["dish-white", "hero-table", "internal-portfolio"]:
    check(p not in src and p not in (V2 / "print/print.html").read_text(), f"no reference to {p}")

async def ui():
    srv = subprocess.Popen(["python3", "-m", "http.server", "8771", "-d", str(V2 / "web")], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    await asyncio.sleep(1)
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path="/usr/bin/google-chrome")
        for vp in ({"width": 390, "height": 844}, {"width": 1366, "height": 900}):
            pg = await b.new_page(viewport=vp)
            errs = []
            pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
            pg.on("requestfailed", lambda r: errs.append("failed " + r.url))
            await pg.goto("http://127.0.0.1:8771/index.html", wait_until="networkidle")
            sw = await pg.evaluate("document.documentElement.scrollWidth")
            check(sw <= vp["width"], f"no horizontal overflow at {vp['width']}px ({sw})")
            bad = await pg.evaluate("[...document.images].filter(i=>!i.complete||!i.naturalWidth).map(i=>i.src)")
            check(not bad, f"all images load at {vp['width']}px")
            check(not errs, f"no console/network errors at {vp['width']}px {errs}")
        # builder: defaults to the anchored trio at 30 tables
        txt = lambda s: pg.inner_text(s)
        check(await txt("#per") == "$111" and await txt("#total") == "$3,330", "builder starts at anchored trio, 30 tables = $3,330")
        await pg.click('.seg button[data-n="40"]')
        check(await txt("#total") == "$4,440", "builder 40 tables = $4,440")
        await pg.click('.chip[data-chip="terracotta"]')
        check(await txt("#total") == "$2,160", "terracotta preset at 40 = $2,160")
        await pg.click('.chip[data-chip="clear"]')
        await pg.click('.b-row[data-id="green6"] .inc')
        await pg.click('.seg button[data-n="30"]')
        check(await txt("#total") == "$870" and "minimum" in (await txt("#warn")).lower(), "one $29 piece at 30 tables flags the $1,000 minimum")
        await pg.fill("#other", "35")
        check(await txt("#total") == "$1,015" and await txt("#warn") == "", "custom 35 tables clears the minimum")
        fs = await pg.evaluate("parseFloat(getComputedStyle(document.querySelector('.card-b p')).fontSize)")
        check(fs >= 14, f"card text >= 14px ({fs})")
        await b.close()
    srv.terminate()

asyncio.run(ui())
print(f"\n{len(fails)} failures")
sys.exit(1 if fails else 0)
