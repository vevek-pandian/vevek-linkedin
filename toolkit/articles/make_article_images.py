"""Jagged Intelligence article images (design v2).

Usage:
  python3 toolkit/articles/make_article_images.py <spec.json> <out_dir>

Spec JSON:
{
  "cover":  {"kicker": "jagged intelligence · article", "title": "Your agent's rules live in the ==wrong place.==", "sub": "// a field guide to AI agent guardrails"},
  "inline": [ {"name": "framework", "type": "grid", "title": "...", "sub": "...", "tiles": [[label,title,desc] x4], "hi": 2},
              {"name": "flow", "type": "flow", "title": "...", "note": "...", "nodes": [[icon,title,desc,on?] x3]} ]
}
Outputs: <out_dir>/cover.png (1920x1080, LinkedIn article cover) and <out_dir>/<name>.png (1600x900 inline images).
"""
import asyncio, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "carousel"))
from make_carousel import CSS, ZIG, ARROW, PHOTO, md, icon  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402

EXTRA = """
.cv{width:1920px;height:1080px;padding:110px 130px;box-sizing:border-box;display:flex;justify-content:space-between;align-items:stretch;gap:80px;font-family:'IN'}
.inl{width:1600px;height:900px;padding:80px 100px;box-sizing:border-box;display:flex;flex-direction:column;justify-content:space-between;font-family:'IN'}
"""

def cover(c):
    return f'''<div class="cv dark">
<div style="display:flex;flex-direction:column;justify-content:space-between;flex:1">
<div class="code" style="display:flex;gap:16px;align-items:center;font-size:30px">{ZIG.format(c="#5AA9FF")}<span>// {c.get("kicker","jagged intelligence · article")}</span></div>
<div style="display:flex;flex-direction:column;gap:36px">
<h1 style="font-size:{c.get("size",112)}px;line-height:1.05">{md(c["title"])}</h1>
<p class="code" style="font-size:36px;color:#C9CED6;margin:0">{md(c.get("sub",""))}</p></div>
<div><b style="font-family:SG;font-weight:600;font-size:36px;display:block">Vevek Pandian</b><span style="font-size:26px;color:#9AA3AF">AI Engineering Leader · UAE</span></div></div>
<div style="width:520px;border-radius:40px;overflow:hidden;border:5px solid #5AA9FF;align-self:center;height:640px"><img src="file://{PHOTO}" style="width:100%;height:100%;object-fit:cover;object-position:50% 20%"></div></div>'''

def inline(s):
    if s["type"] == "grid":
        tl = "".join(f'<div class="tile {"hi" if k==s.get("hi") else ""}"><span class="lb">{a}</span><span class="t" style="font-size:42px">{md(b)}</span><span class="ds">{md(c)}</span></div>' for k, (a, b, c) in enumerate(s["tiles"]))
        body = f'<div style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:22px">{tl}</div>'
        theme = "dark"
    else:
        parts = []
        for k, nd in enumerate(s["nodes"]):
            on = len(nd) > 3 and nd[3]
            if k: parts.append(f'<div style="margin-top:48px">{ARROW}</div>')
            parts.append(f'<div class="node" style="width:300px"><div class="ic {"on" if on else ""}">{icon(nd[0],on)}</div><b>{nd[1]}</b><span>{md(nd[2])}</span></div>')
        body = f'<div style="display:flex;justify-content:space-around;align-items:flex-start">{"".join(parts)}</div>'
        theme = "light"
    return f'''<div class="inl {theme}"><div class="top"><span class="code">// {s.get("kicker","jagged intelligence")}</span><span class="code" style="font-size:22px">Vevek Pandian · AI Engineering Leader · UAE</span></div>
<div style="display:flex;flex-direction:column;gap:14px"><h2 style="font-size:64px;line-height:1.05">{md(s["title"])}</h2>
<p class="code" style="font-size:26px;margin:0">// {s.get("sub", s.get("note",""))}</p></div>{body}</div>'''

async def main(spec_path, out):
    spec = json.load(open(spec_path)); out = os.path.abspath(out); os.makedirs(out, exist_ok=True)
    jobs = [("cover", cover(spec["cover"]), 1920, 1080)] + [(s["name"], inline(s), 1600, 900) for s in spec.get("inline", [])]
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name, html, w, h in jobs:
            pg = await b.new_page(viewport={"width": w, "height": h})
            doc = f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}{EXTRA}html,body{{width:{w}px;height:{h}px}}</style></head><body>{html}</body></html>'
            f = os.path.join(out, name + ".html"); open(f, "w").write(doc)
            await pg.goto("file://" + f); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(300)
            await pg.screenshot(path=os.path.join(out, name + ".png")); os.remove(f); await pg.close()
        await b.close()
    print("images ->", out)

if __name__ == "__main__":
    asyncio.run(main(sys.argv[1], sys.argv[2]))
