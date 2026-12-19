"""Convert the 309 snapshot photos to webp at sensible sizes. Writes assets/img/ and _src/images.json."""
import os, re, json, sys
from PIL import Image, ImageOps
SRC = "/Volumes/T7/SPG/3. FULFILLMENT/Clients/Logan Marine/15 - Website Rebuild 2026-12/snapshot-2026-12-18/images"
BRAND = "/Volumes/T7/SPG/3. FULFILLMENT/Clients/Logan Marine/01 - Brand"
OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "img")
SKIP = {"favicon.png", "LoganMarine_FINAL_Logo-2-1-1.png", "david-logan.jpg"}
WIDTHS = [480, 960, 1600]
def slug(f):
    s = os.path.splitext(f)[0].lower()
    s = re.sub(r'-scaled$', '', s); s = re.sub(r'[^a-z0-9]+', '-', s).strip('-')
    return s
manifest = {}
for f in sorted(os.listdir(SRC)):
    if f.startswith('._') or f in SKIP: continue
    im = Image.open(os.path.join(SRC, f)); im = ImageOps.exif_transpose(im).convert('RGB')
    w, h = im.size; s = slug(f); made = []
    for W in WIDTHS:
        if W > w and made: break
        tw = min(W, w); th = round(h * tw / w)
        out = os.path.join(OUT, f"{s}-{W}.webp")
        if not os.path.exists(out):
            im.resize((tw, th), Image.LANCZOS).save(out, 'WEBP', quality=72, method=5)
        made.append(W)
    manifest[f] = {"slug": s, "w": w, "h": h, "widths": made}
# brand
b = os.path.join(OUT, "..", "brand")
logo = Image.open(os.path.join(BRAND, "web/logan-marine-logo-800.png")).convert('RGBA')
for W in (96, 192, 400):
    logo.resize((W, W), Image.LANCZOS).save(os.path.join(b, f"logo-{W}.webp"), 'WEBP', quality=88)
logo.resize((512, 512), Image.LANCZOS).save(os.path.join(b, "logo-512.png"))
fav = Image.open(os.path.join(BRAND, "web/logan-marine-favicon-256.png")).convert('RGBA')
fav.resize((32, 32), Image.LANCZOS).save(os.path.join(b, "favicon-32.png"))
fav.resize((180, 180), Image.LANCZOS).save(os.path.join(b, "apple-touch-icon.png"))
dav = ImageOps.exif_transpose(Image.open(os.path.join(BRAND, "david-logan-owner-photo.jpg"))).convert('RGB')
for W in (480, 900):
    dav.resize((W, round(dav.height * W / dav.width)), Image.LANCZOS).save(os.path.join(b, f"david-logan-{W}.webp"), 'WEBP', quality=78)
json.dump(manifest, open(os.path.join(os.path.dirname(__file__), "images.json"), "w"), indent=1)
print(len(manifest), "images")
