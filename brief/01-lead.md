# Lead #72 — how this arrived

**Lead id:** 72 · **status:** `contacted` (was `qualified`; moved Dec 3 after Geoff's call)
**Source:** website quote form · **landing page:** `/corporate-gifting` · **submitted from:** `/office-plants` · Google search referrer
**Submitted:** Wed Nov 25, 2026, 11:17 AM ET

## Contact

- **Amy Thompson** — Office Manager / Executive Assistant
- Global Alzheimer's Platform Foundation
- athompson@globalalzplatform.org · 913-982-7950

## Form fields

- Space size: 3,000–10,000 sq ft
- Timeline: 1–3 months
- Score: `hot` (company name given + metro-ATL mention in the message)
- Form type stored: `quote`

## Her message, verbatim

> "We are having our annual conference in Atlanta, at the Grand Hyatt Buckhead, March 1-3 and for
> our table centerpieces we are intersted in mini succulents and native Georgia plants in terracotta
> pots.  I've approximated 120 (4 per table). We are a nonprofit that supports clinical trials in
> Alzheimer's. Thank you "

## What she received automatically (and the bug behind it)

An auto-acknowledgement went out the same morning (Gmail `1a2137f6fc550ea9`) promising a
**walkthrough** — office-plant language, not gifting language:

> "Thanks for telling us about your space at Global Alzheimer's Platform Foundation. We've received
> your request and will reach out within one business day to schedule your complimentary walkthrough.
> Every program includes design, installation, and ongoing care - you never touch a watering can."

**Cause:** the lead engine chose the acknowledgement from `formType` alone (`quote`), so a gifting
request submitted from the office-plants page got the office-plant reply.
**Fix shipped Dec 1:** `app/gifting_intent.py` detects gifting intent (wording, landing page, tags)
on `quote`/`contact` and routes to a `gifting_quote` template — gifting catalogue link, same
one-business-day promise, no walkthrough language. Commit `f426fe5`, Railway auto-deployed; verified
live with a test lead using her exact payload (subject *"Your corporate gifting request — Atlanta
Houseplants"*, Gmail `1a234701f29892e0`).

**Still owed to her:** she has never received a correct reply. A corrected reply is drafted and
waiting on Geoff's approval — nothing has been sent.

## Why this matters for the design

She came in expecting a **gift/event** conversation and got an **office-plant** one. The proposal
should read like an event vendor's document — banquet tables, placement logistics, a take-home
piece — not like an office plant-care program.
