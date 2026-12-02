# Design v2 reference spec (from 3 Dec 2026): highlight marker, // code notes, dashed tip box, hero photo on the hook.
NAME = "example-v2"
TAG = "Agent design"
SOURCE = "Amazon News,<br>1 Dec 2026"
SEED = 9
MUSIC = {"bpm": 76, "chords": [[50, 53, 57, 62], [46, 50, 53, 58], [53, 57, 60, 65], [48, 52, 55, 60]],
         "voice": "bell", "pattern": [0, None, 2, None, 1, None, 3, None], "step": 0.5, "pad": 0.18, "bass": 0.08, "lead": 0.07, "hats": 0, "tick": 880}
PHOTO = __import__("os").path.join(__import__("os").path.dirname(__file__), "..", "..", "..", "toolkit", "assets", "photo.jpg")
T = '<svg width="60" height="60" viewBox="0 0 52 52" style="flex-shrink:0"><circle cx="26" cy="26" r="26" fill="#16A34A"/><path d="M15 27l7 7 15-16" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg>'
SCENES = [
 {"dur": 5.5, "html": f"""
  <h1 class="a" data-t="0.2" style="font-size:104px">Your agent's rules live in the <span class="hl">wrong place.</span></h1>
  <p class="code a" data-t="1.2">// a prompt can be argued with</p>
  <div class="hero a" data-t="1.8"><img src="file://{PHOTO}"></div>"""},
 {"dur": 6.0, "html": """
  <p class="code a" data-t="0.1">// the example</p>
  <h1 class="a" data-t="0.3" style="font-size:260px;color:#5AA9FF;letter-spacing:-.05em">$201</h1>
  <h2 class="a" data-t="1.0" style="font-size:64px">gets blocked when the rule says <span class="hl">over $200</span> needs approval.</h2>"""},
 {"dur": 5.0, "light": True, "html": """
  <p class="q a" data-t="0.1">“</p>
  <h2 class="a" data-t="0.35" style="font-size:100px">Let the model decide <span class="hl">how.</span> Not what's allowed.</h2>"""},
 {"dur": 7.0, "html": f"""
  <h2 class="a" data-t="0.1">3 ways to <span class="hl">smooth the edge</span></h2>
  <div class="tile a" data-t="0.7">{T}<span class="t">List the 5 rules it must never break</span></div>
  <div class="tile a" data-t="1.3">{T}<span class="t">Move the costliest out of the prompt</span></div>
  <div class="tile a" data-t="1.9">{T}<span class="t">Log every block, review weekly</span></div>
  <div class="tip a" data-t="2.6">Start with the rule that would cost most if broken.</div>
  <div class="pill a" data-t="3.2">Follow Vevek Pandian</div>"""},
]
