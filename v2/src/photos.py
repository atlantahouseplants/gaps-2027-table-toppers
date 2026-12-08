"""Product photos for the menu: the real greenhouse/shop photos, cropped only.
No background removal, no retouching beyond a resize. Renders from Geoff are copied as delivered."""
from PIL import Image
I = "images/"
OUT = "v2/assets/photos/"
# name: (source, crop box)   — square crops, subject centred
CROPS = {
    "garden-6":   ("reference/sku-dish-garden-6.jpg", (0, 150, 750, 900)),
    "garden-8":   ("batch-01/bowl-brown-glazed-tropical-mix.jpg", (0, 290, 960, 1250)),
    "garden-10":  ("reference/sku-dish-garden-10.jpg", (0, 200, 825, 1025)),
    "succulent-6": ("reference/sku-succulent-dish-6.jpg", (0, 12, 976, 988)),
    "succulent-6-trio": ("usable/hero-bowls.jpg", (0, 250, 1600, 1150)),     # landscape: three 6" dishes
    "succulent-8": ("reference/sku-succulent-garden-8.jpg", (110, 0, 1000, 890)),
    "basket-6":   ("reference/sku-euro-basket-6.jpg", (0, 150, 750, 900)),
    "basket-8":   ("reference/sku-euro-basket-8.jpg", (0, 110, 750, 860)),   # starts below the tag in the top-left corner
    "basket-10":  ("reference/sku-euro-basket-10.jpg", (0, 150, 825, 975)),
    "bromeliad-10": ("batch-04/bromeliads-metal-pot-04.jpg", (0, 110, 960, 1070)),
    "succulent-4": ("reference/sku-potted-4in-terracotta.jpg", (140, 0, 965, 825)),
    "succulent-2": ("reference/sku-succulent-2in-wrapped.jpg", (0, 120, 750, 870)),
}
# Gallery: best of the greenhouse photos, 4:5 portrait crops. Tag-free frames only; no cactus.
B = (0, 40, 960, 1240)   # standard crop for the 960x1280 greenhouse frames
GALLERY = {
    "g-garden-marble":    ("reference/sku-dish-garden-6.jpg", (0, 31, 750, 968)),
    "g-garden-large":     ("batch-01/bowl-large-ceramic-tropical-mix.jpg", B),
    "g-garden-glazed":    ("batch-02/bowl-brown-glazed-mixed-02.jpg", B),
    "g-garden-ribbed":    ("batch-04/pot-brown-tropical-mix-04.jpg", B),
    "g-garden-blue":      ("batch-03/pot-blue-textured-syngonium.jpg", B),
    "g-garden-mustard":   ("batch-03/pot-mustard-yellow-display.jpg", B),
    "g-garden-cordyline": ("batch-05/pot-speckled-cordyline-mix-05.jpg", B),
    "g-garden-blue-white": ("batch-07/bowl-blue-white-brick-07.jpg", B),
    "g-succulent-white":  ("usable/hero-bowls.jpg", (40, 300, 640, 1050)),
    "g-succulent-close":  ("reference/sku-succulent-dish-6.jpg", (88, 0, 888, 1000)),
    "g-succulent-8":      ("reference/sku-succulent-garden-8.jpg", (200, 0, 912, 890)),
    "g-bromeliad-pot":    ("batch-04/bromeliads-metal-pot-04.jpg", B),
    "g-bromeliad-close":  ("batch-05/bromeliads-metal-pot-05.jpg", B),
    "g-basket-syngonium": ("batch-06/basket-woven-pink-syngonium-06.jpg", B),
    "g-basket-kalanchoe": ("batch-07/basket-wicker-pink-kalanchoe-07.jpg", B),
    "g-basket-calathea":  ("batch-07/basket-wicker-kalanchoe-calathea-07.jpg", B),
    # added Dec 8, 7 pm — more bench shots; tagged frames only where the crop removes the tag entirely
    "g-garden-classic":   ("batch-01/bowl-brown-glazed-tropical-mix.jpg", B),
    "g-garden-dieffenbachia": ("batch-05/pots-mixed-cordyline-dieffenbachia-05.jpg", B),
    "g-garden-philodendron": ("batch-04/pot-speckled-variegated-philodendron.jpg", (64, 240, 896, 1280)),
    "g-bench-colorful":   ("batch-02/pots-shelf-colorful-03.jpg", B),
    "g-bench-blue-brown": ("batch-03/pots-shelf-blue-brown-green.jpg", B),
    "g-bench-terracotta": ("batch-03/shelves-mixed-terracotta-blue.jpg", B),
    "g-bench-assortment": ("batch-02/pots-shelf-assortment-02.jpg", B),
    "g-bench-decorative": ("batch-01/pots-decorative-blue-white.jpg", B),
    "g-basket-croton":    ("batch-04/basket-wicker-croton-mix-04.jpg", (64, 220, 896, 1260)),
    "g-basket-8":         ("reference/sku-euro-basket-8.jpg", (70, 110, 750, 960)),
    "g-succulent-tray":   ("reference/sku-succulent-2in-wrapped.jpg", (0, 31, 750, 968)),
    "g-succulent-terracotta": ("reference/sku-potted-4in-terracotta.jpg", (220, 0, 880, 825)),
}

if __name__ == "__main__":
    for k, (src, box) in GALLERY.items():
        im = Image.open(I + src).convert("RGB").crop(box)
        im = im.resize((720, 900), Image.LANCZOS)
        im.save(OUT + k + ".jpg", quality=85, optimize=True, progressive=True)
    print("gallery", len(GALLERY))
    for k, (src, box) in CROPS.items():
        im = Image.open(I + src).convert("RGB").crop(box)
        w = 1100 if im.width > im.height else 900
        if im.width > w:
            im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        im.save(OUT + k + ".jpg", quality=86, optimize=True, progressive=True)
        print(k, im.size)
    # renders: web-size copies (print uses the full-size originals)
    for k in ["trio", "one-bowl", "bromeliad", "favors"]:
        im = Image.open(f"v2/assets/renders/src-{k}.jpg").convert("RGB")
        im.resize((1800, round(im.height * 1800 / im.width)), Image.LANCZOS).save(f"v2/assets/renders/{k}.jpg", quality=84, optimize=True, progressive=True)
        # card crop: tighter on the table so the centerpiece reads at card size (16:10)
        c = im.crop((380, 300, 2140, 1400)).resize((1600, 1000), Image.LANCZOS)
        c.save(f"v2/assets/renders/{k}-card.jpg", quality=84, optimize=True, progressive=True)
        print("render", k)
