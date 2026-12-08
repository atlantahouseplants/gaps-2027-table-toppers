"""Print edition: five US-Letter pages from the same menu data. Writes v2/print/print.html."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from menu import *  # noqa
from build_web import font_face, MARK, esc, contents

OUT = pathlib.Path("v2/print")
IMG = "../web/img/"

CSS = """
:root{--forest:#1B3A2F;--ivory:#F6F2E9;--linen:#EEE7DA;--stage:rgb(240,231,216);--clay:#B07A55;--gold:#B08D57;--ink:#22201D;--muted:#6A665C;--rule:#DED5C5;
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
h1,h2,h3,h4{font-family:var(--serif);font-weight:400;color:var(--forest);margin:0;line-height:1.04}
h1{font-size:40pt;letter-spacing:-.01em}
h2{font-size:30pt;margin-bottom:6pt}
h3{font-size:19pt}
h4{font-size:15pt}
p{margin:0 0 6pt}
.kicker{font-size:10pt;font-weight:600;color:var(--clay);margin-bottom:6pt}
.muted{color:var(--muted)}
.top{display:flex;justify-content:space-between;align-items:center;padding-bottom:10pt;border-bottom:.6pt solid var(--rule);margin-bottom:18pt}
.brand{display:flex;align-items:center;gap:7pt;font-weight:600;color:var(--forest);font-size:10.5pt}
.mark{width:22pt;height:22pt}
.for{font-size:8.5pt;color:var(--muted);text-align:right;line-height:1.35}
.foot{margin-top:auto;padding-top:8pt;border-top:.6pt solid var(--rule);display:flex;justify-content:space-between;font-size:8pt;color:var(--muted)}
/* cover */
.lede{font-size:12pt;line-height:1.45;max-width:33em;margin-top:8pt}
.cover-img{margin:12pt 0 0;background:var(--stage);border-radius:6pt;overflow:hidden;flex:none}
.cover-img img{display:block;height:2.75in;width:auto;margin:0 auto;padding-top:8pt}
.cover-img figcaption{font-size:8.5pt;color:var(--muted);padding:0 10pt 7pt;text-align:center}
.glance{width:100%;border-collapse:collapse;margin-top:14pt}
.glance th,.glance td{padding:3.5pt 0;border-bottom:.6pt solid var(--rule);text-align:right;vertical-align:baseline}
.glance thead th{font-size:8.5pt;font-weight:600;color:var(--muted);border-bottom:.8pt solid var(--forest);padding-top:0}
.glance th:first-child,.glance td:first-child{text-align:left}
.glance tbody td:first-child{font-size:11pt}
.glance tbody td:first-child b{font-family:var(--serif);font-weight:400;font-size:14pt;color:var(--forest);margin-right:6pt}
.glance small{display:block;color:var(--muted);font-size:9pt}
.glance td.num{font-size:13pt;color:var(--forest);font-weight:500;padding-left:14pt;white-space:nowrap}
.pill{display:inline-block;font-size:7.5pt;font-weight:600;border-radius:10pt;padding:1pt 6pt;background:var(--linen);color:var(--forest);vertical-align:3pt}
.pill.pick{background:var(--forest);color:var(--ivory)}
.fine{font-size:8.5pt;color:var(--muted);margin-top:6pt}
.how{display:grid;grid-template-columns:repeat(3,1fr);gap:8pt;margin-top:8pt;padding:0;list-style:none;counter-reset:h}
.how li{background:#fff;border-radius:5pt;padding:6pt 9pt;font-size:9pt;line-height:1.4;counter-increment:h}
.how li::before{content:counter(h)". ";font-weight:600;color:var(--forest)}
/* menu */
.cards{display:grid;grid-template-columns:repeat(4,1fr);gap:10pt;margin-top:4pt}
.card{background:var(--ivory);border-radius:6pt;overflow:hidden;display:flex;flex-direction:column}
.card img{display:block;width:100%;aspect-ratio:5/4;object-fit:cover}
.card-b{padding:8pt 9pt 9pt;display:flex;flex-direction:column;flex:1}
.fam{font-size:7.5pt;font-weight:600;color:var(--clay);margin:0}
.card h4{font-size:14pt;margin:1pt 0 3pt}
.card p.d{font-size:8.5pt;line-height:1.35;color:var(--ink)}
.price{margin-top:auto;display:flex;align-items:baseline;gap:4pt;flex-wrap:wrap}
.big{font-size:20pt;font-weight:500;color:var(--forest)}
.each{font-size:8.5pt;color:var(--muted)}
.mto{font-size:7pt;color:var(--clay);border:.6pt solid var(--clay);border-radius:8pt;padding:0 4pt;margin-left:auto}
.x30{font-size:8pt;color:var(--muted);margin:2pt 0 0}
.sizes{margin-top:auto;display:flex;gap:7pt;flex-wrap:wrap;align-items:baseline;font-size:8pt;color:var(--muted)}
.sizes b{font-size:15pt;font-weight:500;color:var(--forest)}
.intro{display:grid;grid-template-columns:1.1fr 1fr;gap:24pt;align-items:end;margin-bottom:8pt}
.intro p{font-size:10pt;color:var(--muted);margin:0}
.note{font-size:8.5pt;color:var(--muted);margin-top:10pt}
/* looks */
.looks{display:grid;grid-template-columns:1fr 1fr;gap:12pt;margin-top:6pt}
.look{border:.6pt solid var(--rule);border-radius:7pt;overflow:hidden;display:flex;flex-direction:column;background:#fff}
.look.pick{border:1.4pt solid var(--forest)}
.look figure{margin:0;background:var(--stage)}
.look figure img{display:block;width:100%;aspect-ratio:1200/640;object-fit:cover;object-position:50% 85%}
.look figcaption{font-size:8pt;color:var(--muted);text-align:center;padding:0 8pt 5pt;margin-top:-4pt}
.look-b{padding:7pt 10pt 8pt;display:flex;flex-direction:column;flex:1}
.look-h{display:flex;align-items:center;gap:7pt;margin-bottom:4pt}
.look-b p{font-size:9pt;line-height:1.35;margin-bottom:4pt}
.look-b p.alt{font-size:8.5pt;color:var(--muted)}
.tot{display:grid;grid-template-columns:repeat(3,1fr);margin-top:auto;padding-top:6pt;border-top:.6pt solid var(--rule)}
.tot dt{font-size:7.5pt;color:var(--muted)} .tot dd{margin:0;font-size:15pt;font-weight:500;color:var(--forest)}
dl{margin:0}
/* worksheet */
.ws{width:100%;border-collapse:collapse;margin-top:8pt}
.ws th,.ws td{padding:3pt 6pt;border-bottom:.6pt solid var(--rule);text-align:right;vertical-align:middle;font-size:10pt}
.ws thead th{font-size:8pt;font-weight:600;color:var(--muted);border-bottom:.8pt solid var(--forest)}
.ws th:first-child,.ws td:first-child{text-align:left;padding-left:0}
.ws td.n{display:flex;align-items:center;gap:7pt}
.ws td.n img{width:22pt;height:22pt;border-radius:3pt;object-fit:cover}
.ws td.n span{color:var(--forest);font-weight:500}
.box{display:inline-block;width:30pt;height:15pt;border:.8pt solid var(--forest);border-radius:3pt;vertical-align:middle}
.ws td.num{white-space:nowrap}
.ws tfoot td{border-bottom:0;padding-top:9pt;font-weight:600;color:var(--forest)}
.ex{margin-top:14pt;display:grid;grid-template-columns:1fr 1fr;gap:6pt 22pt}
.ex div{display:flex;justify-content:space-between;gap:10pt;padding:5pt 0;border-bottom:.6pt solid var(--rule);font-size:9.5pt}
.ex div span:last-child{white-space:nowrap;color:var(--forest);font-weight:500}
.math{background:var(--ivory);border-radius:6pt;padding:9pt 12pt;font-size:10pt;margin-top:10pt}
/* details */
.three{display:grid;grid-template-columns:repeat(3,1fr);gap:20pt;margin-top:6pt}
.three h3{font-size:16pt;margin-bottom:6pt}
.ticks{list-style:none;padding:0;margin:0}
.ticks li{padding:5pt 0 5pt 15pt;position:relative;border-bottom:.6pt solid var(--rule);font-size:10pt}
.ticks li::before{content:"";position:absolute;left:1pt;top:9pt;width:7pt;height:3.5pt;border-left:1.1pt solid var(--forest);border-bottom:1.1pt solid var(--forest);transform:rotate(-45deg)}
.terms div{padding:5pt 0;border-bottom:.6pt solid var(--rule);font-size:10pt}
.terms dt{display:inline;font-weight:600;color:var(--forest)} .terms dd{display:inline;margin:0}
.steps{list-style:none;padding:0;margin:0;counter-reset:s}
.steps li{counter-increment:s;padding:5pt 0 5pt 18pt;position:relative;border-bottom:.6pt solid var(--rule);font-size:10pt}
.steps li::before{content:counter(s);position:absolute;left:0;top:5pt;font-weight:600;color:var(--clay)}
.steps b{color:var(--forest)}
.close{display:grid;grid-template-columns:1.2fr 1fr;gap:18pt;margin-top:20pt}
.season{background:var(--linen);border-radius:7pt;padding:14pt 16pt}
.season h3{font-size:17pt;margin-bottom:6pt}
.season p{font-size:10pt}
.next{background:var(--forest);color:var(--ivory);border-radius:7pt;padding:16pt}
.next h3{color:var(--ivory);font-size:19pt;margin-bottom:8pt}
.next p{color:#E6E0D2;font-size:10pt}
.next .c{margin-top:8pt;padding-top:8pt;border-top:.6pt solid rgba(246,242,233,.3);font-size:10pt;line-height:1.7}
"""


def head(right):
    return f'<header class="top"><div class="brand">{MARK}<span>{BRAND["name"]}</span></div><div class="for">{right}</div></header>'


def foot(n, total=5):
    return f'<footer class="foot"><span>{BRAND["phone"]} · {BRAND["email"]} · {BRAND["site"]}</span><span class="num">{n} / {total}</span></footer>'


def build():
    def pill(tag):
        if not tag:
            return ""
        return f'<span class="pill{" pick" if tag == "Our pick" else ""}">{esc(tag)}</span>'

    glance = "".join(
        f'<tr><td><b>{esc(l["name"])}</b>{pill(l["tag"])}<small>{esc(contents(l["items"]))}</small></td>'
        f'<td class="num">{money(per_table(l["items"]))}</td><td class="num">{money(per_table(l["items"])*30)}</td>'
        f'<td class="num">{money(per_table(l["items"])*40)}</td></tr>' for l in LOOKS)

    cards = []
    seen = False
    for p in PIECES:
        if p.get("family") == "basket":
            if seen:
                continue
            seen = True
            b = [x for x in PIECES if x.get("family") == "basket"]
            sz = "".join(f'<span>{x["size"]} <b class="num">{money(x["price"])}</b></span>' for x in b)
            cards.append(f'<article class="card"><img src="{IMG}basket.jpg" alt="Basket garden"><div class="card-b"><p class="fam">Baskets</p>'
                         f'<h4>Basket garden</h4><p class="d">{esc(b[0]["blurb"])}</p><div class="sizes">{sz}</div><p class="x30">Three sizes · priced each</p></div></article>')
            continue
        fam = {"Succulent dishes": "Succulents", "Green plant dishes": "Green plants", "Single plants": "Single plants", "Baskets and bromeliads": "Bromeliads"}[p["group"]]
        mto = '<span class="mto">Made to order</span>' if p["mto"] else ""
        cards.append(f'<article class="card"><img src="{IMG}{p["tile"]}.jpg" alt="{esc(p["size"])} {esc(p["name"])}"><div class="card-b"><p class="fam">{fam}</p>'
                     f'<h4>{esc(p["size"])} {esc(p["name"].lower())}</h4><p class="d">{esc(p["blurb"])}</p>'
                     f'<div class="price"><span class="big num">{money(p["price"])}</span><span class="each">each</span>{mto}</div>'
                     f'<p class="x30 num">One per table · 30 tables {money(p["price"]*30)}</p></div></article>')

    looks = "".join(f'''<article class="look{" pick" if l["tag"]=="Our pick" else ""}"><figure><img src="{IMG}lineup-{l["id"]}.jpg" alt="{esc(contents(l["items"]))}"><figcaption>{esc(contents(l["items"]))}</figcaption></figure>
<div class="look-b"><div class="look-h"><h3>{esc(l["name"])}</h3>{('<span class="pill' + (' pick' if l["tag"]=="Our pick" else '') + '">' + esc(l["tag"]) + '</span>') if l["tag"] else ''}</div>
<p>{esc(l["line"])}</p>{('<p class="alt">' + esc(l["alt"]) + '</p>') if l["alt"] else ''}
<dl class="tot"><div><dt>Per table</dt><dd class="num">{money(per_table(l["items"]))}</dd></div><div><dt>30 tables</dt><dd class="num">{money(per_table(l["items"])*30)}</dd></div><div><dt>40 tables</dt><dd class="num">{money(per_table(l["items"])*40)}</dd></div></dl></div></article>''' for l in LOOKS)

    ws = "".join(f'<tr><td class="n"><img src="{IMG}{p["tile"]}.jpg" alt=""><span>{esc(p["size"])} {esc(p["name"].lower())}</span></td>'
                 f'<td class="num">{money(p["price"])}</td><td class="num">{money(p["price"]*30)}</td><td class="num">{money(p["price"]*40)}</td>'
                 f'<td><span class="box"></span></td></tr>' for p in PIECES)
    ex = "".join(f'<div><span>{esc(n)}</span><span class="num">{money(per_table(it))} · {money(per_table(it)*30)} for 30</span></div>' for n, it in BUILD_EXAMPLES)
    included = "".join(f"<li>{esc(x)}</li>" for x in INCLUDED)
    terms = "".join(f"<div><dt>{esc(a)}.</dt> <dd>{esc(b)}</dd></div>" for a, b in TERMS)
    steps = "".join(f"<li><b>{esc(a)}.</b> {esc(b)}</li>" for a, b in STEPS)

    html = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Table centerpieces — {esc(CLIENT['org'])}</title>
<style>{font_face('../web/fonts/')}{CSS}</style></head><body>

<section class="page ivory">
  {head(f"Prepared for {esc(CLIENT['contact'])}<br>{esc(CLIENT['org'])}")}
  <p class="kicker">Your annual conference · {CLIENT['venue']} · {CLIENT['dates']}</p>
  <h1>Living centerpieces<br>for your tables</h1>
  <p class="lede">A short menu of plants and planted dishes from our Atlanta grower, four table ideas at different budgets, and a simple way to build your own. Every price includes delivery to the {CLIENT['venue']} and placement on every table.</p>
  <figure class="cover-img"><img src="{IMG}cover-anchored.jpg" alt="Our pick: one 8-inch green dish garden with two 6-inch succulent dishes.">
    <figcaption>Our pick: one 8" green dish garden with two 6" succulent dishes, $111 a table. Real pieces from our grower.</figcaption></figure>
  <table class="glance"><thead><tr><th>Four table ideas</th><th>Per table</th><th>30 tables</th><th>40 tables</th></tr></thead><tbody>{glance}</tbody></table>
  <p class="fine">{esc(TABLE_NOTE)} Prices include delivery, placement and packing removal; sales tax not included. 50% deposit books production.</p>
  <p class="fine" style="margin-top:2pt"><b style="color:var(--forest)">How to use this menu:</b> every piece, priced each, is on page 2 · table ideas on page 3 · build your own on page 4 · terms and next step on page 5.</p>
  {foot(1)}
</section>

<section class="page white">
  {head("The menu")}
  <div class="intro"><div><p class="kicker">The menu</p><h2>Every piece, priced individually</h2></div>
    <p>Mix and match anything here. Prices are per piece and include delivery and placement. {esc(MTO_NOTE)}</p></div>
  <div class="cards">{''.join(cards)}</div>
  <p class="note">{esc(PHOTO_NOTE)}</p>
  {foot(2)}
</section>

<section class="page ivory">
  {head("Table ideas")}
  <p class="kicker">Table ideas</p><h2>Four ways to set a table, by budget</h2>
  <div class="looks">{looks}</div>
  {foot(3)}
</section>

<section class="page white">
  {head("Build your own")}
  <div class="intro"><div><p class="kicker">Build your own</p><h2>Mix your own table</h2></div>
    <p>Choose how many of each piece go on one table. Two to four pieces usually look best on a banquet round. The columns show each piece times 30 and 40 tables, so you can add up a mix.</p></div>
  <table class="ws"><thead><tr><th>Piece</th><th>Each</th><th>× 30 tables</th><th>× 40 tables</th><th>How many per table</th></tr></thead><tbody>{ws}</tbody></table>
  <div class="math"><b>To total a mix:</b> add up the price of the pieces on one table, then multiply by your number of tables. Example: one 8" green dish ($37) + two 4" terracotta plants ($36) = $73 a table, or $2,190 for 30 tables.</div>
  <p class="kicker" style="margin-top:14pt;margin-bottom:0">A few other mixes that work</p>
  <div class="ex">{ex}</div>
  <p class="fine" style="margin-top:10pt">$1,000 order minimum. A single $29 piece per table needs at least 35 tables to clear it.</p>
  {foot(4)}
</section>

<section class="page ivory">
  {head("The details")}
  <p class="kicker">The details</p><h2>Delivered, placed, and cleared away</h2>
  <div class="three">
    <div><h3>Included in every price</h3><ul class="ticks">{included}</ul></div>
    <div><h3>Terms</h3><dl class="terms">{terms}</dl></div>
    <div><h3>How it works</h3><ol class="steps">{steps}</ol></div>
  </div>
  <div class="close">
    <div class="season"><h3>A note on native Georgia plants</h3><p>{esc(GEORGIA)}</p><p class="muted" style="margin:0">{esc(CARE)}</p></div>
    <div class="next"><h3>Next step</h3><p>{esc(NEXT)}</p><p>{esc(NEXT_NEEDS)}</p>
      <div class="c">{BRAND['name']}<br>{BRAND['phone']}<br>{BRAND['email']}<br>{BRAND['site']}</div></div>
  </div>
  <p class="fine" style="margin-top:auto;margin-bottom:6pt">{esc(PHOTO_NOTE)} {VERSION}.</p>
  {foot(5)}
</section>
</body></html>"""
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "print.html").write_text(html)
    print("wrote", OUT / "print.html")


if __name__ == "__main__":
    build()
