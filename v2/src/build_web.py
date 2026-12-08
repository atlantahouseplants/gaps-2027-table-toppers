"""Build the web menu: v2/web/index.html (+ img/, fonts/). Run from the repo root."""
import json, pathlib, shutil, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from menu import *  # noqa

OUT = pathlib.Path("v2/web")
TILES = pathlib.Path("v2/assets/tiles")
FONTS = ["instrument-serif-latin-400-normal", "instrument-serif-latin-400-italic",
         "instrument-sans-latin-400-normal", "instrument-sans-latin-500-normal", "instrument-sans-latin-600-normal"]

MARK = ('<svg viewBox="0 0 48 48" class="mark" aria-hidden="true"><rect width="48" height="48" rx="10" fill="#1B3A2F"/>'
        '<path d="M24 38 V18" stroke="#F6F2E9" stroke-width="2.4" stroke-linecap="round" fill="none"/>'
        '<path d="M24 22 C16 21 12 15 13 9 C19 10 24 15 24 22 Z" fill="#F6F2E9"/>'
        '<path d="M24 26 C32 25 36 19 35 13 C29 14 24 19 24 26 Z" fill="#F6F2E9" opacity=".8"/></svg>')


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def font_face(prefix):
    spec = [("Instrument Serif", 400, "normal", FONTS[0]), ("Instrument Serif", 400, "italic", FONTS[1]),
            ("Instrument Sans", 400, "normal", FONTS[2]), ("Instrument Sans", 500, "normal", FONTS[3]),
            ("Instrument Sans", 600, "normal", FONTS[4])]
    return "".join(f'@font-face{{font-family:"{n}";font-weight:{w};font-style:{s};font-display:swap;src:url({prefix}{f}.woff2) format("woff2")}}'
                   for n, w, s, f in spec)


def piece_label(p):
    return f'{p["size"]} {p["name"].lower()}'


def recipe(items, cls="recipe"):
    """Real photo tiles, sized by pot diameter, with a quantity badge."""
    out = []
    for pid, q in items:
        p = P[pid]
        pct = {4: 52, 6: 74, 8: 100, 10: 100}[p["inches"]]
        out.append(f'<figure class="rc" style="--s:{pct}"><div class="rc-img"><img src="img/{p["tile"]}.jpg" alt="{esc(piece_label(p))}">'
                   f'<span class="qty">×{q}</span></div><figcaption>{esc(p["size"])} {esc(p["name"].lower())}</figcaption></figure>')
    return f'<div class="{cls}">' + '<span class="plus" aria-hidden="true">+</span>'.join(out) + "</div>"


def menu_cards():
    cards = []
    seen_basket = False
    for p in PIECES:
        if p.get("family") == "basket":
            if seen_basket:
                continue
            seen_basket = True
            b = [x for x in PIECES if x.get("family") == "basket"]
            sizes = "".join(f'<span><span class="sz">{x["size"]}</span> <b class="num">{money(x["price"])}</b></span>' for x in b)
            cards.append(f'''<article class="card"><img src="img/{b[0]["tile"]}.jpg" alt="Mixed foliage and a flowering plant in a woven basket">
<div class="card-b"><p class="fam">Baskets</p><h4>Basket garden</h4><p>{esc(b[0]["blurb"])}</p>
<p class="sizes">{sizes}</p><p class="x30">Three sizes · priced each</p></div></article>''')
            continue
        mto = '<span class="mto">Made to order</span>' if p["mto"] else ""
        fam = p["group"].replace("Baskets and bromeliads", "Bromeliads").rstrip("s").replace("Succulent dishe", "Succulents").replace("Green plant dishe", "Green plants").replace("Single plant", "Single plants")
        cards.append(f'''<article class="card"><img src="img/{p["tile"]}.jpg" alt="{esc(piece_label(p))}">
<div class="card-b"><p class="fam">{esc(fam)}</p><h4>{esc(p["size"])} {esc(p["name"].lower())}</h4><p>{esc(p["blurb"])}</p>
<div class="price"><span class="num big">{money(p["price"])}</span><span class="each">each</span>{mto}</div>
<p class="x30 num">One per table · 30 tables {money(p["price"]*30)}</p></div></article>''')
    return f'<div class="cards">{"".join(cards)}</div>'


def contents(items):
    return " + ".join(f'{q}× {P[i]["size"]} {P[i]["name"].lower()}' for i, q in items)


def look_cards():
    out = []
    for l in LOOKS:
        pt = per_table(l["items"])
        tag = f'<span class="tag{" tag-pick" if l["tag"] == "Our pick" else ""}">{esc(l["tag"])}</span>' if l["tag"] else ""
        alt = f'<p class="alt">{esc(l["alt"])}</p>' if l["alt"] else ""
        out.append(f'''<article class="look{" is-pick" if l["tag"] == "Our pick" else ""}" id="look-{l["id"]}">
<figure class="look-stage"><img src="img/lineup-{l["id"]}.jpg" alt="{esc(contents(l["items"]))}"><figcaption>{esc(contents(l["items"]))}</figcaption></figure>
<div class="look-b"><div class="look-h"><h3>{esc(l["name"])}</h3>{tag}</div>
<p>{esc(l["line"])}</p>{alt}
<dl class="totals"><div><dt>Per table</dt><dd class="num">{money(pt)}</dd></div>
<div><dt>30 tables</dt><dd class="num">{money(pt*30)}</dd></div>
<div><dt>40 tables</dt><dd class="num">{money(pt*40)}</dd></div></dl>
<button type="button" class="ghost" data-preset="{l["id"]}">Start building from this</button></div></article>''')
    return "".join(out)


def builder_rows():
    rows = []
    for p in PIECES:
        rows.append(f'''<li class="b-row" data-id="{p["id"]}"><img src="img/{p["tile"]}.jpg" alt="">
<div class="b-name"><span>{esc(p["size"])} {esc(p["name"].lower())}</span><span class="num muted">{money(p["price"])} each</span></div>
<div class="step"><button type="button" class="dec" aria-label="One fewer {esc(piece_label(p))}">−</button>
<output class="num" aria-live="polite">0</output>
<button type="button" class="inc" aria-label="One more {esc(piece_label(p))}">+</button></div></li>''')
    return "".join(rows)


CSS = """
:root{--forest:#1B3A2F;--ivory:#F6F2E9;--linen:#EEE7DA;--clay:#B07A55;--gold:#B08D57;--ink:#22201D;--muted:#6A665C;--rule:#E1D9CA;--white:#FFFFFF;
--serif:"Instrument Serif",Georgia,serif;--sans:"Instrument Sans",-apple-system,"Segoe UI",Helvetica,Arial,sans-serif}
*{box-sizing:border-box;min-width:0}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth;scroll-padding-top:20px}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}*,*::before,*::after{animation:none!important;transition:none!important}}
body{margin:0;background:var(--ivory);color:var(--ink);font:400 17px/1.6 var(--sans);overflow-x:clip}
.num{font-variant-numeric:tabular-nums lining-nums;font-feature-settings:"tnum","lnum"}
img{display:block;max-width:100%}
h1,h2,h3,h4{font-family:var(--serif);font-weight:400;color:var(--forest);margin:0;line-height:1.05;text-wrap:balance}
h1{font-size:clamp(44px,7.4vw,84px);letter-spacing:-.01em}
h2{font-size:clamp(36px,5vw,56px)}
h3{font-size:clamp(26px,3vw,32px)}
h4{font-size:24px}
p{margin:0 0 .9em}
.wrap{max-width:1200px;margin:0 auto;padding:0 clamp(18px,4vw,40px)}
section{padding:clamp(56px,8vw,104px) 0}
.white{background:var(--white)}
.kicker{font-size:15px;color:var(--clay);font-weight:600;margin-bottom:12px}
.lede{font-size:clamp(18px,2vw,21px);line-height:1.55;color:var(--ink);max-width:34em}
.muted{color:var(--muted)}
/* top */
.top{display:flex;justify-content:space-between;align-items:center;gap:16px;padding:18px 0}
.brand{display:flex;align-items:center;gap:10px;font-weight:600;color:var(--forest);font-size:16px}
.mark{width:32px;height:32px}
.for{font-size:14px;color:var(--muted);text-align:right;line-height:1.4}
/* hero */
.hero{padding:clamp(28px,5vw,64px) 0 clamp(56px,7vw,88px)}
.hero-grid{display:grid;gap:clamp(28px,5vw,64px);align-items:center}
@media(min-width:920px){.hero-grid{grid-template-columns:1.05fr 1fr}}
.mosaic{display:grid;grid-template-columns:1.35fr 1fr;grid-template-rows:1fr 1fr;gap:12px;aspect-ratio:1.25/1}
.mosaic img{width:100%;height:100%;object-fit:cover;border-radius:6px}
.mosaic img:first-child{grid-row:1/3}
.mosaic-cap{font-size:14px;color:var(--muted);margin-top:12px}
.facts{display:flex;flex-wrap:wrap;gap:10px 28px;margin:26px 0 30px;padding:0;list-style:none;font-size:16px}
.facts li{display:flex;gap:8px;align-items:baseline}.facts b{color:var(--forest);font-weight:600}
.how{display:grid;gap:12px;counter-reset:h;padding:0;margin:0;list-style:none}
@media(min-width:640px){.how{grid-template-columns:repeat(3,1fr)}}
.how li{background:var(--white);border-radius:8px;padding:16px 18px;font-size:16px;line-height:1.45;counter-increment:h;display:grid;gap:8px;align-content:start}
.how li::before{content:counter(h);display:inline-grid;place-items:center;width:28px;height:28px;border-radius:50%;background:var(--forest);color:var(--ivory);font-weight:600;font-size:14px;}
.how a{color:var(--forest);font-weight:600}
/* menu */
.sec-head{display:grid;gap:14px;margin-bottom:clamp(28px,4vw,44px)}
@media(min-width:900px){.sec-head{grid-template-columns:1fr 1fr;align-items:end;gap:48px}}
.sec-head p{color:var(--muted);margin:0;max-width:32em}
.group+.group{margin-top:44px}
.group>h3{font-size:22px;font-family:var(--sans);font-weight:600;color:var(--forest);padding-bottom:12px;border-bottom:1px solid var(--rule);margin-bottom:20px}
.cards{display:grid;gap:18px;grid-template-columns:repeat(auto-fill,minmax(min(100%,240px),1fr))}
@media(min-width:1040px){.cards{grid-template-columns:repeat(4,1fr)}}
.fam{font-size:13.5px;color:var(--clay);font-weight:600;margin:0 0 2px}
.sizes{display:flex;gap:14px;flex-wrap:wrap}.sz{font-size:14px;color:var(--muted)}
.card{background:var(--ivory);border-radius:10px;overflow:hidden;display:flex;flex-direction:column}
.card img{aspect-ratio:1/1;width:100%;object-fit:cover}
.card-b{padding:16px 18px 18px;display:flex;flex-direction:column;flex:1}
.card-b h4{margin-bottom:6px}
.card-b p{font-size:15.5px;line-height:1.5;color:var(--ink)}
.price{margin-top:auto;display:flex;align-items:baseline;gap:8px;flex-wrap:wrap}
.big{font-size:32px;font-weight:500;color:var(--forest);letter-spacing:-.01em}
.each{font-size:15px;color:var(--muted)}
.mto{display:inline-block;margin-left:auto;font-size:12.5px;color:var(--clay);border:1px solid var(--clay);border-radius:20px;padding:0 8px;vertical-align:1px}
.x30{font-size:14px;color:var(--muted);margin:6px 0 0}
.sizes{margin-top:auto;margin-bottom:0;font-size:16px;color:var(--muted)}.sizes b{color:var(--forest);font-size:24px;font-weight:500}
.photo-note{font-size:14px;color:var(--muted);margin-top:28px;max-width:46em}
/* looks */
.looks{display:grid;gap:24px}
@media(min-width:900px){.looks{grid-template-columns:1fr 1fr}}
.look{background:var(--white);border-radius:12px;overflow:hidden;display:flex;flex-direction:column;border:1px solid var(--rule)}
.look.is-pick{border:2px solid var(--forest)}
.look-stage{background:rgb(240,231,216);margin:0}.look-stage img{width:100%;aspect-ratio:1200/760;object-fit:cover}.look-stage figcaption{font-size:14px;color:var(--muted);text-align:center;padding:0 16px 14px;margin-top:-6px}
.recipe{display:flex;align-items:flex-end;justify-content:center;gap:10px}
.rc{margin:0;flex:0 1 calc(var(--s) * 2.5px);max-width:calc(var(--s) * 2.5px)}
.rc-img{position:relative}
.rc img{width:100%;aspect-ratio:1/1;object-fit:cover;border-radius:8px;box-shadow:0 8px 20px -12px rgba(34,32,29,.45)}
.qty{position:absolute;right:-6px;top:-10px;background:var(--forest);color:var(--ivory);font-weight:600;font-size:15px;border-radius:20px;padding:2px 10px}
.rc figcaption{font-size:13.5px;color:var(--muted);text-align:center;margin-top:8px;line-height:1.3}
.plus{align-self:center;color:var(--gold);font-size:26px;margin-bottom:26px}
.look-b{padding:22px 24px 24px;display:flex;flex-direction:column;flex:1}
.look-h{display:flex;flex-wrap:wrap;gap:8px 12px;align-items:center;margin-bottom:10px}
.tag{font-size:13px;font-weight:600;border-radius:20px;padding:3px 10px;background:var(--linen);color:var(--forest)}
.tag-pick{background:var(--forest);color:var(--ivory)}
.alt{font-size:15px;color:var(--muted)}
.totals{display:grid;grid-template-columns:repeat(3,1fr);margin:auto 0 0;padding-top:16px;border-top:1px solid var(--rule)}
.totals dt{font-size:13.5px;color:var(--muted)}
.totals dd{margin:2px 0 0;font-size:26px;font-weight:500;color:var(--forest)}
.totals div:first-child dd{font-size:30px}
.ghost{margin-top:18px;align-self:flex-start;background:none;border:1px solid var(--forest);color:var(--forest);font:600 15px var(--sans);border-radius:24px;padding:10px 18px;min-height:44px;cursor:pointer}
.ghost:hover{background:var(--forest);color:var(--ivory)}
.ghost:focus-visible,.step button:focus-visible,.seg button:focus-visible,.chip:focus-visible{outline:2px solid var(--gold);outline-offset:2px}
.count-note{font-size:15px;color:var(--muted);margin-top:22px;max-width:44em}
/* builder */
.builder{display:grid;gap:28px;align-items:start}
@media(min-width:960px){.builder{grid-template-columns:1.35fr 1fr}}
.b-list{list-style:none;margin:0;padding:0;background:var(--ivory);border-radius:12px}
.b-row{display:grid;grid-template-columns:56px 1fr auto;gap:14px;align-items:center;padding:10px 14px;border-bottom:1px solid var(--rule)}
.b-row:last-child{border-bottom:0}
.b-row img{width:56px;height:56px;border-radius:8px;object-fit:cover}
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
.sum label,.sum .lbl{font-size:14px;color:#D9D3C4;display:block;margin-bottom:8px}
.seg{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-bottom:18px}
.seg button{min-height:44px;min-width:56px;border-radius:24px;border:1px solid rgba(246,242,233,.5);background:transparent;color:var(--ivory);font:600 16px var(--sans);cursor:pointer;padding:0 14px}
.seg button[aria-pressed="true"]{background:var(--ivory);color:var(--forest);border-color:var(--ivory)}
.seg input{width:84px;min-height:44px;border-radius:24px;border:1px solid rgba(246,242,233,.5);background:transparent;color:var(--ivory);font:600 16px var(--sans);text-align:center}
.seg input::placeholder{color:#BDB6A6}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:20px}
.chip{min-height:40px;border-radius:20px;border:1px solid rgba(246,242,233,.4);background:transparent;color:var(--ivory);font:500 14.5px var(--sans);padding:0 14px;cursor:pointer}
.chip:hover{background:rgba(246,242,233,.12)}
.lines{list-style:none;margin:0 0 14px;padding:0;font-size:15px;color:#E6E0D2;min-height:24px}
.lines li{display:flex;justify-content:space-between;gap:12px;padding:3px 0}
.res{border-top:1px solid rgba(246,242,233,.25);padding-top:14px;display:grid;gap:6px}
.res div{display:flex;justify-content:space-between;align-items:baseline;gap:12px}
.res .k{font-size:15px;color:#D9D3C4}
.res .v{font-size:22px;font-weight:500}
.res .total .v{font-size:38px;letter-spacing:-.01em}
.warn{font-size:14.5px;color:#F2C9A8;margin-top:10px;min-height:1em}
.sum .fine{font-size:13.5px;color:#C9C2B2;margin-top:14px}
.ex{margin-top:26px}
.ex h4{font-family:var(--sans);font-weight:600;font-size:17px;margin-bottom:8px}
.ex ul{list-style:none;padding:0;margin:0}
.ex li{display:flex;justify-content:space-between;gap:16px;padding:9px 0;border-bottom:1px solid var(--rule);font-size:15.5px}
.ex li span:last-child{color:var(--forest);font-weight:500;text-align:right}
@media(max-width:600px){.ex li{flex-direction:column;gap:2px}.ex li span:last-child{text-align:left}}
/* details */
.det{display:grid;gap:36px}
@media(min-width:900px){.det{grid-template-columns:repeat(3,1fr);gap:48px}}
.det h3{font-size:26px;margin-bottom:14px}
.ticks{list-style:none;padding:0;margin:0}
.ticks li{padding:9px 0 9px 28px;position:relative;border-bottom:1px solid var(--rule);font-size:16px}
.ticks li::before{content:"";position:absolute;left:3px;top:16px;width:11px;height:6px;border-left:2px solid var(--forest);border-bottom:2px solid var(--forest);transform:rotate(-45deg)}
.terms{margin:0}.terms div{padding:9px 0;border-bottom:1px solid var(--rule);font-size:16px}
.terms dt{font-weight:600;color:var(--forest);display:inline}.terms dd{display:inline;margin:0}
.steps{list-style:none;padding:0;margin:0;counter-reset:s}
.steps li{counter-increment:s;padding:9px 0 9px 36px;position:relative;border-bottom:1px solid var(--rule);font-size:16px}
.steps li::before{content:counter(s);position:absolute;left:0;top:9px;width:24px;height:24px;border-radius:50%;border:1px solid var(--forest);display:grid;place-items:center;font-size:13px;font-weight:600;color:var(--forest)}
.steps b{color:var(--forest)}
.close{display:grid;gap:32px;margin-top:clamp(48px,6vw,72px)}
@media(min-width:900px){.close{grid-template-columns:1.2fr 1fr;gap:48px}}
.season{background:var(--linen);border-radius:12px;padding:26px 28px}
.season h3{font-size:26px;margin-bottom:12px}
.season p{font-size:16px}
.next{background:var(--forest);color:var(--ivory);border-radius:12px;padding:28px}
.next h3{color:var(--ivory);margin-bottom:12px}
.next p{color:#E6E0D2}
.next .contact{margin-top:16px;padding-top:14px;border-top:1px solid rgba(246,242,233,.25);font-size:16px;line-height:1.9}
.next a{color:var(--ivory)}
footer{padding:28px 0 44px;font-size:14px;color:var(--muted)}
@media(max-width:600px){.card{display:grid;grid-template-columns:128px 1fr}.card img{height:100%;aspect-ratio:auto;min-height:150px}.card-b{padding:12px 14px}.card-b h4{font-size:21px}.card-b p{font-size:14.5px}.big{font-size:27px}.x30{font-size:13px}.mto{margin-left:0}}
"""

JS = r"""
{
const P=__PIECES__, LOOKS=__LOOKS__, MIN=__MIN__;
const q={}; P.forEach(p=>q[p.id]=0);
let tables=30;
const fmt=v=>'$'+Math.round(v).toLocaleString('en-US');
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
function render(){
  let per=0, n=0; const lines=[];
  P.forEach(p=>{const k=q[p.id]; per+=k*p.price; n+=k;
    const row=document.querySelector(`.b-row[data-id="${p.id}"]`);
    row.querySelector('output').textContent=k; row.classList.toggle('on',k>0);
    row.querySelector('.dec').disabled=k===0; row.querySelector('.inc').disabled=k>=6;
    if(k) lines.push(`<li><span>${k} × ${p.size} ${p.name.toLowerCase()}</span><span class="num">${fmt(k*p.price)}</span></li>`);});
  $('#lines').innerHTML=lines.join('')||'<li><span>Add pieces with the + buttons.</span></li>';
  const total=per*tables;
  $('#per').textContent=fmt(per); $('#pcs').textContent=n+' per table · '+(n*tables)+' total';
  $('#total').textContent=fmt(total); $('#dep').textContent=fmt(total/2);
  $('#tlabel').textContent=tables+' tables';
  $('#warn').textContent = per>0 && total<MIN ? `Below our $1,000 order minimum — add a piece, or ${Math.ceil(MIN/per)}+ tables.` : (n>4?'More than four pieces can crowd a banquet round.':'');
}
$$('.b-row').forEach(r=>{const id=r.dataset.id;
  r.querySelector('.inc').addEventListener('click',()=>{q[id]=Math.min(6,q[id]+1);render();});
  r.querySelector('.dec').addEventListener('click',()=>{q[id]=Math.max(0,q[id]-1);render();});});
function setTables(n,btn){tables=n;$$('.seg button').forEach(b=>b.setAttribute('aria-pressed',b===btn?'true':'false'));render();}
$$('.seg button').forEach(b=>b.addEventListener('click',()=>{$('#other').value='';setTables(+b.dataset.n,b);}));
$('#other').addEventListener('input',e=>{const v=parseInt(e.target.value,10); if(v>0&&v<500) setTables(v,null);});
function preset(id){const l=LOOKS.find(x=>x.id===id); P.forEach(p=>q[p.id]=0); l.items.forEach(([pid,k])=>q[pid]=k); render();}
$$('[data-preset]').forEach(b=>b.addEventListener('click',()=>{preset(b.dataset.preset); document.getElementById('build').scrollIntoView({block:'start'});}));
$$('.chip[data-chip]').forEach(b=>b.addEventListener('click',()=>{ if(b.dataset.chip==='clear'){P.forEach(p=>q[p.id]=0);render();} else preset(b.dataset.chip);}));
preset('anchored');
}
"""


def build():
    (OUT / "img").mkdir(parents=True, exist_ok=True)
    (OUT / "fonts").mkdir(parents=True, exist_ok=True)
    # clear old images so only what the page uses ships
    for f in (OUT / "img").glob("*"):
        f.unlink()
    for f in TILES.glob("*.jpg"):
        shutil.copy(f, OUT / "img" / f.name)
    (OUT / "img/icon.svg").write_text(MARK.replace('class="mark" aria-hidden="true"', 'xmlns="http://www.w3.org/2000/svg"'))

    looks_js = json.dumps([{"id": l["id"], "items": l["items"]} for l in LOOKS])
    pieces_js = json.dumps([{"id": p["id"], "name": p["name"], "size": p["size"], "price": p["price"]} for p in PIECES])
    js = JS.replace("__PIECES__", pieces_js).replace("__LOOKS__", looks_js).replace("__MIN__", str(MINIMUM))

    looks_summary = "".join(f'<li><span>{esc(l["name"])}</span><span class="num">{money(per_table(l["items"]))}/table</span></li>' for l in LOOKS)
    examples = "".join(f'<li><span>{esc(name)}</span><span class="num">{money(per_table(it))} a table · {money(per_table(it)*30)} for 30</span></li>'
                       for name, it in BUILD_EXAMPLES)
    included = "".join(f"<li>{esc(x)}</li>" for x in INCLUDED)
    terms = "".join(f"<div><dt>{esc(a)}.</dt> <dd>{esc(b)}</dd></div>" for a, b in TERMS)
    steps = "".join(f"<li><b>{esc(a)}.</b> {esc(b)}</li>" for a, b in STEPS)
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
/* VOICE: a florist's price card handed across a desk — calm, specific, generous with photos.
   IDEA: a menu: pieces with prices, a few set "table ideas", and a build-your-own card.
   PICTURE: real product photos, background softened, tiles sized by pot diameter.
   COLOUR+TYPE: ivory and white grounds, forest ink, clay accent; Instrument Serif + Sans, tabular prices.
   LAYOUT: hero with photo mosaic; menu grid; 2x2 table ideas; builder with live total; details. */
{font_face('fonts/')}
{CSS}
</style>
</head>
<body>
<div class="wrap">
  <header class="top"><div class="brand">{MARK}<span>{BRAND['name']}</span></div>
    <div class="for">Prepared for {esc(CLIENT['contact'])}<br>{esc(CLIENT['org'])}</div></header>
</div>

<section class="hero"><div class="wrap hero-grid">
  <div>
    <p class="kicker">Your annual conference · {CLIENT['dates']}</p>
    <h1>Living centerpieces for your tables</h1>
    <p class="lede" style="margin-top:20px">A short menu of plants and planted dishes from our Atlanta grower, a few table ideas at different budgets, and a simple way to build your own. Every price includes delivery to the {CLIENT['venue']} and placement on every table.</p>
    <ul class="facts"><li><b>{CLIENT['dates']}</b></li><li>{CLIENT['venue']}</li><li>Priced for 30 and 40 tables</li></ul>
    <ol class="how">
      <li><span>Browse <a href="#menu">the menu</a> — every piece, priced each.</span></li>
      <li><span>Pick one of <a href="#ideas">four table ideas</a>, or <a href="#build">build your own</a>.</span></li>
      <li><span>Tell us your table count. We take it from there.</span></li>
    </ol>
  </div>
  <figure style="margin:0">
    <div class="mosaic">
      <img src="img/green-8.jpg" alt="An 8-inch green dish garden: variegated tropical foliage in a carved brown ceramic bowl.">
      <img src="img/succulent-6.jpg" alt="A 6-inch succulent dish in a white ceramic bowl with pale stones.">
      <img src="img/succulent-6b.jpg" alt="A second 6-inch succulent dish with rosettes in sage, grey and copper.">
    </div>
    <figcaption class="mosaic-cap">Our pick for your tables: one 8" green dish garden with two 6" succulent dishes. Real pieces from our grower.</figcaption>
  </figure>
</div></section>

<section class="white" id="menu"><div class="wrap">
  <div class="sec-head"><div><p class="kicker">The menu</p><h2>Every piece, priced individually</h2></div>
    <p>Mix and match anything here. Prices are per piece and already include delivery and placement. {esc(MTO_NOTE)}</p></div>
  {menu_cards()}
  <p class="photo-note">{esc(PHOTO_NOTE)}</p>
</div></section>

<section id="ideas"><div class="wrap">
  <div class="sec-head"><div><p class="kicker">Table ideas</p><h2>Four ways to set a table, by budget</h2></div>
    <p>Each idea is priced per table, then for 30 and 40 tables. Photos in each idea are shown at their relative sizes.</p></div>
  <div class="looks">{look_cards()}</div>
  <p class="count-note">{esc(TABLE_NOTE)}</p>
</div></section>

<section class="white" id="build"><div class="wrap">
  <div class="sec-head"><div><p class="kicker">Build your own</p><h2>Mix your own table</h2></div>
    <p>Choose how many of each piece go on one table. The total updates as you go. Two to four pieces usually look best on a banquet round.</p></div>
  <div class="builder">
    <div>
      <ul class="b-list">{builder_rows()}</ul>
      <div class="ex"><h4>A few other mixes that work</h4><ul>{examples}</ul></div>
    </div>
    <aside class="sum" aria-label="Your table">
      <h3>Your table</h3>
      <span class="lbl">Start from an idea</span>
      <div class="chips">{chips}<button type="button" class="chip" data-chip="clear">Clear</button></div>
      <ul class="lines" id="lines"></ul>
      <div class="res">
        <div><span class="k">Per table</span><span class="v num" id="per">$0</span></div>
        <div><span class="k">Pieces</span><span class="num" id="pcs" style="font-size:15px">0</span></div>
      </div>
      <span class="lbl" style="margin-top:18px">Number of tables</span>
      <div class="seg" role="group" aria-label="Number of tables">
        <button type="button" data-n="30" aria-pressed="true">30</button>
        <button type="button" data-n="40" aria-pressed="false">40</button>
        <input id="other" type="number" inputmode="numeric" min="1" max="499" placeholder="Other" aria-label="Other number of tables">
      </div>
      <div class="res">
        <div class="total"><span class="k">Total for <span id="tlabel">30 tables</span></span><span class="v num" id="total">$0</span></div>
        <div><span class="k">50% deposit to book</span><span class="num" id="dep">$0</span></div>
      </div>
      <p class="warn" id="warn" aria-live="polite"></p>
      <p class="fine">Includes delivery to the {CLIENT['venue']}, placement on every table and packing removal. Sales tax not included.</p>
    </aside>
  </div>
</div></section>

<section id="details"><div class="wrap">
  <div class="sec-head"><div><p class="kicker">The details</p><h2>Delivered, placed, and cleared away</h2></div></div>
  <div class="det">
    <div><h3>Included in every price</h3><ul class="ticks">{included}</ul></div>
    <div><h3>Terms</h3><dl class="terms">{terms}</dl></div>
    <div><h3>How it works</h3><ol class="steps">{steps}</ol></div>
  </div>
  <div class="close">
    <div class="season"><h3>A note on native Georgia plants</h3><p>{esc(GEORGIA)}</p><p class="muted" style="margin:0">{esc(CARE)}</p></div>
    <div class="next"><h3>Next step</h3><p>{esc(NEXT)}</p><p style="font-size:15px">{esc(NEXT_NEEDS)}</p>
      <div class="contact">{BRAND['name']}<br>{BRAND['phone']}<br><a href="mailto:{BRAND['email']}">{BRAND['email']}</a><br><a href="https://{BRAND['site']}">{BRAND['site']}</a></div></div>
  </div>
</div></section>

<footer><div class="wrap">{BRAND['name']} · Prepared for {esc(CLIENT['org'])} · Prices include delivery and placement; sales tax not included · {VERSION}</div></footer>
<script>{js}</script>
</body>
</html>"""
    (OUT / "index.html").write_text(html)
    print("wrote", OUT / "index.html")


if __name__ == "__main__":
    build()
