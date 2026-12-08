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
    "basket-8":   ("reference/sku-euro-basket-8.jpg", (0, 40, 750, 790)),
    "basket-10":  ("reference/sku-euro-basket-10.jpg", (0, 150, 825, 975)),
    "bromeliad-10": ("batch-04/bromeliads-metal-pot-04.jpg", (0, 110, 960, 1070)),
    "succulent-4": ("reference/sku-potted-4in-terracotta.jpg", (140, 0, 965, 825)),
    "succulent-2": ("reference/sku-succulent-2in-wrapped.jpg", (0, 120, 750, 870)),
}
if __name__ == "__main__":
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
