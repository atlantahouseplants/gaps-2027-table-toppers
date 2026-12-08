"""Crop the real product photos used in v2. Sources are read-only; outputs go to v2/web/img."""
from PIL import Image, ImageEnhance
import sys
R = "images/"
OUT = "v2/web/img/"
CROPS = {
    # name: (source, box)
    "succulent-bowl-white-a": ("usable/hero-bowls.jpg", (1078, 395, 1600, 905)),   # right white bowl only (teal bowl excluded)
    "succulent-mini":         ("usable/mini-succulent.jpg", (20, 60, 664, 440)),   # brick wall cropped out
    "succulent-detail":       ("usable/succulent-hero.jpg", (90, 70, 932, 602)),
    "tropical-foliage":       ("usable/dish-bronze.jpg", (0, 60, 720, 602)),
    "terracotta-format":      ("reference/sku-potted-4in-terracotta.jpg", (20, 235, 1100, 780)),
}
for name, (src, box) in CROPS.items():
    im = Image.open(R + src).convert("RGB").crop(box)
    im.save(OUT + name + ".jpg", quality=88, optimize=True, progressive=True)
    print(name, im.size)
