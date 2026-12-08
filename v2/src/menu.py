"""Single source of truth for the client menu: families, pieces, prices, table looks, copy.

Prices (set Dec 8, 2026 — see v2/PRICING.md for the internal cost/margin sheet):
regular price ≈ 2.3x Southland cost; the client sees regular and nonprofit (regular − 10%).
No cost or margin data lives in this file.
"""

BRAND = {"name": "Atlanta Houseplants", "phone": "(404) 977-4539",
         "email": "service@atlantahouseplants.com", "site": "atlantahouseplants.com"}
CLIENT = {"org": "Global Alzheimer’s Platform Foundation", "contact": "Amy Thompson",
          "venue": "Grand Hyatt Buckhead", "dates": "March 1–3, 2027"}
VERSION = "December 2026 · draft for review"
TABLES = (30, 40)
MINIMUM = 1000
DISCOUNT = 0.10


def np(regular):
    return round(regular * (1 - DISCOUNT), 2)


FAMILIES = [
    dict(id="garden", name="Garden bowls", lead="garden-8", mto=False,
         blurb="Lush tropical foliage — dieffenbachia, croton, syngonium, pothos — planted together in a glazed "
               "ceramic bowl. Our most popular piece: full, green, and easy to keep for years.",
         items=[dict(id="garden6", size='6"', regular=35, photo="garden-6", detail="Compact; 3–4 plants"),
                dict(id="garden8", size='8"', regular=45, photo="garden-8", detail="The classic table centerpiece"),
                dict(id="garden10", size='10"', regular=70, photo="garden-10", detail="Generous and full")]),
    dict(id="succulent", name="Succulent dishes", lead="succulent-6-trio", mto=True,
         blurb="Assorted succulents planted in a low ceramic bowl and finished with stones. Sculptural, "
               "low enough to talk over, and almost no care at home.",
         items=[dict(id="succ6", size='6"', regular=45, photo="succulent-6", detail="Five succulents"),
                dict(id="succ8", size='8"', regular=70, photo="succulent-8", detail="Nine succulents, softer and trailing")]),
    dict(id="bromeliad", name="Bromeliad bowls", lead="bromeliad-10", mto=True,
         blurb="Three bromeliads with bright red, yellow and magenta blooms that last for weeks. "
               "The most color we offer, in one piece.",
         items=[dict(id="brom10", size='10"', regular=70, photo="bromeliad-10", detail="Three blooming bromeliads")]),
    dict(id="basket", name="Garden baskets", lead="basket-10", mto=False,
         blurb="Mixed foliage — sometimes with a flowering plant — in a woven basket with a handle. "
               "A classic gift look.",
         items=[dict(id="basket6", size='6"', regular=35, photo="basket-6", detail="Small mixed basket"),
                dict(id="basket8", size='8"', regular=45, photo="basket-8", detail="Medium mixed basket"),
                dict(id="basket10", size='10"', regular=60, photo="basket-10", detail="Large, often with a bloom")]),
    dict(id="single", name="Single succulents", lead="succulent-4", mto=False,
         blurb="One succulent per pot — our simplest, lowest-cost option. On their own they read small "
               "on a banquet round, so they work best as a take-home favor at each place setting.",
         items=[dict(id="succ2", size='2"', regular=10, photo="succulent-2", detail="Favor size; one per guest"),
                dict(id="succ4", size='4"', regular=18, photo="succulent-4", detail="In a classic clay pot")]),
]

PIECES = []
for _f in FAMILIES:
    for _i in _f["items"]:
        PIECES.append(dict(_i, family=_f["id"], fname=_f["name"], price=np(_i["regular"]), mto=_f["mto"]))
P = {p["id"]: p for p in PIECES}


def label(pid):
    p = P[pid]
    singular = {"garden": "garden bowl", "succulent": "succulent dish", "bromeliad": "bromeliad bowl",
                "basket": "garden basket", "single": "succulent"}[p["family"]]
    return f'{p["size"]} {singular}'


GUESTS_SHOWN = 8
LOOKS = [
    dict(id="trio", name="Garden bowl + two succulent dishes", tag="Our recommendation", render="trio",
         items=[("garden8", 1), ("succ6", 2)],
         line="An 8\" garden bowl of tropical plants with a 6\" succulent dish on each side. Height in the middle, "
              "texture at the sides, and low enough to talk over. The setup we recommend."),
    dict(id="one", name="One garden bowl", tag="Best value", render="one-bowl",
         items=[("garden8", 1)],
         line="A single 8\" garden bowl in the center of each table. Full and green, and the lowest cost per table."),
    dict(id="bromeliad", name="Bromeliad bowl", tag="Most color", render="bromeliad",
         items=[("brom10", 1)],
         line="One 10\" bowl of blooming bromeliads per table. A bright, cheerful centerpiece that lasts well past the event."),
    dict(id="favors", name="Garden bowl + guest favors", tag=None, render="favors",
         items=[("garden8", 1), ("succ2", GUESTS_SHOWN)],
         line=f"An 8\" garden bowl in the center and a 2\" succulent at every place setting for guests to take home. "
              f"Priced here for {GUESTS_SHOWN} guests per table; each favor is $9.00."),
]


def per_table(items):
    return round(sum(P[i]["price"] * q for i, q in items), 2)


def money(v):
    """Totals: whole dollars when exact, cents otherwise."""
    return f"${v:,.2f}" if abs(v - round(v)) > 0.001 else f"${v:,.0f}"


def unit(v):
    """Per-piece and per-table prices: always with cents, so a column of prices lines up."""
    return f"${v:,.2f}"


# ---- checks: the agreed prices must not drift ----
_EXPECT = {"garden6": 31.5, "garden8": 40.5, "garden10": 63, "succ6": 40.5, "succ8": 63, "brom10": 63,
           "basket6": 31.5, "basket8": 40.5, "basket10": 54, "succ2": 9, "succ4": 16.2}
for _k, _v in _EXPECT.items():
    assert abs(P[_k]["price"] - _v) < 0.001, _k
assert [per_table(l["items"]) for l in LOOKS] == [121.5, 40.5, 63, 112.5]
for _l in LOOKS:
    assert per_table(_l["items"]) * 30 >= MINIMUM

DELIVERY = ("We deliver everything to the Grand Hyatt Buckhead ahead of your event. "
            "If you’d like us to set the pieces out on the tables, just ask — we’re happy to.")
WHY_TITLE = "How most clients order"
WHY_INTRO = ("Our team builds every piece from fresh plants we source from our growers in Florida, plus some we grow "
             "here locally. Clients find the most success with one of two approaches:")
WHY_POINTS = [
    ("Planted bowls on each table", "One garden bowl, succulent dish or bromeliad bowl per table — or mix and match two or three."),
    ("Individual succulents", "A small potted succulent at each place setting for guests to take home, on its own or alongside a bowl."),
]
WHY_CLOSE = "Building in our standard sizes keeps the work simple, the price low, and every table looking the same."
INCLUDED = [
    "Our 10% nonprofit discount — already applied to every price",
    "Delivery to the Grand Hyatt Buckhead",
    "3-day healthy-on-delivery guarantee",
]
TERMS = [
    ("Deposit", "50% books your order; the balance is due on delivery."),
    ("Timing", "Pieces take 7–14 days to build once the order is confirmed."),
    ("Minimum", "$1,000 order minimum. Every table idea here clears it."),
    ("Tax", "Prices do not include sales tax."),
]
STEPS = [
    ("Choose", "Pick a table idea, or build your own, and confirm your table count."),
    ("Book", "A 50% deposit reserves your order and your plants."),
    ("Build", "Your pieces are planted and finished over 7–14 days."),
    ("Deliver", "We bring everything to the Grand Hyatt Buckhead before your event."),
]
TABLE_NOTE = ("Your note said about 120 pieces at four per table — about 30 tables. "
              "Every price is shown for 30 tables, with 40 beside it in case the count is higher.")
MTO_NOTE = "Succulent dishes and bromeliad bowls are made to order; we confirm the full count with our grower when you book."
PRICE_NOTE = "Prices shown are per piece with our 10% nonprofit discount applied. Regular prices are shown for reference."
PHOTO_NOTE = ("Product photos are real pieces our team has made, photographed in the greenhouse. Each one is planted by hand, "
              "so plants and pot finishes vary a little from piece to piece.")
RENDER_NOTE = "Illustrative render — shows the look on a banquet table. Not a photo of your venue; your pieces are the ones in the menu."
GEORGIA = ("You asked about native Georgia plants, and we want to be straight with you about the season. "
           "Early March is still late winter in Atlanta: most native perennials are dormant, more bare stem than "
           "centerpiece. So we plant with greenhouse-grown indoor plants and succulents, which look full in March and "
           "keep going at home afterward. If any Georgia-grown seasonal accents are looking their best that week, "
           "we will happily work them in.")
CARE = ("After the event: bright, indirect light. Water garden bowls and baskets when the top of the soil is dry; "
        "succulents only every couple of weeks; bromeliads by filling the center cup.")
NEXT = ("Let us know if this is in the right ballpark. If something catches your eye, we can jump on a quick call "
        "or trade a few emails to dial it in, and we’ll put together a firm quote.")
NEXT_NEEDS = "Before delivery we’ll also need the hotel’s delivery window and any vendor requirements."

BUILD_EXAMPLES = [
    ('One 10" garden bowl', [("garden10", 1)]),
    ('One 8" succulent dish', [("succ8", 1)]),
    ('8" garden bowl + two 4" succulents', [("garden8", 1), ("succ4", 2)]),
    ('Three 6" garden bowls', [("garden6", 3)]),
]

# Gallery: (photo, caption, in_print)
GALLERY_TITLE = "From the greenhouse"
GALLERY_INTRO = ("A look at real pieces like the ones on your menu, photographed on the greenhouse benches. "
                 "Pots and plant mixes rotate with what’s growing best. If you’d like a particular color, or neutral pots only, just tell us.")
GALLERY = [
    ("g-garden-large", "Garden bowl, full tropical mix", True),
    ("g-succulent-white", "Succulent dish", True),
    ("g-bromeliad-pot", "Bromeliad bowl", True),
    ("g-basket-kalanchoe", "Garden basket with kalanchoe", True),
    ("g-garden-classic", "8\" garden bowl", True),
    ("g-succulent-8", "8\" succulent dish", True),
    ("g-garden-blue-white", "Garden bowl, blue-and-white pot", True),
    ("g-basket-calathea", "Garden basket", True),
    ("g-bench-colorful", "Garden bowls on the bench", True),
    ("g-succulent-close", "Succulent dish, up close", True),
    ("g-garden-ribbed", "Garden bowl, ribbed pot", True),
    ("g-basket-syngonium", "Garden basket, pink syngonium", True),
    ("g-garden-marble", "6\" garden bowl", True),
    ("g-bromeliad-close", "Bromeliad bowl, up close", True),
    ("g-garden-glazed", "Garden bowl, glazed pot", True),
    ("g-basket-croton", "Garden basket with croton", True),
    ("g-bench-assortment", "A bench of finished bowls", True),
    ("g-succulent-terracotta", "4\" succulents in clay pots", True),
    ("g-garden-dieffenbachia", "Garden bowl with dieffenbachia", True),
    ("g-basket-8", "8\" garden basket", True),
    ("g-bench-blue-brown", "Garden bowls, ready to go", True),
    ("g-succulent-tray", "2\" succulents, assorted", True),
    ("g-garden-philodendron", "Garden bowl with philodendron", True),
    ("g-garden-mustard", "Garden bowl, mustard pot", True),
    ("g-bench-terracotta", "Benches of finished pieces", False),
    ("g-garden-blue", "Garden bowls, textured pots", False),
    ("g-garden-cordyline", "Garden bowl with cordyline", False),
    ("g-bench-decorative", "Decorative pots, mixed foliage", False),
]
