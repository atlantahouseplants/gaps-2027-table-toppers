"""Single source of truth for the proposal menu: pieces, prices, table ideas, terms.

Sell prices come from brief/03-pricing-and-options.md. Two prices are PROPOSED (not yet in the
repo) and flagged for Geoff in NOTES.md: the bromeliad bowl (2x the $30.50 Southland cost).
No cost or margin data is stored here.
"""

BRAND = {"name": "Atlanta Houseplants", "phone": "(404) 937-6056",
         "email": "service@atlantahouseplants.com", "site": "atlantahouseplants.com"}
CLIENT = {"org": "Global Alzheimer’s Platform Foundation", "contact": "Amy Thompson",
          "venue": "Grand Hyatt Buckhead", "dates": "March 1–3, 2027"}
VERSION = "December 2026 · draft for review"

TABLES = (30, 40)          # her math: 120 pieces at 4 per table = 30; 40 is the alternate
MINIMUM = 1000

# id, group, name, size label, price, blurb, tile, inches (for recipe scale), made_to_order
PIECES = [
    dict(id="succ6", group="Succulent dishes", name="Succulent dish", size='6"', price=37, tile="succulent-6",
         inches=6, mto=True,
         blurb="Five assorted succulents in a white ceramic bowl, finished with stones."),
    dict(id="succ8", group="Succulent dishes", name="Succulent garden", size='8"', price=61, tile="succulent-8",
         inches=8, mto=True,
         blurb="Nine succulents in a wider bowl, with a softer, trailing edge."),
    dict(id="green6", group="Green plant dishes", name="Green dish garden", size='6"', price=29, tile="green-6",
         inches=6, mto=False,
         blurb="A compact mix of easy foliage — pothos, aglaonema, fern — in a ceramic dish."),
    dict(id="green8", group="Green plant dishes", name="Green dish garden", size='8"', price=37, tile="green-8",
         inches=8, mto=False,
         blurb="A fuller tropical mix with a little height. The natural center of a table."),
    dict(id="green10", group="Green plant dishes", name="Green dish garden", size='10"', price=62, tile="green-10",
         inches=10, mto=False,
         blurb="A generous, layered tropical mix. One is plenty for a table."),
    dict(id="tc4", group="Single plants", name="Plant in terracotta", size='4"', price=18, tile="terracotta-4",
         inches=4, mto=False,
         blurb="One succulent or tropical plant, individually potted in classic clay."),
    dict(id="basket6", group="Baskets and bromeliads", name="Basket garden", size='6"', price=29, tile="basket",
         inches=6, mto=False, family="basket",
         blurb="Mixed foliage, sometimes with a flowering plant, in a woven basket."),
    dict(id="basket8", group="Baskets and bromeliads", name="Basket garden", size='8"', price=40, tile="basket",
         inches=8, mto=False, family="basket", blurb=""),
    dict(id="basket10", group="Baskets and bromeliads", name="Basket garden", size='10"', price=51, tile="basket",
         inches=10, mto=False, family="basket", blurb=""),
    dict(id="brom10", group="Baskets and bromeliads", name="Bromeliad bowl", size='10"', price=61, tile="bromeliad",
         inches=10, mto=True, proposed=True,
         blurb="Three bromeliads with bright, long-lasting blooms. The most colorful piece we offer."),
]
P = {p["id"]: p for p in PIECES}

LOOKS = [
    dict(id="one", name="One centerpiece", tag=None,
         items=[("green8", 1)],
         line="A single 8\" green dish garden in the middle of each table. Simple, and easy on the budget.",
         alt="Prefer succulents? One 6\" succulent dish is the same $37. Want more presence? One 10\" dish is $62."),
    dict(id="terracotta", name="Terracotta trio", tag="Closest to your request",
         items=[("tc4", 3)],
         line="Three 4\" plants in classic clay pots — a mix of succulents and small tropicals. Easy for guests to carry home.",
         alt="Your original note had four per table: that is $72 a table."),
    dict(id="little", name="Little trio", tag=None,
         items=[("green6", 3)],
         line="Three matching 6\" green dish gardens, clustered at the center. A full three-piece look at a lower price.",
         alt="Swap any of the three for a 6\" succulent dish: +$8 each."),
    dict(id="anchored", name="Anchored trio", tag="Our pick",
         items=[("green8", 1), ("succ6", 2)],
         line="One 8\" green dish garden in the middle, a 6\" succulent dish on each side. Height in the center, texture at the edges, and nothing tall enough to block the view across the table.",
         alt=None),
]

BUILD_EXAMPLES = [
    ("Four terracotta pots — your original 120 pieces", [("tc4", 4)]),
    ("One 10\" green dish garden", [("green10", 1)]),
    ("8\" green dish + two 4\" terracotta pots", [("green8", 1), ("tc4", 2)]),
    ("All succulent: 8\" garden + two 6\" dishes", [("succ8", 1), ("succ6", 2)]),
]


def per_table(items):
    return sum(P[i]["price"] * q for i, q in items)


def money(v):
    return f"${v:,.0f}"


# ---- checks: the numbers that must not drift (README) ----
assert per_table([("green8", 1), ("succ6", 2)]) == 111
assert per_table([("green6", 3)]) == 87
assert per_table([("tc4", 3)]) == 54
for _l in LOOKS:
    for _n in TABLES:
        assert per_table(_l["items"]) * _n >= MINIMUM, _l["id"]
assert [per_table(l["items"]) * 30 for l in LOOKS] == [1110, 1620, 2610, 3330]
assert [per_table(l["items"]) * 40 for l in LOOKS] == [1480, 2160, 3480, 4440]

INCLUDED = [
    "Hand delivery to the Grand Hyatt Buckhead",
    "Placement on every table before your opening session",
    "All packing and transport materials taken away",
    "3-day healthy-on-delivery guarantee",
]
TERMS = [
    ("Deposit", "50% books your production slot; the balance is due on delivery."),
    ("Timing", "Pieces take 7–14 days to build once the order is confirmed."),
    ("Minimum", "$1,000 order minimum. Every table idea here clears it."),
    ("Tax", "Prices do not include sales tax."),
]
STEPS = [
    ("Choose", "Pick a table idea, or build your own, and confirm your table count."),
    ("Book", "A 50% deposit reserves production with our Atlanta grower."),
    ("Build", "Your pieces are planted and finished over 7–14 days."),
    ("Place", "We deliver, set every table before the opening session, and take the packing away."),
]
TABLE_NOTE = ("Your note said about 120 pieces at four per table — about 30 tables. "
              "Every price here is shown for 30 tables, with 40 beside it in case the count is higher.")
MTO_NOTE = "Succulent dishes and bromeliad bowls are made to order; we confirm the full count with our grower when you book."
GEORGIA = ("You asked about native Georgia plants, and we want to be straight with you about the season. "
           "Early March is still late winter in Atlanta: most native perennials are dormant, "
           "more bare stem than centerpiece. So we plant with greenhouse-grown indoor plants and succulents, "
           "which look full in March and keep going at home afterward. If any Georgia-grown seasonal accents are "
           "looking their best that week, we will happily work them in.")
CARE = ("After the event: bright, indirect light. Water green plants when the top of the soil is dry; "
        "succulents only every couple of weeks.")
NEXT = ("Reply with the look you like — or your own mix — and your table count. "
        "We will confirm the details and send the deposit request.")
NEXT_NEEDS = "Before delivery we will also need the hotel’s load-in window and any vendor requirements."
PHOTO_NOTE = ("Photos show real pieces from our grower, with the greenhouse background softened. "
              "Every arrangement is planted by hand, so plants and pot finishes vary a little from piece to piece.")
