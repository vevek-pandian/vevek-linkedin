# Setting up "Jagged Map" on Medium

Prepared 5 December 2026 (rebranded to Jagged Map the same day). Images are in `brand/images/` in the repo; the same files were sent to you in chat. Facts about how Medium works are linked in **Sources** at the end; Medium changes its settings pages often, so if a menu name differs, look for the closest match.

---

## 1. Do you need a publication?

**Yes, but it's not what gets you readers at first.** Short version:

| | Your own publication | Submitting to a big AI publication |
|---|---|---|
| What it gives you | A brand home ("Jagged Map"), a follow button for the brand, your own banners and navigation, and later the chance to join Medium's **Boost Nomination** and **Editor Partner** programmes | Instant reach: their followers see your story. Data Science Collective (the largest AI/ML publication on Medium, ~919K followers) is open to submissions |
| Readers on day 1 | Close to zero; it grows with your followers | Thousands, if accepted |
| Control | Full | Their editors' rules and timing |

**Recommended plan:**
1. **Create the Jagged Map publication now** (free with your membership) and publish your weekly essays there. It builds the brand you already use on LinkedIn and X.
2. **Once a month, submit your strongest story to a large AI publication** instead (Data Science Collective, Towards AI or Level Up Coding). Use those stories to send readers back to your publication in the end-of-story template.
3. **After 3–6 months of steady publishing,** apply to Medium's **Boost Nomination Program** as a publication. Medium looks for a focused topic, Boost-quality stories, editors with real expertise, and clear submission guidelines. You'd have all four.

Two rules to remember:
- **Never post the same story to two Medium publications.** Medium treats it as duplicate content.
- A story doesn't need to be in a publication to be Boosted, but being in one helps a little.

---

## 2. Create it (10 minutes)

1. On Medium, click your profile photo → **Publications** (or go to medium.com/me/publications) → **New publication**.
2. Fill in:

| Field | What to enter |
|---|---|
| **Name** | Jagged Map |
| **Tagline** (short description) | Where AI is brilliant, where it breaks, and how engineering leaders build for both. |
| **Avatar / icon** | `avatar-1000.png` (square, 1000×1000) |
| **Logo** (shown at the top of every story) | `medium-logo-600x72.png` (600×72, transparent, dark text for a white header). Use `medium-logo-dark-600x72.png` if you choose a dark header colour |
| **Contact email** | Your public writing email |
| **Topics / tags** | Artificial Intelligence, Machine Learning, Leadership, Software Engineering, Technology |
| **Social links** | Your LinkedIn and X (@vevek_pandian) |
| **Custom URL** | `medium.com/jagged-map` (or the closest free one) |
| **Custom domain** (later, optional) | `JaggedMap.com`, with Medium's Pro Writer Tools ($70 first year). Until then, forward JaggedMap.com to `medium.com/jagged-map` in your domain registrar's settings (free) |

3. **Homepage → Header:** choose the **large** header with an image and upload `medium-header-2000x1000.png` (2:1; Medium's minimum is 1500×750). Header colour: **ink `#0D1117`**, accent **blue `#5AA9FF`**. If the header shows the publication name as text over the image, turn that text off: the image already has it.
4. **Navigation** (up to about 5 tabs): `Essays` · `Field Guides` · `Leadership` · `UAE AI` · `Write for us` (add the last one later, when you open submissions).
5. **About page:** paste the text below.
6. **Writers:** just you for now. Add editors only if you open submissions.

### About page text (paste as is)

> **Jagged Map** is about the shape of AI that nobody draws on the slide.
>
> Today's AI can beat researchers at their own work and still miss something a junior engineer would catch. Researchers call this *jagged intelligence*: brilliant here, quietly wrong right next to it. That edge is where projects succeed or fail, so we map it.
>
> Each week: one deep dive for engineering leaders, builders and students on where AI is brilliant, where it stumbles, and how to build teams and systems that work with both. Every number is sourced. No hype, no doom.
>
> Written by **Vevek Pandian**, AI Engineering Leader in the UAE.
>
> Follow the publication to get each new essay in your feed. More at **JaggedMap.com**.

---

## 3. Your profile (Medium readers check it before following)

Profiles with a full, specific bio convert noticeably more readers into followers.

| Field | What to enter |
|---|---|
| **Name** | Vevek Pandian |
| **Photo** | Your usual headshot (`toolkit/assets/photo.jpg`) |
| **Short bio** (160 characters max) | AI Engineering Leader, UAE. Writing Jagged Map: where AI is brilliant, where it breaks, and how teams build for both. JaggedMap.com |
| **About section** | Re-use the publication About text, written in first person |
| **Pinned story** | Pin your best-performing story once you have 3 or more |

---

## 4. Image sizes (all made in your blue design)

| Image | File | Size | Where it goes |
|---|---|---|---|
| Publication avatar | `avatar-1000.png` | 1000×1000 | Publication settings → avatar. Medium shows it small and round, so the mark is centred |
| Publication logo | `medium-logo-600x72.png` | 600×72 | Publication settings → logo. Medium's logo area is 72 px tall, up to 600 px wide |
| Logo for a dark header | `medium-logo-dark-600x72.png` | 600×72 | Only if the header colour is dark |
| Publication header | `medium-header-2000x1000.png` | 2000×1000 (2:1) | Homepage → large header image. Medium's minimum is 1500×750 |
| Story cover | `medium-cover-01-1600x900.png` | 1600×900 (16:9) | First image in the story. Medium uses it as the preview card on Medium, LinkedIn and X |
| End-of-story banner | `medium-promo-footer-1600x500.png` | 1600×500 | Bottom of every story, above the follow text |

To make new story covers in the same style, edit the COVER block and run `python3 brand/make_brand_images.py`.

---

## 5. Writing rules that matter on Medium (2026)

**How you get paid and seen:**
- You earn from **paying members' reading time** on your paywalled stories. Non-members don't count towards earnings, but they do count towards your audience.
- Medium sorts every story into **Network** (only your followers), **General** (matched to interested readers) or **Boost** (extra-high quality; Medium's curators pick these). Boost needs a new story that meets Medium's distribution guidelines. Length isn't a factor, and paywalled and free stories are equally eligible.
- About two-thirds of Medium stories aren't paywalled. The paying third is where the money is, so **paywall your best essays.**

**AI rules (important for us):**
- **Mostly AI-generated writing can't go behind the paywall,** disclosed or not, and doing it repeatedly can get you removed from the Partner Program.
- **AI for outlining, fact-checking, spelling and grammar is fine** and needs no label.
- **AI-assisted text must be labelled** at the top of the story; unlabelled, it's limited to your own followers.
- **AI-generated images need a caption saying so.** Our covers are designed graphics, not AI images, so no caption is needed.
- **What this means in practice:** use the drafts I prepare as detailed outlines and research packs, and write the final story in your own words with your own experience. That keeps every story eligible for the paywall and Boost, and it's what Medium readers reward anyway.
- Stories about Medium itself (earnings, tips) can't be paywalled. We won't write those.

**Length:** aim for a **6–8 minute read (about 1,300–1,900 words).** Several large analyses found 7 minutes was the sweet spot; Boost itself doesn't care about length. Under 4 minutes earns little; over 12 loses readers.

**Structure that holds readers:**
1. **Title** under ~60 characters with a number or a named company, and tension ("Brilliant at the Hard Part. Wrong on the Easy One.").
2. **Subtitle**: the promise, in one sentence.
3. **Opening**: the most surprising fact within the first 3 sentences. No throat-clearing.
4. **A subheading every 250–400 words.** Short paragraphs (1–4 sentences).
5. **One save-worthy framework** (the "Jagged Map" style), with its own subheading.
6. **One or two real experiences of your own.** This is what separates a Boosted essay from a summary.
7. **End** with a one-line question, then the end-of-story template.

**Tags (5 max; the first ones matter most).** Use the big, active tags, not tiny ones. "Artificial Intelligence" has millions of followers; "AI" has very few.

| Use on most stories | Swap in when it fits |
|---|---|
| Artificial Intelligence | Generative AI · LLM · AI Agents |
| Machine Learning | Data Science · Deep Learning |
| Leadership | Engineering Management · Management · Future Of Work |
| Software Engineering | Programming · Software Development |
| Technology | Startup · Cybersecurity · UAE (UAE stories only) |

Before publishing, type each tag in Medium's tag box: it shows how big each one is. Pick the large ones that honestly describe the story.

**When to publish:** Tuesday to Thursday, around 7–9am New York time (3–5pm UAE), when most members read. Use Medium's own **Schedule** option.

**How often:** one strong story a week beats three weak ones. A partner also needs at least one story every 6 months to stay in the programme; weekly is plenty.

---

## 6. Weekly routine (about 30–45 minutes)

1. **Sunday:** the weekly article run sends you a Medium research pack: an outline, verified facts with sources, title and subtitle options, tags and a cover image.
2. **Write it in your own words** (20–30 minutes), adding one real experience.
3. **Paste into Medium,** set the cover, tags and paywall, add it to the publication, and **schedule** for Tuesday–Thursday morning New York time.
4. **Publishing day:** share it on LinkedIn and X (see the end of the story file) and reply to every comment within 24 hours.
5. **Once a month:** send your best story to a large AI publication instead, to reach new readers.

---

## 7. Setup checklist

- [ ] Medium membership active (done)
- [ ] Partner Program: Settings → Partner Program → apply, connect Stripe, complete tax details. Check the UAE is on the supported-country list
- [ ] Profile: name, photo, short bio, About
- [ ] Publication created with name, tagline, avatar, logo, header, colours, About, navigation
- [ ] First story: rewritten in your voice, cover added, 5 tags, paywalled, published in the publication, scheduled
- [ ] End-of-story template saved somewhere easy to paste

---

## Sources

- Medium Help Center, *Which stories are eligible to be Boosted:* https://help.medium.com/hc/en-us/articles/26716922635159-Which-stories-are-eligible-to-be-Boosted
- Medium Help Center, *Boost Nomination Program participation:* https://help.medium.com/hc/en-us/articles/26729526741399-Boost-Nomination-Program-Participation
- Medium Help Center, *Distribution guidelines (Network, General, Boost):* https://help.medium.com/hc/en-us/articles/360006362473
- Medium Help Center, *AI content policy:* https://help.medium.com/hc/en-us/articles/22576852947223-Artificial-Intelligence-AI-content-policy
- Medium Help Center, *Content not eligible for the paywall:* https://help.medium.com/hc/en-us/articles/31090080813591-Content-not-eligible-for-the-paywall
- Medium Help Center, *Partner Program eligibility:* https://help.medium.com/hc/en-us/articles/39121627791639-Medium-Partner-Program-eligibility
- Medium blog, *How to make your publication look great* (header 2:1, minimum 1500×750): https://medium.com/@dahanese/9d788f0fcb2f
- Blogging Guide, *Medium publication logo* (72 px tall, up to 600 px wide): https://medium.com/blogging-guide/medium-publication-logo-9b35285a4d4a
- Data Science Collective, *I run Medium's largest AI/ML publication* (2026 distribution, bios, submissions): https://medium.com/data-science-collective/i-run-mediums-largest-ai-ml-publication-here-s-what-i-wish-every-writer-knew-5bcf3b42d22d
- Medium blog, *How can I get Boosted?* (publications help a little; nominations): https://medium.com/p/541884654fdb
- SketchDeck, *After 10,000+ data points…* (6–7 minute reads get more recommends): https://sketchdeck.com/blog/after-10000-data-points-we-figured-out-how-to-write-a-perfect-medium-post/
- Tag sizes ("Artificial Intelligence" ~3.5M followers vs "AI" ~17K): https://readmedium.com/the-15-biggest-topics-on-medium-right-now-ac7aa7ab7028
