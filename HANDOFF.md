# HANDOFF — build the v2 proposal

**Paste this whole file into Claude Design (or any design-capable agent) as the brief.**

---

## The job

You are designing a **client-facing proposal** for a nonprofit conference table-centerpiece order.
The current version (v1.0, in this repo) is factually correct but visually weak: it is a text-heavy
document with small product snapshots. We want a **visual proposal** — one that makes a banquet
director and an office manager *see* the tables before they read a price.

**Repo:** https://github.com/atlantahouseplants/gaps-2027-table-toppers *(private — request access
if you cannot open it)*

**Client:** Global Alzheimer's Platform Foundation (GAPF) · contact Amy Thompson, Office Manager/EA.
**Event:** annual conference, Grand Hyatt Buckhead, Atlanta, **March 1–3, 2027**.
**Ask:** table centerpieces, three pieces per table, three price tiers.
**Status:** v1.0 is unapproved and unsent. You are building v2 for Geoff's review. **Nothing you
produce goes to the client without his approval.**

## Read in this order

1. `README.md` — the map and the numbers that must not drift.
2. `brief/01-lead.md` — how the lead arrived, her message verbatim, the wrong-acknowledgement story.
3. `brief/02-call-notes-2026-12-03.md` — what she actually wants and the 30-vs-40 table problem.
4. `brief/03-pricing-and-options.md` — SKUs, costs, the three tiers, margins (**internal — never on a
   client page**).
5. `brief/04-logistics-and-terms.md` — venue, delivery, deposit, guarantee, the Georgia-natives note.
6. `brief/06-brand-and-copy-rules.md` — voice, allowed claims, forbidden claims.
7. `IMAGE-BRIEF.md` and `images/README.md` — what photography we have, what is missing.
8. `proposal-v1/spec.json` — the spec v1.0 was generated from; reuse its language where it is good.

## Deliverables

1. **Web proposal** — a single responsive page (or a small static build), mobile-first, that reads as
   a designed document, not a landing page. Must work as a link Geoff can email. Include a sticky
   price summary and a table-count switcher (25 / 30 / 35 / 40) that recalculates every tier live.
2. **Print PDF** — 6 pages maximum, 8.5×11, vector text, 300 dpi images, built from the same content
   and visual system. Page 1 must work on its own if forwarded.
3. **One hero image** — a single frame that could carry an email or a social post about this order.

Put your work in a new `v2/` directory. Do not modify `proposal-v1/`, `brief/`, or `images/usable/` —
they are the record. Commit to a branch and open a pull request.

## The content that must be exact

Three pieces per table. All totals include hand delivery and placement at the Hyatt.

| Tier | What's on the table | Per table | 30 tables | 40 tables |
|---|---|---|---|---|
| **A — Anchored Trio** *(recommended, "what we'd do")* | 1× 8" ceramic tropical dish + 2× 6" mini succulent ceramic dishes | **$111** | **$3,330** | **$4,440** |
| **B — Matching 6" Trio** *(best value)* | 3× 6" ceramic green dish gardens | **$87** | **$2,610** | **$3,480** |
| **C — Terracotta Trio** *(minimum cost, her original sketch)* | 3× 4" individual plants in clay terracotta | **$54** | **$1,620** | **$2,160** |

Also true and usable: $1,000 order minimum (all tiers clear it) · 50% deposit books production,
balance on delivery · 7–14 day turnaround · 3-day healthy-on-delivery guarantee · packing removed ·
sales tax not included · any 6" green dish can swap to a succulent dish for +$8/piece.

## Hard constraints

- **Do not invent numbers, availability, lead times, discounts or testimonials.** If it is not in
  this repo, it does not go in the document.
- **No nonprofit discount** is approved — do not imply one.
- **"Native Georgia plants"** is a seasonal note, never a promised line item. Early March is late
  winter here; say so plainly and elegantly.
- **No Grand Hyatt photography or branding** — we have no rights and it implies a partnership.
- **One brand:** Atlanta Houseplants. Do not introduce the AWP sister brand.
- The **margin/cost data is internal.** It never appears in v2 deliverables.
- Do not show faces; no readable text baked into imagery; no coloured planters.

## Design direction

The material is botanical, warm and quiet — the opposite of event-florist maximalism. Aim for
**editorial garden catalogue**, not wedding brochure.

- **Palette:** deep forest `#1B3A2F` · ivory `#F6F2E9` · clay `#B07A55` · muted gold `#B08D57` ·
  charcoal `#22201D`. Ivory ground, forest type, gold used sparingly for rules and tier labels.
- **Type:** a high-contrast serif for headlines (Instrument Serif or equivalent), a clean grotesque
  for body (Instrument Sans / Inter), tabular figures for every price. Numbers must align in columns.
- **Grid:** generous margins, 12-column, asymmetric — one dominant image per spread, text in a narrow
  measure (60–70 characters). White space is the premium signal; do not fill it.
- **Photography:** the real images are shop shots. Use them as **insets and details**, cropped tight
  and captioned honestly. For missing scenes (banquet table, tiers side by side, take-home) generate
  per `IMAGE-BRIEF.md` and label each **"Illustrative render"** in the caption. Never present a
  render as a photo of the client's event.
- **Diagrams:** a clean overhead table-round diagram per tier, drawn as line art in forest on ivory,
  labelled in small caps. This is the piece v1.0 got closest to right — keep and improve it.
- **Motion (web only):** restrained. A price number that counts up once when the table switcher
  changes. No parallax, no carousels, no autoplay video.
- **Print:** the PDF should look like a piece of stationery, not a slide deck. No full-bleed colour on
  every page; alternate ivory and white, let the photography breathe.

## Suggested structure

1. **Cover / the offer in one line** — event, venue, dates, three pieces per table, one hero image.
2. **What arrives on the table** — the three tiers side by side, honest scale, price per table.
3. **Option A in detail** — layout diagram, what it looks like at seat height, why it is the
   recommendation, 30- and 40-table pricing.
4. **Options B and C** — same treatment, shorter. C carries the honest caveat about visual weight.
5. **What's included / how delivery works** — placement before the opening session, packing removed,
   guarantee, deposit, timeline. A simple 4-step production timeline.
6. **The Georgia natives note + take-home care + next step** — the honest seasonal paragraph, one line
   on after-care, and a single clear next action for Amy.

## Acceptance criteria

- [ ] Every number matches the table above at 30 and 40 tables; the switcher recalculates correctly.
- [ ] Three tiers are visually distinguishable at a glance, with the recommended one marked but not
      shouty.
- [ ] The document is legible on a phone (body ≥ 16px web, ≥ 11pt print).
- [ ] No invented claims; the Georgia-natives paragraph is present and honest.
- [ ] No internal cost or margin data anywhere in the deliverables.
- [ ] Generated images are labelled illustrative; no faces, logos or venue branding.
- [ ] PDF is vector text, 6 pages max, and page 1 stands alone.
- [ ] Web page loads without external dependencies that can rot (self-host fonts/images).
- [ ] A one-page `v2/NOTES.md` lists what you changed, what you assumed, and anything you need Geoff
      to decide.

## What "done" looks like

A link + a PDF Geoff can open on his phone, look at for thirty seconds, and say *"send that."*
If something in this brief is ambiguous, make the smallest defensible choice, write it in
`v2/NOTES.md`, and keep moving — do not stall the build on a question that only affects taste.
