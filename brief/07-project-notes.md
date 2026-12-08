---
tags: [ahp, project, gifting, lead-72, conference, proposal]
status: proposal-ready-for-geoff-review
created: 2026-12-01
updated: 2026-12-05
lead_id: 72
client: Global Alzheimer's Platform Foundation
contact: Amy Thompson — athompson@globalalzplatform.org — 913-982-7950
event: Grand Hyatt Buckhead · March 1–3, 2027
---

# Global Alzheimer's Platform — Conference Table Toppers (March 2027)

**Status: guide built, nothing sent to the client. Waiting on Geoff's approval of the two options.**

## The ask (verbatim, website quote form, Wed Nov 25 2026 11:17 AM ET)

> "We are having our annual conference in Atlanta, at the Grand Hyatt Buckhead, March 1-3 and for our table centerpieces we are intersted in mini succulents and native Georgia plants in terracotta pots.  I've approximated 120 (4 per table). We are a nonprofit that supports clinical trials in Alzheimer's. Thank you "

- Lead #72 in the lead engine · form `quote` · landing page `/corporate-gifting`, submitted from `/office-plants` · Google search referrer
- Form fields: space size 3,000–10,000 sq ft · timeline 1–3 months · score `hot` (company + metro mention, not event-based)
- ⚠️ Auto-acknowledgement went out 11:17 AM the same morning promising a call "within one business day." As of Dec 1 there is no email from us to her beyond that ack, no reply from her, and the lead still sits at `qualified`. **A human contact is overdue.**

## 📞 Call with Amy — Thu Dec 3, 2026

Geoff called her back. Good conversation; **she was very nice.** What she actually wants:

- Either **three individual 4" plants per table**, or **small centerpieces** — nothing bigger.
- She approximated **120 plants total** (Dec 1 assumption: 4 per table).

**Geoff's direction for the proposal:** his **plant-arrangement trio** idea — **1 medium centerpiece + 2 small**
per table. Give her **three tiers** so the ball is in her court:

1. **"This is what I would do"** — the recommended trio
2. **"Best bang for your buck"**
3. **"Minimum cost"**

**Promised: proposal to Amy by Monday, Dec 8, 2026 at the latest.**

⚠️ **Open math to resolve before pricing:** 120 plants ÷ **3 per table = 40 tables**, not the 30 tables the
Dec 1 plan assumed (120 ÷ 4). Either the table count is ~40, or 30 tables × 4 pieces. Confirm the table count
with her — it changes every total below. Geoff has the working file **on his laptop at home**.

## What Geoff decided (Dec 1, 2026)

- Do **not** sell 120 individual 2" terracotta succulents. Build **mini dish centerpieces** instead.
- Two shapes only:
  1. **Four small per table** — 2 mini succulent dishes + 2 green dish gardens
  2. **One medium + two small per table** — 1× 8" green dish garden + 2× 6" mini succulent dishes
- 30 tables (120 ÷ 4).
- "Native Georgia plants" is treated as our normal tropical houseplant material; only a short seasonal note, not a line item. Native availability in early March is unconfirmed and most natives are dormant.
- Chris at Southland (confirmed by Geoff, Dec 1) can build as many succulent dishes / mini arrangements as needed.

## Pricing used (Southland cost → our guide list)

| Item | Cost | Sell |
|---|---|---|
| 6" mini succulent dish (5 × 2.5" succulents) | $19.60 | $37 |
| 8" succulent dish (9 × 2.5") | $30.50 | $61 |
| 6" green dish garden (ceramic) | $14.40 | $29 |
| 8" green dish garden | $18.70 | $37 |
| 10" green dish garden | $30.90 | $62 |
| 6" / 8" / 10" Euro basket garden | $14.30 / $19.90 / $25.50 | $29 / $37 / $62 |

Source: `~/ahp-digital/procurement/southland-price-list-jan2026.xlsx` (effective Jan 1, 2026).

## The two options

| | Option 1 — four small | Option 2 — one medium + two small |
|---|---|---|
| Per table | 2 × 6" succulent + 2 × 6" green | 1 × 8" green + 2 × 6" succulent |
| Pieces / table | 4 | 3 |
| Total pieces | 120 | 90 |
| Per table | $132 | $111 |
| **Total** | **$3,960** | **$3,330** |
| Our cost | $2,040 | $1,737 |
| Gross profit | $1,920 (48.5%) | $1,593 (47.8%) |

Delivery + placement on all 30 tables at the Hyatt is **baked into both totals** (Geoff to confirm or pull out as a line).
No nonprofit concession quoted. Sales tax not included. $1,000 minimum cleared by both.

## Deliverable built

- PDF: `~/ahp-digital/proposals/global-alzheimers-conference-2027/Global-Alzheimers-Conference-Table-Toppers-2027.pdf` (4 pages)
- Source: `guide.html` in the same folder · page previews `preview-page1..4.png`
- Vault copy: `Projects/Global Alzheimer's Platform — Table Toppers 2027/Global-Alzheimers-Conference-Table-Toppers-2027.pdf`
- Structure: p1 cover + both options at a glance · p2 Option 1 with layout diagram + line pricing · p3 Option 2 same · p4 what's included, Georgia-natives note, timing, comparison table

## Open decisions (Geoff)

1. Approve Option 1, Option 2, or both in the guide.
2. Delivery/install in the price or as a separate line.
3. Any nonprofit concession.
4. Printed card with the foundation's name — offer and price, or skip.

## The ack bug — found and fixed (Dec 1, 2026)

**What happened:** Amy landed on `/corporate-gifting` from a Google search, moved to `/office-plants`, and submitted that page's quote form. The lead engine picked the acknowledgement from `formType` alone (`quote`), so she received the office-plant walkthrough email instead of a gifting reply.

**Fix shipped:** `app/gifting_intent.py` in the lead engine detects gifting intent (wording, landing page, tags) on `quote`/`contact` forms and routes the ack to a new `gifting_quote` template — gifting catalog link, one-business-day promise, no walkthrough language. Stored `form_type` is untouched. Commit `f426fe5`, pushed to `main`, Railway auto-deployed. Verified live: test lead #75 with her exact payload produced subject *"Your corporate gifting request — Atlanta Houseplants"* (Gmail `1a234701f29892e0`). Tests: `app/run_gifting_intent_tests.py` 4/4, full suite green.

**Still owed to Amy:** she received the wrong email on Nov 25 and has had no correct reply since. A corrected reply is drafted and waiting on Geoff's approval — nothing sent.

## Next step

Geoff reviews the PDF → he approves wording → **draft Amy's email** (do not send without explicit approval). Old draft at `Wiki/AHP/digital/drafts/lead-72-global-alzheimers-platform-foundation.md` is superseded (it quoted $11 terracotta, which is off-plan).

## Sources

- Lead engine: `GET /leads/72` (Railway, token in `~/.hermes/.env`)
- Auto-ack: Gmail `1a2137f6fc550ea9` (Wed Nov 25, 11:17 ET)
- Southland order form receipts: `1a1c74f5ba8e1624` (Order 1), `1a1c75461f6e7721` (Order 2)

## 🚀 Proposal Studio v1.0 — Built, Verified & Live Unlisted (Dec 5, 2026)

- **Interactive Web Link (unlisted, `noindex`):** `https://awp-proposals.vercel.app/global-alzheimers-conference-2027/`
- **Downloadable 5-Page Vector PDF (`1.05 MB`):** `https://awp-proposals.vercel.app/global-alzheimers-conference-2027/global-alzheimers-conference-2027-proposal-v1.0.pdf` (vault copy: `Global-Alzheimers-Conference-Table-Toppers-2027-v1.0.pdf`)
- **Spec & Internal Sheets:** `/home/wallg/awp-proposal-studio/samples/global-alzheimers-conference-2027/spec.json` · internal Southland order sheet + 50% deposit Square draft in `dist/global-alzheimers-conference-2027/internal/` (strictly local, verified HTTP 404 on Vercel).
- **Locked 3-Tier Menu (3 pcs/table · Grand Hyatt Buckhead delivery & placement included · interactive 25–40+ table switcher):**
  - **Option A (Recommended — "What We'd Do"):** `1× 8"` ceramic tropical dish + `2× 6"` ceramic succulent dishes = **`$111/table`** · 30 tbls **`$3,330`** (GP `$1,593` / 47.8%) · 40 tbls **`$4,440`** (GP `$2,124`)
  - **Option B (Best Bang for Your Buck):** `3× 6"` matching ceramic green dishes = **`$87/table`** (`+$8`/pc to swap to succulent dish) · 30 tbls **`$2,610`** (GP `$1,314` / 50.3%) · 40 tbls **`$3,480`** (GP `$1,752`)
  - **Option C (Budget-Conscious — Original Sketch):** `3× 4"` terracotta pots = **`$54/table`** · 30 tbls **`$1,620`** (est. GP `$945` / 58.3%) · 40 tbls **`$2,160`** (est. GP `$1,260`)
- **Status:** Ready for Geoff's final eyeball & send approval (promising proposal to Amy by Mon Dec 8; **nothing sent yet**).
