# Jagged Map rebrand kit

Rebranded from "Jagged Intelligence" on 5 December 2026. Everything you need to update LinkedIn, X, Medium and the domain, in order. The images are in `brand/images/`.

---

## 1. The brand in one place

| | |
|---|---|
| **Name** | Jagged Map |
| **Domain** | JaggedMap.com (write it with capital J and M in visuals and bios) |
| **Tagline** | Where AI is brilliant, where it breaks, and how to build for both. |
| **The idea behind it** | *Jagged intelligence*: AI is superhuman at some tasks and quietly wrong at the one right next to it. Jagged Map is about mapping that edge. Since 9 Dec 2026 we never write "jagged intelligence" in anything published: say "the jagged edge of AI" for the idea and "Jagged Map" for the name. |
| **Brand hashtag** | `#JaggedMap` (replaces `#JaggedIntelligence` from today) |
| **Sign-off** | "Follow Vevek Pandian for more from Jagged Map" |
| **Colours and fonts** | Unchanged: ink `#0D1117`, blue `#5AA9FF`, Space Grotesk, Inter, JetBrains Mono |
| **Mark** | The zigzag drawn as a route, with nodes at each turn and a blue pin dot at the end |

Your personal name stays front and centre: people follow **Vevek Pandian**, and Jagged Map is what you write.

---

## 2. Domain: JaggedMap.com (do this first)

1. **Buy** JaggedMap.com (and jagedmap.com with one "g" if it's cheap, for typos).
2. **Turn on WHOIS privacy** (usually free).
3. **Forward it** until you have a website: in your registrar's settings, add a permanent (301) forward from `jaggedmap.com` and `www.jaggedmap.com` to `https://medium.com/jagged-map` (create the Medium publication first, section 5). Everyone who types the domain then lands on your essays.
4. **Later (optional):** connect JaggedMap.com to Medium as a custom domain with Pro Writer Tools ($70 first year), or build a simple site and point the domain there.

---

## 3. LinkedIn

### Profile banner
Upload `linkedin-profile-banner-3168x792.png` (the sharp version of 1584×396). Profile → pencil on the banner → Upload. Your photo covers the lower-left corner; the design leaves it empty on purpose. Check it on your phone once uploaded.

### Headline (paste)
```
AI Engineering Leader | Author of Jagged Map: where AI is brilliant, where it breaks, and how to build for both | UAE
```

### Website link on your profile
Profile → Edit intro → **Website**: `https://jaggedmap.com`, link text **Jagged Map**. (If you use the custom button instead, label it "Visit website".)

### About (paste; about 940 characters, LinkedIn allows 2,600)
```
AI can beat researchers at their own work, then confidently get an easy question wrong.

That uneven edge is where AI projects quietly succeed or fail. Mapping it is what I write about at Jagged Map.

I'm an AI engineering leader in the UAE. Every day I break down one AI story that matters for tech leaders, engineers and students:
✅ Where AI is genuinely brilliant
✅ Where it quietly breaks
✅ What to build, measure and guard so your team gets the first without the second

What you'll find here:
→ Daily posts and carousels on the AI news that matters, with the numbers checked
→ Weekly deep dives on JaggedMap.com and Medium
→ Frameworks you can use on Monday: grading AI pilots, guarding AI agents, measuring what your AI monitor misses
→ A UAE lens on the region's AI build-out

No hype. No doom. Just a clear map of where AI works and where it doesn't.

Follow Vevek Pandian for more from Jagged Map.
```

### Featured section
Add, in this order: your best carousel post, the first Medium essay once it's live, and a link to JaggedMap.com.

### Optional: a Jagged Map LinkedIn page
Only if you want a separate brand page later: cover `linkedin-page-cover-4200x700.png`, logo `avatar-1000.png`. For now your personal profile is the stronger channel, so I wouldn't split your audience yet.

---

## 4. X (@vevek_pandian)

Keep the same handle: your followers and Premium stay with it.

| Field | Paste |
|---|---|
| **Header** | `x-header-3000x1000.png` (the sharp version of 1500×500). Your photo covers the lower-left; the design leaves it empty |
| **Name** (50 characters max) | `Vevek Pandian · Jagged Map` |
| **Bio** (160 characters max) | `AI Engineering Leader, UAE. Jagged Map: where AI is brilliant, where it breaks, and how to build for both. Daily AI breakdowns, weekly deep dives.` |
| **Location** | `UAE` |
| **Website** | `jaggedmap.com` |
| **Pinned post** | Pin your best long post of the week (the weekly review will tell you which) |

The bio is 146 characters. If you'd rather claim the brand handle too, register **@jaggedmap** on X and leave it with just the header, avatar and a bio pointing to @vevek_pandian, so nobody else takes it.

---

## 5. Medium

Full setup steps are in `medium/01-publication-setup.md`. The files to use:

| Where | File |
|---|---|
| Publication avatar | `avatar-1000.png` |
| Publication logo | `medium-logo-600x72.png` (or `medium-logo-dark-600x72.png` on a dark header) |
| Publication header | `medium-header-2000x1000.png` |
| First story cover | `medium-cover-01-1600x900.png` |
| End of every story | `medium-promo-footer-1600x500.png` |

Publication URL: `medium.com/jagged-map`. Profile bio:
```
AI Engineering Leader, UAE. Writing Jagged Map: where AI is brilliant, where it breaks, and how teams build for both. JaggedMap.com
```

---

## 6. Optional: announce the new name (one post)

You've built some recognition for "Jagged Intelligence", so one short post helps people connect the two:

```
Same idea. New name.

For months I've written about jagged intelligence: AI that's brilliant at the hard part and wrong on the easy one.

Today that work gets a home: Jagged Map.

Why "map"? Because knowing that AI is jagged isn't enough. Teams need to know where the edges are, before they fall off one.

What stays the same:
✅ A daily breakdown of the AI story that matters
✅ Numbers checked against the source
✅ Frameworks you can use on Monday

What's new:
→ Weekly deep dives on Medium
→ JaggedMap.com

Where has AI's jagged edge surprised your team most?

Follow Vevek Pandian for more from Jagged Map.

#JaggedMap #AI
```

Tell me if you want it posted on LinkedIn and X, and when, with the new banner as the image.

---

## 7. Rebuilding the images

All brand images come from one script, so a change to the wording or colours is one edit:

```
python3 brand/make_brand_images.py
```

| File | Size | Use |
|---|---|---|
| `linkedin-profile-banner-1584x396.png` / `-3168x792.png` | 1584×396 (and 2×) | LinkedIn profile |
| `x-header-1500x500.png` / `-3000x1000.png` | 1500×500 (and 2×) | X header |
| `linkedin-page-cover-4200x700.png` | 4200×700 | LinkedIn page (optional) |
| `avatar-1000.png` | 1000×1000 | Medium publication, LinkedIn page, @jaggedmap on X |
| `medium-logo-600x72.png`, `medium-logo-dark-600x72.png` | 600×72 | Medium publication logo |
| `medium-header-2000x1000.png` | 2000×1000 | Medium publication header |
| `medium-cover-01-1600x900.png` | 1600×900 | First Medium story |
| `medium-promo-footer-1600x500.png` | 1600×500 | End of every Medium story |
