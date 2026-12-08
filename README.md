# GAPS 2027 — Conference Table Toppers Proposal (collateral + build handoff)

Everything we have on the **Global Alzheimer's Platform Foundation** annual-conference
table-centerpiece proposal: the lead, the call notes, the pricing math, the current v1.0
proposal, all photography we own or have identified, and a handoff prompt for a design build.

**Status: nothing has been sent to the client.** Current v1.0 is a working draft Geoff has
not yet approved. Client deadline: proposal to Amy Thompson by **Mon Dec 8, 2026**.

---

## The one-paragraph brief

GAPF holds its annual conference at the **Grand Hyatt Buckhead, Atlanta, March 1–3, 2027**.
Amy Thompson (Office Manager / EA) asked for **mini succulents and "native Georgia plants" in
terracotta pots** as banquet centerpieces, roughly **120 pieces (4 per table)**. After Geoff's
call with her on **Dec 3**, the offer became **three pieces per table** in three price tiers so
the choice sits with her. Tables are **30 (baseline)** or **40 (if 120 pieces ÷ 3)**. Every quote
includes hand delivery and placement on every table at the Hyatt.

---

## Repo map

| Path | What it is |
|---|---|
| `HANDOFF.md` | **The prompt to give Claude Design.** Self-contained. |
| `IMAGE-BRIEF.md` | What photography exists, what is missing, and generation/shot prompts. |
| `brief/01-lead.md` | Lead #72 — how she arrived, form fields, her message verbatim, the auto-ack bug. |
| `brief/02-call-notes-2026-12-03.md` | What Amy actually said on the call and what Geoff decided. |
| `brief/03-pricing-and-options.md` | SKUs, costs, sell prices, the three tiers, margins, table-count math, price verification. |
| `brief/supplier/` | Southland price/availability export (2026-12-08) + the reconciliation of our eight SKUs. |
| `brief/04-logistics-and-terms.md` | Venue, dates, delivery/placement, deposit, turnaround, guarantee. |
| `brief/05-open-questions.md` | The four decisions still open with Geoff. |
| `brief/06-brand-and-copy-rules.md` | Voice, claims we can and cannot make, what never goes in client copy. |
| `brief/07-project-notes.md` | The working vault note (source of truth for history). |
| `brief/internal/` | **Internal only** — Southland order sheet, Square deposit draft, send-to-Geoff summary. Costs and margins live here. |
| `proposal-v1/gaps-table-toppers-v1.0.pdf` | Current 5-page vector proposal (Dec 5). |
| `proposal-v1/previews/v1-page1..5.png` | Page renders of v1.0 at 140 dpi. |
| `proposal-v1/gaps-table-toppers-v0-4page-dec1.pdf` | The earlier 4-page guide — superseded, kept for reference. |
| `proposal-v1/spec.json` | The machine spec the v1.0 was compiled from (options, SKUs, copy, table counts). |
| `proposal-v1/gifting_skus.json` | SKU catalogue: dimensions, plant counts, cost, sell price, descriptions. |
| `images/usable/` | The 7 photographs worth using. See `images/README.md` for scores and flaws. |
| `images/batch-01/` … `batch-07/` | 26 nursery photos of the real bowls, baskets, pots, succulents and cacti — documentary proof, scored per file. Start at `images/README.md`. |
| `images/reference/` | Every other image we hold — mostly **not** usable as heroes. Context only. |
| `images/internal-portfolio/` | ⚠️ A real installed centerpiece at table height, **quarantined** (another client's banner in frame). Internal and art-direction only — never in the proposal. Read its README. |
| `images/brand/` | AHP / AWP logo marks (SVG). |

---

## Numbers that must not drift

**Updated Dec 8, 2026 (evening):** prices were reset, with a 10% nonprofit discount built in.
The client menu lives in `v2/` (prices in `v2/src/menu.py`). Costs and margins are in `v2/PRICING.md` (internal).
The $111 / $87 / $54 per-table figures in `brief/03` are the **superseded** Dec 5 numbers.

- **30 tables** baseline · **40 tables** alternate (her note: ~120 pieces at 4 per table).
- Nonprofit price per table: **one 8" garden bowl $40.50** ($1,215 / $1,620) · **bromeliad bowl $63** ($1,890 / $2,520) ·
  **garden bowl + 8 favors $112.50** ($3,375 / $4,500) · **garden bowl + two 6" succulent dishes $121.50** ($3,645 / $4,860).
- **Delivery** to the Hyatt is included. Placement is on request only. Sales tax is not included. $1,000 minimum.

## Rules

- Do not invent pricing, availability, lead times, or client quotes. If a number is not in this repo, ask.
- **Prices are verified twice: Southland's Jan 1 2026 workbook and the current FOLIAGE export received 2026-12-08 — identical on every line we use. Dish gardens and euro baskets are `Available`; the succulent gardens are `By Request` with a "base price" caveat. Read `brief/03-pricing-and-options.md` and `brief/supplier/README.md` before treating any cost or availability as firm.**
- "Native Georgia plants" is a **seasonal note**, not a line item — early March is late winter here.
- Nothing goes to the client without Geoff's approval. This repo is private: it contains client contact details and internal cost/margin data.
