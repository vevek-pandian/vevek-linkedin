# Jagged Map content run: RUNBOOK

This is the runbook for the scheduled task "Jagged Map daily AI post". It runs **every day at 08:32 UAE time**. Each run finds the single most viral AI story of the last 24 hours, makes one LinkedIn post with a visual, **publishes it immediately** through Buffer (shareNow), and updates the content log. Nothing is queued in advance.

Everything a fresh session needs is in this repo:

| Path | What |
|---|---|
| `toolkit/DESIGN_LANGUAGE.md` | Visual rules (colours, fonts, layouts, video template). Follow it exactly. |
| `toolkit/assets/` | Vevek's headshot (`photo.jpg`) and fonts (Space Grotesk, Inter). |
| `toolkit/cards/make_cards.py` + `toolkit/cards/examples/` | Post image cards, 1080×1350 PNG. Copy the script, replace the `cards[...]` entries, run it. Output goes to `images/`. |
| `toolkit/carousel/make_carousel.py` + `toolkit/carousel/specs/example-v2.json` | Carousels (design v2). Write a JSON spec in `toolkit/carousel/specs/<NN-topic>.json` (copy the example, which shows every slide type), then run `python3 toolkit/carousel/make_carousel.py toolkit/carousel/specs/<NN-topic>.json carousels/Carousel_N_Topic.pdf`. Use `toolkit/carousel/<NN-topic>/1.png` as the thumbnail. |
| `templates/video/engine.py` + `templates/video/specs/` | Videos. Write a new spec next to the others (NAME, TAG, SOURCE, SEED, MUSIC, SCENES), then run `cd templates/video && python3 engine.py <spec> stills` and check the stills in `build/<NAME>/`. Then run `python3 engine.py <spec> full`. Output goes to `videos/<NAME>.mp4`. |
| `toolkit/VIRAL.md` | **What makes posts travel on LinkedIn and X** (2026 research + our own data). Read it before writing every post and score the draft with its pre-publish checklist (publish at 15+/20). |
| `toolkit/X.md` | **X (Twitter) playbook.** Every LinkedIn post is also published to X (@vevek_pandian) at the same moment, same design: long single post by default (X Plus), 6–7 post thread on Saturday mornings. |
| `toolkit/log/build_log.py`, `add_row.py` | The content log. `python3 toolkit/log/add_row.py '<json list of 10 fields>'`, then `python3 toolkit/log/build_log.py`. This writes `logs/Vevek_LinkedIn_Content_Log.xlsx` and `logs/linkedin-content-log.md`. |

Python needs `playwright` (preinstalled with Chromium), `numpy`, `pypdf`, `openpyxl`, `pillow` and ffmpeg. Install whatever is missing with `pip install --break-system-packages`.

## Fixed facts

- **Person:** Vevek Pandian, AI Engineering Leader, UAE.
- **Medium stories:** follow `medium/MEDIUM_PLAYBOOK.md` for every story (simple, non-technical language; four legs; 3 pull quotes; 4–5 captioned graphics from `medium/make_story_images.py`; never invent Vevek's experiences; free for now; never add an AI-assistance line; Vevek reviews each story). 2 a week, Tue and Thu 5pm UAE, scheduled into the Jagged Map publication. A Sunday 11am push reminds Vevek, and the stories are written and scheduled when he asks (`medium/WEEKLY_MEDIUM_STEPS.md` §A); the Sunday review reads Medium stats and updates `logs/Jagged_Map_Medium_Stories.xlsx` (§B).
- **Brand:** **Jagged Map** (JaggedMap.com; renamed from "Jagged Intelligence" on 5 Dec 2026). Tagline: "Where AI is brilliant, where it breaks, and how to build for both." **Never write "jagged intelligence" or "Jagged Intelligence" anywhere Vevek publishes** (LinkedIn and X posts, cards, carousels, videos, articles, Medium stories, captions, alt text, sign-offs). Vevek asked for this on 9 Dec 2026. Use "Jagged Map" for the brand, and describe the idea in plain words: "the jagged edge of AI", "where AI is brilliant and where it breaks", "brilliant here, wrong right next to it". Good lines: "That's the jagged edge of AI.", "That's the Jagged Map in one chart.", "Put it on your jagged map:". Sign-off: "Follow Vevek Pandian for more from Jagged Map". Brand hashtag: `#JaggedMap`. Brand assets: `brand/` (banners, logos, avatar; rebuild with `python3 brand/make_brand_images.py`).
- **Buffer:** organisation "My Organization" `5b505238cd0a06925135162d`, LinkedIn channel `6aff2c55ece6dfde5f21aa24`, X channel `6b13b7678541f09ecb520833` (@vevek_pandian, X Plus: long posts up to 25,000 characters), timezone Asia/Dubai (+04:00).
- **X cross-post:** whenever a LinkedIn post is published, publish the X version straight after, following `toolkit/X.md`. Same frequency as LinkedIn: if the morning LinkedIn post skips, X skips. The one exception is the evening run's X-only short post on LinkedIn skip nights (see "Two runs a day").
- **Posting time:** one post a day, published around 08:45–09:15 UAE time (best LinkedIn window for UAE + India mornings). Buffer queue slots are not used.
- **Holidays:** post every day, including UAE National Day and other public holidays. Don't skip any day.
- **Public media hosting:** this repo. Use the commit-SHA raw URL `https://raw.githubusercontent.com/vevek-pandian/vevek-linkedin/<SHA>/<path>`, not `/main/`, because `/main/` can lag. Check each URL returns 200 before giving it to Buffer.
- **Git:** commit with `git -c user.name="Vevek Pandian" -c user.email="vevek-pandian@users.noreply.github.com" commit ...`, then push with `git -c push.negotiate=true push origin main`.

## Two runs a day

| Run | Starts (UAE) | Posts around | Audience |
|---|---|---|---|
| **Morning** ("Jagged Map daily AI post") | 08:32 | ~09:00 UAE | UAE, GCC, India, Europe |
| **Evening / US** ("Jagged Map US evening post") | 21:07 | ~21:30 UAE = ~12:30pm ET / ~9:30am PT | United States and Canada |

The evening run follows the same steps below, with these differences:
- Research news from the **last 12–24 hours**, favouring what US tech leaders and engineers are talking about (US companies, US research, US policy and markets, Silicon Valley moves).
- **Never repeat the story or angle of that day's morning post** (check the log for today's rows first). If the best story is the same, find a different angle or the next best story.
- UAE stories are not required in the evening run. Skip the "#UAE" tag unless the story is about the UAE.
- **The evening run is selective: post on roughly 3–4 nights a week, not every night.** Reach per post fell by about two-thirds when we moved to two posts a day (Nov 2026 Buffer data), so a second post must earn its slot. Post only when the story is genuinely strong (a major company or lab, a surprising real number, or broad stakes for US tech leaders and engineers) AND at least 8 hours have passed since the last post. Count this week's (Mon–Sun) evening rows in the log: once 4 have gone out, skip unless the story is exceptional. On a skip, publish nothing, save any draft under `drafts/<date>-evening/`, push, add no log row, and send no notification.
- Two posts a day is the maximum. If a manual post already went out within the previous 8 hours, skip the evening post.
- **X-only post on skip nights:** when the evening LinkedIn post skips, the evening run still posts one short X-only take (under 280 characters, no image, no link, 1 hashtag) on the day's most viral AI story, written for replies (see `toolkit/VIRAL.md` §3). Skip it too only if nothing strong happened or an X post went out in the last 6 hours. Log it with format "X-only short" and "Delivered in" "Buffer X only".

## Run fully automatically

Never ask Vevek for input or approval during a run: no questions and no confirmation requests, and no pausing before web searches, page fetches, Buffer, GitHub or Projects calls. Make every decision yourself using this runbook. If a source can't be fetched, use another reputable source. Only stop for the blockers listed at the end (then save the draft and explain what's waiting in the SendUserMessage; daily post runs send no PushNotification).

**Page fetches must never trigger an approval prompt.** WebFetch runs without a prompt only for URLs that already appeared in this run's WebSearch or WebFetch results. A URL typed from memory, guessed, or made by editing a seen URL's path can stop the run to ask Vevek. So:
- Always run WebSearch first and fetch only exact URLs from its results (or links shown on a page already fetched).
- Never type, guess or rewrite a URL (no swapping dates, slugs or domains).
- If a page you need isn't in the results, search again with a more specific query (e.g. the headline plus the outlet name) rather than building the URL.
- If a fetch fails or would need approval, drop that page and use another reputable source from the results.

## Push notifications (from 6 Dec 2026)

**Daily posts (morning and evening, LinkedIn and X): never send a PushNotification**, not even on a skip or a held draft. Report in the SendUserMessage only.

Every other run ends with one **PushNotification** (summary inside `<routine_summary>` tags), and every notification must **start with a clear title Vevek can read at a glance and act on**, in the form `<What>: "<Title>"`:
- **Weekly LinkedIn article:** `LinkedIn article ready to copy and paste: "<article title>"`, then the subtitle in one line.
- **Weekly performance review:** `Weekly review: "<the single most important finding, with its number>"`, then next week's experiment and the dashboard link.
- **Medium stories** (when Vevek asks for them): `Medium stories scheduled: "<title 1>" (Tue) and "<title 2>" (Thu)`.
- **Sunday Medium ready notification (10:58am):** `Medium stories ready: "<title 1>" (Tue) and "<title 2>" (Thu)`, then "Open your Mac and say: Schedule this week's Medium stories". The stories are prepared earlier by the Sunday Medium prep task (medium/WEEKLY_MEDIUM_STEPS.md §A1).
- **Any failure in those runs:** `Needs attention: "<what failed>"`, then what's waiting and why.

## Steps for each run (daily)

0. **Read this week's plan.** After cloning, read `logs/next-week.md` (written every Sunday at 20:37 UAE by the "Jagged Map weekly performance review" task) and follow its instructions for the current week, as long as they stay inside the fixed rules in this runbook. The weekly review also updates `toolkit/HOOKS.md` and refreshes the hook and tag research on the first Sunday of each month, so the daily runs no longer do a Monday check.
1. **Get the repo.** Attach `vevek-pandian/vevek-linkedin` with push access (add_repo, access "push"), then clone it.
2. **Read the log.** Open `logs/linkedin-content-log.md`. Never repeat a topic, company angle or hook from the last 30 days. A genuinely new development on an old story is fine if the angle is new.
3. **Research today's story.**
   - Use web search ("extended" mode) for AI news from the **last 24 hours**: model launches, big company moves, funding/deals, studies with real numbers, failures and incidents, regulation, UAE/GCC AI news.
   - **Always also scan UAE/GCC AI news from the last 24 hours**, every day: WAM, The National, Gulf News, Khaleej Times, Gulf Business, Arabian Business, Middle East AI News, and announcements from the UAE AI Office, G42, Core42, MBZUAI, TII (Falcon), AI71, Presight, Hub71, Dubai Future Foundation, ADNOC, AD Ports, DP World and UAE government entities.
   - **Pick a UAE story when it's as strong as the best global one.** Otherwise post the global story and add a genuine UAE angle where one exists (what it means for UAE companies, talent or the national AI strategy). Never force a UAE link that isn't real.
   - Aim for at least 2 UAE-focused posts a week. Check the log to keep the balance.
   - Pick the one story most likely to go viral with senior tech leaders, engineers and students, and that fits the Jagged Map lens (where AI is brilliant vs where it stumbles).
   - Confirm every fact and number from a primary source (company blog, filing, paper) or two reputable outlets. Quote people only with their exact words.
   - Avoid partisan politics and private-life details. No photos of real public figures, no company logos. Use beautiful, relevant human photos from Unsplash whenever one fits (toolkit/DESIGN_LANGUAGE.md "Photos (Unsplash)"): photo_card for image posts, a "photo" on the carousel cover, or the photo attached as the first image in Buffer. Never ask Vevek before using Unsplash or any website.
4. **Pick the format for the day.**
   - Default: **text + image card** (1080×1350, `toolkit/cards/`).
   - **Monday, Wednesday and Thursday (morning run):** an 8-slide **carousel** PDF in design v2 (DESIGN_LANGUAGE §0: highlighter, code notes, icon flow, progress tracker, large cover photo; 8 slides is the sweet spot for dwell time) (`toolkit/carousel/`). Build it around a framework, a checklist or a set of real numbers; fall back to an image card only if the story is too thin for 8 slides. The framework/checklist slide must be worth saving, with "Save this…" in its footer, because saves are weighted far above likes. Always attach the PDF as a Buffer `document` asset (a real LinkedIn document post), never as text only.
   - **Evening run:** image card by default, but use a carousel whenever the story has a framework or several numbers (aim for 1–2 evening carousels a week).
   - **Friday:** a 25–35 s vertical **video** (`templates/video/`) with its own original calm soundtrack (new key, voice and tempo), but only when the story is visual or numbers-driven. Our videos averaged ~110 impressions vs ~235 for image cards in Nov 2026, so otherwise make a carousel.
   - **Saturday: "Jagged Map Lab"**, an evergreen how-to carousel (8 slides) that people save, for engineers and students. Build it as levels 0–4 with the progress tracker (`"track": [5, n]`), e.g. "5 levels to a production LLM app" or "5 levels of agent guardrails". Tie it to a story from the week where possible, and never repeat a Lab topic from the log. The cover kicker is `// jagged map lab`.
   - **Sunday:** a lighter take, or a student-focused lesson tied to the day's news.
5. **Viral checklist (apply before writing).**
   - **Hook: follow `toolkit/HOOKS.md` every time.** Run the hook workshop: 10 candidates from at least 4 formulas, scored on Specific / Short / Tension / Stakes / True / On-brand, then post the winner. Line 1 is 3–9 words with a precise number or named company and no question; line 2 is the rehook; together they stay under 140 characters so both show before "see more" on mobile. The card headline or carousel cover repeats the hook.
   - **No external links in the post body or first comment** (reported ~60% reach penalty). Name the source in words instead.
   - **Closing question must be easy to answer in one line**, ideally a choice ("which rule would you move first?", "A or B?"), never "thoughts?".
   - **Add one clear, specific opinion** that only an AI engineering leader would make (a trade-off, a prediction, a "here's what I'd do"). Never invent personal anecdotes, meetings or places Vevek has been. Avoid generic AI phrasing ("in today's fast-paced world", "game-changer", "delve"); posts that read as low-effort AI lose reach.
   - **Hashtags and mentions: follow `toolkit/TAGS.md`.** 2 hashtags by default (#JaggedMap plus one specific topic tag; max 3 on UAE or event posts). Tag only companies or people named in the story, 1–3 at most, woven into the sentence. Auto-tag a company page through Buffer annotations only if it is in the TAGS.md verified registry; otherwise use the plain-text name and list it under "Suggested tags" in the report. Never auto-tag people, and never guess an ID.
   - **No engagement pods, no "comment YES to get the PDF" bait.**
6. **Write the post** in the house style: 2-line hook (statement, then punchline), short paragraphs with the Jagged Map framing (never the words "jagged intelligence"), 3–5 ✅ points, a one-line key line, practical steps, a specific closing question, ~900–1,300 characters, 2 CamelCase hashtags (#JaggedMap plus one specific topic tag; max 3 on UAE/event posts, see `toolkit/TAGS.md`). No AI-disclosure line, no employer (Greenfield) or past employers, "UAE" never "Abu Dhabi", visual call to action "Follow Vevek Pandian".
7. **Make the visual** per `toolkit/DESIGN_LANGUAGE.md` (blue theme, alternate dark/light). Look at it before using it; fix any overflow.
8. **Push** media to GitHub and check the commit-SHA raw URL returns 200.
9. **Publish now in Buffer** with `create_post`: `mode: shareNow`, `schedulingType: automatic`, channel `6aff2c55ece6dfde5f21aa24`. Image `{image:{url, metadata:{altText}}}`, video `{video:{url, metadata:{title}}}`, carousel `{document:{url, title, thumbnailUrl}}`. Then `get_post` to confirm status "sent" and capture the LinkedIn link.
10. **Update the log**: one row `[today, "YYYY-MM-DD HH:MM (posted now)", format, hook, topic key, companies, pillar, key facts + sources, "Posted via Buffer", "Buffer + <repo path>"]` via `toolkit/log/add_row.py`, rebuild with `build_log.py`, commit and push. If the Projects tool is available, write `logs/linkedin-content-log.md` to project doc `claude/linkedin-content-log.md`.
11. **Notify and report** (include the top 3 scored hook candidates and the "Suggested tags" list from `toolkit/TAGS.md` in the SendUserMessage). Do not send a PushNotification for daily posts. Right after `get_post` confirms the post is sent, send a SendUserMessage with the hook, format, LinkedIn link, and sources, and a one-line reminder to reply to comments within the first 60 minutes (the test window that decides reach).

If something blocks the run (no strong story, Buffer or GitHub unreachable, publish error), don't guess and don't post something weak: save the draft under `drafts/<date>/` in the repo, push, and report what's waiting.


## GITEX GLOBAL 2026 week (7–11 December 2026)

Every **morning run** from 7 to 11 December is a GITEX post. Dates: GITEX Summit 7 Dec at Dubai World Trade Centre; the expo runs 8–11 Dec at Dubai Exhibition Centre, Expo City Dubai; Expand North Star (startups and investors) runs 8–10 Dec. Organiser theme: "The Global Reset 2027 – Through a New Lens". Organisers quote 6,000+ exhibitors, 120+ countries, 500+ speakers and 1,000+ investors. Re-verify any figure before using it.

- **Research each day** from the last 24 hours of GITEX coverage: gitex.com news, WAM, Dubai Media Office, The National, Gulf News, Khaleej Times, Gulf Business, Zawya, Arabian Business and exhibitor newsrooms (G42, Core42, e&, du, Microsoft, AWS, Google, Oracle, IBM, Huawei, Dubai Digital Authority, TDRA, UAE Cybersecurity Council, DEWA, plus robotics firms such as Unitree and UBTECH). Pick the single announcement, number or debate most likely to go viral, framed through the Jagged Map lens (where AI is brilliant vs where it breaks).
- **Suggested arc** (the usual format days still apply): Mon 7 carousel "What to watch at GITEX 2026: where AI is brilliant vs where it stumbles"; Tue 8 image card on Day 1's biggest announcement; Wed 9 carousel on the strongest AI, agentic or sovereign-AI announcements; Thu 10 carousel on robotics, embodied AI or cyber; Fri 11 wrap "5 GITEX lessons for engineering leaders" (carousel).
- **Voice: commentary and analysis, never attendance.** Write as an AI engineering leader reading the announcements: "GITEX Day 2: the announcement engineering leaders should watch". **Never** claim or imply being there ("I'm at GITEX", "walking the halls", "on the floor", "at our booth", "come say hi", "see you there", "met with"), and **never** say Vevek is not attending. Just don't make it about where he is.
- **Hashtags (3):** `#JaggedMap #GITEX2026 #UAE` (use `#GITEXGLOBAL` instead of `#UAE` for a global company's announcement, `#ExpandNorthStar` for startup stories). Name every company, entity and speaker discussed in plain text, and list the relevant pages under "Suggested tags" in the report (see `toolkit/TAGS.md`).
- **Evening runs that week are NOT GITEX.** The morning owns GITEX for the UAE audience; the evening covers the single most viral AI story of that day (global, aimed at US tech leaders, engineers and students), on LinkedIn and X. Never a GITEX announcement, never the morning's story or angle. Still selective (strong stories only) and inside the 2-posts-a-day and 8-hour rules.
- **X during GITEX week:** the morning X post is the GITEX post too, written for the UAE audience: a long single post (Saturday thread rules unchanged) with the same visuals, hook and stakes in the first ~250 characters, a UAE angle (UAE entities, Dubai, what it means for teams in the UAE), 2 hashtags `#GITEX2026 #UAE` (or `#GITEX2026 #GITEXGLOBAL` for a global company's announcement), and companies named in plain text. Same no-attendance voice. The evening X post follows the evening's non-GITEX AI story.

## Performance dashboard

Live dashboard: https://claude.ai/artifact/6RvEs5Gu4NiL22vuHRoBJz (charts read Buffer live each time it opens). Its Learning loop section comes from `dashboard/insights.json`, which the Sunday 10:47 UAE weekly review rewrites and re-uploads, together with `logs/next-week.md`. The daily and evening runs follow `logs/next-week.md`; the next review checks whether that worked. That is the feedback loop.
