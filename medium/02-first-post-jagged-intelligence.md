# Medium story 01: "Brilliant at the Hard Part. Wrong on the Easy One."

> **Read this box first. Delete it before publishing.**
>
> - **Make it yours before you paywall it.** Medium does not allow mostly AI-generated writing behind the paywall, and can remove writers from the Partner Program for it. Using AI for outlining, fact-checking and grammar is allowed. So treat this as a detailed draft: rewrite it in your own words, and fill the two **[YOUR STORY]** slots with real experiences of your own. Those two paragraphs are what make it yours, and they're the part readers remember.
> - If you publish it with only light edits, leave it **free** (not paywalled) and add a one-line AI-assistance note at the top. Medium requires one for AI-assisted text.
> - Every number below is checked against the sources at the end. Keep the wording close to the sources if you edit those sentences.
> - **Cover image:** `brand/images/medium-cover-01-1600x900.png`. **End banner:** `brand/images/medium-promo-footer-1600x500.png`.
> - **Length:** about 1,250 words as drafted; about 1,450 with your two stories (a 6–7 minute read, the sweet spot on Medium).

---

## Publishing settings

| Field | Value |
|---|---|
| **Title** (Medium's top line, 51 characters) | Brilliant at the Hard Part. Wrong on the Easy One. |
| **Subtitle** | AI just beat the authors of 28 research papers at their own work. Here is why it still fails where you least expect it, and the 4-step map I use to build for both. |
| **Tags (5)** | Artificial Intelligence · Machine Learning · Leadership · Software Engineering · Technology |
| **Publication** | Jagged Map |
| **Paywall** | Members-only once you've rewritten it in your own voice (see the box above) |
| **SEO title** (Story settings → SEO) | Jagged Intelligence: Why AI Fails at Easy Tasks |
| **SEO description** | AI can beat researchers at their own work and still fail simple tasks. What "jagged intelligence" means for engineering leaders, with a 4-step map to build for it. |
| **Canonical link** | Leave empty (this is an original Medium story) |
| **Best time to publish** | Tuesday–Thursday, 7–9am New York time (3–5pm UAE) |

**Other title options** (test one on LinkedIn first if you like):
1. The Smartest AI in the Room Still Fails the Easy Test
2. AI Is a Genius With Potholes. Here's How to Map Them.
3. 28 Papers Beaten, 16 Total Failures: The Jagged Truth About AI

---

## The story (paste from here)

![Brilliant at the hard part. Wrong on the easy one.](medium-cover-01-1600x900.png)

# Brilliant at the Hard Part. Wrong on the Easy One.

### AI just beat the authors of 28 research papers at their own work. Here is why it still fails where you least expect it, and the 4-step map I use to build for both.

This week, AI agents were handed 48 published computer science papers with the key code deleted, and asked to write it back.

The best one beat the original authors on 28 of them.

On 16 others, every one of the 12 agents tested failed. Not "came close." Failed.

Same week. Same models. Same kind of problem. If that doesn't make you a little uneasy about how you're deploying AI, it should, and this essay is about why.

## The shape nobody draws on the slide

When we talk about AI, we picture a line. A model is "smarter" than last year's, so it sits a bit higher on the chart, and we assume it's better at everything below that line too.

That picture is wrong, and it's the most expensive mistake I see engineering teams make.

AI capability isn't a line. It's a jagged edge. Superhuman on one task, then baffling on the one right next to it, with no warning sign in between. Andrej Karpathy gave this a name in 2024: **jagged intelligence**. His example was almost comic. State-of-the-art models that could solve hard maths problems would confidently tell you that 9.11 is bigger than 9.9.

A year earlier, researchers from Harvard, Wharton, MIT and BCG had already measured the same thing in real work. They gave 758 BCG consultants realistic tasks, some with GPT-4 and some without. On tasks inside what they called the "jagged technological frontier," consultants with AI completed 12.2% more tasks, worked 25.1% faster, and produced work rated about 40% higher in quality.

Then they gave them a task that looked just as hard, but sat outside that frontier. Consultants using AI were **19 percentage points less likely** to get the right answer.

Read that again. The AI didn't just fail to help. It made smart, experienced people worse, because its answers were fluent and convincing, and wrong.

That is the whole problem in one sentence: **the frontier is invisible until you fall off it.**

**[YOUR STORY 1 — 80 to 120 words.]** *A moment from your own work when AI did something impressive and then failed at something simple right next to it. What was the task, what went wrong, how did you find out, and what did it cost? Keep it concrete: a team, a tool, a number. No names of employers. If you don't have one, cut this slot and go straight on.*

## 2026 didn't smooth the edge. It sharpened it.

You might expect the jaggedness to fade as models improve. The latest evidence says the opposite: the peaks get higher, and the valleys stay where they were.

**The peaks.** The study I opened with is FrontierCS 2, from UC Berkeley. Each paper's key code was deleted from its own repository, and agents got five hours to rebuild it. A pass meant beating the authors' code on every metric and every held-out workload. The best agent passed 28 of 48. In one case, an agent rediscovered a storage trick that cut the bytes needed per lookup from 1,760 to 1,280.

In the same week, the UK AI Security Institute reported that OpenAI's GPT-6.2 Astra solved its hardest cyber range, a hardened simulated network with no planted attack path, in all 12 runs.

**The valleys.** Two days earlier, the same institute published a letter about a quieter job: using AI to watch other AI. An AI monitor reviewing agents' actions missed 19% of known violations. When it could also read the agents' reasoning, which you'd expect to help, it missed 51%.

Brilliant attacker. Shaky watcher. More context made it worse, not better.

None of these results is a contradiction. They're the same shape at different points on the edge. And here is what makes it dangerous for anyone running a team: **the model gives you no signal about which side of the edge you're on.** Its confidence looks the same in both places.

## Why it's jagged (the 60-second version)

You don't need the maths to lead well here, but a rough mental model helps.

These systems are best at what they've seen a lot of, and at tasks where a right answer can be checked automatically, because that's where training pushes them hardest. Code that passes tests, maths with a verifiable answer, attacks that either work or don't: that's where the peaks come from.

The valleys tend to sit where the "right" answer depends on context the model doesn't have, where checking is hard, or where a small slip (a decimal, a missed rule, one bad record in a thousand) changes everything. Watching other agents for violations is exactly that kind of task. So is the brand strategy case that tripped up the BCG consultants.

The practical takeaway is simple: **how hard a task looks to you tells you almost nothing about how hard it is for the model.**

## The Jagged Map: 4 steps I use before trusting AI with anything that matters

This is the part to save, and it's why this publication is called Jagged Map. It's what I'd want every team to do before an AI feature or agent goes anywhere near production.

### 1. Map the edge with your own tasks, not benchmarks

Public benchmarks tell you where the peaks are for someone else's work. Collect 30 to 50 real examples from your own workflow, including the boring ones and the edge cases, and run the model on all of them. You're looking for where it fails, not its average score. One of the Harvard researchers put it well: finding which tasks fall on which side means "studying it with your people, deeply in your context."

### 2. Grade like a reviewer, not a fan

Borrow FrontierCS 2's rules. Hide the answer key. Judge the final output once, on examples the model hasn't seen. Pass only if it beats your baseline on the worst case, not on average. And track cost per *successful* result, not cost per run. Most "AI made us faster" numbers fall apart under these four rules, and the ones that survive are the ones worth building on.

### 3. Put a wall where the valley is

Once you know where it fails, don't rely on a prompt to keep it away from there. A prompt is a request. A wall is a rule the system can't talk its way past: a permission it doesn't have, a validation step it can't skip, a human approval it can't fake. Peaks get speed. Valleys get walls.

### 4. Watch the watcher

If an AI is checking another AI, assume it's missing things, because the evidence says it is. Seed known mistakes into the stream every week and measure what your monitor catches. Then randomly sample some of what it *didn't* flag for human review. If you don't know your monitor's miss rate, you don't have oversight. You have a dashboard.

**[YOUR STORY 2 — 60 to 100 words.]** *Which of these four steps would have prevented the failure in Story 1, or which one your team already does and how it caught something? A specific result is ideal ("it caught 3 of 10 seeded errors, so we added a human step").*

## What this means for leaders, starting Monday

Jagged intelligence isn't a reason to slow down. The peaks are real. A model that can beat paper authors at their own work is worth having on your team.

But it changes the job. The old question was "is the AI good enough?" The new question is "**where** is it good enough, and how do I know when I've left that zone?"

The teams that win this decade won't be the ones with the smartest model. Everyone will have the smartest model. They'll be the ones with the best map of where it breaks.

So here's my question for you, and I read every reply:

**Where has AI surprised you most: by being brilliant at something hard, or by failing at something easy?**

---

*Sources*

- Dell'Acqua, F. et al. (2023). *Navigating the Jagged Technological Frontier: Field Experimental Evidence of the Effects of AI on Knowledge Worker Productivity and Quality.* Harvard Business School Working Paper 24-013; published in *Organization Science* (2026). https://papers.ssrn.com/abstract=4573321
- Harvard Business School, *Humans vs. machines: untangling the tasks AI can (and can't) handle.* https://www.library.hbs.edu/working-knowledge/humans-vs-machines-untangling-the-tasks-ai-can-and-cant-handle
- Andrej Karpathy, "Jagged Intelligence" (X, July 2024). https://x.com/karpathy/status/1816531576228053133
- UC Berkeley BAIR blog, *FrontierCS 2* (2 December 2026).
- UK AI Security Institute, cyber evaluation of GPT-6.2 Astra (1 December 2026) and letter on AI monitoring (29 November 2026).

---

## End-of-story template (use on every story)

Paste this after the sources on every story. Change only the line in brackets.

![Know where AI breaks before it breaks on you. Follow Jagged Map.](medium-promo-footer-1600x500.png)

**Thanks for reading Jagged Map.** I'm Vevek Pandian, an AI engineering leader in the UAE. Every week I write one deep dive on where AI is brilliant, where it quietly stumbles, and how engineering teams build for both.

👉 **Follow [Jagged Map](https://medium.com/jagged-map)** so the next one lands in your feed. More at **JaggedMap.com**.
👏 **If this was useful, clap (you can clap up to 50 times)** and **highlight the line you'd share with your team.** It helps the right people find it.
💬 **[One-line version of this story's question, e.g. "Brilliant at the hard thing, or wrong on the easy one: which has surprised you more?"]**

*More from Jagged Map:* [link to story 2] · [link to story 3]
*Daily takes:* Follow Vevek Pandian on LinkedIn and on X ([@vevek_pandian](https://x.com/vevek_pandian)).

---

## Promote it (same day)

1. **LinkedIn:** a short post with the story's best number as the hook and the Medium link in the post. LinkedIn may show posts with links to fewer people, so treat this one as a link post, not a reach post.
2. **X:** a short thread (3–4 posts) of the strongest lines, with the link in the last post only.
3. **Reply to every Medium comment** within the first day.
