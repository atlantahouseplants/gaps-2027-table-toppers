"""Print edition: six US-Letter pages, stationery feel, built from the same content.
Writes v2/print/print.html; render_pdf.py turns it into the PDF.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from content import *  # noqa
from diagrams import table_svg, DIAGRAM_CSS
from build import fonts_css, ROOT_CSS, MARK, tier_items_html

V2 = pathlib.Path("v2")


def pfig(name, cls="", w=None):
    style = f' style="width:{w}"' if w else ""
    return (f'<figure class="ph {cls}"{style}><img src="../web/img/{name}.jpg" alt="{ALT[name]}">'
            f'<figcaption>{CAPTIONS[name]}</figcaption></figure>')


def head(right):
    return (f'<header class="ph-head"><div class="brand">{MARK}<span>{BRAND["name"]}</span></div>'
            f'<div class="rt">{right}</div></header>')


def foot(n):
    return (f'<footer class="pf"><span>{BRAND["phone"]} · {BRAND["email"]} · {BRAND["site"]}</span>'
            f'<span class="num">{n} / 6</span></footer>')


def build_print():
    A, B, C_ = TIERS

    summary_rows = "".join(
        f'<tr class="{"rec" if t["recommended"] else ""}"><th scope="row"><span class="code">{t["code"]}</span> {t["name"]}'
        f'{"<em> · recommended</em>" if t["recommended"] else ""}<small>{t["summary"]}</small></th>'
        f'<td class="num">{money(per_table(t))}</td><td class="num">{money(total(t,30))}</td>'
        f'<td class="num">{money(total(t,40))}</td></tr>' for t in TIERS)

    cols = "".join(f"""
<div class="col{' rec' if t['recommended'] else ''}">
  <div class="dgw">{table_svg(t['id'], f"Option {t['code']} overhead layout")}</div>
  <p class="eyebrow"><b>Option {t['code']}</b> · {t['label']}</p>
  <h3>{t['name']}</h3>
  {tier_items_html(t)}
  <p class="pt"><span class="num">{money(per_table(t))}</span> per table</p>
  <p class="pt2 num">30 tables {money(total(t,30))}<br>40 tables {money(total(t,40))}</p>
</div>""" for t in TIERS)

    dep_rows = "".join(
        f'<tr><th scope="row">{n} tables</th><td class="num">{money(total(A,n))}</td><td class="num">{money(total(A,n)//2)}</td>'
        f'<td class="num">{money(total(A,n)-total(A,n)//2)}</td></tr>' for n in (30, 40))

    def half(t, photo, text):
        return f"""
<div class="half">
  <div class="half-dg">{table_svg(t['id'], f"Option {t['code']} overhead layout")}</div>
  <div class="half-tx">
    <p class="eyebrow"><b>Option {t['code']}</b> · {t['label']}</p>
    <h2 class="h2s">{t['name']}</h2>
    {tier_items_html(t)}
    <div class="tx">{text}</div>
    <dl class="mt"><div><dt>Per table</dt><dd class="num">{money(per_table(t))}</dd></div>
      <div><dt>30 tables</dt><dd class="num">{money(total(t,30))}</dd></div>
      <div><dt>40 tables</dt><dd class="num">{money(total(t,40))}</dd></div></dl>
  </div>
  <div class="half-ph">{photo}</div>
</div>"""

    included = "".join(f"<li><strong>{a}</strong> {b}</li>" for a, b in INCLUDED)
    terms = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in TERMS)
    steps = "".join(f'<li><span class="n num">0{i}</span><h4>{a}</h4><p>{b}</p></li>' for i, (a, b) in enumerate(TIMELINE, 1))

    html = f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<title>{CLIENT['org']} — Living table centerpieces — {BRAND['name']}</title>
<style>
{fonts_css('../web/fonts/')}
{ROOT_CSS}
{DIAGRAM_CSS}
@page{{size:8.5in 11in;margin:0}}
*{{box-sizing:border-box}}
html,body{{margin:0;padding:0}}
body{{font:400 11pt/1.5 var(--sans);color:var(--forest);-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.num{{font-variant-numeric:tabular-nums lining-nums;font-feature-settings:"tnum","lnum"}}
.page{{width:8.5in;height:11in;padding:.62in .75in .6in;position:relative;overflow:hidden;page-break-after:always;break-after:page;display:flex;flex-direction:column}}
.page:last-child{{page-break-after:auto;break-after:auto}}
.ivory{{background:var(--ivory)}} .white{{background:#fff}}
h1,h2,h3,h4{{font-family:var(--serif);font-weight:400;margin:0;line-height:1.04}}
h1{{font-size:44pt;letter-spacing:-.01em}}
h2{{font-size:32pt;margin-bottom:8pt}}
.h2s{{font-size:24pt;margin:2pt 0 6pt}}
h3{{font-size:19pt;margin:2pt 0 6pt}}
h4{{font-size:15pt;margin:4pt 0 3pt}}
p{{margin:0 0 7pt}}
.eyebrow{{font:600 8pt/1.4 var(--sans);letter-spacing:.16em;text-transform:uppercase;color:var(--gold);margin-bottom:5pt}}
.eyebrow b{{color:var(--forest);font-weight:600}}
.ph-head{{display:flex;justify-content:space-between;align-items:center;padding-bottom:9pt;border-bottom:.6pt solid var(--rule);margin-bottom:20pt}}
.brand{{display:flex;align-items:center;gap:7pt;font:600 10pt var(--sans);letter-spacing:.02em}}
.mark{{width:20pt;height:20pt}}
.rt{{font-size:8.5pt;color:var(--muted);text-align:right;line-height:1.4}}
.pf{{margin-top:auto;padding-top:8pt;border-top:.6pt solid var(--rule);display:flex;justify-content:space-between;font-size:8pt;color:var(--muted)}}
figure{{margin:0}}
figcaption{{font-size:8.5pt;line-height:1.4;color:var(--muted);margin-top:5pt}}
figcaption::before{{content:"";display:inline-block;width:10pt;border-top:.6pt solid var(--gold);vertical-align:middle;margin-right:5pt}}
.ph img{{display:block;width:100%;height:auto;object-fit:cover;aspect-ratio:4/3}}
.ph.wide img{{aspect-ratio:2/1}}
.ph.native img{{aspect-ratio:auto}}
.lede{{font-size:12.5pt;line-height:1.5;color:var(--char);max-width:30em;margin-top:10pt}}
.items{{list-style:none;padding:0;margin:4pt 0 8pt;border-top:.6pt solid var(--rule)}}
.items li{{display:grid;grid-template-columns:1.9em 1fr auto;gap:4pt;padding:4pt 0;border-bottom:.6pt solid var(--rule);font-size:10pt;color:var(--char);line-height:1.35}}
.items .q{{color:var(--gold);font-weight:600}} .items .v{{color:var(--muted)}}
/* p1 */
.hero img{{display:block;width:100%;aspect-ratio:2/1;object-fit:cover;object-position:50% 40%}}
.sum{{width:100%;border-collapse:collapse;margin-top:12pt}}
.sum thead th{{font:600 7.5pt var(--sans);letter-spacing:.14em;text-transform:uppercase;color:var(--gold);text-align:right;padding:0 0 4pt;border-bottom:.8pt solid var(--forest)}}
.sum thead th:first-child{{text-align:left}}
.sum tbody th{{text-align:left;font-weight:600;font-size:11pt;padding:6pt 10pt 6pt 0;border-bottom:.6pt solid var(--rule);vertical-align:top}}
.sum tbody th em{{font-style:normal;font-weight:500;color:var(--gold);font-size:8pt;letter-spacing:.1em;text-transform:uppercase}}
.sum tbody th small{{display:block;font-weight:400;font-size:9pt;color:var(--muted);margin-top:1pt}}
.sum .code{{display:inline-block;width:14pt;color:var(--gold)}}
.sum td{{text-align:right;padding:6pt 0 6pt 12pt;border-bottom:.6pt solid var(--rule);font-size:12pt;vertical-align:top;white-space:nowrap}}
.sum tr.rec th,.sum tr.rec td{{border-bottom-color:var(--forest)}}
.sum tr.rec td:nth-child(2){{font-weight:600}}
.fine{{font-size:8.5pt;color:var(--muted);margin-top:6pt}}
.facts{{display:grid;grid-template-columns:repeat(4,1fr);gap:10pt;margin-top:14pt}}
.facts dt{{font:600 7pt var(--sans);letter-spacing:.14em;text-transform:uppercase;color:var(--gold)}}
.facts dd{{margin:2pt 0 0;font-size:10pt;color:var(--char)}}
dl{{margin:0}}
/* p2 */
.cols{{display:grid;grid-template-columns:repeat(3,1fr);gap:14pt;margin-top:14pt}}
.col{{border-top:.8pt solid var(--rule);padding-top:10pt}}
.col.rec{{border-top:2pt solid var(--gold)}}
.dgw{{width:92%;margin:0 auto 6pt}}
.pt{{font-size:10pt;color:var(--muted);margin:6pt 0 2pt}} .pt .num{{font:500 22pt/1 var(--sans);color:var(--forest);margin-right:3pt}}
.pt2{{font-size:10pt;color:var(--char);line-height:1.5}}
.note{{font-size:9.5pt;color:var(--muted);border-left:1.2pt solid var(--gold);padding-left:9pt;margin-top:10pt}}
/* p3 */
.a-grid{{display:grid;grid-template-columns:1.35fr 1fr;gap:24pt;margin-top:4pt}}
.why{{font:400 15pt/1.32 var(--serif);color:var(--forest);margin:6pt 0 12pt}}
table.price{{width:100%;border-collapse:collapse;margin:10pt 0 4pt}}
table.price th,table.price td{{text-align:left;padding:5pt 0;border-bottom:.6pt solid var(--rule);font-weight:400;font-size:11pt}}
table.price thead th{{font:600 7.5pt var(--sans);letter-spacing:.13em;text-transform:uppercase;color:var(--gold);border-bottom:.8pt solid var(--forest)}}
table.price .num{{text-align:right}}
table.price tbody td:nth-child(2){{font-weight:600}}
.stack{{display:grid;gap:14pt;justify-items:start}}
.pair{{display:grid;gap:12pt}}
.pair figure figcaption{{max-width:2.6in}}
/* p4 */
.half{{display:grid;grid-template-columns:1.55in 1fr 2.15in;gap:16pt;padding:12pt 0 14pt;border-top:.8pt solid var(--rule)}}
.half + .half{{margin-top:6pt}}
.half-dg{{padding-top:22pt}}
.tx{{font-size:10.5pt;color:var(--char)}}
.tx .caveat{{display:block;border-left:1.2pt solid var(--clay);padding-left:8pt}}
.mt{{display:grid;grid-template-columns:repeat(3,1fr);border-top:.8pt solid var(--forest);margin-top:8pt}}
.mt div{{padding-top:5pt}} .mt dt{{font:600 7pt var(--sans);letter-spacing:.13em;text-transform:uppercase;color:var(--gold)}}
.mt dd{{margin:2pt 0 0;font:500 15pt/1.1 var(--sans)}}
/* p5 */
.two{{display:grid;grid-template-columns:1fr 1fr;gap:26pt;margin-top:8pt}}
.checks{{list-style:none;padding:0;margin:0}}
.checks li{{padding:7pt 0 7pt 18pt;border-bottom:.6pt solid var(--rule);position:relative;color:var(--char)}}
.checks li::before{{content:"";position:absolute;left:1pt;top:11pt;width:8pt;height:4pt;border-left:1.1pt solid var(--forest);border-bottom:1.1pt solid var(--forest);transform:rotate(-45deg)}}
.checks strong{{color:var(--forest);font-weight:600}}
.terms div{{display:grid;grid-template-columns:6.3em 1fr;gap:6pt;padding:7pt 0;border-bottom:.6pt solid var(--rule)}}
.terms dt{{font:600 7.5pt/2 var(--sans);letter-spacing:.12em;text-transform:uppercase;color:var(--gold)}}
.terms dd{{margin:0;color:var(--char)}}
.steps{{list-style:none;padding:0;margin:24pt 0 0;display:grid;grid-template-columns:repeat(4,1fr);gap:0}}
.steps li{{border-top:.8pt solid var(--forest);padding:9pt 12pt 0 0;position:relative}}
.steps li::before{{content:"";position:absolute;top:-3.4pt;left:0;width:6pt;height:6pt;border-radius:50%;background:var(--gold)}}
.steps .n{{font:600 8pt var(--sans);letter-spacing:.12em;color:var(--gold)}}
.steps p{{font-size:10pt;color:var(--char)}}
.band{{margin-top:22pt;display:grid;grid-template-columns:1fr 1.25fr;gap:18pt;align-items:end}}
/* p6 */
.close{{display:grid;grid-template-columns:1.25fr 1fr;gap:26pt;margin-top:6pt}}
.ga p{{color:var(--char);font-size:11pt}}
.next{{background:var(--forest);color:var(--ivory);padding:18pt 18pt 16pt}}
.next .eyebrow{{color:var(--gold)}}
.next h3{{color:var(--ivory);font-size:21pt;margin:3pt 0 9pt}}
.next p{{color:#ECE6D9}}
.contact{{font-size:10.5pt;line-height:1.75;margin-top:12pt;padding-top:10pt;border-top:.6pt solid rgba(246,242,233,.3)}}
.sc{{font:600 7.5pt var(--sans);letter-spacing:.14em;text-transform:uppercase;color:var(--gold)}}
.care{{margin-top:14pt;padding-top:10pt;border-top:.6pt solid var(--rule)}}
.sig{{margin-top:20pt;font:400 13pt/1.4 var(--serif);color:var(--forest)}}
</style></head><body>

<!-- 1 · cover: stands alone -->
<section class="page ivory">
  {head(f"Prepared for {CLIENT['contact']}<br>{CLIENT['org']}")}
  <p class="eyebrow">Table centerpieces · {CLIENT['event']} · {CLIENT['dates']}</p>
  <h1>Three living pieces<br>on every table.</h1>
  <p class="lede">Low planted centerpieces for your banquet rounds at the {CLIENT['venue']} — grown in Atlanta, placed on every table before the opening session, and easy for guests to carry home. Three options; the choice is yours.</p>
  <figure class="hero" style="margin-top:12pt"><img src="../web/img/hero-illustrative.svg" alt="Illustrative render of Option A on a banquet round.">
    <figcaption>{CAPTIONS['hero']}</figcaption></figure>
  <table class="sum">
    <thead><tr><th scope="col">Three pieces per table</th><th scope="col">Per table</th><th scope="col">30 tables</th><th scope="col">40 tables</th></tr></thead>
    <tbody>{summary_rows}</tbody>
  </table>
  <p class="fine">Every price includes hand delivery to the Grand Hyatt Buckhead, placement on every table and removal of all packing. Sales tax not included. 50% deposit books production; balance on delivery. Table count to be confirmed — see page 2.</p>
  {foot(1)}
</section>

<!-- 2 · the three options -->
<section class="page white">
  {head("What arrives on the table")}
  <p class="eyebrow">The three options</p>
  <h2>Side by side, to scale.</h2>
  <p style="max-width:36em;color:var(--char)">{TABLE_NOTE}</p>
  <div class="cols">{cols}</div>
  <p class="note">{CAPTIONS['diagram']} Totals for other counts are the per-table price times your number of tables; all clear the $1,000 order minimum.</p>
  {foot(2)}
</section>

<!-- 3 · option A -->
<section class="page ivory">
  {head("Option A · What we’d do")}
  <div class="a-grid">
    <div>
      <p class="eyebrow"><b>Option A</b> · What we’d do · Recommended</p>
      <h2>{A['name']}</h2>
      <p class="why">{WHY_A}</p>
      {tier_items_html(A)}
      <table class="price"><thead><tr><th scope="col">Tables</th><th scope="col" class="num">Total</th><th scope="col" class="num">50% deposit</th><th scope="col" class="num">On delivery</th></tr></thead>
      <tbody>{dep_rows}</tbody></table>
      <p class="note">{AVAILABILITY_A}</p>
    </div>
    <div class="stack">
      <div style="width:2.2in">{table_svg('a','Option A overhead layout')}</div>
      <div class="pair">{pfig('succulent-bowl-white-a', w='1.72in')}{pfig('succulent-mini', 'native', w='2.12in')}</div>
    </div>
  </div>
  {foot(3)}
</section>

<!-- 4 · options B and C -->
<section class="page white">
  {head("Options B and C")}
  <p class="eyebrow">The other two</p>
  <h2>Best value, and minimum cost.</h2>
  {half(B, pfig('tropical-foliage'), '<p>' + WHY_B + '</p>')}
  {half(C_, pfig('terracotta-format'), '<p>Your original sketch: three individual plants per table, each in its own clay pot.</p><p class="caveat">' + C_CAVEAT + '</p>')}
  {foot(4)}
</section>

<!-- 5 · included + how it works -->
<section class="page ivory">
  {head("What’s included · how it works")}
  <p class="eyebrow">What’s included</p>
  <h2>Delivered, placed, and cleared away.</h2>
  <div class="two">
    <ul class="checks">{included}</ul>
    <dl class="terms">{terms}</dl>
  </div>
  <p class="eyebrow" style="margin-top:26pt">From yes to the opening session</p>
  <ol class="steps">{steps}</ol>
  <p class="note" style="margin-top:26pt;max-width:34em">{NEXT_NEEDS}</p>
  {foot(5)}
</section>

<!-- 6 · season, care, next step -->
<section class="page white">
  {head("A note on the season · next step")}
  <div class="close">
    <div class="ga">
      <p class="eyebrow">A note on the season</p>
      <h2 style="font-size:27pt">{GEORGIA_TITLE}</h2>
      <p>{GEORGIA_BODY}</p>
      <div class="care"><p class="sc">After the event</p><p>{CARE_LINE}</p></div>
    </div>
    <aside class="next">
      <p class="eyebrow">Next step</p>
      <h3>Choose an option and a table count.</h3>
      <p>{NEXT_STEP}</p>
      <div class="contact">{BRAND['name']}<br>{BRAND['phone']}<br>{BRAND['email']}<br>{BRAND['site']}</div>
    </aside>
  </div>
  <p class="sig">Thank you for considering us for the conference.</p>
  <p class="fine" style="margin-top:auto;margin-bottom:8pt">Prices per table include delivery, placement and packing removal; sales tax not included. {VERSION}.</p>
  {foot(6)}
</section>
</body></html>"""
    (V2 / "print/print.html").write_text(html)
    print("wrote", V2 / "print/print.html")


if __name__ == "__main__":
    build_print()
