"""Print edition: eight US-Letter pages from the same menu data. Writes v2/print/print.html."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from menu import *  # noqa
from build_web import font_face, MARK, esc, contents

OUT = pathlib.Path("v2/print")
IMG = "../web/img/"

CSS = """
:root{--forest:#1B3A2F;--ivory:#F6F2E9;--linen:#EEE7DA;--clay:#B07A55;--gold:#B08D57;--ink:#22201D;--muted:#6A665C;--rule:#DED5C5;
--serif:"Instrument Serif",Georgia,serif;--sans:"Instrument Sans",Helvetica,Arial,sans-serif}
@page{size:8.5in 11in;margin:0}
*{box-sizing:border-box}
html,body{margin:0;padding:0}
body{font:400 11pt/1.45 var(--sans);color:var(--ink);-webkit-print-color-adjust:exact;print-color-adjust:exact}
.num{font-variant-numeric:tabular-nums lining-nums;font-feature-settings:"tnum","lnum"}
.page{width:8.5in;height:11in;padding:.55in .65in .5in;display:flex;flex-direction:column;overflow:hidden;break-after:page}
.page>*{flex-shrink:0}
.page:last-child{break-after:auto}
.ivory{background:var(--ivory)} .white{background:#fff}
h1,h2,h3{font-family:var(--serif);font-weight:400;color:var(--forest);margin:0;line-height:1.04}
h1{font-size:40pt;letter-spacing:-.01em}
h2{font-size:28pt;margin-bottom:6pt}
h3{font-size:18pt}
p{margin:0 0 6pt}
.kicker{font-size:10pt;font-weight:600;color:var(--clay);margin-bottom:5pt}
.muted{color:var(--muted)}
.top{display:flex;justify-content:space-between;align-items:center;padding-bottom:9pt;border-bottom:.6pt solid var(--rule);margin-bottom:16pt}
.brand{display:flex;align-items:center;gap:7pt;font-weight:600;color:var(--forest);font-size:10.5pt}
.mark{width:22pt;height:22pt}
.for{font-size:8.5pt;color:var(--muted);text-align:right;line-height:1.35}
.foot{margin-top:auto;padding-top:8pt;border-top:.6pt solid var(--rule);display:flex;justify-content:space-between;font-size:8pt;color:var(--muted)}
.cap{font-size:8.5pt;color:var(--muted);margin-top:4pt}
.fine{font-size:8.5pt;color:var(--muted)}
.cover-t{display:grid;grid-template-columns:1.05fr 1fr;gap:20pt;align-items:end}
.lede{font-size:11.5pt;line-height:1.5;margin:0}
.hero{margin:14pt 0 0}
.hero img{display:block;width:100%;height:3.55in;object-fit:cover;object-position:50% 58%;border-radius:6pt}
.glance{width:100%;border-collapse:collapse;margin-top:12pt}
.glance th,.glance td{padding:5pt 0;border-bottom:.6pt solid var(--rule);text-align:right;vertical-align:baseline}
.glance thead th{font-size:8.5pt;font-weight:600;color:var(--muted);border-bottom:.8pt solid var(--forest);padding-top:0}
.glance th:first-child,.glance td:first-child{text-align:left}
.glance td:first-child b{font-family:var(--serif);font-weight:400;font-size:14pt;color:var(--forest);margin-right:6pt}
.glance small{display:block;color:var(--muted);font-size:9pt}
.glance td.num{font-size:13pt;color:var(--forest);font-weight:500;padding-left:14pt;white-space:nowrap}
.pill{display:inline-block;font-size:7.5pt;font-weight:600;border-radius:10pt;padding:1pt 6pt;background:var(--linen);color:var(--forest);vertical-align:3pt;white-space:nowrap}
.pill.pick{background:var(--forest);color:var(--ivory)}
.looks{display:grid;grid-template-columns:1fr 1fr;gap:12pt;margin-top:6pt}
.look{border:.6pt solid var(--rule);border-radius:7pt;overflow:hidden;display:flex;flex-direction:column;background:#fff}
.look.pick{border:1.4pt solid var(--forest)}
.look img{display:block;width:100%;aspect-ratio:16/9;object-fit:cover}
.look-b{padding:8pt 10pt 9pt;display:flex;flex-direction:column;flex:1}
.look-h{display:flex;align-items:center;gap:6pt;flex-wrap:wrap;margin-bottom:2pt}
.look-h h3{font-size:16pt}
.contents{font-size:8.5pt;color:var(--clay);font-weight:600;margin-bottom:3pt}
.look-b p{font-size:9pt;line-height:1.35;margin-bottom:5pt}
.tot{display:grid;grid-template-columns:repeat(3,1fr);margin-top:auto;padding-top:5pt;border-top:.6pt solid var(--rule)}
.tot dt{font-size:7.5pt;color:var(--muted)} .tot dd{margin:0;font-size:14pt;font-weight:500;color:var(--forest)}
dl{margin:0}
.pnote{background:var(--linen);border-radius:5pt;padding:6pt 10pt;font-size:9pt;margin:0 0 8pt}
.fam{display:grid;grid-template-columns:2.15in 1fr;gap:16pt;padding:9pt 0;border-top:.6pt solid var(--rule)}
.fam.first{border-top:0;padding-top:2pt}
.fam-lead img{display:block;width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:5pt}
.fam-h{display:flex;align-items:center;gap:7pt;margin-bottom:3pt}
.mto{font-size:7pt;color:var(--clay);border:.6pt solid var(--clay);border-radius:8pt;padding:0 5pt}
.fam-b>p{font-size:9.5pt;line-height:1.4}
.sizes{list-style:none;margin:5pt 0 0;padding:0}
.sizes li{display:grid;grid-template-columns:.56in 1fr auto;gap:9pt;align-items:center;padding:3.5pt 0;border-top:.6pt solid var(--rule)}
.sizes img{width:.56in;height:.56in;border-radius:4pt;object-fit:cover}
.sz b{display:block;color:var(--forest);font-size:10.5pt}
.sz span{font-size:8.5pt;color:var(--muted)}
.pr{text-align:right;line-height:1.15}
.reg{display:block;font-size:7.5pt;color:var(--muted)}
.np{font-size:17pt;font-weight:500;color:var(--forest)}
.why{background:var(--forest);color:var(--ivory);border-radius:7pt;padding:13pt 16pt;margin-top:12pt}
.why h3{color:var(--ivory);font-size:17pt;margin-bottom:5pt}
.why p{color:#E6E0D2;font-size:10pt;margin:0}
.why-l{margin:6pt 0;padding:0;list-style:none;counter-reset:w}
.why-l li{counter-increment:w;padding:2pt 0 2pt 17pt;position:relative;color:#E6E0D2;font-size:10pt}
.why-l li::before{content:counter(w);position:absolute;left:0;top:2.5pt;width:11pt;height:11pt;border-radius:50%;background:var(--ivory);color:var(--forest);font-weight:600;font-size:7.5pt;display:grid;place-items:center}
.why-l b{color:var(--ivory)}
.why .why-c{font-size:9pt;color:#C9C2B2}
.intro{display:grid;grid-template-columns:1.1fr 1fr;gap:22pt;align-items:end;margin-bottom:8pt}
.intro p{font-size:10pt;color:var(--muted);margin:0}
.ws{width:100%;border-collapse:collapse;margin-top:4pt}
.ws th,.ws td{padding:3pt 5pt;border-bottom:.6pt solid var(--rule);text-align:right;vertical-align:middle;font-size:10pt}
.ws thead th{font-size:8pt;font-weight:600;color:var(--muted);border-bottom:.8pt solid var(--forest)}
.ws th:first-child,.ws td:first-child{text-align:left;padding-left:0}
.ws td.n{display:flex;align-items:center;gap:7pt}
.ws td.n img{width:22pt;height:22pt;border-radius:3pt;object-fit:cover}
.ws td.n span{color:var(--forest);font-weight:500}
.ws td.r{color:var(--muted);font-size:9pt}
.ws td.p{color:var(--forest);font-weight:600}
.box{display:inline-block;width:30pt;height:15pt;border:.8pt solid var(--forest);border-radius:3pt;vertical-align:middle}
.math{background:var(--ivory);border-radius:6pt;padding:9pt 12pt;font-size:10pt;margin-top:10pt}
.ivory .math{background:#fff}
.ex{margin-top:6pt;display:grid;grid-template-columns:1fr 1fr;gap:4pt 22pt}
.ex div{display:flex;justify-content:space-between;gap:10pt;padding:5pt 0;border-bottom:.6pt solid var(--rule);font-size:9.5pt}
.ex div span:last-child{white-space:nowrap;color:var(--forest);font-weight:500}
.gal{display:grid;grid-template-columns:repeat(4,1fr);gap:9pt 10pt;margin-top:6pt}
.gal figure{margin:0}
.gal img{display:block;width:100%;aspect-ratio:4/5;object-fit:cover;border-radius:4pt}
.gal figcaption{font-size:8pt;color:var(--muted);margin-top:3pt;line-height:1.3}
.three{display:grid;grid-template-columns:repeat(3,1fr);gap:18pt;margin-top:6pt}
.three h3{font-size:16pt;margin-bottom:5pt}
.ticks,.steps{list-style:none;padding:0;margin:0}
.ticks li{padding:5pt 0 5pt 15pt;position:relative;border-bottom:.6pt solid var(--rule);font-size:10pt}
.ticks li::before{content:"";position:absolute;left:1pt;top:9pt;width:7pt;height:3.5pt;border-left:1.1pt solid var(--forest);border-bottom:1.1pt solid var(--forest);transform:rotate(-45deg)}
.deliv{font-size:9.5pt;margin-top:7pt}
.terms div{padding:5pt 0;border-bottom:.6pt solid var(--rule);font-size:10pt}
.terms dt{display:inline;font-weight:600;color:var(--forest)} .terms dd{display:inline;margin:0}
.steps{counter-reset:s}
.steps li{counter-increment:s;padding:5pt 0 5pt 16pt;position:relative;border-bottom:.6pt solid var(--rule);font-size:10pt}
.steps li::before{content:counter(s);position:absolute;left:0;top:5pt;font-weight:600;color:var(--clay)}
.steps b{color:var(--forest)}
.close{display:grid;grid-template-columns:1.2fr 1fr;gap:16pt;margin-top:18pt}
.season{background:var(--linen);border-radius:7pt;padding:13pt 15pt}
.season h3{font-size:16pt;margin-bottom:5pt}
.season p{font-size:9.5pt}
.next{background:var(--forest);color:var(--ivory);border-radius:7pt;padding:15pt}
.next h3{color:var(--ivory);font-size:18pt;margin-bottom:7pt}
.next p{color:#ECE6D9;font-size:10pt}
.next .c{margin-top:7pt;padding-top:7pt;border-top:.6pt solid rgba(246,242,233,.3);font-size:10pt;line-height:1.7}
"""


def head(right):
    return f'<header class="top"><div class="brand">{MARK}<span>{BRAND["name"]}</span></div><div class="for">{right}</div></header>'


def foot(n, total=8):
    return f'<footer class="foot"><span>{BRAND["phone"]} · {BRAND["email"]} · {BRAND["site"]}</span><span class="num">{n} / {total}</span></footer>'


def pill(tag):
    if not tag:
        return ""
    return f'<span class="pill{" pick" if tag.startswith("Our rec") else ""}">{esc(tag)}</span>'


def fam_block(f, first=False):
    mto = '<span class="mto">Made to order</span>' if f["mto"] else ""
    rows = "".join(f'<li><img src="{IMG}{i["photo"]}.jpg" alt="{esc(label(i["id"]))}"><div class="sz"><b>{esc(label(i["id"]))}</b>'
                   f'<span>{esc(i["detail"])}</span></div><div class="pr"><span class="reg num">Regular {unit(i["regular"])}</span>'
                   f'<span class="np num">{unit(P[i["id"]]["price"])}</span></div></li>' for i in f["items"])
    return (f'<article class="fam{" first" if first else ""}"><div class="fam-lead"><img src="{IMG}{f["lead"]}.jpg" alt="{esc(f["name"])}"></div>'
            f'<div class="fam-b"><div class="fam-h"><h3>{esc(f["name"])}</h3>{mto}</div><p>{esc(f["blurb"])}</p><ul class="sizes">{rows}</ul></div></article>')


def build():
    F = {f["id"]: f for f in FAMILIES}
    glance = "".join(
        f'<tr><td><b>{esc(l["name"])}</b>{pill(l["tag"])}<small>{esc(contents(l["items"]))}</small></td>'
        f'<td class="num">{unit(per_table(l["items"]))}</td><td class="num">{money(per_table(l["items"])*30)}</td>'
        f'<td class="num">{money(per_table(l["items"])*40)}</td></tr>' for l in LOOKS)
    looks = "".join(f'''<article class="look{" pick" if l["tag"] and l["tag"].startswith("Our rec") else ""}">
<img src="{IMG}render-{l["render"]}-card.jpg" alt="Illustrative render: {esc(contents(l["items"]))}">
<div class="look-b"><div class="look-h"><h3>{esc(l["name"])}</h3>{pill(l["tag"])}</div>
<p class="contents">{esc(contents(l["items"]))}</p><p>{esc(l["line"])}</p>
<dl class="tot"><div><dt>Per table</dt><dd class="num">{unit(per_table(l["items"]))}</dd></div><div><dt>30 tables</dt><dd class="num">{money(per_table(l["items"])*30)}</dd></div><div><dt>40 tables</dt><dd class="num">{money(per_table(l["items"])*40)}</dd></div></dl></div></article>''' for l in LOOKS)
    ws = "".join(f'<tr><td class="n"><img src="{IMG}{p["photo"]}.jpg" alt=""><span>{esc(label(p["id"]))}</span></td>'
                 f'<td class="r num">{unit(p["regular"])}</td><td class="p num">{unit(p["price"])}</td>'
                 f'<td class="num">{money(p["price"]*30)}</td><td class="num">{money(p["price"]*40)}</td><td><span class="box"></span></td></tr>' for p in PIECES)
    ex = "".join(f'<div><span>{esc(n)}</span><span class="num">{unit(per_table(it))} · {money(per_table(it)*30)} for 30</span></div>' for n, it in BUILD_EXAMPLES)
    why_points = "".join(f"<li><b>{esc(a)}.</b> {esc(b)}</li>" for a, b in WHY_POINTS)
    gp = [g for g in GALLERY if g[2]]
    gal1, gal2 = ("".join(f'<figure><img src="{IMG}{f}.jpg" alt="{esc(c)}"><figcaption>{esc(c)}</figcaption></figure>' for f, c, _ in chunk)
                  for chunk in (gp[:12], gp[12:24]))
    included = "".join(f"<li>{esc(x)}</li>" for x in INCLUDED)
    terms = "".join(f"<div><dt>{esc(a)}.</dt> <dd>{esc(b)}</dd></div>" for a, b in TERMS)
    steps = "".join(f"<li><b>{esc(a)}.</b> {esc(b)}</li>" for a, b in STEPS)

    html = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Table centerpieces — {esc(CLIENT['org'])}</title>
<style>{font_face('../web/fonts/')}{CSS}</style></head><body>

<section class="page ivory">
  {head(f"Prepared for {esc(CLIENT['contact'])}<br>{esc(CLIENT['org'])}")}
  <div class="cover-t"><div><p class="kicker">Your annual conference · {CLIENT['dates']}</p><h1>Living centerpieces for your tables</h1></div>
  <p class="lede">Four ways to set your banquet tables with fresh plants from our growers in Florida and here in Atlanta, and the full menu of pieces with prices. Every price includes our 10% nonprofit discount and delivery to the {CLIENT['venue']}.</p></div>
  <figure class="hero" style="margin-left:0;margin-right:0"><img src="../assets/renders/src-trio.jpg" alt="Illustrative render of a banquet table with an 8-inch garden bowl and two 6-inch succulent dishes."><figcaption class="cap">{esc(RENDER_NOTE)}</figcaption></figure>
  <table class="glance"><thead><tr><th>Four table ideas</th><th>Per table</th><th>30 tables</th><th>40 tables</th></tr></thead><tbody>{glance}</tbody></table>
  <p class="fine" style="margin-top:6pt">{esc(TABLE_NOTE)} Prices include our 10% nonprofit discount and delivery to the {CLIENT['venue']}; sales tax not included. A 50% deposit books your order.</p>
  {foot(1)}
</section>

<section class="page white">
  {head("Table ideas")}
  <p class="kicker">Table ideas</p><h2>Four ways to set your tables</h2>
  <div class="looks">{looks}</div>
  <p class="cap" style="margin-top:8pt">{esc(RENDER_NOTE)}</p>
  {foot(2)}
</section>

<section class="page ivory">
  {head("The menu")}
  <p class="kicker">The menu</p><h2>Every piece, with its price</h2>
  <p class="pnote">{esc(PRICE_NOTE)} {esc(MTO_NOTE)}</p>
  {fam_block(F["garden"], True)}{fam_block(F["succulent"])}{fam_block(F["bromeliad"])}
  {foot(3)}
</section>

<section class="page white">
  {head("The menu, continued")}
  {fam_block(F["basket"], True)}{fam_block(F["single"])}
  <div class="why"><h3>{esc(WHY_TITLE)}</h3><p>{esc(WHY_INTRO)}</p><ol class="why-l">{why_points}</ol><p class="why-c">{esc(WHY_CLOSE)}</p></div>
  <p class="cap" style="margin-top:8pt">{esc(PHOTO_NOTE)}</p>
  {foot(4)}
</section>

<section class="page ivory">
  {head("Build your own")}
  <div class="intro"><div><p class="kicker">Build your own</p><h2>Mix your own table</h2></div>
    <p>Choose how many of each piece go on one table — one to three centerpieces, plus a favor at each seat if you like. The columns show each piece across 30 and 40 tables.</p></div>
  <table class="ws"><thead><tr><th>Piece</th><th>Regular</th><th>Nonprofit</th><th>× 30 tables</th><th>× 40 tables</th><th>Per table</th></tr></thead><tbody>{ws}</tbody></table>
  <div class="math"><b>To total a mix:</b> add up the nonprofit prices for one table, then multiply by your number of tables. Example: one 8" garden bowl ($40.50) + eight 2" succulent favors ($72.00) = $112.50 a table, or $3,375 for 30 tables.</div>
  <p class="kicker" style="margin-top:12pt;margin-bottom:0">A few other mixes</p>
  <div class="ex">{ex}</div>
  <p class="fine" style="margin-top:8pt">$1,000 order minimum.</p>
  {foot(5)}
</section>

<section class="page white">
  {head("The details")}
  <p class="kicker">The details</p><h2>Simple to order, delivered to the Hyatt</h2>
  <div class="three">
    <div><h3>Included</h3><ul class="ticks">{included}</ul><p class="deliv">{esc(DELIVERY)}</p></div>
    <div><h3>Terms</h3><dl class="terms">{terms}</dl></div>
    <div><h3>How it works</h3><ol class="steps">{steps}</ol></div>
  </div>
  <div class="close">
    <div class="season"><h3>A note on native Georgia plants</h3><p>{esc(GEORGIA)}</p><p class="muted" style="margin:0">{esc(CARE)}</p></div>
    <div class="next"><h3>Next step</h3><p>{esc(NEXT)}</p><p>{esc(NEXT_NEEDS)}</p>
      <div class="c">{BRAND['name']}<br>{BRAND['phone']}<br>{BRAND['email']}<br>{BRAND['site']}</div></div>
  </div>
  <p class="fine" style="margin-top:auto;margin-bottom:6pt">{esc(PHOTO_NOTE)} {VERSION}.</p>
  {foot(6)}
</section>

<section class="page ivory">
  {head("Gallery")}
  <div class="intro"><div><p class="kicker">Gallery</p><h2>{esc(GALLERY_TITLE)}</h2></div><p>{esc(GALLERY_INTRO)}</p></div>
  <div class="gal">{gal1}</div>
  {foot(7)}
</section>

<section class="page white">
  {head("Gallery, continued")}
  <div class="gal" style="margin-top:0">{gal2}</div>
  <p class="cap" style="margin-top:10pt">{esc(PHOTO_NOTE)}</p>
  {foot(8)}
</section>
</body></html>"""
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "print.html").write_text(html)
    print("wrote", OUT / "print.html")


if __name__ == "__main__":
    build()
