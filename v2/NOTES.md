# v2 — notes for Geoff

**Deliverables.** `web/index.html` (self-contained folder) · `print/gaps-2027-table-centerpieces-v2.pdf` (6 pp, Letter) · `hero/` (SVG + 2400×1600 + 1200×630). Rebuild with `python3 v2/src/build.py && python3 v2/src/render.py`. `python3 v2/src/verify.py` runs 110 checks, including prices at 25, 30, 35 and 40 tables, banned words, and whether any cost data leaks into the pages. All pass. Copy and numbers live in one file, `src/content.py`, which refuses to build if a total drifts from the README.

## Decide before this goes to Amy

1. **Two "usable" photos are the quarantined GT install.** `images/usable/dish-white.jpg` and `hero-table.jpg` are crops of `internal-portfolio/…installed.jpg`: same bowl, same anthurium, same room. `dish-white` shows the GT banner and a face. I left both out. **Suggest moving them to `internal-portfolio/` too.** I did not touch `images/usable/`, because the brief says it's the record.
2. **`hero-bowls.jpg` has a teal bowl** (off-palette). I used crops of the white bowls only.
3. **Hero is a vector illustration, not a photoreal render.** The Vercel AI Gateway call returned 401 (nothing billed). I drew it to the IMAGE-BRIEF #1 composition and labelled it "Illustrative render." If you want photoreal, run the IMAGE-BRIEF #1 prompt once the gateway is working and swap `web/img/hero-illustrative.svg`. The captions already say illustrative.
4. **Hosting.** v1 lives on `awp-proposals.vercel.app`. That URL carries the sister brand, which breaks the one-brand rule. Host v2 under an Atlanta Houseplants domain, or a neutral one.
5. **Open decisions left open, not hard-coded:** which tiers ship, delivery as its own line, nonprofit concession, printed card. All three tiers are shown and delivery is inside the price, as in v1. No concession or card is mentioned anywhere.
6. **Succulent volume.** The repo contradicts itself. `07-project-notes` says Chris confirmed he can build as many as needed. The supplier README says the succulent gardens are `By Request` and need a call. The copy takes the safe side: tropical dishes are "standing stock with our grower"; succulent dishes are "built to order… we confirm the full count when you book." No lead time or stock claim beyond that.

## What changed from v1

- Editorial layout on the brief's palette: Instrument Serif and Instrument Sans, self-hosted, tabular figures for every price.
- Diagrams are now **drawn to scale on a 60" round**. Vessels are at their true diameter, a dashed halo shows foliage spread, and the eight place settings are marked. At true scale, C visibly reads light, which makes the caveat visual instead of only verbal.
- Photos are tight-cropped insets with honest captions.
- Web page: sticky price bar, a 25/30/35/40 switcher that updates every total (cards and bar), and a one-time count-up that is off under reduced-motion. No external requests, `noindex`.
- PDF: alternates ivory and white pages, vector text, only Instrument fonts embedded. Page 1 carries every tier at 30 and 40 tables plus terms and contact, so it works when forwarded alone.
- Option A page adds the 50% deposit and balance figures (the stated 50% applied to each total).

## Assumptions (smallest defensible choice)

- **60" round** for the diagrams. Captioned "table size to be confirmed." Hotel table size is unknown.
- **No heights quoted.** The repo gives no height for the 8" tropical dish. Copy says only "nothing is tall."
- **After-care line** is generic: light, and water when dry. No care card is promised.
- **AHP mark recolored** to forest and ivory, same shape, to fit the palette.
- **Inch marks** use `"`. The ″ glyph isn't in Instrument's latin subset, and it was falling back to other fonts in the PDF.
- **US spelling throughout.** Captions are 8.5pt print and 13.5px web. Body text is 11pt and 17px.
- **Print photos sized for 300 ppi.** The source files are small (522–1080 px), so they print as small insets. Measured: 302–338 ppi. The hero is vector.

## Not done

- No photoreal renders for IMAGE-BRIEF #2–#8. The scale diagrams cover #2 (tiers side by side).
- No deploy. Only the PR is opened; nothing goes to the client.
