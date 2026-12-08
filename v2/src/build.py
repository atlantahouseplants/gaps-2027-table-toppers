"""Build v2: web/index.html and print/print.html from content.py. Run from repo root:
    python3 v2/src/build.py
"""
import json
import pathlib
import shutil
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from content import *  # noqa
from diagrams import table_svg, DIAGRAM_CSS

V2 = pathlib.Path("v2")
FOREST, IVORY, CLAY, GOLD, CHAR = "#1B3A2F", "#F6F2E9", "#B07A55", "#B08D57", "#22201D"

MARK = (f'<svg viewBox="0 0 48 48" class="mark" aria-hidden="true"><rect width="48" height="48" rx="9" fill="{FOREST}"/>'
        f'<path d="M24 38 V18" stroke="{IVORY}" stroke-width="2.4" stroke-linecap="round" fill="none"/>'
        f'<path d="M24 22 C16 21 12 15 13 9 C19 10 24 15 24 22 Z" fill="{IVORY}"/>'
        f'<path d="M24 26 C32 25 36 19 35 13 C29 14 24 19 24 26 Z" fill="{IVORY}" opacity=".8"/>'
        f'<circle cx="24" cy="38" r="2.2" fill="{IVORY}"/></svg>')


def fonts_css(prefix):
    f = [("Instrument Serif", 400, "normal", "instrument-serif-latin-400-normal"),
         ("Instrument Serif", 400, "italic", "instrument-serif-latin-400-italic"),
         ("Instrument Sans", 400, "normal", "instrument-sans-latin-400-normal"),
         ("Instrument Sans", 500, "normal", "instrument-sans-latin-500-normal"),
         ("Instrument Sans", 600, "normal", "instrument-sans-latin-600-normal")]
    return "".join(f'@font-face{{font-family:"{n}";font-weight:{w};font-style:{s};font-display:swap;'
                   f'src:url({prefix}{file}.woff2) format("woff2")}}' for n, w, s, file in f)


ROOT_CSS = f""":root{{--forest:{FOREST};--ivory:{IVORY};--clay:{CLAY};--gold:{GOLD};--char:{CHAR};
--paper:#FFFFFF;--rule:#DCD3C2;--muted:#5C5A52;
--serif:"Instrument Serif",Georgia,"Times New Roman",serif;
--sans:"Instrument Sans",-apple-system,"Segoe UI",Helvetica,Arial,sans-serif}}"""


def tier_items_html(t, cls="items"):
    rows = []
    for k, q in t["items"]:
        p = PIECES[k]
        rows.append(f'<li><span class="q">{q}×</span><span class="n">{p["name"]}</span>'
                    f'<span class="v num">{money(p["price"])}</span></li>')
    return f'<ul class="{cls}">' + "".join(rows) + "</ul>"


def fig(name, cls="", sizes=""):
    return (f'<figure class="ph {cls}"><img src="img/{name}.jpg" alt="{ALT[name]}" decoding="async">'
            f'<figcaption>{CAPTIONS[name]}</figcaption></figure>')


# ============================================================================ WEB
def build_web():
    out = V2 / "web"
    shutil.copy(V2 / "hero/hero-illustrative.svg", out / "img/hero-illustrative.svg")
    (out / "img/icon.svg").write_text(MARK.replace('class="mark" aria-hidden="true"', 'xmlns="http://www.w3.org/2000/svg"'))

    tiers_cards = []
    for t in TIERS:
        rec = '<span class="rec">Recommended</span>' if t["recommended"] else ""
        tiers_cards.append(f"""
<article class="tier{' is-rec' if t['recommended'] else ''}" id="tier-{t['id']}">
  <div class="tier-diagram">{table_svg(t['id'], f"Option {t['code']} overhead layout")}</div>
  <p class="tier-code"><span>Option {t['code']}</span> · {t['label']} {rec}</p>
  <h3>{t['name']}</h3>
  <p class="tier-sum">{t['summary']}</p>
  {tier_items_html(t)}
  <div class="tier-price">
    <div><span class="big num">{money(per_table(t))}</span><span class="unit">per table · 3 pieces</span></div>
    <div class="tot"><span class="num" data-total="{t['id']}">{money(total(t, DEFAULT_TABLES))}</span>
      <span class="unit" data-tables-label>for {DEFAULT_TABLES} tables</span></div>
  </div>
</article>""")

    t_a, t_b, t_c = TIERS
    pricing_rows = "".join(
        f'<tr><th scope="row">{n} tables</th><td class="num">{money(total(t_a, n))}</td>'
        f'<td class="num">{money(total(t_a, n)//2)}</td></tr>' for n in (30, 40))

    def compact_tier(t, photo, extra):
        return f"""
<article class="opt" id="option-{t['id']}">
  <div class="opt-head">
    <p class="eyebrow">Option {t['code']} · {t['label']}</p>
    <h3>{t['name']}</h3>
    <p class="lede-s">{t['summary']}</p>
  </div>
  <div class="opt-grid">
    <div class="opt-diagram">{table_svg(t['id'], f"Option {t['code']} overhead layout")}</div>
    <div class="opt-body">
      {tier_items_html(t, 'items items-lg')}
      <p>{extra}</p>
      <dl class="mini-totals">
        <div><dt>Per table</dt><dd class="num">{money(per_table(t))}</dd></div>
        <div><dt>30 tables</dt><dd class="num">{money(total(t,30))}</dd></div>
        <div><dt>40 tables</dt><dd class="num">{money(total(t,40))}</dd></div>
      </dl>
    </div>
  </div>
  {photo}
</article>"""

    included = "".join(f"<li><strong>{a}</strong> {b}</li>" for a, b in INCLUDED)
    terms = "".join(f"<div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in TERMS)
    steps = "".join(f'<li><span class="step-n num">{i}</span><h4>{a}</h4><p>{b}</p></li>'
                    for i, (a, b) in enumerate(TIMELINE, 1))
    presets = "".join(
        f'<button type="button" role="radio" aria-checked="{"true" if n == DEFAULT_TABLES else "false"}" data-n="{n}">{n}</button>'
        for n in PRESETS)
    bar_totals = "".join(
        f'<div class="bar-t{" is-rec" if t["recommended"] else ""}"><span class="bar-code">{t["code"]}</span>'
        f'<span class="num" data-total="{t["id"]}">{money(total(t, DEFAULT_TABLES))}</span></div>' for t in TIERS)
    js_data = json.dumps({t["id"]: per_table(t) for t in TIERS})

    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<link rel="icon" href="img/icon.svg" type="image/svg+xml">
<title>Living table centerpieces — {CLIENT['org']} · {BRAND['name']}</title>
<meta name="description" content="Three living pieces on every table: three options for the {CLIENT['event'].lower()}, {CLIENT['dates']}.">
<link rel="preload" href="fonts/instrument-serif-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/instrument-sans-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<style>
{fonts_css('fonts/')}
{ROOT_CSS}
{DIAGRAM_CSS}
*{{box-sizing:border-box}}
html{{-webkit-text-size-adjust:100%;scroll-behavior:smooth}}
@media (prefers-reduced-motion:reduce){{html{{scroll-behavior:auto}}}}
body{{margin:0;background:var(--ivory);color:var(--forest);font:400 17px/1.6 var(--sans);
  font-feature-settings:"kern","liga";padding-bottom:132px}}
.num{{font-variant-numeric:tabular-nums lining-nums;font-feature-settings:"tnum","lnum"}}
a{{color:var(--forest)}}
.wrap{{max-width:1180px;margin:0 auto;padding:0 22px}}
.measure{{max-width:34em}}
h1,h2,h3,h4{{font-family:var(--serif);font-weight:400;margin:0;letter-spacing:-.005em;line-height:1.05}}
h1{{font-size:clamp(44px,9vw,92px)}}
h2{{font-size:clamp(34px,5.4vw,54px);margin-bottom:.35em}}
h3{{font-size:clamp(28px,3.6vw,36px)}}
h4{{font-size:22px}}
p{{margin:0 0 1em}}
.eyebrow,.tier-code,.sc{{font:600 12px/1.4 var(--sans);letter-spacing:.14em;text-transform:uppercase;color:var(--gold)}}
.rule{{border:0;border-top:1px solid var(--gold);width:56px;margin:0 0 22px}}
/* header */
.top{{display:flex;justify-content:space-between;align-items:center;gap:16px;padding:18px 0;border-bottom:1px solid var(--rule)}}
.brand{{display:flex;align-items:center;gap:10px;font:600 15px var(--sans);letter-spacing:.02em}}
.mark{{width:30px;height:30px}}
.for{{font-size:13px;color:var(--muted);text-align:right}}
/* cover */
.cover{{padding:44px 0 34px}}
.cover .lede{{font-size:clamp(18px,2.2vw,21px);line-height:1.55;max-width:31em;color:var(--char);margin-top:22px}}
.hero{{margin:34px 0 0}}
.hero img{{display:block;width:100%;height:auto;border-radius:2px;background:#2B241D;aspect-ratio:3/2;object-fit:cover}}
figcaption{{font-size:13.5px;line-height:1.45;color:var(--muted);margin-top:10px;max-width:40em}}
figcaption::before{{content:"";display:inline-block;width:14px;border-top:1px solid var(--gold);vertical-align:middle;margin-right:8px}}
.facts{{display:grid;grid-template-columns:1fr 1fr;gap:18px 26px;margin:30px 0 0;padding:22px 0 0;border-top:1px solid var(--rule)}}
.facts dt{{font:600 11.5px/1.3 var(--sans);letter-spacing:.14em;text-transform:uppercase;color:var(--gold)}}
.facts dd{{margin:4px 0 0;font-size:16px;color:var(--char)}}
@media(min-width:820px){{.facts{{grid-template-columns:repeat(4,1fr)}}}}
section{{padding:64px 0;border-top:1px solid var(--rule)}}
section.white{{background:var(--paper)}}
/* tiers */
.tiers{{display:grid;gap:22px;margin-top:30px}}
@media(min-width:900px){{.tiers{{grid-template-columns:repeat(3,1fr)}}}}
.tier{{background:var(--paper);border:1px solid var(--rule);padding:22px 22px 20px;display:flex;flex-direction:column}}
section.white .tier{{background:var(--ivory)}}
.tier.is-rec{{border-color:var(--forest);box-shadow:inset 0 3px 0 var(--gold)}}
.tier-diagram{{max-width:260px;margin:0 auto 16px;width:100%}}
.tier-code span{{color:var(--forest)}}
.rec{{display:inline-block;margin-left:6px;padding:1px 8px;border:1px solid var(--gold);border-radius:20px;color:var(--forest);letter-spacing:.1em;font-size:10.5px}}
.tier h3{{margin:6px 0 8px}}
.tier-sum{{color:var(--char);font-size:16px}}
.items{{list-style:none;margin:4px 0 16px;padding:0;border-top:1px solid var(--rule)}}
.items li{{display:grid;grid-template-columns:2.2em 1fr auto;gap:6px;padding:8px 0;border-bottom:1px solid var(--rule);font-size:15.5px;color:var(--char)}}
.items .q{{color:var(--gold);font-weight:600}}
.items .v{{color:var(--muted)}}
.tier-price{{margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end;gap:12px}}
.big{{font:500 40px/1 var(--sans);letter-spacing:-.02em;display:block}}
.unit{{display:block;font-size:13px;color:var(--muted);margin-top:4px}}
.tot{{text-align:right}}
.tot .num{{font:600 21px/1 var(--sans)}}
.scale-note{{font-size:13.5px;color:var(--muted);margin-top:18px}}
/* option detail */
.opt{{padding-top:8px}}
.opt + .opt{{margin-top:56px;padding-top:44px;border-top:1px solid var(--rule)}}
.opt-head{{max-width:36em}}
.lede-s{{font-size:18px;color:var(--char);margin-top:8px}}
.opt-grid{{display:grid;gap:26px;margin-top:24px;align-items:start}}
@media(min-width:820px){{.opt-grid{{grid-template-columns:minmax(220px,300px) 1fr;gap:48px}}}}
.opt-body p{{max-width:34em;color:var(--char)}}
.items-lg li{{font-size:16.5px}}
.mini-totals{{display:grid;grid-template-columns:repeat(3,1fr);gap:0;margin:20px 0 0;border-top:1px solid var(--forest)}}
.mini-totals div{{padding:12px 0 0}}
.mini-totals dt{{font-size:12px;letter-spacing:.12em;text-transform:uppercase;color:var(--gold);font-weight:600}}
.mini-totals dd{{margin:4px 0 0;font:500 24px/1.1 var(--sans)}}
.photos{{display:grid;gap:22px;margin-top:34px}}
@media(min-width:700px){{.photos{{grid-template-columns:1.25fr 1fr}}}}
.ph{{margin:0}}
.ph img{{display:block;width:100%;height:auto;aspect-ratio:4/3;object-fit:cover;border-radius:2px}}
.ph.wide img{{aspect-ratio:2/1}}
.a-detail{{display:grid;gap:34px}}
@media(min-width:900px){{.a-detail{{grid-template-columns:7fr 5fr;gap:60px}}}}
.why{{font:400 clamp(22px,2.6vw,27px)/1.35 var(--serif);color:var(--forest);margin:18px 0 22px;max-width:24em}}
table.price{{width:100%;border-collapse:collapse;margin:18px 0 8px;font-size:16px}}
table.price th,table.price td{{text-align:left;padding:10px 0;border-bottom:1px solid var(--rule);font-weight:400}}
table.price thead th{{font:600 11.5px var(--sans);letter-spacing:.13em;text-transform:uppercase;color:var(--gold);border-bottom:1px solid var(--forest)}}
table.price td.num,table.price th.num{{text-align:right}}
table.price tbody td:nth-child(2){{font-weight:600;font-size:19px}}
.note{{font-size:14.5px;color:var(--muted);border-left:2px solid var(--gold);padding:2px 0 2px 14px;margin-top:20px}}
.caveat{{background:var(--ivory);border-left:2px solid var(--clay);padding:14px 16px;font-size:16px;color:var(--char)}}
section.white .caveat{{background:var(--ivory)}}
/* included */
.inc-grid{{display:grid;gap:40px;margin-top:26px}}
@media(min-width:900px){{.inc-grid{{grid-template-columns:1fr 1fr;gap:70px}}}}
.checks{{list-style:none;padding:0;margin:0}}
.checks li{{padding:12px 0 12px 30px;border-bottom:1px solid var(--rule);position:relative;color:var(--char)}}
.checks li::before{{content:"";position:absolute;left:2px;top:19px;width:12px;height:6px;border-left:1.6px solid var(--forest);border-bottom:1.6px solid var(--forest);transform:rotate(-45deg)}}
.checks strong{{color:var(--forest);font-weight:600}}
.terms{{margin:0;display:grid;gap:0}}
.terms div{{display:grid;grid-template-columns:7.5em 1fr;gap:10px;padding:12px 0;border-bottom:1px solid var(--rule)}}
.terms dt{{font:600 12px/1.9 var(--sans);letter-spacing:.12em;text-transform:uppercase;color:var(--gold)}}
.terms dd{{margin:0;color:var(--char)}}
.steps{{list-style:none;padding:0;margin:46px 0 0;display:grid;gap:22px;counter-reset:s}}
@media(min-width:820px){{.steps{{grid-template-columns:repeat(4,1fr);gap:0}}.steps li{{padding-right:26px;border-top:1px solid var(--forest);padding-top:18px}}}}
.steps li{{position:relative}}
.step-n{{font:500 13px var(--sans);color:var(--gold);letter-spacing:.1em}}
.steps h4{{margin:6px 0 6px}}
.steps p{{font-size:15.5px;color:var(--char)}}
/* close */
.close-grid{{display:grid;gap:44px}}
@media(min-width:900px){{.close-grid{{grid-template-columns:7fr 5fr;gap:70px}}}}
.ga p{{color:var(--char)}}
.ga h3{{margin-bottom:14px}}
.next{{background:var(--forest);color:var(--ivory);padding:30px 28px}}
.next .eyebrow{{color:var(--gold)}}
.next h3{{color:var(--ivory);margin:6px 0 14px}}
.next p{{color:#E9E3D6}}
.next a{{color:var(--ivory)}}
.contact{{font-size:15px;line-height:1.9;margin-top:18px;padding-top:16px;border-top:1px solid rgba(246,242,233,.25)}}
.care{{margin-top:28px;font-size:15.5px;color:var(--char)}}
footer{{padding:28px 0 40px;font-size:13px;color:var(--muted);border-top:1px solid var(--rule)}}
/* sticky price summary */
.bar{{position:fixed;left:0;right:0;bottom:0;z-index:10;background:rgba(246,242,233,.97);border-top:1px solid var(--forest);
  backdrop-filter:saturate(1.2) blur(6px);-webkit-backdrop-filter:saturate(1.2) blur(6px)}}
.bar-in{{max-width:1180px;margin:0 auto;padding:10px 22px 12px;display:grid;gap:8px 18px;grid-template-columns:1fr;align-items:center}}
.bar-l{{display:flex;align-items:center;gap:12px;flex-wrap:wrap}}
.bar-lbl{{font:600 11px var(--sans);letter-spacing:.14em;text-transform:uppercase;color:var(--gold)}}
.seg{{display:inline-flex;border:1px solid var(--forest);border-radius:2px;overflow:hidden}}
.seg button{{appearance:none;border:0;background:transparent;color:var(--forest);font:600 15px var(--sans);
  font-variant-numeric:tabular-nums;min-width:46px;min-height:40px;padding:0 10px;cursor:pointer}}
.seg button + button{{border-left:1px solid var(--forest)}}
.seg button[aria-checked="true"]{{background:var(--forest);color:var(--ivory)}}
.seg button:focus-visible{{outline:2px solid var(--gold);outline-offset:-4px}}
.bar-totals{{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}}
.bar-t{{display:flex;align-items:baseline;gap:8px;padding:2px 0}}
.bar-t .num{{font:600 19px/1 var(--sans)}}
.bar-code{{font:600 11px var(--sans);letter-spacing:.12em;color:var(--gold)}}
.bar-t.is-rec .bar-code::after{{content:" · rec.";letter-spacing:.06em}}
.bar-fine{{font-size:12px;color:var(--muted);grid-column:1/-1}}
@media(min-width:900px){{.bar-in{{grid-template-columns:auto 1fr;}}.bar-totals{{justify-items:end}}.bar-fine{{grid-column:1/-1}}body{{padding-bottom:112px}}}}
@media print{{.bar{{display:none}}}}
</style>
</head>
<body>
<div class="wrap">
  <header class="top">
    <div class="brand">{MARK}<span>{BRAND['name']}</span></div>
    <div class="for">Prepared for {CLIENT['contact']}<br>{CLIENT['org']}</div>
  </header>

  <div class="cover">
    <p class="eyebrow">Table centerpieces · {CLIENT['event']} · {CLIENT['dates']}</p>
    <h1>Three living pieces<br>on every table.</h1>
    <p class="lede">Low planted centerpieces for your banquet rounds at the {CLIENT['venue']}. Grown in Atlanta, placed on every table before the opening session, and easy for guests to carry home. Three options below — the choice is yours.</p>
    <figure class="hero">
      <img src="img/hero-illustrative.svg" width="1560" height="1040" alt="Illustrative render: an ivory-linen banquet round with a low trio of plain ceramic bowls — a tropical dish in the center and a succulent dish on each side.">
      <figcaption>{CAPTIONS['hero']}</figcaption>
    </figure>
    <dl class="facts">
      <div><dt>Event</dt><dd>{CLIENT['dates']}</dd></div>
      <div><dt>Venue</dt><dd>{CLIENT['venue']}</dd></div>
      <div><dt>On each table</dt><dd>Three pieces</dd></div>
      <div><dt>Delivery &amp; placement</dt><dd>Included in every price</dd></div>
    </dl>
  </div>
</div>

<section class="white" id="options">
  <div class="wrap">
    <p class="eyebrow">What arrives on the table</p>
    <h2>Three options, side by side.</h2>
    <p class="measure" style="color:var(--char)">{TABLE_NOTE} Use the table count at the bottom of the page — every total updates.</p>
    <div class="tiers">{''.join(tiers_cards)}</div>
    <p class="scale-note">{CAPTIONS['diagram']}</p>
  </div>
</section>

<section id="option-a-detail">
  <div class="wrap a-detail">
    <div>
      <p class="eyebrow">Option A · What we’d do · Recommended</p>
      <h2>{t_a['name']}</h2>
      <p class="why">{WHY_A}</p>
      {tier_items_html(t_a, 'items items-lg')}
      <table class="price">
        <thead><tr><th scope="col">Tables</th><th scope="col" class="num">Total</th><th scope="col" class="num">50% deposit</th></tr></thead>
        <tbody>{pricing_rows}</tbody>
      </table>
      <p class="note">{AVAILABILITY_A}</p>
    </div>
    <div>
      <div style="max-width:300px">{table_svg('a', 'Option A overhead layout')}</div>
      <div class="photos" style="grid-template-columns:1fr">
        {fig('succulent-bowl-white-a')}
        {fig('succulent-mini')}
      </div>
    </div>
  </div>
</section>

<section class="white" id="options-b-c">
  <div class="wrap">
    <p class="eyebrow">The other two</p>
    <h2>Options B and C.</h2>
    {compact_tier(t_b, '<div class="photos">' + fig('tropical-foliage') + fig('succulent-detail') + '</div>', WHY_B)}
    {compact_tier(t_c, '<div class="photos" style="grid-template-columns:1fr">' + fig('terracotta-format', 'wide') + '</div>', '<span class="caveat" style="display:block">' + C_CAVEAT + '</span>')}
  </div>
</section>

<section id="included">
  <div class="wrap">
    <p class="eyebrow">What’s included · how it works</p>
    <h2>Delivered, placed, and cleared away.</h2>
    <div class="inc-grid">
      <div><ul class="checks">{included}</ul></div>
      <div><dl class="terms">{terms}</dl></div>
    </div>
    <ol class="steps">{steps}</ol>
    <p class="note">{NEXT_NEEDS}</p>
  </div>
</section>

<section class="white" id="next">
  <div class="wrap close-grid">
    <div class="ga">
      <p class="eyebrow">A note on the season</p>
      <h3>{GEORGIA_TITLE}</h3>
      <p>{GEORGIA_BODY}</p>
      <p class="care"><span class="sc">After the event</span><br>{CARE_LINE}</p>
    </div>
    <aside class="next">
      <p class="eyebrow">Next step</p>
      <h3>Choose an option and a table count.</h3>
      <p>{NEXT_STEP}</p>
      <div class="contact">{BRAND['name']}<br>
        <a href="tel:+14049376056">{BRAND['phone']}</a><br>
        <a href="mailto:{BRAND['email']}">{BRAND['email']}</a><br>
        <a href="https://{BRAND['site']}">{BRAND['site']}</a></div>
    </aside>
  </div>
</section>

<footer><div class="wrap">{BRAND['name']} · Prepared for {CLIENT['org']} · Prices per table include delivery and placement; sales tax not included. · {VERSION}</div></footer>

<div class="bar" role="region" aria-label="Price summary">
  <div class="bar-in">
    <div class="bar-l"><span class="bar-lbl" id="seg-lbl">Tables</span>
      <div class="seg" role="radiogroup" aria-labelledby="seg-lbl">{presets}</div></div>
    <div class="bar-totals" aria-live="polite">{bar_totals}</div>
    <div class="bar-fine">Totals for <span class="num" data-tables>{DEFAULT_TABLES}</span> tables · 3 pieces per table · delivery &amp; placement included · sales tax not included</div>
  </div>
</div>

<script>
(function(){{
  var PER={js_data}, n={DEFAULT_TABLES};
  var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  function fmt(v){{return '$'+Math.round(v).toLocaleString('en-US');}}
  function animate(el,from,to){{
    if(reduce||from===to){{el.textContent=fmt(to);return;}}
    var t0=null,d=480;
    function step(t){{if(!t0)t0=t;var p=Math.min(1,(t-t0)/d),e=1-Math.pow(1-p,3);
      el.textContent=fmt(from+(to-from)*e);if(p<1)requestAnimationFrame(step);}}
    requestAnimationFrame(step);
  }}
  function set(next){{
    var prev=n;n=next;
    document.querySelectorAll('[data-total]').forEach(function(el){{
      var k=el.getAttribute('data-total');animate(el,PER[k]*prev,PER[k]*n);}});
    document.querySelectorAll('[data-tables]').forEach(function(el){{el.textContent=n;}});
    document.querySelectorAll('[data-tables-label]').forEach(function(el){{el.textContent='for '+n+' tables';}});
    document.querySelectorAll('.seg button').forEach(function(b){{
      var on=+b.dataset.n===n;b.setAttribute('aria-checked',on?'true':'false');b.tabIndex=on?0:-1;}});
  }}
  var btns=[].slice.call(document.querySelectorAll('.seg button'));
  btns.forEach(function(b,i){{
    b.tabIndex=b.getAttribute('aria-checked')==='true'?0:-1;
    b.addEventListener('click',function(){{set(+b.dataset.n);}});
    b.addEventListener('keydown',function(e){{
      var j=e.key==='ArrowRight'||e.key==='ArrowDown'?i+1:e.key==='ArrowLeft'||e.key==='ArrowUp'?i-1:null;
      if(j===null)return;e.preventDefault();j=(j+btns.length)%btns.length;btns[j].focus();set(+btns[j].dataset.n);}});
  }});
}})();
</script>
</body>
</html>
"""
    (out / "index.html").write_text(html)
    print("wrote", out / "index.html")


if __name__ == "__main__":
    build_web()
    if "--print" in sys.argv or True:
        from build_print import build_print
        build_print()
