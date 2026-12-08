# v2: centerpiece menu — notes for Geoff

The first v2 was a document. Your Dec 8 feedback was that it should be a **menu**, and this rebuild is that menu: what we offer, what each piece costs, a few table ideas by budget, and a build-your-own option.

**Deliverables**
- **Web:** `web/index.html`. It's self-contained, with no external requests, and has a live build-your-own tool.
- **PDF:** `print/gaps-2027-centerpiece-menu.pdf`. 5 Letter pages with vector text. Page 1 works on its own.
- **Email or social image:** `web/img/cover-anchored.jpg`.

**Rebuild and check:** run `python3 v2/src/build_web.py && python3 v2/src/build_print.py && python3 v2/src/render_pdf.py`, then `python3 v2/src/verify.py`. The verify script runs 118 checks and all of them pass. Every price comes from `src/menu.py`, which refuses to build if a README number drifts.

## Her request, and the table count
- **Form, Nov 25:** "mini succulents and native Georgia plants in terracotta pots … approximated 120 (4 per table)." That works out to **30 tables**.
- **Call, Dec 3:** "three individual 4" plants per table, or small centerpieces, nothing bigger."
- **What the menu does:** 30 tables is the lead figure everywhere, with 40 alongside it. The builder also accepts any other number.

## Structure
1. **The menu.** Eight cards, each with a real photo, the size, what's in it, the price each, and the cost of one per table across 30 tables.
2. **Four table ideas, cheapest first:**
   - One centerpiece: **$37** a table
   - Terracotta trio: **$54**, tagged *closest to your request*
   - Little trio: **$87**
   - Anchored trio: **$111**, tagged *our pick*

   Each shows the per-table price and totals for 30 and 40 tables.
3. **Build your own.** The web version has + and − buttons for each piece, a 30/40/other table count, a live total and 50% deposit, and a warning below the $1,000 minimum. The PDF version is a worksheet with each piece at ×30 and ×40 and blank boxes to fill in.
4. **Details.** What's included, terms, the 4 steps, the honest native-plants note, after-care, and the next step.

## Decide before sending
1. **Bromeliad bowl, $61. This price is proposed, not from the repo.** It's 2× the $30.50 Southland cost, which matches your usual markup. Southland lists it as `By Request`.
2. **Basket prices: $29 / $40 / $51.** These come from `03-pricing-and-options.md`. The vault note in `07` says $29/$37/$62. Pick one.
3. **Bromeliads and baskets are on the menu but not in any table idea.** Your repo notes rejected them earlier: the arched handle blocks sightlines, and the bromeliad pot is loud. Tell me if you want one in a table idea.
4. **Native option worth asking Chris about.** Southland's current list has *Gaultheria (wintergreen), 4", $7.75, Available*. Gaultheria procumbens is a real Georgia native: evergreen, with red berries in winter. In terracotta it would answer her "native Georgia plants" ask honestly. It's not in the client copy until you confirm he can supply it in late February.
5. **Still open from before:** a nonprofit concession, a printed card, and whether delivery is its own line. None of these appear anywhere; all prices include delivery.
6. **Two photos to re-file.** `images/usable/dish-white.jpg` and `hero-table.jpg` are crops of the quarantined GT install. Neither is used here.

## How the photos were made, and their limits
- **Menu tiles** are the real product photos with the subject kept sharp and the greenhouse background blurred and washed toward ivory. Masks came from rembg (isnet) plus OpenCV GrabCut. Nothing was painted in or replaced. Every page carries a note saying the background is softened.
- **Table-idea pictures** are the real pieces cut out and placed side by side, at true relative size within each idea:
  - In the anchored trio, the two succulent bowls tuck behind the 8" dish. Their inner edges were cropped in the source photo where the teal bowl sat.
  - The **little trio uses the 6" green dish photo three times as tiles**. That plant runs off the edge of its source photo, so it can't be cleanly cut out. A proper studio shot of a 6" green dish would fix this.
- **Resolution:** the sources are 500–1,100 px. Small photos print at roughly 300 ppi; the cover image prints at about 220 ppi.
- **Best next upgrade:** shoot the 6" green dish, the 10" green dish and three terracotta pots against a plain wall, about 10 minutes at Southland. Drop the files into `assets/` and rebuild.
- **Image generation:** it returned 401 earlier, so nothing in this build is AI-generated.

## Files
- `src/`: menu data, the web and print builders, the PDF renderer, the photo tools (`tiles.py`, `lineup.py`, `cleanup.py`, `grabcut.py`, `compose.py` for the shared color grade), and `verify.py`.
- `assets/tiles/` and `assets/cutouts/`: the processed photos the pages use, committed as outputs.
- `previews/`: phone and desktop screenshots and the five PDF pages.
