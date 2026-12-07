"""Download an Unsplash photo and crop it for a LinkedIn article.
Usage: python3 toolkit/articles/fetch_photo.py <unsplash_url or local file> <out.jpg> [cover|inline]
cover = 1920x1080, inline = 1600x900. Centre-crops to 16:9. Exits 1 if the download fails."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from photos import get_photo
from PIL import Image
url, out = sys.argv[1], sys.argv[2]
size = (1920, 1080) if (sys.argv[3] if len(sys.argv) > 3 else "cover") == "cover" else (1600, 900)
if url.startswith("http"):
    url = url.split("&w=")[0] + "&w=2400&fit=max" if "?" in url else url + "?w=2400&fit=max"
src = get_photo(url)  # also accepts a local file (e.g. a Pixabay download)
if not src: sys.exit(1)
im = Image.open(src).convert("RGB")
tw, th = size; r = tw / th
w, h = im.size
if w / h > r: nw = int(h * r); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
else: nh = int(w / r); im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
im.resize(size, Image.LANCZOS).save(out, "JPEG", quality=90)
print(out)
