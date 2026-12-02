# Jagged Intelligence hook playbook

Every post lives or dies on its first ~140 characters, which is what shows before "…see more" on mobile (~210 on desktop). Read this file before writing any post, and follow the **hook workshop** below every time.

Last research refresh: **2 Dec 2026**. Refresh monthly (first Monday of each month; see "Keeping this file current").

---

## 1. What the data says (2026)

| Finding | Evidence | Source |
|---|---|---|
| A **number in the first line** lifts median likes by about 35% (35 vs 26) | 1.18M posts | MagicPost, 2026 |
| **Opening with a question** cuts median likes by about 34% (19 vs 29), at every follower size | 1.18M posts | MagicPost, 2026 |
| **Short first lines win.** 1–5 words is best; hooks under 10 words got ~40% more "see more" clicks; under 40 characters performed best | 1.18M / 1,000+ / 310K posts | MagicPost; ConnectSafely; AuthoredUp (via Ordinal) |
| **Top hook types:** curiosity gap, emotional/stakes, story opener, contrarian, bold claim. **Bottom:** list promise ("7 tips…"), how-to, question | 41K-post report (small hook sample); 310K posts | ViralBrain Q3 2026; AuthoredUp |
| **Odd-precision numbers** ("$4,217.38", not "~$4k") and **"the era of X is over"** openers outperform | 400 viral posts | Serge Bulaev, DEV, 2026 |
| **Our own best hooks (Nov 2026):** "Nvidia lost close to $500B in a week" (1,625 reached), "4 rides. Out of 320 million." (1,428), "60,000 people were offered a way out" (698), "1 engineer. A team of AI agents. 10 weeks." (5.1% engagement). Abstract and question hooks underperformed. | Buffer metrics | logs/performance.md |

These are vendor datasets and correlations, so treat them as strong defaults, not laws. Our own weekly numbers win any conflict.

---

## 2. The rules

1. **Line 1 is 3–9 words**, contains a **specific number or a named company/lab/country**, and creates tension. No question, no "I'm excited to share", no "In today's world".
2. **Line 2 is the rehook**: a short twist that makes line 1 unfinished ("Then it called humans back." / "Nothing broke. That's the point."). Lines 1 and 2 together stay **under 140 characters**, so both show on mobile.
3. **Be precise**: "22.28%", "$201", "60,000", "35 days", never "many", "huge" or "a lot".
4. **Open a curiosity gap you close in the post.** The answer must be in the body. Never bait-and-switch.
5. **Name the stakes for the reader**: their job, team, budget, career, country. Engineers and leaders need to feel "this is about me".
6. **Use tension, not hype**: brilliant vs stumbling, expected vs actual, before vs after, the number vs the reality. This is the Jagged Intelligence signature.
7. **The visual repeats the hook.** The card headline or carousel cover uses the same words (with the ==highlight== on the twist), so the image and text hit together.
8. **Never**: invented or rounded-up numbers, fear-mongering, fake urgency, "you won't believe", all-caps, emoji in the hook, clickbait the post doesn't pay off, hooks about a real person's private life, or partisan politics. Viral reach on a false hook destroys trust. A hook must survive a fact-check.

---

## 3. Hook formulas (Jagged Intelligence versions)

Pick the formula that fits the story; don't force one.

| # | Formula | Pattern | Example |
|---|---|---|---|
| 1 | **Precise number + twist** | `[Exact number]. [What it hides].` | "4 rides. Out of 320 million." |
| 2 | **Brilliant / stumbles** | `[AI did impressive X]. [It still fails at simple Y].` | "AI passed exams experts fail. Then missed an easy question 16 times." |
| 3 | **Smarter but worse** | `[Better on paper]. [Worse where it matters].` | "Smarter model. Hides failures twice as often." |
| 4 | **The era is over** | `The era of [X] is over. [What replaces it].` | "The era of the prompt-only guardrail is over." |
| 5 | **Reversal** | `[They did X]. Then [opposite].` | "They replaced 700 people with AI. Then asked them back." |
| 6 | **Odd-precision money** | `$[exact]. [For what].` | "$201. The refund an AI agent can't approve any more." |
| 7 | **Scale shock** | `[Huge number] [people/$]. One [small thing].` | "80,000 government employees. One new skill." |
| 8 | **Speed contrast** | `[Short time] to [result]. [Long time] to make it possible.` | "35 days to deploy. Years to make it possible." |
| 9 | **Contrarian with receipts** | `Everyone says [X]. [Data] says [Y].` | "Everyone wants more AI agents. Teams with one each got worse." |
| 10 | **Hidden cost** | `[Benefit] is the easy part. [Cost] is the bill.` | "Writing the code is free now. Reviewing it isn't." |
| 11 | **Named stakes** | `Your [agent/team/job] [consequence].` | "Your AI agent got hacked. Your bank says that's your problem." |
| 12 | **Explain it simply** (for saves, students) | `[Complex thing] in [N] levels.` | "A production LLM app in 5 levels." |

---

## 4. Hook workshop (do this for every post)

1. Write **10 candidate hooks** (line 1 + line 2) from at least 4 different formulas.
2. Score each from 0 to 2 on six tests (max 12):
   - **Specific**: a precise number or named entity in line 1
   - **Short**: line 1 ≤ 9 words, and lines 1+2 ≤ 140 characters
   - **Tension**: a gap, reversal or contrast that makes you want line 3
   - **Stakes**: an engineer, leader or student feels it's about them
   - **True**: every word survives a fact-check against the sources
   - **On-brand**: shows where AI is brilliant vs where it stumbles
3. Discard anything scoring 0 on **True**. Post the highest total. On a tie, prefer the one with a number.
4. Put the top 3 hooks (with scores) in the run report so Vevek sees the options, and log the chosen formula number in the content log's topic field, e.g. `[H1]`.

---

## 5. Hall of fame (our own data; update weekly)

| Week | Hook | Formula | Reach | Engagement |
|---|---|---|---|---|
| Nov 2026 | Nvidia lost close to $500B in a week. | 7 | 1,625 | 0.28% |
| Nov 2026 | 4 rides. Out of 320 million. | 1 | 1,428 | 1.34% |
| Nov 2026 | 60,000 people were offered a way out. | 7 | 698 | 0.22% |
| Nov 2026 | 1 engineer. A team of AI agents. 10 weeks. | 1 | 314 | 5.11% |

**Retired (underperformed; avoid the pattern):**
- Question-led and abstract hooks, e.g. "AI tools change every few months." (~107 reached) and "Same AI tools." (~68 reached)

---

## 6. Keeping this file current

- **Every Monday** (during the weekly performance check): add the week's top 2 hooks by reach to the Hall of fame with their formula number, add any hook under ~100 impressions to Retired with a one-line reason, and note which formulas are winning. If a formula loses 3 weeks running, move it to the bottom of section 3.
- **First Monday of each month**: run fresh web research on LinkedIn hook and algorithm data from the last 1–2 months, update section 1 with dated findings and sources, change "Last research refresh", and commit.
