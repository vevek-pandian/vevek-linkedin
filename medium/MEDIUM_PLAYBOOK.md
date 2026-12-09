# Jagged Map: Medium playbook

How we write Medium stories for Jagged Map. Built from a study of the biggest AI publications on Medium (Dec 2026). Follow it for every story.

---

## 0. The one rule that beats every other rule

**Medium does not distribute AI-generated writing.** Its Boost help page says AI-generated writing is not eligible for distribution, let alone Boosting, and can get a writer removed from the Partner Program. Editors of the big AI publications reject "AI slop" on sight.

So every Jagged Map story needs real human input from Vevek before it goes out:

1. **One true moment from Vevek's own work**, a few lines, given by Vevek (a decision, a mistake, a meeting, a number his team saw). Never invent one.
2. **One opinion Vevek actually holds** that a reader could disagree with.
3. **Vevek reads the draft and changes anything that doesn't sound like him.**

Recommended workflow: with each draft, give Vevek 2–3 short questions about the topic ("Have you seen this happen on your team? What did you do?"). Two-line answers are enough; weave them in before the publish time. Never invent his experiences.

Vevek reviews every story himself before it goes live. Never add an AI-assistance or AI-disclosure line to a story. Stories stay free (not paywalled) for now.

Strip every AI tell before publishing (see §6).

---

## 1. Audience and tone

- **Reader:** a busy professional, manager or leader who uses AI but is not an engineer. Medium's paying members are working professionals who pay for signal over noise.
- **Simple, not technical.** Explain everything as you would to a smart friend over coffee. If a term needs a glossary, replace it. No code, no acronyms without a plain explanation, no jargon like "CI config", "diff", "held-out workload", "branch protection".
- **Plain-English test:** could a marketing director or a CFO follow every sentence? If not, rewrite.
- **Voice:** first person, calm, confident, a bit wry. Short sentences mixed with longer ones. One clear opinion per story.
- **Use an everyday metaphor** to carry the main idea (the best story we studied used the Fantasia broom scene to explain AI agents). One metaphor per story, used all the way through.

---

## 2. Topics that work for us

Pick stories where **AI is brilliant at one thing and breaks on the next** (the Jagged Map lens; never write "jagged intelligence" in a story), told through something people already heard about this month.

Good shapes:
- **"I tried it" experiments:** Vevek (or his team) tried an AI tool on real work. What happened, the surprise, what he changed. (Example from the study: "I Hired a Team of AI Agents. I Became Their Worst Manager.")
- **A big headline, explained simply:** a model launch, a funding round, a failure in the news, and what it means for an ordinary team on Monday.
- **A contrarian take:** "Stop doing X. Do Y." (Example: "Stop Buying AI Agents. Start Building Harnesses.")
- **A leadership lesson from an AI story:** trust, accountability, judgement, hiring, speed. (Example from AI Advances: "AI Saved Your Team Hours. So Why Is Everyone Cooked?", which takes a work-life problem every manager feels and backs it with named research.)

Avoid:
- Tutorials, code walkthroughs, model internals (too technical for our reader).
- Roundups and "10 tools" lists (Medium's top editors say these no longer earn: anyone can generate them).
- Hype and doom without evidence.
- Shocking or sensational titles and covers (not eligible for Boost).

---

## 3. The four legs (every story must have all four)

From the editor of Data Science Collective, the largest AI/ML publication on Medium (919K followers), whose stories that flopped were missing one of these:

1. **A clear position in the title** the reader can agree or argue with.
2. **Recent news as proof**, usually from the last 30 days.
3. **Named people, companies and products**, with dates and numbers.
4. **Something useful to take away:** a checklist, a decision rule, a thing to try on Monday.

---

## 4. Titles and subtitles

- Medium's CEO says a click-through rate of 2–3% is too low, and 7–10% is the sweet spot. Below 3% after 48 hours: rewrite the title.
- **Specific beats curious.** Name the company, the number or the claim.
- Patterns from the top stories this month:
  - **"I did X. Y happened."** I Hired a Team of AI Agents. I Became Their Worst Manager.
  - **"Big thing happened. Here's the catch."** Bun Shipped a Million Lines Nobody Read.
  - **"Stop X. Start Y."** Stop Buying AI Agents. Start Building Harnesses.
  - **"We do X now. We just want Y."** We trust AI now. We just want someone to blame when it's wrong.
- **Subtitle** = the twist in one line, often two short contrasting sentences: "Usage went up. Trust went down."
- Title under ~70 characters. Subtitle under 140 (Medium cuts the preview at 140).

---

## 5. Story shape

- **Length:** 1,000–1,500 words (5–7 minute read). Read-to-the-end rate matters more than views: a story with fewer views but 85% read-through earns more than a popular one at 40%.
- **Opening (first 3–4 lines):** a scene or a surprising fact in very short lines. No throat-clearing. ("Every evening at 7:28, my CEO sends me a report. My CEO is an AI agent.")
- **Sections:** 4–6 short sections with **short, punchy headers** (2–4 words: "The flood", "Done", "What I changed"). No headers that read like a template.
- **Middle:** one human moment (§0), the news, the simple explanation, the metaphor.
- **"But what about…" section:** raise the 2–3 strongest objections a smart reader would have and answer them fairly. Top leadership stories do this; it builds trust and invites comments.
- **Practical part:** 3–4 plain-English rules or steps, or a single "Monday test": one concrete thing the reader can try next week.
- **Ending:** a short "Conclusion" section, then two or three punchy closing lines ("My agents can do the work. Only I can decide it's done."), then one question for comments.
- **Footer:** the Jagged Map end template (banner, follow, clap, question, LinkedIn and X links).

---

## 6. Formatting

- **3 pull quotes per story:** the most shareable lines, as bold quotes. Use lines that work out of context.
- **Cover: a full-width HD Unsplash photo, never a generated graphic.** Pick a beautiful photo of a person in the story's situation (moody, cinematic light works best), insert it as the first image, and choose the third layout button (full width). Medium uses it as the feed preview. Caption: one line tied to the story, then "Photo by <name> on Unsplash".
- **6–7 images per story:** the full-width Unsplash cover, 2–3 Jagged Map graphics (one idea each, big numbers, few words, source printed on the image), **2 human photos from Unsplash** where they fit the story (real people in the situation the story describes: shopping on a phone, a first day at work, a mentor and a junior), and the follow banner.
- **Unsplash photos:** search with the Unsplash connector (short, focused queries; landscape; free photos only, never Unsplash+), pick natural, warm, unposed-looking photos with no logos or readable brand names, call download_asset for each one (Unsplash requires it), and use the returned URL with `&w=2000&fit=max`. Never use photos of real public figures or photographers' portraits of named people.
- **Backup photos: Pixabay** (`toolkit/pixabay.py`, see DESIGN_LANGUAGE.md "Photos") for inline photos when Unsplash has nothing that fits. Download, commit, and use the commit-SHA raw URL (Pixabay forbids hotlinking). Keep the cover on Unsplash (HD). Caption ends "Photo by <name> on Pixabay".
- **Every image gets a written caption.** Graphics: a one-line takeaway plus the source. Photos: a one-line takeaway that ties the photo to the story, then "Photo by <name> on Unsplash".
- Bold one key sentence per section at most.
- Sources at the end as a short list.

**AI tells to remove** (editors reject on sight): "delve", "unlock", "in today's fast-paced world", "it's important to note", "game-changer", perfectly parallel groups of three, every paragraph the same length, headers that sound like a prompt, overuse of colons and em dashes, empty summaries that repeat the section.

---

## 7. Topics (tags) and distribution

- Medium uses the **first three tags** to decide where a story enters readers' feeds. Use **specific tags first**, broad ones last. Example: AI Agent, Future Of Work, Leadership, Artificial Intelligence, Technology.
- Only use established tags (Medium shows follower counts). Never one marked "(new)".
- **Which big publications fit us** (checked Dec 2026):
  - **AI Advances** (aiadvances.org): the best fit. Runs non-technical leadership and "what this means" stories next to tutorials, and takes outside writers.
  - **Data Science Collective** (919K followers): leans technical (production case studies, tutorials), but runs opinion pieces on AI at work.
  - **Towards AI** (152K followers): aimed at AI engineers and courses. Too technical for us.
- **Publications matter more than anything for small accounts.** About half of Boosted stories come from publication editors' nominations, and stories in a Boost-enabled publication reach that publication's followers, not just the writer's few hundred. Jagged Map has no followers yet, so from time to time submit a story to a large Boost-enabled publication that fits non-technical AI readers, and link back to Jagged Map in the footer.
- **Quality over frequency.** Medium's top editors say volume strategies are suppressed in 2026. 2 strong stories a week, maximum.
- **Paywall:** free for now; Vevek decides when to paywall.
- **Profile:** full bio, same photo as LinkedIn and X, link to JaggedMap.com.

---

## 8. Pre-publish checklist

- [ ] Vevek's real moment and real opinion are in the story (§0), and he has read it
- [ ] A CFO could follow every sentence: no jargon
- [ ] All four legs: position title, recent news, named people and numbers, takeaway
- [ ] Title specific, under 70 characters; subtitle under 140
- [ ] Opening hooks in 3–4 short lines
- [ ] Short punchy section headers; Conclusion section; closing lines; one question
- [ ] 3 pull quotes; 6–7 images (full-width Unsplash photo cover), all captioned
- [ ] No AI tells (§6)
- [ ] Every number checked against a source in the list
- [ ] Specific tags first, all established; added to Jagged Map; scheduled Tue or Thu, 8am New York

## 9. Learning loop

After 48 hours, check each story's views, reads, read ratio and followers gained. Rewrite the title if the click rate looks weak. Record what worked in §10 every Sunday with the weekly review.

## 10. Our own data

**6 Dec 2026:** no data yet. M01 ("Your AI Bought the Wrong Thing. Your Bank Says That's Your Problem.", money/trust, 1,262 words, named-stakes title) goes live Tue 8 Dec. M02 ("AI Isn't Coming for Your Job. It's Coming for Your First One.", jobs, 1,155 words, "not X, it's Y" contrarian title) goes live Thu 10 Dec. Next Sunday ranks them by read ratio and follows against title pattern, topic type and length. Rules change only when a pattern repeats for 2+ weeks.

The §4 monthly title-pattern refresh was due 6 Dec but could not run: the AI tag's recommended page wasn't reachable from the cloud review. §4 stands as researched on 5 Dec; retry on 13 Dec.

---

*Sources: Medium Help Center, "Which stories are eligible to be Boosted" and Distribution Guidelines; Paolo Perrone, "I Run Medium's Largest AI/ML Publication. Here's What I Wish Every Writer Knew" (Data Science Collective, Apr 2026); Medium Blog on the Boost Nomination Program; review of the AI tag's recommended stories and the front pages of Data Science Collective, AI Advances and Towards AI, plus close reads of "I Hired a Team of AI Agents. I Became Their Worst Manager." and "AI Saved Your Team Hours. So Why Is Everyone Cooked?", 5 Dec 2026.*
