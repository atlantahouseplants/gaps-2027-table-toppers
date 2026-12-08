# Supplier pricing — Southland Greenhouse

## Files

| File | What it is |
|---|---|
| `southland-foliage-availability-2026-12-08.csv` | Current FOLIAGE **price + availability** export, received 2026-12-08. 299 rows, 171 Available. |
| `../03-pricing-and-options.md` | The SKUs, tiers and margins this proposal is built on. |

The CSV is the **current** source. The older workbook
(`~/ahp-digital/procurement/southland-price-list-jan2026.xlsx`, "Effective Jan 1, 2026") is the
historical one; every price we use is **identical in both**, so nothing in the tier math moves.

## Our eight SKUs — checked against the 2026-12-08 export

| SKU (as written in the vendor file) | Pot | Price | Status |
|---|---|---|---|
| Dish Garden XS | 6" | $14.40 | **Available** |
| Dish Garden S | 8" | $18.70 | **Available** |
| Dish Garden L | 10" | $30.90 | **Available** |
| Dish Garden XL | 12" | $42.10 | **Available** |
| Dish Garden XXL | 14" | $53.15 | Available — *Upon Request* |
| Euro Basket Garden XS | 6" | $14.30 | **Available** |
| Euro Basket Garden S | 8" | $19.90 | **Available** |
| Euro Basket Garden M | 10" | $25.50 | **Available** |
| Euro Basket Garden L | 12" | $32.30 | **Available** |
| Euro Basket Garden XL | 14" | $49.85 | Available — *Made on Demand* |
| Succulent Garden (5 × 2.5") | 6" | $19.60 | **By Request** |
| Succulent Garden (9 × 2.5") | 8" | $30.50 | **By Request** |
| Succulent Garden | 12" | n/a | **By Request** |
| Bromeliad Guzmania Garden | 10" | $30.50 | **By Request** |

**Verdict: every price in the proposal is confirmed on the current export. Nothing has moved.**

## What this settles, and what it does not

**Settled.** The dish gardens and the euro basket gardens — the entire Option A and Option B build —
are **standing stock and Available**. The "11-month-old price list" worry is gone: the same numbers
appear in a current export.

**Not settled.** All three succulent gardens and the bromeliad garden are **By Request**, not
Available. "This is base price" appears on both succulent rows, which means the planted price can move
with top-dressing or a pot upgrade. At 90–120 pieces for a late-February build, availability is still a
conversation with Chris, not something a spreadsheet can promise.

**Still unexplained.** The 8" Succulent Garden row carries a stray value in the unnamed column after
"Product Line" — `29` in this export, `28.75` in the January workbook. Every other row on the sheet
leaves that column empty. It has followed the row across two files, so it is something the vendor
typed on purpose, but there is no header that explains it. **Ask Chris what it is** — if it is a
price, it is a $1.75/piece swing.

## Practical notes for anyone parsing this file

- **The status column has four different misspellings of "Unavailable"**: `Unavailabe` (2 rows),
  `Unavailble` (1), `Unavilable` (1). A filter that matches only `Unavailable` will silently treat
  those four as buyable. Normalize on `status.lower().startswith("unavail")`.
- Prices arrive as `$14.40` strings with the dollar sign; strip it before arithmetic.
- `n/a` appears as a price on the 12" Succulent Garden — that means *ask*, not free.
- Pot sizes are bare numbers in inches (`6`, `8`, `10`), not `6"`.

## Options this export opens up (not currently in the proposal)

- **`Succulents Assorted` 6" at $10.00 — now Available** (it was `Unavailable` in the January
  workbook). That is a $10 cost basis for a 6" succulent pot, well under the $19.60 dish garden.
  A cheaper ceramic-adjacent tier is possible if the client's budget tightens.
- **`Dish Garden XL` 12" at $42.10** and **`Dish Garden XXL` 14" at $53.15** — both Available, both
  usable as an upgrade tier if she wants a taller anchor than the 8".
- **4" potted stock** is all Available and cheap: philodendron/pothos $4.40–$4.90, sansevieria $4.90,
  aloe $5.10, jade $5.35. Option C is buildable at volume today.
- **Bromeliad Guzmania Garden 10" $30.50** exists and is available by request, but bromeliads were
  rejected on taste for this room — do not add it back.
- **Cactus is all Available and all disqualified** — spines, injury risk on a banquet round.
