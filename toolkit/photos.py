"""Download an Unsplash (or any https) photo for designs. Returns a local path, or None if blocked."""
import hashlib, os, urllib.request
CACHE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "build", "photos"))

def get_photo(src):
    if not src:
        return None
    if not src.startswith("http"):
        return os.path.abspath(src) if os.path.exists(src) else None
    os.makedirs(CACHE, exist_ok=True)
    url = src if "w=" in src else src + ("&" if "?" in src else "?") + "w=2000&fit=max&q=85"
    path = os.path.join(CACHE, hashlib.md5(url.encode()).hexdigest()[:16] + ".jpg")
    if os.path.exists(path) and os.path.getsize(path) > 10000:
        return path
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=30) as r, open(path, "wb") as f:
            f.write(r.read())
        return path if os.path.getsize(path) > 10000 else None
    except Exception as e:
        print("photo download failed, falling back to the standard design:", e)
        return None
