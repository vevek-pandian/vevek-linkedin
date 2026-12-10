"""Jagged Map brand images (blue design v2).

Run: python3 brand/make_brand_images.py
Writes to brand/images/ (see JOBS for names and sizes).
"""
import asyncio, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "toolkit", "carousel"))
from make_carousel import CSS, PHOTO  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402

OUT = os.path.join(HERE, "images")
BLUE, INK, PAPER = "#5AA9FF", "#0D1117", "#F3F1EA"

def mark(w, c=BLUE, stroke=3.5, node=None):
    """The Jagged Map mark: a jagged route with map nodes, ending in a filled pin dot."""
    pts = [(2, 18), (10, 4), (18, 16), (26, 6), (34, 14), (42, 3)]
    h = w / 2
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="{2.1}" fill="{node or INK}" stroke="{c}" stroke-width="1.6"/>' for x, y in pts[:-1])
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 44 22" style="overflow:visible">'
            f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="{c}" stroke-width="{stroke}" stroke-linejoin="round" stroke-linecap="round"/>'
            f'{dots}<circle cx="42" cy="3" r="3.4" fill="{c}"/></svg>')

def chip(t):
    return f'<span style="font-family:JB;font-weight:500;font-size:VAR;color:#8FB8E8;border:2px solid #252D39;border-radius:999px;padding:6px 16px;background:#161C25">{t}</span>'

def chips(size, items=("// where AI is brilliant", "// where it breaks", "// how to build for both")):
    return "".join(chip(t).replace("VAR", f"{size}px") for t in items)

WORD = lambda size, color=PAPER: f'<span style="font-family:SG;font-weight:700;font-size:{size}px;letter-spacing:-.035em;color:{color};line-height:1">Jagged <span style="color:{BLUE if color==PAPER else "#1D5FBF"}">Map</span></span>'

# LinkedIn personal banner. Photo covers the lower-left on desktop and the centre-left on mobile, so content sits right.
LI = f'''<div class="dark" style="width:1584px;height:396px;padding:46px 70px 46px 520px;display:flex;flex-direction:column;justify-content:center;gap:20px;font-family:IN">
<div style="display:flex;align-items:center;gap:22px">{mark(92)}{WORD(84)}</div>
<p style="font-size:30px;color:#C9CED6;margin:0;line-height:1.3">Where AI is brilliant, where it breaks, and how engineering leaders build for both.</p>
<div style="display:flex;gap:14px;align-items:center;flex-wrap:wrap"><span style="font-family:JB;font-weight:600;font-size:22px;color:{BLUE}">JaggedMap.com</span><span style="color:#5B6370;font-size:22px">·</span><span style="font-family:JB;font-weight:500;font-size:22px;color:#9AA3AF">// daily AI insights · weekly deep dives</span></div></div>'''

# X header: avatar overlaps lower-left; top and bottom can be cropped on some screens, keep content in the middle band.
X = f'''<div class="dark" style="width:1500px;height:500px;padding:60px 90px 60px 460px;display:flex;flex-direction:column;justify-content:center;gap:24px;font-family:IN">
<div style="display:flex;align-items:center;gap:22px">{mark(96)}{WORD(92)}</div>
<p style="font-size:32px;color:#C9CED6;margin:0;line-height:1.3">Where AI is brilliant, where it breaks, and how to build for both.</p>
<div style="display:flex;gap:12px;flex-wrap:wrap">{chips(20)}</div>
<span style="font-family:JB;font-weight:600;font-size:24px;color:{BLUE}">JaggedMap.com</span></div>'''

# LinkedIn page cover (if you create a Jagged Map company page): 4200x700, logo sits lower-left.
LIPAGE = f'''<div class="dark" style="width:4200px;height:700px;padding:90px 260px 90px 1100px;display:flex;align-items:center;justify-content:space-between;gap:120px;font-family:IN">
<div style="display:flex;flex-direction:column;gap:34px"><div style="display:flex;align-items:center;gap:40px">{mark(190)}{WORD(190)}</div>
<p style="font-size:62px;color:#C9CED6;margin:0">Where AI is brilliant, where it breaks, and how to build for both.</p></div>
<span style="font-family:JB;font-weight:600;font-size:58px;color:{BLUE};white-space:nowrap">JaggedMap.com</span></div>'''

AVATAR = f'''<div class="dark" style="width:1000px;height:1000px;display:flex;align-items:center;justify-content:center">
<div style="width:700px;height:700px;border-radius:350px;border:12px solid {BLUE};display:flex;align-items:center;justify-content:center;background:#12202F">{mark(440)}</div></div>'''

LOGO = lambda txt: f'''<div style="width:600px;height:72px;display:flex;align-items:center;gap:16px;padding:0 4px">
{mark(62, "#1D5FBF" if txt==INK else BLUE, node="#FFFFFF" if txt==INK else INK)}{WORD(42, txt)}</div>'''

MHEAD = f'''<div class="dark" style="width:2000px;height:1000px;padding:120px 150px;display:flex;flex-direction:column;justify-content:space-between;font-family:IN">
<div style="display:flex;align-items:center;gap:22px"><span class="code" style="font-size:36px">// a publication by Vevek Pandian</span></div>
<div style="display:flex;flex-direction:column;gap:44px">
<div style="display:flex;align-items:center;gap:44px">{mark(230)}{WORD(170)}</div>
<p style="font-size:52px;line-height:1.3;color:#C9CED6;max-width:1600px;margin:0">Where AI is brilliant, where it quietly breaks, and how engineering leaders build for both.</p></div>
<div style="display:flex;justify-content:space-between;align-items:flex-end">
<span class="code" style="font-size:32px;color:#9AA3AF">// ai engineering · leadership · production lessons</span>
<span style="font-family:JB;font-weight:600;font-size:34px;color:{BLUE}">JaggedMap.com</span></div></div>'''

PROMO = f'''<div class="dark" style="width:1600px;height:500px;padding:64px 84px;display:flex;align-items:center;justify-content:space-between;gap:60px;font-family:IN">
<div style="display:flex;flex-direction:column;gap:26px;flex:1">
<div style="display:flex;align-items:center;gap:16px">{mark(70)}<span class="code" style="font-size:28px">// jagged map</span></div>
<h2 style="font-size:68px;line-height:1.05">Know where AI <span class="hl">breaks</span> before it breaks on you.</h2>
<p style="font-size:30px;color:#C9CED6">One deep dive a week for engineering leaders. Follow Jagged Map.</p></div>
<div style="display:flex;flex-direction:column;align-items:center;gap:20px">
<div style="width:200px;height:200px;border-radius:100px;overflow:hidden;border:5px solid {BLUE}"><img src="file://{PHOTO}" style="width:100%;height:100%;object-fit:cover;object-position:50% 20%"></div>
<span style="font-family:SG;font-weight:600;font-size:30px">Vevek Pandian</span>
<span style="background:{BLUE};color:{INK};font-family:SG;font-weight:700;font-size:28px;padding:14px 34px;border-radius:40px">Follow →</span></div></div>'''

COVER = f'''<div class="dark" style="width:1600px;height:900px;padding:90px 110px;display:flex;flex-direction:column;justify-content:space-between;font-family:IN">
<div style="display:flex;align-items:center;gap:18px">{mark(70)}<span class="code" style="font-size:30px">// jagged map · essay 01</span></div>
<div style="display:flex;gap:70px;align-items:center">
<div style="display:flex;flex-direction:column;gap:30px;flex:1">
<h1 style="font-size:96px;line-height:1.02">Brilliant at the hard part. <span class="hl">Wrong</span> on the easy one.</h1>
<p class="code" style="font-size:32px;color:#C9CED6">// why AI fails where you least expect it</p></div>
<div style="width:380px;display:flex;flex-direction:column;gap:18px">
<div style="background:#12202F;border:2px solid {BLUE};border-radius:22px;padding:26px 30px"><span class="code" style="font-size:22px;color:#8FB8E8">// brilliant</span><div style="font-family:SG;font-weight:700;font-size:64px;color:{BLUE}">28/48</div><span style="font-size:24px;color:#C9CED6">research papers beaten</span></div>
<div style="background:#161C25;border:2px solid #252D39;border-radius:22px;padding:26px 30px"><span class="code" style="font-size:22px;color:#9AA3AF">// breaks</span><div style="font-family:SG;font-weight:700;font-size:64px;color:{PAPER}">9.11 &gt; 9.9</div><span style="font-size:24px;color:#C9CED6">said with confidence</span></div></div></div>
<div style="display:flex;justify-content:space-between;align-items:flex-end;border-top:2px solid #252D39;padding-top:26px">
<span style="font-family:SG;font-weight:600;font-size:30px">Vevek Pandian <span style="font-family:IN;font-weight:400;color:#9AA3AF;font-size:24px">· AI Engineering Leader · UAE</span></span>
<span style="font-family:JB;font-weight:600;font-size:24px;color:{BLUE}">JaggedMap.com</span></div></div>'''

COVER2 = f'''<div class="dark" style="width:1600px;height:900px;padding:90px 110px;display:flex;flex-direction:column;justify-content:space-between;font-family:IN">
<div style="display:flex;align-items:center;gap:18px">{mark(70)}<span class="code" style="font-size:30px">// jagged map · essay 02</span></div>
<div style="display:flex;gap:70px;align-items:center">
<div style="display:flex;flex-direction:column;gap:30px;flex:1">
<h1 style="font-size:92px;line-height:1.02">AI writes half the code. Its security <span class="hl">hasn't moved.</span></h1>
<p class="code" style="font-size:32px;color:#C9CED6">// the review gap nobody budgets for</p></div>
<div style="width:380px;display:flex;flex-direction:column;gap:18px">
<div style="background:#12202F;border:2px solid {BLUE};border-radius:22px;padding:26px 30px"><span class="code" style="font-size:22px;color:#8FB8E8">// brilliant</span><div style="font-family:SG;font-weight:700;font-size:64px;color:{BLUE}">~50%</div><span style="font-size:24px;color:#C9CED6">of new code at Google is AI-written</span></div>
<div style="background:#161C25;border:2px solid #252D39;border-radius:22px;padding:26px 30px"><span class="code" style="font-size:22px;color:#9AA3AF">// breaks</span><div style="font-family:SG;font-weight:700;font-size:64px;color:{PAPER}">44%</div><span style="font-size:24px;color:#C9CED6">of AI coding tasks add a known flaw</span></div></div></div>
<div style="display:flex;justify-content:space-between;align-items:flex-end;border-top:2px solid #252D39;padding-top:26px">
<span style="font-family:SG;font-weight:600;font-size:30px">Vevek Pandian <span style="font-family:IN;font-weight:400;color:#9AA3AF;font-size:24px">· AI Engineering Leader · UAE</span></span>
<span style="font-family:JB;font-weight:600;font-size:24px;color:{BLUE}">JaggedMap.com</span></div></div>'''


# Medium homepage background: no text (Medium draws the name and subtitle on top). Mark sits right, left stays calm for the title.
MHEADBG = f'''<div class="dark" style="width:2000px;height:1000px;position:relative;overflow:hidden">
<div style="position:absolute;right:120px;top:50%;transform:translateY(-50%);opacity:.45">{mark(700, stroke=1.6)}</div>
<div style="position:absolute;left:0;top:0;width:1150px;height:1000px;background:linear-gradient(90deg,#0D1117 55%,rgba(13,17,23,0))"></div>
<span style="position:absolute;right:130px;bottom:90px;font-family:JB;font-weight:600;font-size:34px;color:#5AA9FF">JaggedMap.com</span></div>'''

# Medium publication header as Medium displays it: a wide strip (~8:1). Mark small and vertically centred on the right.
MSTRIP = f'''<div class="dark" style="width:3000px;height:375px;position:relative;overflow:hidden">
<div style="position:absolute;right:260px;top:50%;transform:translateY(-50%);opacity:.6">{mark(360, stroke=1.8)}</div>
<span style="position:absolute;right:270px;bottom:34px;font-family:JB;font-weight:600;font-size:30px;color:#5AA9FF;opacity:.9">JaggedMap.com</span></div>'''

# YouTube channel banner: 2560x1440, everything inside the 1546x423 centre safe area (visible on phones).
YT = f'''<div class="dark" style="width:2560px;height:1440px;display:flex;align-items:center;justify-content:center;font-family:IN">
<div style="width:1546px;height:423px;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:26px;text-align:center">
<div style="display:flex;align-items:center;gap:26px">{mark(110)}{WORD(104)}</div>
<p style="font-size:38px;color:#C9CED6;margin:0;line-height:1.3">Where AI is brilliant, where it breaks, and how to build for both.</p>
<div style="display:flex;gap:14px;justify-content:center">{chips(22)}</div>
<span style="font-family:JB;font-weight:600;font-size:28px;color:{BLUE}">New Shorts daily · JaggedMap.com</span></div></div>'''

JOBS = [
    ("youtube-banner-2560x1440", YT, 2560, 1440, 1, False),
    ("medium-header-strip-3000x375", MSTRIP, 3000, 375, 1, False),
    ("medium-header-bg-2000x1000", MHEADBG, 2000, 1000, 1, False),
    ("linkedin-profile-banner-1584x396", LI, 1584, 396, 1, False),
    ("linkedin-profile-banner-3168x792", LI, 1584, 396, 2, False),
    ("x-header-1500x500", X, 1500, 500, 1, False),
    ("x-header-3000x1000", X, 1500, 500, 2, False),
    ("linkedin-page-cover-4200x700", LIPAGE, 4200, 700, 1, False),
    ("avatar-1000", AVATAR, 1000, 1000, 1, False),
    ("medium-logo-600x72", LOGO(INK), 600, 72, 1, True),
    ("medium-logo-dark-600x72", LOGO(PAPER), 600, 72, 1, True),
    ("medium-header-2000x1000", MHEAD, 2000, 1000, 1, False),
    ("medium-promo-footer-1600x500", PROMO, 1600, 500, 1, False),
    ("medium-cover-01-1600x900", COVER, 1600, 900, 1, False),
    ("medium-cover-02-1600x900", COVER2, 1600, 900, 1, False),
]

async def main():
    os.makedirs(OUT, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name, html, w, h, scale, transparent in JOBS:
            if len(sys.argv) > 1 and name not in sys.argv[1:]:
                continue
            pg = await b.new_page(viewport={"width": w, "height": h}, device_scale_factor=scale)
            bg = "background:transparent;" if transparent else ""
            doc = f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}html,body{{width:{w}px;height:{h}px;{bg}}}</style></head><body>{html}</body></html>'
            f = os.path.join(OUT, name + ".html"); open(f, "w").write(doc)
            await pg.goto("file://" + f)
            await pg.wait_for_timeout(500)
            sw = await pg.evaluate("[document.body.scrollWidth, document.body.scrollHeight]")
            if sw[0] > w or sw[1] > h:
                print("OVERFLOW", name, sw)
            await pg.screenshot(path=os.path.join(OUT, name + ".png"), omit_background=transparent)
            await pg.close(); os.remove(f)
        await b.close()
    print("done")

asyncio.run(main())
