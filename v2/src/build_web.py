"""Build the web menu: v2/web/index.html (+ img/, fonts/). Run from the repo root."""
import json, pathlib, shutil, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from menu import *  # noqa

OUT = pathlib.Path("v2/web")
PHOTOS = pathlib.Path("v2/assets/photos")
RENDERS = pathlib.Path("v2/assets/renders")
FONTS = ["instrument-serif-latin-400-normal", "instrument-serif-latin-400-italic",
         "instrument-sans-latin-400-normal", "instrument-sans-latin-500-normal", "instrument-sans-latin-600-normal"]

MARK = ('<svg viewBox="0 0 48 48" class="mark" aria-hidden="true"><rect width="48" height="48" rx="10" fill="#1B3A2F"/>'
        '<path d="M24 38 V18" stroke="#F6F2E9" stroke-width="2.4" stroke-linecap="round" fill="none"/>'
        '<path d="M24 22 C16 21 12 15 13 9 C19 10 24 15 24 22 Z" fill="#F6F2E9"/>'
        '<path d="M24 26 C32 25 36 19 35 13 C29 14 24 19 24 26 Z" fill="#F6F2E9" opacity=".8"/></svg>')


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def font_face(prefix):
    spec = [("Instrument Serif", 400, "normal", FONTS[0]), ("Instrument Serif", 400, "italic", FONTS[1]),
            ("Instrument Sans", 400, "normal", FONTS[2]), ("Instrument Sans", 500, "normal", FONTS[3]),
            ("Instrument Sans", 600, "normal", FONTS[4])]
    return "".join(f'@font-face{{font-family:"{n}";font-weight:{w};font-style:{s};font-display:swap;src:url({prefix}{f}.woff2) format("woff2")}}'
                   for n, w, s, f in spec)


def contents(items):
    return " + ".join(f'{q}× {label(i)}' for i, q in items)


def look_cards():
    out = []
    for l in LOOKS:
        pt = per_table(l["items"])
        tag = f'<span class="tag{" pick" if l["tag"].startswith("Our pick") else ""}">{esc(l["tag"])}</span>' if l["tag"] else ""
        out.append(f'''<article class="look{" is-pick" if l["tag"] and l["tag"].startswith("Our pick") else ""}">
<figure><img src="img/render-{l["render"]}-card.jpg" alt="Illustrative render: {esc(contents(l["items"]))} on a banquet table"></figure>
<div class="look-b"><div class="look-h"><h3>{esc(l["name"])}</h3>{tag}</div>
<p class="contents">{esc(contents(l["items"]))}</p>
<p>{esc(l["line"])}</p>
<dl class="totals"><div><dt>Per table</dt><dd class="num">{unit(pt)}</dd></div>
<div><dt>30 tables</dt><dd class="num">{money(pt*30)}</dd></div><div><dt>40 tables</dt><dd class="num">{money(pt*40)}</dd></div></dl>
<button type="button" class="ghost" data-preset="{l["id"]}">Start building from this</button></div></article>''')
    return "".join(out)


def family_rows():
    out = []
    for f in FAMILIES:
        lead_alt = {"garden": "An 8-inch garden bowl of tropical foliage in a carved brown ceramic bowl, in the greenhouse",
                    "succulent": "Three 6-inch succulent dishes side by side",
                    "bromeliad": "A bromeliad bowl with red, yellow and magenta blooms, in the greenhouse",
                    "basket": "A 10-inch garden basket with pink kalanchoe and foliage",
                    "single": "Small succulents in clay terracotta pots"}[f["id"]]
        mto = '<span class="mto">Made to order</span>' if f["mto"] else ""
        rows = "".join(f'''<li><img src="img/{i["photo"]}.jpg" alt="{esc(label(i["id"]))}">
<div class="sz"><b>{esc(label(i["id"]))}</b><span>{esc(i["detail"])}</span></div>
<div class="pr"><span class="reg num">Regular {unit(i["regular"])}</span><span class="np num">{unit(P[i["id"]]["price"])}</span></div></li>''' for i in f["items"])
        out.append(f'''<article class="fam" id="fam-{f["id"]}">
<figure class="fam-lead"><img src="img/{f["lead"]}.jpg" alt="{esc(lead_alt)}"></figure>
<div class="fam-b"><div class="fam-h"><h3>{esc(f["name"])}</h3>{mto}</div><p>{esc(f["blurb"])}</p>
<ul class="sizes">{rows}</ul></div></article>''')
    return "".join(out)


def builder_rows():
    return "".join(f'''<li class="b-row" data-id="{p["id"]}"><img src="img/{p["photo"]}.jpg" alt="">
<div class="b-name"><span>{esc(label(p["id"]))}</span><span class="num muted">{unit(p["price"])} each</span></div>
<div class="step"><button type="button" class="dec" aria-label="One fewer {esc(label(p["id"]))}">−</button>
<output class="num" aria-live="polite">0</output>
<button type="button" class="inc" aria-label="One more {esc(label(p["id"]))}">+</button></div></li>''' for p in PIECES)


CSS = """
:root{--forest:#1B3A2F;--ivory:#F6F2E9;--linen:#EEE7DA;--clay:#B07A55;--gold:#B08D57;--ink:#22201D;--muted:#6A665C;--rule:#E1D9CA;--white:#FFFFFF;
--serif:"Instrument Serif",Georgia,serif;--sans:"Instrument Sans",-apple-system,"Segoe UI",Helvetica,Arial,sans-serif}
*{box-sizing:border-box;min-width:0}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*::before,*::after{animation:none!important;transition:none!important}}
body{margin:0;background:var(--ivory);color:var(--ink);font:400 17px/1.6 var(--sans);overflow-x:clip}
.num{font-variant-numeric:tabular-nums lining-nums;font-feature-settings:"tnum","lnum"}
img{display:block;max-width:100%}
h1,h2,h3{font-family:var(--serif);font-weight:400;color:var(--forest);margin:0;line-height:1.05;text-wrap:balance}
h1{font-size:clamp(44px,7vw,82px);letter-spacing:-.01em}
h2{font-size:clamp(34px,4.6vw,52px)}
h3{font-size:clamp(25px,2.6vw,30px)}
p{margin:0 0 .9em}
.wrap{max-width:1200px;margin:0 auto;padding:0 clamp(18px,4vw,40px)}
section{padding:clamp(56px,8vw,100px) 0}
.white{background:var(--white)}
.kicker{font-size:15px;color:var(--clay);font-weight:600;margin-bottom:10px}
.muted{color:var(--muted)}
.top{display:flex;justify-content:space-between;align-items:center;gap:16px;padding:18px 0}
.brand{display:flex;align-items:center;gap:10px;font-weight:600;color:var(--forest);font-size:16px}
.mark{width:32px;height:32px}
.for{font-size:14px;color:var(--muted);text-align:right;line-height:1.4}
/* hero */
.hero{padding:clamp(20px,4vw,48px) 0 clamp(48px,6vw,80px)}
.hero-t{display:grid;gap:18px;margin-bottom:28px}
@media(min-width:900px){.hero-t{grid-template-columns:1.1fr 1fr;align-items:end;gap:56px}}
.lede{font-size:clamp(18px,1.9vw,20px);line-height:1.55;margin:0}
.hero figure{margin:0}
.hero img{width:100%;height:auto;aspect-ratio:3/2;object-fit:cover;border-radius:10px}
figcaption,.cap{font-size:13.5px;color:var(--muted);margin-top:10px;line-height:1.45}
.facts{display:flex;flex-wrap:wrap;gap:8px 26px;margin:22px 0 0;padding:0;list-style:none;font-size:16px}
.facts b{color:var(--forest);font-weight:600}
/* section heads */
.sec-head{display:grid;gap:14px;margin-bottom:clamp(26px,4vw,40px)}
@media(min-width:900px){.sec-head{grid-template-columns:1fr 1fr;align-items:end;gap:48px}}
.sec-head p{color:var(--muted);margin:0;max-width:32em}
/* looks */
.looks{display:grid;gap:24px}
@media(min-width:900px){.looks{grid-template-columns:1fr 1fr}}
.look{background:var(--white);border:1px solid var(--rule);border-radius:12px;overflow:hidden;display:flex;flex-direction:column}
.look.is-pick{border:2px solid var(--forest)}
.look figure{margin:0}
.look img{width:100%;height:auto;aspect-ratio:16/10;object-fit:cover}
.look-b{padding:20px 22px 22px;display:flex;flex-direction:column;flex:1}
.look-h{display:flex;flex-wrap:wrap;gap:8px 12px;align-items:center;margin-bottom:6px}
.contents{font-size:15px;color:var(--clay);font-weight:600;margin-bottom:8px}
.look-b p{font-size:16px}
.tag{font-size:13px;font-weight:600;border-radius:20px;padding:3px 10px;background:var(--linen);color:var(--forest);white-space:nowrap}
.tag.pick{background:var(--forest);color:var(--ivory)}
.totals{display:grid;grid-template-columns:repeat(3,1fr);margin:auto 0 0;padding-top:14px;border-top:1px solid var(--rule)}
.totals dt{font-size:13.5px;color:var(--muted)}
.totals dd{margin:2px 0 0;font-size:25px;font-weight:500;color:var(--forest)}
.ghost{margin-top:16px;align-self:flex-start;background:none;border:1px solid var(--forest);color:var(--forest);font:600 15px var(--sans);border-radius:24px;padding:10px 18px;min-height:44px;cursor:pointer}
.ghost:hover{background:var(--forest);color:var(--ivory)}
.ghost:focus-visible,.step button:focus-visible,.seg button:focus-visible,.chip:focus-visible,.seg input:focus-visible{outline:2px solid var(--gold);outline-offset:2px}
.note{font-size:14.5px;color:var(--muted);margin-top:22px;max-width:46em}
/* why band */
.why{background:var(--forest);color:var(--ivory);padding:clamp(40px,6vw,64px) 0}
.why-g{display:grid;gap:18px}
@media(min-width:900px){.why-g{grid-template-columns:1fr 1.4fr;gap:56px;align-items:center}}
.why h2{color:var(--ivory)}
.why p{color:#E6E0D2;font-size:18px;margin:0}
.why-l{margin:16px 0;padding:0;list-style:none;counter-reset:w;display:grid;gap:12px}
.why-l li{counter-increment:w;padding-left:40px;position:relative;color:#E6E0D2;font-size:17px;line-height:1.5}
.why-l li::before{content:counter(w);position:absolute;left:0;top:0;width:26px;height:26px;border-radius:50%;background:var(--ivory);color:var(--forest);font-weight:600;font-size:14px;display:grid;place-items:center}
.why-l b{color:var(--ivory);font-weight:600}
.why .why-c{font-size:16px;color:#C9C2B2}
/* menu families */
.fam{display:grid;gap:22px;padding:28px 0;border-top:1px solid var(--rule)}
.fam:first-of-type{border-top:0;padding-top:0}
@media(min-width:880px){.fam{grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:44px;align-items:start}}
.fam-lead{margin:0}
.fam-lead img{width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:10px}
.fam-h{display:flex;flex-wrap:wrap;align-items:center;gap:8px 12px;margin-bottom:8px}
.mto{font-size:12.5px;color:var(--clay);border:1px solid var(--clay);border-radius:20px;padding:1px 9px}
.fam-b>p{font-size:16px;max-width:36em}
.sizes{list-style:none;margin:14px 0 0;padding:0}
.sizes li{display:grid;grid-template-columns:76px 1fr auto;gap:14px;align-items:center;padding:12px 0;border-top:1px solid var(--rule)}
.sizes img{width:76px;height:76px;border-radius:8px;object-fit:cover}
.sz{display:flex;flex-direction:column;line-height:1.35}
.sz b{color:var(--forest);font-weight:600;font-size:17px}
.sz span{font-size:14.5px;color:var(--muted)}
.pr{display:flex;flex-direction:column;align-items:flex-end;line-height:1.2}
.reg{font-size:13.5px;color:var(--muted)}
.np{font-size:27px;font-weight:500;color:var(--forest)}
.price-note{background:var(--linen);border-radius:10px;padding:14px 18px;font-size:15px;color:var(--ink);margin-bottom:30px}
/* builder */
.builder{display:grid;gap:28px;align-items:start}
@media(min-width:960px){.builder{grid-template-columns:1.35fr 1fr}}
.b-list{list-style:none;margin:0;padding:0;background:var(--ivory);border-radius:12px}
.b-row{display:grid;grid-template-columns:52px 1fr auto;gap:14px;align-items:center;padding:9px 14px;border-bottom:1px solid var(--rule)}
.b-row:last-child{border-bottom:0}
.b-row img{width:52px;height:52px;border-radius:8px;object-fit:cover}
.b-name{display:flex;flex-direction:column;line-height:1.3}
.b-name span:first-child{font-weight:500;color:var(--forest)}
.b-name .muted{font-size:14.5px}
.step{display:flex;align-items:center;gap:4px}
.step button{width:44px;height:44px;border-radius:50%;border:1px solid var(--forest);background:var(--white);color:var(--forest);font-size:22px;line-height:1;cursor:pointer}
.step button:disabled{opacity:.3;cursor:default}
.step output{min-width:28px;text-align:center;font-weight:600;font-size:18px}
.b-row.on{background:var(--white)}
.sum{background:var(--forest);color:var(--ivory);border-radius:12px;padding:24px}
@media(min-width:960px){.sum{position:sticky;top:20px}}
.sum h3{color:var(--ivory);font-size:28px;margin-bottom:14px}
.lbl{font-size:14px;color:#D9D3C4;display:block;margin-bottom:8px}
.seg{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-bottom:16px}
.seg button{min-height:44px;min-width:56px;border-radius:24px;border:1px solid rgba(246,242,233,.5);background:transparent;color:var(--ivory);font:600 16px var(--sans);cursor:pointer;padding:0 14px}
.seg button[aria-pressed="true"]{background:var(--ivory);color:var(--forest);border-color:var(--ivory)}
.seg input{width:84px;min-height:44px;border-radius:24px;border:1px solid rgba(246,242,233,.5);background:transparent;color:var(--ivory);font:600 16px var(--sans);text-align:center}
.seg input::placeholder{color:#BDB6A6}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:18px}
.chip{min-height:40px;border-radius:20px;border:1px solid rgba(246,242,233,.4);background:transparent;color:var(--ivory);font:500 14.5px var(--sans);padding:0 14px;cursor:pointer}
.chip:hover{background:rgba(246,242,233,.12)}
.lines{list-style:none;margin:0 0 14px;padding:0;font-size:15px;color:#E6E0D2;min-height:24px}
.lines li{display:flex;justify-content:space-between;gap:12px;padding:3px 0}
.res{border-top:1px solid rgba(246,242,233,.25);padding-top:12px;display:grid;gap:6px;margin-bottom:12px}
.res div{display:flex;justify-content:space-between;align-items:baseline;gap:12px}
.res .k{font-size:15px;color:#D9D3C4}
.res .v{font-size:22px;font-weight:500}
.res .total .v{font-size:38px;letter-spacing:-.01em}
.warn{font-size:14.5px;color:#F2C9A8;min-height:1em;margin:4px 0 0}
.sum .fine{font-size:13.5px;color:#C9C2B2;margin-top:12px}
/* details */
.det{display:grid;gap:36px}
@media(min-width:900px){.det{grid-template-columns:repeat(3,1fr);gap:48px}}
.det h3{font-size:26px;margin-bottom:12px}
.ticks,.steps{list-style:none;padding:0;margin:0}
.ticks li{padding:9px 0 9px 28px;position:relative;border-bottom:1px solid var(--rule);font-size:16px}
.ticks li::before{content:"";position:absolute;left:3px;top:16px;width:11px;height:6px;border-left:2px solid var(--forest);border-bottom:2px solid var(--forest);transform:rotate(-45deg)}
.terms{margin:0}.terms div{padding:9px 0;border-bottom:1px solid var(--rule);font-size:16px}
.terms dt{font-weight:600;color:var(--forest);display:inline}.terms dd{display:inline;margin:0}
.steps{counter-reset:s}
.steps li{counter-increment:s;padding:9px 0 9px 36px;position:relative;border-bottom:1px solid var(--rule);font-size:16px}
.steps li::before{content:counter(s);position:absolute;left:0;top:9px;width:24px;height:24px;border-radius:50%;border:1px solid var(--forest);display:grid;place-items:center;font-size:13px;font-weight:600;color:var(--forest)}
.steps b{color:var(--forest)}
.deliv{margin-top:14px;font-size:15.5px;color:var(--ink)}
.close{display:grid;gap:28px;margin-top:clamp(44px,6vw,68px)}
@media(min-width:900px){.close{grid-template-columns:1.2fr 1fr;gap:44px}}
.season{background:var(--linen);border-radius:12px;padding:24px 26px}
.season h3{font-size:26px;margin-bottom:10px}
.season p{font-size:16px}
.next{background:var(--forest);color:var(--ivory);border-radius:12px;padding:26px}
.next h3{color:var(--ivory);margin-bottom:10px}
.next p{color:#E6E0D2}
.next .contact{margin-top:14px;padding-top:12px;border-top:1px solid rgba(246,242,233,.25);font-size:16px;line-height:1.9}
.next a{color:var(--ivory)}
footer{padding:28px 0 44px;font-size:14px;color:var(--muted)}
.gallery{display:grid;gap:18px;grid-template-columns:repeat(2,minmax(0,1fr))}
@media(min-width:760px){.gallery{grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}}
.gallery figure{margin:0}
.gallery img{width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;border-radius:8px}
.gallery figcaption{margin-top:7px;font-size:14px}
@media(max-width:600px){.sizes li{grid-template-columns:60px 1fr auto;gap:10px}.sizes img{width:60px;height:60px}.np{font-size:23px}.totals dd{font-size:21px}}
"""

JS = r"""
{
const P=__PIECES__, LOOKS=__LOOKS__, MIN=__MIN__;
const q={}; P.forEach(p=>q[p.id]=0);
let tables=30;
const cents=v=>'$'+v.toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:2});
const fmt=v=>Math.abs(v-Math.round(v))<0.005?'$'+Math.round(v).toLocaleString('en-US'):cents(v);
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
function render(){
  let per=0, n=0; const lines=[];
  P.forEach(p=>{const k=q[p.id]; per+=k*p.price; n+=k;
    const row=document.querySelector(`.b-row[data-id="${p.id}"]`);
    row.querySelector('output').textContent=k; row.classList.toggle('on',k>0);
    row.querySelector('.dec').disabled=k===0; row.querySelector('.inc').disabled=k>=12;
    if(k) lines.push(`<li><span>${k} × ${p.label}</span><span class="num">${cents(k*p.price)}</span></li>`);});
  per=Math.round(per*100)/100;
  $('#lines').innerHTML=lines.join('')||'<li><span>Add pieces with the + buttons.</span></li>';
  const total=Math.round(per*tables*100)/100;
  $('#per').textContent=cents(per); $('#pcs').textContent=n+' per table · '+(n*tables)+' total';
  $('#total').textContent=fmt(total); $('#dep').textContent=fmt(Math.round(total*50)/100);
  $('#tlabel').textContent=tables+' tables';
  $('#warn').textContent = per>0 && total<MIN ? `Below our $1,000 order minimum — add a piece, or ${Math.ceil(MIN/per)}+ tables.` : '';
}
$$('.b-row').forEach(r=>{const id=r.dataset.id;
  r.querySelector('.inc').addEventListener('click',()=>{q[id]=Math.min(12,q[id]+1);render();});
  r.querySelector('.dec').addEventListener('click',()=>{q[id]=Math.max(0,q[id]-1);render();});});
function setTables(n,btn){tables=n;$$('.seg button').forEach(b=>b.setAttribute('aria-pressed',b===btn?'true':'false'));render();}
$$('.seg button').forEach(b=>b.addEventListener('click',()=>{$('#other').value='';setTables(+b.dataset.n,b);}));
$('#other').addEventListener('input',e=>{const v=parseInt(e.target.value,10); if(v>0&&v<500) setTables(v,null);});
function preset(id){const l=LOOKS.find(x=>x.id===id); P.forEach(p=>q[p.id]=0); l.items.forEach(([pid,k])=>q[pid]=k); render();}
$$('[data-preset]').forEach(b=>b.addEventListener('click',()=>{preset(b.dataset.preset); document.getElementById('build').scrollIntoView({block:'start'});}));
$$('.chip[data-chip]').forEach(b=>b.addEventListener('click',()=>{ if(b.dataset.chip==='clear'){P.forEach(p=>q[p.id]=0);render();} else preset(b.dataset.chip);}));
preset('one');
}
"""


def build():
    (OUT / "img").mkdir(parents=True, exist_ok=True)
    for f in (OUT / "img").glob("*"):
        f.unlink()
    for f in PHOTOS.glob("*.jpg"):
        shutil.copy(f, OUT / "img" / f.name)
    for k in ["trio", "one-bowl", "bromeliad", "favors"]:
        shutil.copy(RENDERS / f"{k}.jpg", OUT / "img" / f"render-{k}.jpg")
        shutil.copy(RENDERS / f"{k}-card.jpg", OUT / "img" / f"render-{k}-card.jpg")
    (OUT / "img/icon.svg").write_text(MARK.replace('class="mark" aria-hidden="true"', 'xmlns="http://www.w3.org/2000/svg"'))

    js = (JS.replace("__PIECES__", json.dumps([{"id": p["id"], "label": label(p["id"]), "price": p["price"]} for p in PIECES]))
            .replace("__LOOKS__", json.dumps([{"id": l["id"], "items": l["items"]} for l in LOOKS]))
            .replace("__MIN__", str(MINIMUM)))
    included = "".join(f"<li>{esc(x)}</li>" for x in INCLUDED)
    terms = "".join(f"<div><dt>{esc(a)}.</dt> <dd>{esc(b)}</dd></div>" for a, b in TERMS)
    steps = "".join(f"<li><b>{esc(a)}.</b> {esc(b)}</li>" for a, b in STEPS)
    why_points = "".join(f"<li><b>{esc(a)}.</b> {esc(b)}</li>" for a, b in WHY_POINTS)
    gallery = "".join(f'<figure><img src="img/{f}.jpg" alt="{esc(c)}" loading="lazy" width="720" height="900"><figcaption>{esc(c)}</figcaption></figure>' for f, c, _ in GALLERY)
    chips = "".join(f'<button type="button" class="chip" data-chip="{l["id"]}">{esc(l["name"])}</button>' for l in LOOKS)

    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>Table centerpieces — {esc(CLIENT['org'])}</title>
<link rel="icon" href="img/icon.svg" type="image/svg+xml">
<link rel="preload" href="fonts/{FONTS[0]}.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/{FONTS[2]}.woff2" as="font" type="font/woff2" crossorigin>
<style>
/* VOICE: a grower's price menu handed across the desk — calm, specific, photo-led.
   IDEA: four table looks shown on a real banquet table, then the full menu of pieces with prices.
   PICTURE: illustrative table renders for the looks; real greenhouse photos for every piece.
   COLOUR+TYPE: ivory and white, forest ink, clay accent; Instrument Serif + Sans, tabular prices.
   LAYOUT: hero render; 2x2 looks; why-ready-made band; family rows; builder; details. */
{font_face('fonts/')}
{CSS}
</style>
</head>
<body>
<div class="wrap"><header class="top"><div class="brand">{MARK}<span>{BRAND['name']}</span></div>
<div class="for">Prepared for {esc(CLIENT['contact'])}<br>{esc(CLIENT['org'])}</div></header></div>

<section class="hero"><div class="wrap">
  <div class="hero-t">
    <div><p class="kicker">Your annual conference · {CLIENT['dates']}</p><h1>Living centerpieces for your tables</h1></div>
    <p class="lede">Four ways to set your banquet tables with fresh plants from our growers in Florida and here in Atlanta, the full menu of pieces with prices, and an easy way to build your own mix. Every price includes our 10% nonprofit discount and delivery to the {CLIENT['venue']}.</p>
  </div>
  <figure><img src="img/render-trio.jpg" width="1800" height="1200" alt="Illustrative render: a banquet table with an 8-inch garden bowl between two 6-inch succulent dishes."><figcaption>{esc(RENDER_NOTE)}</figcaption></figure>
  <ul class="facts"><li><b>{CLIENT['dates']}</b></li><li>{CLIENT['venue']}</li><li>Priced for 30 and 40 tables</li><li>10% nonprofit discount applied</li></ul>
</div></section>

<section class="white" id="ideas"><div class="wrap">
  <div class="sec-head"><div><p class="kicker">Table ideas</p><h2>Four ways to set your tables</h2></div>
    <p>{esc(TABLE_NOTE)}</p></div>
  <div class="looks">{look_cards()}</div>
  <p class="note">{esc(RENDER_NOTE)}</p>
</div></section>

<div class="why"><div class="wrap why-g"><h2>{esc(WHY_TITLE)}</h2><div><p>{esc(WHY_INTRO)}</p><ol class="why-l">{why_points}</ol><p class="why-c">{esc(WHY_CLOSE)}</p></div></div></div>

<section id="menu"><div class="wrap">
  <div class="sec-head"><div><p class="kicker">The menu</p><h2>Every piece, with its price</h2></div>
    <p>{esc(MTO_NOTE)}</p></div>
  <p class="price-note">{esc(PRICE_NOTE)}</p>
  {family_rows()}
  <p class="note">{esc(PHOTO_NOTE)}</p>
</div></section>

<section class="white" id="build"><div class="wrap">
  <div class="sec-head"><div><p class="kicker">Build your own</p><h2>Mix your own table</h2></div>
    <p>Choose how many of each piece go on one table. The total updates as you go. One to three centerpieces per table, plus a favor at each seat if you like.</p></div>
  <div class="builder">
    <ul class="b-list">{builder_rows()}</ul>
    <aside class="sum" aria-label="Your table">
      <h3>Your table</h3>
      <span class="lbl">Start from an idea</span>
      <div class="chips">{chips}<button type="button" class="chip" data-chip="clear">Clear</button></div>
      <ul class="lines" id="lines"></ul>
      <div class="res"><div><span class="k">Per table</span><span class="v num" id="per">$0.00</span></div>
        <div><span class="k">Pieces</span><span class="num" id="pcs" style="font-size:15px">0</span></div></div>
      <span class="lbl">Number of tables</span>
      <div class="seg" role="group" aria-label="Number of tables">
        <button type="button" data-n="30" aria-pressed="true">30</button><button type="button" data-n="40" aria-pressed="false">40</button>
        <input id="other" type="number" inputmode="numeric" min="1" max="499" placeholder="Other" aria-label="Other number of tables"></div>
      <div class="res"><div class="total"><span class="k">Total for <span id="tlabel">30 tables</span></span><span class="v num" id="total">$0</span></div>
        <div><span class="k">50% deposit to book</span><span class="num" id="dep">$0</span></div></div>
      <p class="warn" id="warn" aria-live="polite"></p>
      <p class="fine">Includes our 10% nonprofit discount and delivery to the {CLIENT['venue']}. Sales tax not included.</p>
    </aside>
  </div>
</div></section>

<section id="details"><div class="wrap">
  <div class="sec-head"><div><p class="kicker">The details</p><h2>Simple to order, delivered to the Hyatt</h2></div></div>
  <div class="det">
    <div><h3>Included</h3><ul class="ticks">{included}</ul><p class="deliv">{esc(DELIVERY)}</p></div>
    <div><h3>Terms</h3><dl class="terms">{terms}</dl></div>
    <div><h3>How it works</h3><ol class="steps">{steps}</ol></div>
  </div>
  <div class="close">
    <div class="season"><h3>A note on native Georgia plants</h3><p>{esc(GEORGIA)}</p><p class="muted" style="margin:0">{esc(CARE)}</p></div>
    <div class="next"><h3>Next step</h3><p>{esc(NEXT)}</p><p style="font-size:15px">{esc(NEXT_NEEDS)}</p>
      <div class="contact">{BRAND['name']}<br>{BRAND['phone']}<br><a href="mailto:{BRAND['email']}">{BRAND['email']}</a><br><a href="https://{BRAND['site']}">{BRAND['site']}</a></div></div>
  </div>
</div></section>
<section class="white" id="gallery"><div class="wrap">
  <div class="sec-head"><div><p class="kicker">Gallery</p><h2>{esc(GALLERY_TITLE)}</h2></div><p>{esc(GALLERY_INTRO)}</p></div>
  <div class="gallery">{gallery}</div>
</div></section>

<footer><div class="wrap">{BRAND['name']} · Prepared for {esc(CLIENT['org'])} · Prices include our 10% nonprofit discount and delivery; sales tax not included · {VERSION}</div></footer>
<script>{js}</script>
</body>
</html>"""
    (OUT / "index.html").write_text(html)
    print("wrote", OUT / "index.html")


if __name__ == "__main__":
    build()
