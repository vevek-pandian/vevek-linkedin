"""Pixabay photo search and download (backup when Unsplash has nothing good).

The API key is NOT stored in the repo. Pass it as the PIXABAY_KEY environment variable
(the scheduled task prompts carry it).

  PIXABAY_KEY=... python3 toolkit/pixabay.py search "woman shopping on phone" [horizontal|vertical] [n]
      -> lists id, photographer, size, tags, preview URL
  PIXABAY_KEY=... python3 toolkit/pixabay.py get <id> <out.jpg>
      -> downloads the full-size photo to out.jpg and prints "Photo by <user> on Pixabay"

Rules: Pixabay forbids hotlinking (its image URLs expire within 24 hours), so always download
the file, commit it to the repo and use the commit-SHA raw URL (Buffer, Medium). Free for
commercial use; credit is optional but use "Photo by <user> on Pixabay" in Medium captions.
Photos only (image_type=photo), safesearch on, people preferred; never real public figures, no logos.
"""
import json, os, sys, urllib.parse, urllib.request

API = "https://pixabay.com/api/"

def _key():
    k = os.environ.get("PIXABAY_KEY")
    if not k: sys.exit("Set PIXABAY_KEY")
    return k

def _get(params):
    url = API + "?" + urllib.parse.urlencode({"key": _key(), "image_type": "photo", "safesearch": "true", **params})
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=30) as r:
        return json.load(r)

def search(q, orientation="horizontal", n=10):
    d = _get({"q": q, "orientation": orientation, "per_page": max(3, min(int(n), 200)), "order": "popular"})
    return [{"id": h["id"], "user": h["user"], "size": f'{h["imageWidth"]}x{h["imageHeight"]}', "tags": h["tags"],
             "preview": h["webformatURL"], "page": h["pageURL"]} for h in d["hits"]]

def get(pid, out):
    h = _get({"id": pid})["hits"][0]
    src = h.get("largeImageURL") or h["webformatURL"]
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with urllib.request.urlopen(urllib.request.Request(src, headers={"User-Agent": "Mozilla/5.0"}), timeout=60) as r, open(out, "wb") as f:
        f.write(r.read())
    return f'Photo by {h["user"]} on Pixabay'

if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "search":
        for x in search(sys.argv[2], *(sys.argv[3:5])): print(json.dumps(x))
    elif cmd == "get":
        print(get(sys.argv[2], sys.argv[3]))
