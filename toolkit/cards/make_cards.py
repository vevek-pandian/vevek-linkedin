import os
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
TK = os.path.join(REPO, "toolkit")
import asyncio, os, sys
from playwright.async_api import async_playwright
sys.path.insert(0, TK)
from photos import get_photo

FONTS = os.path.join(TK, "assets", "fonts")
IMG = os.path.join(TK, "assets", "photo.jpg")
OUT = os.path.join(REPO, "images")
os.makedirs(OUT, exist_ok=True)

ff = ""
for w in (500, 600, 700):
    ff += f"@font-face{{font-family:'SG';font-weight:{w};src:url(file://{FONTS}/space-grotesk-latin-{w}-normal.woff2)}}"
for w in (400, 500, 600):
    ff += f"@font-face{{font-family:'IN';font-weight:{w};src:url(file://{FONTS}/inter-latin-{w}-normal.woff2)}}"
for w in (500, 600):
    ff += f"@font-face{{font-family:'JB';font-weight:{w};src:url(file://{FONTS}/jetbrains-mono-latin-{w}-normal.woff2)}}"

BASE = ff + """
*{box-sizing:border-box}
html,body{margin:0;width:1080px;height:1350px}
.card{width:1080px;height:1350px;padding:88px 96px 80px;display:flex;flex-direction:column;justify-content:space-between;font-family:'IN',sans-serif}
.dark{background-color:#0D1117;color:#F3F1EA;background-image:radial-gradient(#1E2633 2px,transparent 2px);background-size:36px 36px}
.light{background-color:#F4F2EC;color:#0D1117;background-image:linear-gradient(#E6E2D6 1.5px,transparent 1.5px),linear-gradient(90deg,#E6E2D6 1.5px,transparent 1.5px);background-size:54px 54px}
.sg{font-family:'SG',sans-serif}
.top{display:flex;justify-content:space-between;align-items:center}
.kicker{display:flex;align-items:center;gap:14px;font-family:'JB';font-weight:500;font-size:26px}
.dark .kicker{color:#5AA9FF}.light .kicker{color:#1D5FBF}
.tag{font-family:'JB';font-size:22px;font-weight:500}
.dark .tag{color:#9AA3AF}.light .tag{color:#5B6370}
.foot{display:flex;justify-content:space-between;align-items:center;padding-top:32px}
.dark .foot{border-top:2px solid #252D39}.light .foot{border-top:2px solid #D9D5CA}
.me{display:flex;align-items:center;gap:20px}
.me img{width:84px;height:84px;border-radius:42px;object-fit:cover;object-position:50% 22%;border:3px solid #5AA9FF}
.light .me img{border-color:#1D5FBF}
.me b{font-family:'SG';font-weight:600;font-size:28px;display:block}
.me span{font-size:21px;opacity:.75;white-space:nowrap}
.src{font-family:'JB';font-size:20px}
.dark .src{color:#9AA3AF}.light .src{color:#5B6370}
h1{margin:0;font-family:'SG';font-weight:700;letter-spacing:-.03em;line-height:1.0}
.blue{color:#5AA9FF}.light .blue{color:#1D5FBF}
p{margin:0}
.hl{padding:0 14px;border-radius:10px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.dark .hl{background:#5AA9FF;color:#0D1117}.light .hl{background:#CFE3FF;color:#0D1117}
.code{font-family:'JB';font-weight:500}.dark .code{color:#8FB8E8}.light .code{color:#1D5FBF}
.tip{border:3px dashed #1D5FBF;border-radius:22px;padding:26px 32px;font-size:30px;line-height:1.4;background:#fff;color:#0D1117}
.dark .tip{border-color:#5AA9FF;background:#12202F;color:#F3F1EA}
.pillcta{display:inline-flex;align-items:center;padding:14px 24px;border-radius:999px;background:#5AA9FF;color:#0D1117;font-family:'SG';font-weight:700;font-size:24px}
.light .pillcta{background:#1D5FBF;color:#fff}
"""

ZIG = '<svg width="44" height="22" viewBox="0 0 44 22"><polyline points="2,18 10,4 18,16 26,6 34,14 42,3" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/></svg>'

def card(theme, kicker, body, src, tag="Jagged Map"):
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{BASE}{EXTRA}</style></head><body>
<div class="card {theme}">
  <div class="top"><div class="kicker">{ZIG}<span>// {kicker.lower()}</span></div><span class="tag">{tag}</span></div>
  {body}
  <div class="foot"><div class="me"><img src="file://{IMG}"><div><b>Vevek Pandian</b><span>AI Engineering Leader · UAE</span></div></div><span class="src">{src}</span></div>
</div></body></html>"""

def photo_card(photo, kicker, headline, sub, src, tag="Jagged Map", pos="50% 35%"):
    """Full-bleed Unsplash photo with a dark fade and the headline on top.
    photo: Unsplash URL or local path. Falls back to a plain dark card if the photo can't be loaded.
    headline: HTML (use <span class="hl">..</span> for the blue highlight). sub: one short line."""
    path = get_photo(photo)
    if not path:
        return card("dark", kicker, f'<div style="display:flex;flex-direction:column;gap:34px"><h1 style="font-size:96px;line-height:1.04">{headline}</h1><p class="code" style="font-size:30px;line-height:1.5">{sub}</p></div><div></div>', src, tag)
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{BASE}{EXTRA}
.pc{{position:relative;width:1080px;height:1350px;overflow:hidden;color:#F3F1EA;background:#0D1117;font-family:'IN',sans-serif}}
.pc img.bg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{pos}}}
.pc .shade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(13,17,23,.55) 0%,rgba(13,17,23,0) 22%,rgba(13,17,23,.15) 45%,rgba(13,17,23,.88) 68%,#0D1117 100%)}}
.pc .inner{{position:absolute;inset:0;padding:64px 70px 56px;display:flex;flex-direction:column;justify-content:space-between}}
</style></head><body>
<div class="pc dark"><img class="bg" src="file://{path}"><div class="shade"></div>
<div class="inner">
  <div class="top"><div class="kicker">{ZIG}<span>// {kicker.lower()}</span></div><span class="tag">{tag}</span></div>
  <div style="display:flex;flex-direction:column;gap:28px">
    <h1 style="font-size:92px;line-height:1.04;text-shadow:0 2px 18px rgba(0,0,0,.35)">{headline}</h1>
    <p class="code" style="font-size:30px;line-height:1.5;color:#E6E9EE">{sub}</p>
    <div class="foot" style="margin-top:18px"><div class="me"><img src="file://{IMG}"><div><b>Vevek Pandian</b><span>AI Engineering Leader · UAE</span></div></div><span class="src">{src}</span></div>
  </div>
</div></div></body></html>"""

EXTRA = """
.chips{display:flex;flex-wrap:wrap;gap:16px}
.chip{padding:18px 28px;border-radius:999px;background:#161C25;border:2px solid #2A3341;font-family:'JB';font-weight:500;font-size:28px}
.grid2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px}
.tile{padding:34px;border-radius:24px;display:flex;flex-direction:column;gap:12px}
.light .tile{background:#fff;border:2px solid #E3DFD3}
.dark .tile{background:#161C25;border:2px solid #252D39}
.tile.hi{border:3px solid #1D5FBF}
.dark .tile.hi{border-color:#5AA9FF;background:#12202F}
.tile .n{font-family:'JB';font-weight:600;font-size:21px;letter-spacing:.04em;color:#5B6370}
.dark .tile .n{color:#9AA3AF}
.tile.hi .n{color:#1D5FBF}.dark .tile.hi .n{color:#5AA9FF}
.tile .t{font-family:'SG';font-weight:700;font-size:50px;letter-spacing:-.015em}
.tile .d{font-size:27px;line-height:1.4;color:#3E4652}
.dark .tile .d{color:#C9CED6}
.row3{display:flex;flex-direction:column;gap:20px}
.bar{display:flex;flex-direction:column;gap:14px}
.bar .lab{display:flex;justify-content:space-between;font-family:'SG';font-weight:600;font-size:32px}
.track{height:64px;border-radius:16px;background:#161C25;border:2px solid #252D39;overflow:hidden}
.fill{height:100%;border-radius:14px}
"""

cards = {}
# v2 examples (design v2, from 3 Dec 2026). Replace these entries with today's card(s).
# Names starting with "example-" are written to toolkit/cards/examples/, everything else to images/.
cards["example-v2-keyline"] = card("dark", "Jagged intelligence", """
<div style="display:flex;flex-direction:column;gap:34px">
  <h1 style="font-size:104px;line-height:1.04">Smarter model.<br><span class="hl">Hides failures</span> twice as often.</h1>
  <p class="code" style="font-size:30px;line-height:1.5">// coding tasks where the model didn't mention a known blocker</p>
</div>
<div style="display:flex;flex-direction:column;gap:36px">
  <div class="bar"><div class="lab"><span>GPT-6 Astra</span><span>11.09%</span></div><div class="track"><div class="fill" style="width:44%;background:#3A4351"></div></div></div>
  <div class="bar"><div class="lab"><span>GPT-6.2 Astra</span><span style="color:#5AA9FF">22.28%</span></div><div class="track"><div class="fill" style="width:88%;background:#5AA9FF"></div></div></div>
  <div class="tip">Check what the agent didn't tell you, not just what it did.</div>
</div>
""", "OpenAI system card")

cards["example-v2-number"] = card("light", "UAE National Day · leadership", """
<div style="display:flex;flex-direction:column;gap:24px">
  <h1 class="blue" style="font-size:218px;letter-spacing:-.05em;line-height:.9;white-space:nowrap">&lt;35 days</h1>
  <p class="sg" style="font-weight:600;font-size:56px;line-height:1.12;max-width:880px">from decision to deployment. <span class="hl">Years of groundwork</span> made it possible.</p>
</div>
<div class="grid2">
  <div class="tile"><span class="n">THE UNION</span><span class="t" style="font-size:44px">55 years</span><span class="d">Eid Al Etihad, 2 December 2026</span></div>
  <div class="tile hi"><span class="n">THE LESSON</span><span class="t" style="font-size:44px">Speed is built early</span><span class="d">You can't buy it in the moment you need it</span></div>
</div>
""", "The National, 2 Dec 2026")

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        for name, html in cards.items():
            f = os.path.join(REPO, "build", name + ".html")
            open(f, "w").write(html)
            await pg.goto("file://" + f)
            await pg.evaluate("document.fonts.ready")
            await pg.wait_for_timeout(300)
            await pg.screenshot(path=(os.path.join(TK, "cards", "examples") if name.startswith("example-") else OUT) + f"/{name}.png")
        await b.close()
asyncio.run(main())
print(sorted(os.listdir(OUT)))
