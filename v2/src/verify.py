"""Acceptance checks for v2. Exit non-zero on any failure."""
import asyncio, pathlib, re, subprocess, sys
from playwright.async_api import async_playwright
V2 = pathlib.Path("v2").resolve()
fails = []
def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond: fails.append(msg)

web_src = (V2 / "web/index.html").read_text()
web = subprocess.run(["python3", "-c", "import html,re,sys;t=open(sys.argv[1]).read();t=re.sub(r'<(script|style)[^>]*>.*?</\\1>','',t,flags=re.S);print(html.unescape(re.sub(r'<[^>]+>',' ',t)))", str(V2 / "web/index.html")], capture_output=True, text=True).stdout
pdf_text = subprocess.run(["pdftotext", "-layout", str(V2 / "print/gaps-2027-table-centerpieces-v2.pdf"), "-"], capture_output=True, text=True).stdout
for name, txt in [("web", web), ("pdf", pdf_text)]:
    low = txt.lower()
    for bad in ["wholesale", "margin", "gross profit", "gp ", "19.60", "14.40", "18.70", "30.50", "7.50", "southland",
                "workplace plants", "awp", "in stock", "ready to ship", "discount", "nonprofit rate", "donation",
                "elevate", "seamless", "curated", "unleash", "testimonial", "chris", "by request", "internal-portfolio",
                "dish-white", "hero-table", "gt commercialization", "7-day", "7 day"]:
        check(bad not in low, f"{name}: no '{bad}'")
    check("!" not in re.sub(r"<!doctype html>|<!--.*?-->|!==|!=|!important", "", txt, flags=re.S | re.I), f"{name}: no exclamation marks")
    for s in ["$111", "$3,330", "$4,440", "$87", "$2,610", "$3,480", "$54", "$1,620", "$2,160", "$1,000", "+$8", "7–14", "50%", "3-day"]:
        check(s in txt, f"{name}: contains {s}")
    check("native" in low and "late winter" in low, f"{name}: Georgia-natives note present")
    check("illustrative render" in low, f"{name}: render labelled illustrative")
check("Pages:           6" in subprocess.run(["pdfinfo", str(V2 / "print/gaps-2027-table-centerpieces-v2.pdf")], capture_output=True, text=True).stdout, "pdf: 6 pages")
fonts = subprocess.run(["pdffonts", str(V2 / "print/gaps-2027-table-centerpieces-v2.pdf")], capture_output=True, text=True).stdout
check("Type 3" not in fonts and "Instrument" in fonts, "pdf: vector text, embedded Instrument fonts only")
check(not re.search(r'(src|href)="https?://(?!atlantahouseplants)', web_src), "web: no external asset URLs")
check("fonts.googleapis" not in web_src and "woff2" in web_src, "web: fonts self-hosted")

EXPECT = {25: (2775, 2175, 1350), 30: (3330, 2610, 1620), 35: (3885, 3045, 1890), 40: (4440, 3480, 2160)}
async def ui():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width": 390, "height": 844})
        errs = []
        pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
        pg.on("requestfailed", lambda r: errs.append("failed " + r.url))
        srv = subprocess.Popen(["python3", "-m", "http.server", "8765", "-d", str(V2 / "web")], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        await asyncio.sleep(1)
        await pg.goto("http://127.0.0.1:8765/index.html", wait_until="networkidle")
        fonts_ok = await pg.evaluate("document.fonts.ready.then(()=>[...document.fonts].filter(f=>f.status==='loaded').map(f=>f.family+' '+f.weight))")
        check(any('Serif' in f for f in fonts_ok) and any('Sans' in f for f in fonts_ok), f"self-hosted fonts load {fonts_ok}")
        for n, (a, bb, c) in EXPECT.items():
            await pg.click(f'.seg button[data-n="{n}"]')
            await pg.wait_for_timeout(700)
            got = await pg.eval_on_selector_all(".bar [data-total]", "els=>els.map(e=>e.textContent)")
            want = [f"${v:,}" for v in (a, bb, c)]
            check(got == want, f"switcher {n} tables -> {got}")
            cards = await pg.eval_on_selector_all(".tier [data-total]", "els=>els.map(e=>e.textContent)")
            check(cards == want, f"tier cards follow switcher at {n}")
        fs = await pg.evaluate("parseFloat(getComputedStyle(document.querySelector('.tier-sum')).fontSize)")
        check(fs >= 16, f"web body text >= 16px ({fs})")
        imgs = await pg.evaluate("[...document.images].filter(i=>!i.complete||i.naturalWidth===0).map(i=>i.src)")
        check(not imgs, f"all images load {imgs}")
        check(not errs, f"no console/network errors {errs}")
        await b.close()
        srv.terminate()
asyncio.run(ui())
print(f"\n{len(fails)} failures")
sys.exit(1 if fails else 0)
