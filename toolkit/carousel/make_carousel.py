"""Jagged Map carousel builder (design v2, from 3 Dec 2026).

Usage:
  python3 toolkit/carousel/make_carousel.py <spec.json> carousels/Carousel_N_Topic.pdf

The spec is JSON: {"slides": [ {...}, ... ]}. Each slide has a "type" and fields below.
Text fields support ==highlight== (blue marker block) and **bold**.
Slides are written as HTML to toolkit/carousel/<spec-name>/N.html, rendered to PNG and merged into one PDF.

Slide types (alternate dark/light automatically unless "theme" is given):
  cover    kicker, title, sub, (count)          dark, large photo, swipe cue
  context  kicker, title, paras[], source       light
  number   kicker, big, caption, tiles[[v,l],[v,l]], source   dark
  flow     kicker, title, note, nodes[[icon,title,desc,on?] x3], tip, source   light, icon flow with arrows
  ticks    kicker, title, items[[title,desc] x3-4], source   light, green ticks
  grid     kicker, title, sub, tiles[[label,title,desc] x4], hi (index), footer   dark, 2x2, one highlighted
  keyline  text                                  blue background quote
  close    question, sub                         dark, profile card + Follow Vevek Pandian pill
Optional on any inner slide: "track": [total, current] -> numbered progress dots top-right (e.g. [5, 2] for levels 0-4).
Icons for flow nodes: chat, shield, check, data, chip, user, bolt, lock, chart, globe, robot, doc, cloud, search, warn.

Cover slide options: "photo" (an Unsplash URL, full-bleed behind the title) and "photo_pos" (CSS background-position, default "50% 35%").
"""
import sys, asyncio, json, os, re, sys
from playwright.async_api import async_playwright
from pypdf import PdfWriter, PdfReader

HERE = os.path.dirname(os.path.abspath(__file__))
TK = os.path.dirname(HERE)
F = os.path.join(TK, "assets", "fonts")
PHOTO = os.path.join(TK, "assets", "photo.jpg")
sys.path.insert(0, TK)
from photos import get_photo

FONTS = "".join(f"@font-face{{font-family:'SG';font-weight:{w};src:url(file://{F}/space-grotesk-latin-{w}-normal.woff2)}}" for w in (500, 600, 700))
FONTS += "".join(f"@font-face{{font-family:'IN';font-weight:{w};src:url(file://{F}/inter-latin-{w}-normal.woff2)}}" for w in (400, 500, 600))
FONTS += "".join(f"@font-face{{font-family:'JB';font-weight:{w};src:url(file://{F}/jetbrains-mono-latin-{w}-normal.woff2)}}" for w in (500, 600))

CSS = FONTS + """
*{box-sizing:border-box}html,body{margin:0;width:1080px;height:1350px}
.s{width:1080px;height:1350px;padding:88px 96px 80px;display:flex;flex-direction:column;justify-content:space-between;font-family:'IN';position:relative;overflow:hidden}
.dark{background-color:#0D1117;color:#F3F1EA;background-image:radial-gradient(#1E2633 2px,transparent 2px);background-size:36px 36px}
.light{background-color:#F4F2EC;color:#0D1117;background-image:linear-gradient(#E6E2D6 1.5px,transparent 1.5px),linear-gradient(90deg,#E6E2D6 1.5px,transparent 1.5px);background-size:54px 54px}
.blue{background:#5AA9FF;color:#0D1117}
.top{display:flex;justify-content:space-between;align-items:center}
.code{font-family:'JB';font-weight:500;font-size:26px}
.dark .code{color:#8FB8E8}.light .code{color:#1D5FBF}.blue .code{color:#0D1117}
.num{font-family:'JB';font-weight:500;font-size:24px}.dark .num{color:#9AA3AF}.light .num{color:#5B6370}
h1,h2{margin:0;font-family:'SG';font-weight:700;letter-spacing:-.03em}
p{margin:0}
.hl{padding:0 14px;border-radius:10px;-webkit-box-decoration-break:clone;box-decoration-break:clone}
.dark .hl{background:#5AA9FF;color:#0D1117}.light .hl{background:#CFE3FF}.blue .hl{background:#0D1117;color:#5AA9FF}
.trk{display:flex;align-items:center}
.trk .d{width:46px;height:46px;border-radius:23px;display:flex;align-items:center;justify-content:center;font-family:'JB';font-weight:600;font-size:20px}
.light .trk .d{border:2.5px solid #0D1117;background:#fff;color:#0D1117}.dark .trk .d{border:2.5px solid #F3F1EA;background:#0D1117;color:#F3F1EA}
.light .trk .d.done{background:#CFE3FF;border-color:#1D5FBF;color:#1D5FBF}.dark .trk .d.done{background:#12202F;border-color:#5AA9FF;color:#5AA9FF}
.trk .d.on{width:56px;height:56px;border-radius:28px;font-size:24px}
.light .trk .d.on{background:#1D5FBF;border-color:#1D5FBF;color:#fff}.dark .trk .d.on{background:#5AA9FF;border-color:#5AA9FF;color:#0D1117}
.trk .l{width:16px;border-top:2.5px dashed #8A93A0}
.swipe{font-family:'JB';font-size:24px;display:flex;align-items:center;gap:14px}
.light .swipe{color:#1D5FBF}.dark .swipe{color:#8FB8E8}
.me{display:flex;align-items:center;gap:18px}.me img{width:72px;height:72px;border-radius:36px;object-fit:cover;object-position:50% 22%;border:3px solid #1D5FBF}
.dark .me img{border-color:#5AA9FF}
.me b{font-family:'SG';font-weight:600;font-size:26px;display:block}.me span{font-size:20px;opacity:.75;white-space:nowrap}
.foot{display:flex;justify-content:space-between;align-items:center;gap:24px}
.src{font-family:'JB';font-size:20px;text-align:right}.dark .src{color:#9AA3AF}.light .src{color:#5B6370}
.node{display:flex;flex-direction:column;align-items:center;gap:18px;width:250px;text-align:center}
.ic{width:120px;height:120px;border-radius:60px;display:flex;align-items:center;justify-content:center;border:3px solid #0D1117;background:#fff}
.ic.on{background:#1D5FBF;border-color:#1D5FBF}
.node b{font-family:'SG';font-weight:700;font-size:40px}.node span{font-size:28px;line-height:1.35;color:#3E4652}
.tip{border:3px dashed #1D5FBF;border-radius:22px;padding:28px 34px;font-size:32px;line-height:1.4;background:#fff;color:#0D1117}
.dark .tip{border-color:#5AA9FF;background:#12202F;color:#F3F1EA}
.tile{padding:34px;border-radius:24px;display:flex;flex-direction:column;gap:12px}
.dark .tile{background:#161C25;border:2px solid #252D39}.light .tile{background:#fff;border:2px solid #E3DFD3}
.dark .tile.hi{background:#12202F;border:3px solid #5AA9FF}.light .tile.hi{border:3px solid #1D5FBF}
.tile .lb{font-family:'JB';font-weight:600;font-size:21px;letter-spacing:.04em}
.dark .tile .lb{color:#9AA3AF}.dark .tile.hi .lb{color:#5AA9FF}.light .tile .lb{color:#5B6370}.light .tile.hi .lb{color:#1D5FBF}
.tile .t{font-family:'SG';font-weight:700;font-size:46px;letter-spacing:-.015em}
.tile .ds{font-size:27px;line-height:1.4}.dark .tile .ds{color:#C9CED6}.light .tile .ds{color:#3E4652}
.row{display:flex;gap:28px;align-items:flex-start;padding:28px 32px;border-radius:22px;background:#fff;border:2px solid #E3DFD3}
.row b{font-family:'SG';font-weight:600;font-size:38px;line-height:1.15;display:block}.row span{font-size:28px;line-height:1.4;color:#3E4652}
.pill{display:flex;align-items:center;gap:12px;padding:16px 26px;border-radius:999px;font-family:'SG';font-weight:700;font-size:27px}
"""

ZIG = '<svg width="44" height="22" viewBox="0 0 44 22"><polyline points="2,18 10,4 18,16 26,6 34,14 42,3" fill="none" stroke="{c}" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/></svg>'
SWIPE = 'swipe <svg width="90" height="20" viewBox="0 0 90 20"><path d="M2 10h80M72 3l9 7-9 7" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ARROW = '<svg width="70" height="24" viewBox="0 0 70 24"><path d="M2 12h60M50 3l12 9-12 9" fill="none" stroke="#1D5FBF" stroke-width="3" stroke-dasharray="7 6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
TICK = '<svg width="52" height="52" viewBox="0 0 52 52" style="flex-shrink:0"><circle cx="26" cy="26" r="26" fill="#16A34A"/><path d="M15 27l7 7 15-16" fill="none" stroke="#FFFFFF" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ICONS = {
 "chat": '<path d="M4 5h16v11H8l-4 4z"/>',
 "shield": '<path d="M12 3l8 4v5c0 5-3.5 8-8 9-4.5-1-8-4-8-9V7z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>',
 "check": '<path d="M5 12l4 4 10-10"/>',
 "data": '<ellipse cx="12" cy="6" rx="7" ry="3"/><path d="M5 6v12c0 1.7 3 3 7 3s7-1.3 7-3V6M5 12c0 1.7 3 3 7 3s7-1.3 7-3"/>',
 "chip": '<rect x="7" y="7" width="10" height="10" rx="1.5"/><path d="M10 3v4M14 3v4M10 17v4M14 17v4M3 10h4M3 14h4M17 10h4M17 14h4"/>',
 "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21c1-4 4-6 8-6s7 2 8 6"/>',
 "bolt": '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
 "lock": '<rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V8a4 4 0 018 0v3"/>',
 "chart": '<path d="M4 20V10M10 20V4M16 20v-7M21 20H3"/>',
 "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>',
 "robot": '<rect x="5" y="8" width="14" height="11" rx="3"/><path d="M12 4v4M9 13h.01M15 13h.01M9 16h6"/>',
 "doc": '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h6"/>',
 "cloud": '<path d="M7 18h10a4 4 0 000-8 6 6 0 00-11.5 1.5A3.5 3.5 0 007 18z"/>',
 "search": '<circle cx="11" cy="11" r="6"/><path d="M20 20l-4.5-4.5"/>',
 "warn": '<path d="M12 3l10 18H2z"/><path d="M12 10v5M12 18h.01"/>',
}

def icon(name, on):
    c = "#FFFFFF" if on else "#0D1117"
    return f'<svg width="56" height="56" viewBox="0 0 24 24" fill="none" stroke="{c}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICONS.get(name, ICONS["check"])}</svg>'

def md(t):
    t = re.sub(r"==(.+?)==", r'<span class="hl">\1</span>', t)
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)

def track(total, cur):
    out = []
    for i in range(total):
        c = "on" if i == cur else ("done" if i < cur else "")
        out.append(f'<span class="d {c}">{i}</span>')
    return '<div class="trk">' + '<span class="l"></span>'.join(out) + "</div>"

def me(): return f'<div class="me"><img src="file://{PHOTO}"><div><b>Vevek Pandian</b><span>AI Engineering Leader · UAE</span></div></div>'

def top(s, i, n):
    right = track(*s["track"]) if s.get("track") else f'<span class="num">{i:02d} / {n:02d}</span>'
    return f'<div class="top"><span class="code">// {s.get("kicker","")}</span>{right}</div>'

def foot(s, last=False):
    right = f'<span class="src">{s["source"]}</span>' if s.get("source") else ""
    sw = "" if last else f'<div class="swipe">{SWIPE}</div>'
    if right and sw: right = f'<div style="display:flex;flex-direction:column;align-items:flex-end;gap:10px">{sw}{right}</div>'
    elif sw: right = sw
    return f'<div class="foot">{me()}{right}</div>'

def slide(s, i, n):
    t = s["type"]
    if t == "cover" and s.get("photo") and get_photo(s["photo"]):
        bg = get_photo(s["photo"])
        return f'''<img src="file://{bg}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{s.get("photo_pos","50% 35%")};z-index:0">
<div style="position:absolute;inset:0;z-index:0;background:linear-gradient(180deg,rgba(13,17,23,.6) 0%,rgba(13,17,23,0) 20%,rgba(13,17,23,.2) 42%,rgba(13,17,23,.9) 66%,#0D1117 100%)"></div>
<div class="top" style="position:relative;z-index:1"><div class="code" style="display:flex;gap:14px;align-items:center">{ZIG.format(c="#5AA9FF")}<span>// {s.get("kicker","jagged map")}</span></div><span class="num">01 / {n:02d}</span></div>
<div style="position:relative;z-index:1;display:flex;flex-direction:column;gap:28px">
<h1 style="font-size:{s.get("size",92)}px;line-height:1.05;text-shadow:0 2px 18px rgba(0,0,0,.35)">{md(s["title"])}</h1>
<p class="code" style="font-size:30px;line-height:1.5;color:#E6E9EE">{md(s.get("sub",""))}</p>
<div style="display:flex;justify-content:space-between;align-items:center;margin-top:16px">{me()}<div class="swipe" style="font-size:28px">{SWIPE}</div></div></div>'''
    if t == "cover":
        return f'''<div class="top"><div class="code" style="display:flex;gap:14px;align-items:center">{ZIG.format(c="#5AA9FF")}<span>// {s.get("kicker","jagged map")}</span></div><span class="num">01 / {n:02d}</span></div>
<div style="display:flex;flex-direction:column;gap:34px;margin-top:-30px">
<h1 style="font-size:{s.get("size",98)}px;line-height:1.06">{md(s["title"])}</h1>
<p class="code" style="font-size:32px;line-height:1.5;color:#C9CED6">{md(s.get("sub",""))}</p></div>
<div style="display:flex;justify-content:space-between;align-items:flex-end">
<div style="display:flex;flex-direction:column;gap:110px"><div class="swipe" style="font-size:28px">{SWIPE}</div>
<div><b style="font-family:SG;font-weight:600;font-size:30px;display:block">Vevek Pandian</b><span style="font-size:22px;color:#9AA3AF">AI Engineering Leader · UAE</span></div></div>
<div style="width:380px;height:440px;border-radius:32px;overflow:hidden;border:4px solid #5AA9FF;margin:0 -10px -10px 0"><img src="file://{PHOTO}" style="width:100%;height:100%;object-fit:cover;object-position:50% 20%"></div></div>'''
    if t == "context":
        paras = "".join(f'<p style="font-size:38px;line-height:1.45;color:#2B323C">{md(p)}</p>' for p in s["paras"])
        return f'''{top(s,i,n)}<div style="display:flex;flex-direction:column;gap:40px">
<h2 style="font-size:{s.get("size",84)}px;line-height:1.05">{md(s["title"])}</h2>
<div style="width:120px;height:8px;border-radius:4px;background:#1D5FBF"></div>{paras}</div>{foot(s)}'''
    if t == "number":
        tiles = "".join(f'<div class="tile"><span class="t" style="font-size:60px">{v}</span><span class="ds">{l}</span></div>' for v, l in s.get("tiles", []))
        return f'''{top(s,i,n)}<div style="display:flex;flex-direction:column;gap:24px">
<span style="font-family:SG;font-weight:700;font-size:{s.get("size",280)}px;line-height:.9;letter-spacing:-.05em;color:#5AA9FF;white-space:nowrap">{s["big"]}</span>
<p style="font-family:SG;font-weight:600;font-size:54px;line-height:1.12;max-width:880px">{md(s["caption"])}</p></div>
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px">{tiles}</div>{foot(s)}'''
    if t == "flow":
        parts = []
        for k, nd in enumerate(s["nodes"]):
            ic, ti, de = nd[0], nd[1], nd[2]; on = len(nd) > 3 and nd[3]
            if k: parts.append(f'<div style="margin-top:48px">{ARROW}</div>')
            parts.append(f'<div class="node"><div class="ic {"on" if on else ""}">{icon(ic,on)}</div><b>{ti}</b><span>{md(de)}</span></div>')
        tip = f'<div class="tip">{md(s["tip"])}</div>' if s.get("tip") else ""
        return f'''{top(s,i,n)}<div style="display:flex;flex-direction:column;gap:22px">
<h2 style="font-size:{s.get("size",88)}px;line-height:1.04">{md(s["title"])}</h2>
<p class="code" style="font-size:28px;color:#3E4652">// {s.get("note","")}</p></div>
<div style="display:flex;justify-content:space-between;align-items:flex-start">{"".join(parts)}</div>{tip}{foot(s)}'''
    if t == "ticks":
        rows = "".join(f'<div class="row">{TICK}<div><b>{md(a)}</b><span>{md(b)}</span></div></div>' for a, b in s["items"])
        return f'''{top(s,i,n)}<h2 style="font-size:{s.get("size",76)}px;line-height:1.04">{md(s["title"])}</h2>
<div style="display:flex;flex-direction:column;gap:20px">{rows}</div>{foot(s)}'''
    if t == "grid":
        tl = "".join(f'<div class="tile {"hi" if k==s.get("hi") else ""}" style="min-height:290px"><span class="lb">{a}</span><span class="t">{md(b)}</span><span class="ds">{md(c)}</span></div>' for k, (a, b, c) in enumerate(s["tiles"]))
        return f'''{top(s,i,n)}<div style="display:flex;flex-direction:column;gap:18px">
<h2 style="font-size:{s.get("size",80)}px;line-height:1.02">{md(s["title"])}</h2>
<p style="font-size:32px;line-height:1.4;color:#B4BBC6">{md(s.get("sub",""))}</p></div>
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:22px">{tl}</div>
{foot(dict(s, source=s.get("footer","save this for your next design review")))}'''
    if t == "keyline":
        return f'''{top(s,i,n)}<div style="display:flex;flex-direction:column;gap:20px">
<span style="font-family:SG;font-weight:700;font-size:200px;line-height:.6;height:100px">“</span>
<h2 style="font-size:{s.get("size",100)}px;line-height:1.04">{md(s["text"])}</h2></div>
<div class="foot"><div class="me"><img src="file://{PHOTO}" style="border-color:#0D1117"><div><b>Vevek Pandian</b><span>AI Engineering Leader · UAE</span></div></div><div class="swipe" style="color:#0D1117">{SWIPE}</div></div>'''
    if t == "close":
        return f'''{top(dict(s,kicker=s.get("kicker","over to you")),i,n)}<div style="display:flex;flex-direction:column;gap:36px">
<h2 style="font-size:{s.get("size",88)}px;line-height:1.03">{md(s["question"])}</h2>
<p class="code" style="font-size:30px;color:#C9CED6">// {s.get("sub","tell me in the comments")}</p></div>
<div style="display:flex;flex-direction:column;gap:28px;padding:40px;border-radius:28px;background:#161C25;border:2px solid #252D39">
<div style="display:flex;align-items:center;gap:28px"><img src="file://{PHOTO}" style="width:150px;height:150px;border-radius:75px;object-fit:cover;object-position:50% 22%;border:4px solid #5AA9FF">
<div><b style="font-family:SG;font-weight:700;font-size:44px;display:block">Vevek Pandian</b><span style="font-size:28px;color:#B4BBC6">AI Engineering Leader · UAE</span></div></div>
<div style="display:flex;flex-wrap:wrap;gap:16px"><span class="pill" style="background:#5AA9FF;color:#0D1117">+ Follow Vevek Pandian</span>
<span class="pill" style="border:2px solid #3A4351;font-family:IN;font-weight:600;font-size:26px">Repost if useful</span>
<span class="pill" style="border:2px solid #3A4351;font-family:IN;font-weight:600;font-size:26px">Save for later</span></div></div>
<div class="foot"><span class="code" style="font-size:22px;color:#9AA3AF">// where AI is brilliant, and where it stumbles</span>{ZIG.format(c="#5AA9FF")}</div>'''
    raise ValueError("unknown slide type " + t)

DEFAULT_THEME = {"cover": "dark", "context": "light", "number": "dark", "flow": "light", "ticks": "light", "grid": "dark", "keyline": "blue", "close": "dark"}

async def build(spec_path, out_pdf):
    spec = json.load(open(spec_path))
    name = os.path.splitext(os.path.basename(spec_path))[0]
    d = os.path.join(HERE, name); os.makedirs(d, exist_ok=True)
    slides = spec["slides"]; n = len(slides)
    files = []
    for i, s in enumerate(slides, 1):
        theme = s.get("theme", DEFAULT_THEME[s["type"]])
        html = f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="s {theme}">{slide(s, i, n)}</div></body></html>'
        f = os.path.join(d, f"{i}.html"); open(f, "w").write(html); files.append(f)
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        w = PdfWriter()
        for f in files:
            await pg.goto("file://" + f); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(300)
            over = await pg.evaluate("(()=>{const s=document.querySelector('.s');return s.scrollHeight>1351||s.scrollWidth>1081})()")
            if over: print("WARNING overflow on", os.path.basename(f))
            await pg.screenshot(path=f[:-5] + ".png")
            tmp = f[:-5] + ".pdf"
            await pg.pdf(path=tmp, width="1080px", height="1350px", print_background=True, margin={"top": "0", "bottom": "0", "left": "0", "right": "0"})
            w.add_page(PdfReader(tmp).pages[0]); os.remove(tmp)
        os.makedirs(os.path.dirname(os.path.abspath(out_pdf)), exist_ok=True)
        w.write(out_pdf); await b.close()
    print(f"{n} slides -> {out_pdf}; PNGs in {d} (1.png is the Buffer thumbnail)")

if __name__ == "__main__":
    asyncio.run(build(sys.argv[1], sys.argv[2]))
