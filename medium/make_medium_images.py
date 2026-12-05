"""Jagged Intelligence Medium images (design v2, blue).

Run: python3 medium/make_medium_images.py
Writes to medium/images/:
  pub-logo-600x72.png            publication logo (header wordmark), transparent, ink text
  pub-logo-dark-600x72.png       same, light text, for a dark header colour
  pub-avatar-1000.png            publication avatar / icon, square
  pub-header-2000x1000.png       publication large header image (2:1)
  promo-footer-1600x500.png      end-of-story "follow the publication" banner
  cover-01-jagged-frontier-1600x900.png   cover for the first story
"""
import asyncio, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "toolkit", "carousel"))
from make_carousel import CSS, ZIG, PHOTO, md  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402

OUT = os.path.join(HERE, "images")
ZIGB = ZIG.replace('width="44" height="22"', 'width="{w}" height="{h}"')

def zig(c, w, h):
    return ZIGB.format(c=c, w=w, h=h)

LOGO = lambda txt, sub: f'''<div style="width:600px;height:72px;display:flex;align-items:center;gap:16px;padding:0 4px;background:transparent">
{zig("#1D5FBF" if txt=="#0D1117" else "#5AA9FF", 58, 30)}
<span style="font-family:SG;font-weight:700;font-size:38px;letter-spacing:-.03em;color:{txt};white-space:nowrap">Jagged Intelligence</span></div>'''

AVATAR = f'''<div class="dark" style="width:1000px;height:1000px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:56px">
<div style="width:620px;height:620px;border-radius:310px;border:10px solid #5AA9FF;display:flex;align-items:center;justify-content:center;background:#12202F">
{zig("#5AA9FF", 400, 200)}</div>
<span style="font-family:JB;font-weight:600;font-size:64px;color:#8FB8E8">// JI</span></div>'''

HEADER = f'''<div class="dark" style="width:2000px;height:1000px;padding:120px 150px;display:flex;flex-direction:column;justify-content:space-between;font-family:IN">
<div style="display:flex;align-items:center;gap:22px">{zig("#5AA9FF", 88, 44)}<span class="code" style="font-size:36px">// a publication by Vevek Pandian</span></div>
<div style="display:flex;flex-direction:column;gap:40px">
<h1 style="font-size:150px;line-height:1">Jagged <span class="hl">Intelligence</span></h1>
<p style="font-size:52px;line-height:1.3;color:#C9CED6;max-width:1500px">Where AI is brilliant, where it quietly stumbles, and how engineering leaders build for both.</p></div>
<div style="display:flex;justify-content:space-between;align-items:flex-end">
<span class="code" style="font-size:32px;color:#9AA3AF">// ai engineering · leadership · production lessons</span>
<span class="code" style="font-size:32px;color:#9AA3AF">UAE</span></div></div>'''

PROMO = f'''<div class="dark" style="width:1600px;height:500px;padding:64px 84px;display:flex;align-items:center;justify-content:space-between;gap:60px;font-family:IN">
<div style="display:flex;flex-direction:column;gap:26px;flex:1">
<div style="display:flex;align-items:center;gap:16px">{zig("#5AA9FF", 60, 30)}<span class="code" style="font-size:28px">// jagged intelligence</span></div>
<h2 style="font-size:68px;line-height:1.05">Know where AI <span class="hl">breaks</span> before it breaks on you.</h2>
<p style="font-size:30px;color:#C9CED6">One deep dive a week for engineering leaders. Follow the publication.</p></div>
<div style="display:flex;flex-direction:column;align-items:center;gap:20px">
<div style="width:200px;height:200px;border-radius:100px;overflow:hidden;border:5px solid #5AA9FF"><img src="file://{PHOTO}" style="width:100%;height:100%;object-fit:cover;object-position:50% 20%"></div>
<span style="font-family:SG;font-weight:600;font-size:30px">Vevek Pandian</span>
<span style="background:#5AA9FF;color:#0D1117;font-family:SG;font-weight:700;font-size:28px;padding:14px 34px;border-radius:40px">Follow →</span></div></div>'''

COVER = f'''<div class="dark" style="width:1600px;height:900px;padding:90px 110px;display:flex;flex-direction:column;justify-content:space-between;font-family:IN">
<div style="display:flex;align-items:center;gap:18px">{zig("#5AA9FF", 64, 32)}<span class="code" style="font-size:30px">// jagged intelligence · essay 01</span></div>
<div style="display:flex;gap:70px;align-items:center">
<div style="display:flex;flex-direction:column;gap:30px;flex:1">
<h1 style="font-size:96px;line-height:1.02">Brilliant at the hard part. <span class="hl">Wrong</span> on the easy one.</h1>
<p class="code" style="font-size:32px;color:#C9CED6">// why AI fails where you least expect it</p></div>
<div style="width:380px;display:flex;flex-direction:column;gap:18px">
<div style="background:#12202F;border:2px solid #5AA9FF;border-radius:22px;padding:26px 30px"><span class="code" style="font-size:22px;color:#8FB8E8">// brilliant</span><div style="font-family:SG;font-weight:700;font-size:64px;color:#5AA9FF">28/48</div><span style="font-size:24px;color:#C9CED6">research papers beaten</span></div>
<div style="background:#161C25;border:2px solid #252D39;border-radius:22px;padding:26px 30px"><span class="code" style="font-size:22px;color:#9AA3AF">// stumbles</span><div style="font-family:SG;font-weight:700;font-size:64px;color:#F3F1EA">9.11 &gt; 9.9</div><span style="font-size:24px;color:#C9CED6">said with confidence</span></div></div></div>
<div style="display:flex;justify-content:space-between;align-items:flex-end;border-top:2px solid #252D39;padding-top:26px">
<span style="font-family:SG;font-weight:600;font-size:30px">Vevek Pandian <span style="font-family:IN;font-weight:400;color:#9AA3AF;font-size:24px">· AI Engineering Leader · UAE</span></span>
<span class="code" style="font-size:24px;color:#9AA3AF">medium · jagged intelligence</span></div></div>'''

JOBS = [
    ("pub-logo-600x72", LOGO("#0D1117", ""), 600, 72, True),
    ("pub-logo-dark-600x72", LOGO("#F3F1EA", ""), 600, 72, True),
    ("pub-avatar-1000", AVATAR, 1000, 1000, False),
    ("pub-header-2000x1000", HEADER, 2000, 1000, False),
    ("promo-footer-1600x500", PROMO, 1600, 500, False),
    ("cover-01-jagged-frontier-1600x900", COVER, 1600, 900, False),
]

async def main():
    os.makedirs(OUT, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name, html, w, h, transparent in JOBS:
            pg = await b.new_page(viewport={"width": w, "height": h})
            bg = "background:transparent;" if transparent else ""
            doc = f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}html,body{{width:{w}px;height:{h}px;{bg}}}</style></head><body>{html}</body></html>'
            f = os.path.join(OUT, name + ".html"); open(f, "w").write(doc)
            await pg.goto("file://" + f)
            await pg.wait_for_timeout(400)
            await pg.screenshot(path=os.path.join(OUT, name + ".png"), omit_background=transparent)
            sw = await pg.evaluate("[document.body.scrollWidth, document.body.scrollHeight]")
            if sw[0] > w or sw[1] > h:
                print("OVERFLOW", name, sw)
            await pg.close(); os.remove(f)
        await b.close()
    print("done")

asyncio.run(main())
