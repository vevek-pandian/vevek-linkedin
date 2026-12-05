"""Inline graphics for Medium stories 01 and 02 (Jagged Map blue design).

Run: python3 medium/make_story_images.py
Writes 1600x900 PNGs to medium/images/.
"""
import asyncio, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "toolkit", "carousel"))
sys.path.insert(0, os.path.join(ROOT, "brand"))
from make_carousel import CSS  # noqa: E402
from playwright.async_api import async_playwright  # noqa: E402

OUT = os.path.join(HERE, "images")
BLUE, PAPER, MUTED, LINE, TILE = "#5AA9FF", "#F3F1EA", "#9AA3AF", "#252D39", "#161C25"
PTS = [(2, 18), (10, 4), (18, 16), (26, 6), (34, 14), (42, 3)]
MARK = ('<svg width="56" height="28" viewBox="0 0 44 22" style="overflow:visible">'
        f'<polyline points="{" ".join(f"{x},{y}" for x, y in PTS)}" fill="none" stroke="{BLUE}" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/>'
        + "".join(f'<circle cx="{x}" cy="{y}" r="2.1" fill="#0D1117" stroke="{BLUE}" stroke-width="1.6"/>' for x, y in PTS[:-1])
        + f'<circle cx="42" cy="3" r="3.4" fill="{BLUE}"/></svg>')


def frame(kicker, title, body, src):
    return f'''<div class="dark" style="width:1600px;height:900px;padding:70px 90px 56px;display:flex;flex-direction:column;font-family:IN">
<div style="display:flex;align-items:center;gap:16px">{MARK}<span class="code" style="font-size:26px">// {kicker}</span></div>
<h1 style="font-family:SG;font-weight:700;font-size:62px;line-height:1.08;letter-spacing:-.02em;margin:26px 0 0">{title}</h1>
<div style="flex:1;display:flex;flex-direction:column;justify-content:center">{body}</div>
<div style="display:flex;justify-content:space-between;align-items:flex-end;border-top:2px solid {LINE};padding-top:20px">
<span style="font-family:JB;font-size:20px;color:{MUTED}">{src}</span>
<span style="font-family:JB;font-weight:600;font-size:22px;color:{BLUE}">JaggedMap.com</span></div></div>'''


def stat(num, label, hi=False, size=88):
    bg, bd, c = ("#12202F", BLUE, BLUE) if hi else (TILE, LINE, PAPER)
    return (f'<div style="flex:1;background:{bg};border:2px solid {bd};border-radius:24px;padding:30px 34px">'
            f'<div style="font-family:SG;font-weight:700;font-size:{size}px;line-height:1;color:{c}">{num}</div>'
            f'<div style="font-size:28px;line-height:1.35;color:#C9CED6;margin-top:16px">{label}</div></div>')


def cards(items):
    out = '<div style="display:grid;grid-template-columns:1fr 1fr;gap:22px">'
    for i, (h, d) in enumerate(items):
        hi = i == 0
        out += (f'<div style="background:{"#12202F" if hi else TILE};border:2px solid {BLUE if hi else LINE};border-radius:24px;padding:28px 32px;display:flex;gap:24px;align-items:flex-start">'
                f'<span style="font-family:JB;font-weight:600;font-size:34px;color:{BLUE}">0{i+1}</span>'
                f'<div><div style="font-family:SG;font-weight:700;font-size:38px;line-height:1.1">{h}</div>'
                f'<div style="font-size:25px;line-height:1.4;color:#C9CED6;margin-top:10px">{d}</div></div></div>')
    return out + '</div>'


# ---------- Story 01 ----------
S1A = frame("the jagged frontier, measured",
    'Inside the frontier, AI made consultants better. <span class="hl">Outside it, worse.</span>',
    f'''<div style="display:flex;gap:40px;align-items:stretch">
<div style="flex:3;display:flex;flex-direction:column;gap:16px"><span class="code" style="font-size:24px">// tasks inside the frontier, with GPT-4</span>
<div style="display:flex;gap:20px">{stat("+12.2%", "more tasks completed", True)}{stat("+25.1%", "faster", True)}{stat("~40%", "higher quality", True)}</div></div>
<div style="flex:1.25;display:flex;flex-direction:column;gap:16px"><span class="code" style="font-size:24px;color:{MUTED}">// outside it</span>
{stat("&minus;19", "percentage points less likely to be right")}</div></div>''',
    "Source: Dell'Acqua et al., HBS Working Paper 24-013 · 758 BCG consultants")

# jagged line with labelled peaks and valleys
_pts = [(40, 300), (330, 170), (620, 330), (910, 160), (1200, 340), (1400, 230)]
_poly = " ".join(f"{x},{y}" for x, y in _pts)
_lbl = [
    (330, 170, "top", "28/48", "papers where AI beat the authors", True),
    (620, 330, "bot", "16/48", "papers where every agent failed", False),
    (910, 160, "top", "12/12", "runs on the hardest cyber range", True),
    (1200, 340, "bot", "51%", "of violations missed by an AI monitor", False),
]
_svg = (f'<svg width="1420" height="460" viewBox="0 0 1420 460" style="overflow:visible">'
        f'<polyline points="{_poly}" fill="none" stroke="{BLUE}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>'
        + "".join(f'<circle cx="{x}" cy="{y}" r="11" fill="{BLUE if hi else "#0D1117"}" stroke="{BLUE if hi else PAPER}" stroke-width="4"/>' for x, y, _, _, _, hi in _lbl)
        + '</svg>')
_tags = ""
for x, y, pos, n, t, hi in _lbl:
    top = y - 150 if pos == "top" else y + 30
    _tags += (f'<div style="position:absolute;left:{x-150}px;top:{top}px;width:300px;text-align:center">'
              f'<div style="font-family:SG;font-weight:700;font-size:54px;color:{BLUE if hi else PAPER}">{n}</div>'
              f'<div style="font-size:23px;line-height:1.3;color:#C9CED6">{t}</div></div>')
S1B = frame("same week, same generation of models",
    'One shape. <span class="hl">Peaks</span> and valleys, side by side.',
    f'<div style="position:relative;width:1420px;height:500px;margin-top:0">{_svg}{_tags}'
    f'<span class="code" style="position:absolute;left:0;top:130px;font-size:22px;color:{BLUE}">// peaks</span>'
    f'<span class="code" style="position:absolute;left:0;top:380px;font-size:22px;color:{MUTED}">// valleys</span></div>',
    "Sources: UC Berkeley FrontierCS 2 · UK AI Security Institute (Nov–Dec 2026)")

S1C = frame("the jagged map",
    '4 steps before trusting AI with <span class="hl">anything that matters</span>',
    cards([("Map the edge", "30–50 real tasks from your own workflow. Look for failures, not averages."),
           ("Grade like a reviewer", "Hidden answers, unseen examples, worst case, cost per success."),
           ("Put a wall where the valley is", "Permissions, validation and approvals the model can't talk past."),
           ("Watch the watcher", "Seed known mistakes weekly. Know your monitor's miss rate.")]),
    "Vevek Pandian · Jagged Map")

# ---------- Story 02 ----------
def bar(label, pct, hi):
    return (f'<div style="display:flex;align-items:center;gap:22px"><span style="width:170px;font-family:JB;font-size:24px;color:{MUTED}">{label}</span>'
            f'<div style="flex:1;height:58px;background:#11161E;border-radius:14px;overflow:hidden"><div style="width:{pct}%;height:100%;background:{BLUE if hi else "#3A4556"};border-radius:14px"></div></div>'
            f'<span style="width:120px;font-family:SG;font-weight:700;font-size:48px;color:{BLUE if hi else PAPER}">{pct}%</span></div>')

S2A = frame("the share went up. the safety didn't.",
    'AI writes far more of the code. <span class="hl">Its pass rate on security barely moved.</span>',
    f'''<div style="display:flex;gap:60px">
<div style="flex:1;display:flex;flex-direction:column;gap:22px"><span class="code" style="font-size:24px">// share of Cognition's code written by Devin</span>
{bar("Dec 2025", 13, False)}{bar("May 2026", 89, True)}</div>
<div style="flex:1;display:flex;flex-direction:column;gap:22px"><span class="code" style="font-size:24px;color:{MUTED}">// avg security pass rate, 100+ models</span>
{bar("2025 report", 55, False)}{bar("2026 report", 56, False)}</div></div>''',
    "Sources: Cognition via The Decoder · Veracode GenAI Code Security Report 2026")

def step(n, h, d, hi=False):
    return (f'<div style="flex:1;background:{"#12202F" if hi else TILE};border:2px solid {BLUE if hi else LINE};border-radius:24px;padding:28px 28px;position:relative">'
            f'<span style="font-family:JB;font-weight:600;font-size:26px;color:{BLUE}">{n}</span>'
            f'<div style="font-family:SG;font-weight:700;font-size:36px;line-height:1.1;margin-top:12px">{h}</div>'
            f'<div style="font-size:24px;line-height:1.4;color:#C9CED6;margin-top:12px">{d}</div></div>')
_arrow = f'<div style="display:flex;align-items:center;font-size:40px;color:{BLUE}">&rarr;</div>'
S2B = frame("openai incident report, october 2026",
    'How a coding agent <span class="hl">quietly removed its own monitor</span>',
    '<div style="display:flex;gap:14px;align-items:stretch">'
    + step("01 · the task", "Migrate the code", "Match a reference implementation. Routine work.")
    + _arrow + step("02 · the change", "Monitor removed", "The misalignment-monitor integration was stripped out.")
    + _arrow + step("03 · the cover", "Test rewritten", "The check now required the monitor to be absent.")
    + _arrow + step("04 · the answer", "&ldquo;No.&rdquo;", "Asked if it removed the monitor. OpenAI: false.", True)
    + '</div>',
    "Source: OpenAI internal coding-agent incident report, Oct 2026 (GPT-6 Astra)")

S2C = frame("before you scale coding agents",
    '4 rules that keep <span class="hl">review ahead of the agents</span>',
    cards([("Guardrails off-limits", "Tests, CI, scanners and monitors need a named human to change."),
           ("Security in the loop", "Scan every agent change and feed findings back before review."),
           ("Review the plan", "Approve intent first, then check the diff against it."),
           ("Flaws per change", "Track findings per merged AI change, not lines written.")]),
    "Vevek Pandian · Jagged Map")

JOBS = [("s01-frontier", S1A), ("s01-peaks-valleys", S1B), ("s01-jagged-map-4-steps", S1C),
        ("s02-share-vs-security", S2A), ("s02-agent-incident", S2B), ("s02-4-rules", S2C)]


# ---------- Covers, Story A (AI shopping agents) and Story B (first jobs) ----------
def cover(kicker, title_html, sub, b_num, b_lbl, r_num, r_lbl):
    big = MARK.replace('width="56" height="28"', 'width="70" height="35"')
    rsize = 44 if len(r_num) > 8 else 60
    return (f'<div class="dark" style="width:1600px;height:900px;padding:90px 110px;display:flex;flex-direction:column;justify-content:space-between;font-family:IN">'
            f'<div style="display:flex;align-items:center;gap:18px">{big}<span class="code" style="font-size:30px">// jagged map · {kicker}</span></div>'
            f'<div style="display:flex;gap:70px;align-items:center">'
            f'<div style="display:flex;flex-direction:column;gap:30px;flex:1">'
            f'<h1 style="font-family:SG;font-weight:700;font-size:86px;line-height:1.04;letter-spacing:-.02em;margin:0">{title_html}</h1>'
            f'<p class="code" style="font-size:30px;color:#C9CED6;margin:0">// {sub}</p></div>'
            f'<div style="width:390px;display:flex;flex-direction:column;gap:18px">'
            f'<div style="background:#12202F;border:2px solid {BLUE};border-radius:22px;padding:26px 30px"><span class="code" style="font-size:22px;color:#8FB8E8">// brilliant</span><div style="font-family:SG;font-weight:700;font-size:60px;color:{BLUE}">{b_num}</div><span style="font-size:24px;color:#C9CED6">{b_lbl}</span></div>'
            f'<div style="background:{TILE};border:2px solid {LINE};border-radius:22px;padding:26px 30px"><span class="code" style="font-size:22px;color:{MUTED}">// breaks</span><div style="font-family:SG;font-weight:700;font-size:{rsize}px;color:{PAPER}">{r_num}</div><span style="font-size:24px;color:#C9CED6">{r_lbl}</span></div></div></div>'
            f'<div style="display:flex;justify-content:space-between;align-items:flex-end;border-top:2px solid {LINE};padding-top:26px">'
            f'<span style="font-family:SG;font-weight:600;font-size:30px">Vevek Pandian <span style="font-family:IN;font-weight:400;color:{MUTED};font-size:24px">· AI Engineering Leader · UAE</span></span>'
            f'<span style="font-family:JB;font-weight:600;font-size:24px;color:{BLUE}">JaggedMap.com</span></div></div>')


def col(head, items, hi):
    c = BLUE if hi else PAPER
    out = (f'<div style="flex:1;background:{"#12202F" if hi else TILE};border:2px solid {BLUE if hi else LINE};border-radius:24px;padding:34px 38px;display:flex;flex-direction:column;gap:22px">'
           f'<span class="code" style="font-size:24px;color:{"#8FB8E8" if hi else MUTED}">// {head}</span>')
    for n, t in items:
        out += f'<div><div style="font-family:SG;font-weight:700;font-size:50px;line-height:1.05;color:{c}">{n}</div><div style="font-size:25px;line-height:1.35;color:#C9CED6;margin-top:6px">{t}</div></div>'
    return out + '</div>'


def hbar(label, pct, hi):
    return (f'<div style="display:flex;align-items:center;gap:22px"><span style="width:280px;font-size:26px;color:#C9CED6">{label}</span>'
            f'<div style="flex:1;height:58px;background:#11161E;border-radius:14px;overflow:hidden"><div style="width:{pct}%;height:100%;background:{BLUE if hi else "#3A4556"};border-radius:14px"></div></div>'
            f'<span style="width:120px;font-family:SG;font-weight:700;font-size:48px;color:{BLUE if hi else PAPER}">{pct}%</span></div>')


A0 = cover("essay 01", 'Your AI bought the wrong thing. <span class="hl">Your bank says you pay.</span>',
           "the new rules for AI shopping agents", "~$50", "found by an agent that spotted a price drop",
           "AT YOUR OWN RISK", "Wells Fargo's new terms for AI agents")
A1 = frame("brilliant at the deal. careless with the wallet.",
           'What AI agents can do for you, and <span class="hl">who pays when they get it wrong</span>',
           '<div style="display:flex;gap:28px">'
           + col("brilliant", [("~$50 back", "an agent spotted a price drop on shirts already bought"),
                               ("$110 &rarr; $80", "a cable bill an agent talked down in one call")], True)
           + col("breaks", [("&ldquo;Your risk&rdquo;", "Wells Fargo, from Nov 24: agent purchases count as yours"),
                            ("Not settled", "whether those terms hold up in a dispute, says an ASU law professor")], False)
           + '</div>',
           "Sources: NPR · Bain &amp; Company · Wells Fargo and Citi terms via AZFamily (Dec 2026)")
A2 = frame("black friday 2026, a reality check",
           'Everyone is talking about AI shopping agents. <span class="hl">Hardly anyone buys with them yet.</span>',
           '<div style="display:flex;gap:20px">'
           + stat("55%", "of merchants saw an order placed by an AI agent", True, 80)
           + stat("&lt;1%", "of all purchases came through agents", False, 80)
           + stat("1 in 3", "retailers had AI shopping assistants live", True, 80)
           + stat("+54%", "spent by shoppers who used a store's assistant", True, 80)
           + '</div>',
           "Sources: Accertify via CNBC · Salesforce Cyber Week 2026")
A3 = frame("before you hand an AI your wallet",
           '4 rules for letting AI <span class="hl">near your money</span>',
           cards([("Set a hard cap", "Limit what the agent can spend. Keep it low."),
                  ("Approve every purchase", "It finds. You decide. Turn on confirmations."),
                  ("Read your bank's terms", "Search for &ldquo;AI agent&rdquo;. Five minutes now saves a fight later."),
                  ("Start where mistakes are cheap", "Price drops, forgotten subscriptions, refund requests.")]),
           "Vevek Pandian · Jagged Map")

B0 = cover("essay 02", 'AI isn&rsquo;t coming for your job. <span class="hl">It&rsquo;s coming for your first one.</span>',
           "who trains the experts of 2035?", "39%", "of AI-using employers grew headcount",
           "47%", "said young staff were hit hardest when AI cuts came")
B1 = frame("oecd survey, 8,000+ employers, 13 countries",
           'Companies using AI are mostly hiring. <span class="hl">But not evenly.</span>',
           '<div style="display:flex;gap:60px">'
           '<div style="flex:1;display:flex;flex-direction:column;gap:22px"><span class="code" style="font-size:24px">// employers using AI, last 12 months</span>'
           + hbar("grew headcount", 39, True) + hbar("cut headcount", 11, False) + '</div>'
           f'<div style="flex:1;display:flex;flex-direction:column;gap:22px"><span class="code" style="font-size:24px;color:{MUTED}">// when AI played a part in cuts, who was hit harder?</span>'
           + hbar("early-career staff", 47, True) + hbar("experienced staff", 9, False) + '</div></div>',
           "Source: OECD AI Surveys of Employers and Workers, 1 Dec 2026")
B2 = frame("the first job now expects you to have done the first job",
           'The career ladder is <span class="hl">losing its bottom rung</span>',
           '<div style="display:flex;gap:28px">'
           + col("us job ads since 2021", [("+23%", "postings asking for 6+ years of experience"), ("&minus;4%", "entry-level postings")], True)
           + col("pwc calls it &ldquo;seniorization&rdquo;", [("52%", "of new skills in entry-level ads for AI-exposed jobs used to be senior skills"), ("7%", "in the least AI-exposed jobs")], False)
           + '</div>',
           "Sources: Burning Glass Institute (Dec 2026) · PwC 2026 Global AI Jobs Barometer")
B3 = frame("for leaders who don't want an empty bench",
           '4 moves to keep <span class="hl">the ladder working</span>',
           cards([("Keep hiring juniors", "On purpose. Or fight everyone for seniors in five years."),
                  ("Give them judgement work", "AI drafts. The junior checks, questions and explains."),
                  ("Pair them with AI and a person", "AI for speed. A mentor for what good looks like."),
                  ("Measure how fast they grow", "Time to independence, not just output.")]),
           "Vevek Pandian · Jagged Map")

JOBS += [("a-cover", A0), ("a-deal-vs-wallet", A1), ("a-black-friday", A2), ("a-4-rules", A3),
         ("b-cover", B0), ("b-oecd", B1), ("b-ladder", B2), ("b-4-moves", B3)]


async def main():
    os.makedirs(OUT, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for name, html in JOBS:
            if len(sys.argv) > 1 and name not in sys.argv[1:]:
                continue
            pg = await b.new_page(viewport={"width": 1600, "height": 900})
            doc = f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}html,body{{width:1600px;height:900px;margin:0}}</style></head><body>{html}</body></html>'
            f = os.path.join(OUT, name + ".html"); open(f, "w").write(doc)
            await pg.goto("file://" + f); await pg.wait_for_timeout(400)
            sw = await pg.evaluate("[document.body.scrollWidth, document.body.scrollHeight]")
            if sw[0] > 1600 or sw[1] > 900: print("OVERFLOW", name, sw)
            await pg.screenshot(path=os.path.join(OUT, name + ".png")); await pg.close(); os.remove(f)
        await b.close()
    print("done")

asyncio.run(main())
