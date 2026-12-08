"""Single source of truth for v2 client copy and numbers.

Every number here traces to README.md "Numbers that must not drift" and
brief/03-pricing-and-options.md (sell prices only — no cost or margin data lives in v2).
"""

BRAND = {
    "name": "Atlanta Houseplants",
    "phone": "(404) 937-6056",
    "email": "service@atlantahouseplants.com",
    "site": "atlantahouseplants.com",
}

CLIENT = {
    "org": "Global Alzheimer’s Platform Foundation",
    "contact": "Amy Thompson",
    "event": "Annual Conference",
    "venue": "Grand Hyatt Buckhead, Atlanta",
    "dates": "March 1–3, 2027",
}

VERSION = "v2.0 · December 2026 · draft for review"

PRESETS = [25, 30, 35, 40]
DEFAULT_TABLES = 30
MINIMUM = 1000

# Unit sell prices (brief/03). Per-table totals are computed, then asserted against README.
PIECES = {
    "tropical8": {"name": "8&quot; ceramic tropical dish", "price": 37,
                  "desc": "Layered tropical foliage in a low ceramic dish — the center of the table."},
    "succulent6": {"name": "6&quot; mini succulent ceramic dish", "price": 37,
                   "desc": "Five 2.5&quot; succulents planted together in a glazed ceramic bowl, top-dressed with stones."},
    "green6": {"name": "6&quot; ceramic green dish garden", "price": 29,
               "desc": "Compact tropical foliage — aglaonema, pothos, fern — in a ceramic dish."},
    "terracotta4": {"name": "4&quot; plant in clay terracotta", "price": 18,
                    "desc": "One tropical or succulent plant, individually potted in classic clay."},
}

TIERS = [
    {
        "code": "A", "id": "a", "name": "Anchored Trio", "label": "What we’d do",
        "recommended": True,
        "items": [("tropical8", 1), ("succulent6", 2)],
        "summary": "One 8&quot; ceramic tropical dish at the center, two 6&quot; mini succulent dishes beside it.",
        "expect_per_table": 111, "expect": {30: 3330, 40: 4440},
    },
    {
        "code": "B", "id": "b", "name": "Matching 6&quot; Trio", "label": "Best value",
        "recommended": False,
        "items": [("green6", 3)],
        "summary": "Three matching 6&quot; ceramic green dish gardens, clustered at the center.",
        "expect_per_table": 87, "expect": {30: 2610, 40: 3480},
    },
    {
        "code": "C", "id": "c", "name": "Terracotta Trio", "label": "Minimum cost · your original sketch",
        "recommended": False,
        "items": [("terracotta4", 3)],
        "summary": "Three individual 4&quot; plants in classic clay terracotta.",
        "expect_per_table": 54, "expect": {30: 1620, 40: 2160},
    },
]


def per_table(t):
    return sum(PIECES[k]["price"] * q for k, q in t["items"])


def total(t, n):
    return per_table(t) * n


# Hard check — the build fails if any number drifts from the README table.
for _t in TIERS:
    assert per_table(_t) == _t["expect_per_table"], _t["code"]
    for _n, _v in _t["expect"].items():
        assert total(_t, _n) == _v, (_t["code"], _n)
    for _n in PRESETS:
        assert total(_t, _n) >= MINIMUM, (_t["code"], _n)
assert per_table(TIERS[0]) - per_table(TIERS[1]) == 24


def money(v):
    return f"${v:,.0f}"


INCLUDED = [
    ("Hand delivery", "to the Grand Hyatt Buckhead."),
    ("Placement on every table", "before the opening session."),
    ("Packing removed", "— all packing and transport materials leave with us."),
    ("3-day healthy-on-delivery guarantee", "on every piece."),
]

TERMS = [
    ("Deposit", "50% books the production slot. Balance due on delivery."),
    ("Turnaround", "7–14 days to build once the order is confirmed."),
    ("Minimum", "$1,000 order minimum. All three options clear it."),
    ("Tax", "Sales tax is not included in the prices shown."),
]

TIMELINE = [
    ("Choose", "Pick an option and confirm your table count."),
    ("Book", "A 50% deposit reserves the production slot with our Atlanta grower."),
    ("Build", "Pieces are planted and finished — 7–14 days."),
    ("Place", "We deliver, set every table before the opening session, and take the packing away. Balance due on delivery."),
]

GEORGIA_TITLE = "On Georgia native plants in early March"
GEORGIA_BODY = (
    "You asked about native Georgia plants, and we would like to be straight with you about the season. "
    "Early March is still late winter in Atlanta. Most of our native perennials are dormant then — "
    "plugs and bare stems rather than anything that would hold a table under ballroom light. "
    "So we plant with greenhouse-grown indoor greenery — aglaonema, pothos, croton, palms and ferns — "
    "alongside sculptural succulents, which look full in March and keep going indoors once guests take them home. "
    "If any Georgia-grown seasonal accents are looking their best that week, we will weave them in."
)

CARE_LINE = (
    "Bright, indirect light. Water the green dishes when the top of the soil feels dry; "
    "the succulents need water only every couple of weeks."
)

AVAILABILITY_A = (
    "The tropical dish gardens are standing stock with our grower. The succulent dishes are built to order, "
    "so we confirm the full count with the grower when you book."
)

C_CAVEAT = (
    "An honest note: three single 4&quot; pots read lighter on a full banquet round than either ceramic trio. "
    "They are also the easiest piece for a guest to carry home."
)

WHY_A = (
    "This is the shape we recommend for a banquet round. The 8&quot; tropical dish gives the table a center; "
    "the two low succulent bowls add texture at the edges of the cluster. Nothing is tall, and nothing has a "
    "handle, so the view across the table stays open."
)

WHY_B = (
    "The same three-bowl ceramic look at $24 less per table. Prefer some succulents? Any 6&quot; green dish can "
    "be swapped for a 6&quot; mini succulent dish at +$8 per piece (succulent dishes are built to order)."
)

NEXT_STEP = (
    "Reply with the option you prefer and your table count — 30, 40, or another number — "
    "and we will send the deposit request to book production."
)
NEXT_NEEDS = "Before we schedule delivery, we will need the hotel’s load-in window and any vendor requirements they have."

TABLE_NOTE = (
    "Your note of about 120 pieces at four per table suggests 30 tables; at three pieces per table, "
    "120 pieces would be 40. Every option is priced both ways — tell us which is right."
)

CAPTIONS = {
    "hero": "Illustrative render of Option A on a banquet round. Not a photograph of your event or the venue.",
    "succulent-bowl-white-a": "A succulent dish garden in a white ceramic bowl. Real piece, photographed in our shop; planting varies from bowl to bowl.",
    "succulent-mini": "A compact succulent bowl at table scale — the format of the 6&quot; mini succulent dish. Real piece, photographed in our shop.",
    "succulent-detail": "If you swap in succulent dishes: soft, spineless rosettes only — nothing a guest can catch a hand on.",
    "tropical-foliage": "The tropical mix — dieffenbachia, syngonium, croton — photographed at our grower’s greenhouse.",
    "terracotta-format": "The Option C format: one plant per clay pot. Reference photo of the style — not a measure of the 4&quot; pots quoted.",
    "diagram": "Overhead, drawn to scale on a 60&quot; round. Dashed lines show approximate foliage spread. Table size to be confirmed.",
}

ALT = {
    "succulent-bowl-white-a": "Mixed succulents and pale stones in a shallow white ceramic bowl.",
    "succulent-mini": "A low ceramic bowl filled with rosette succulents in sage, grey and dusty pink.",
    "succulent-detail": "Close-up of green and white-striped succulent rosettes over smooth stones.",
    "tropical-foliage": "Close-up of variegated tropical leaves: cream-and-green dieffenbachia, yellow-veined croton, arrow-shaped syngonium.",
    "terracotta-format": "Five small clay terracotta pots, each holding a single succulent.",
}
