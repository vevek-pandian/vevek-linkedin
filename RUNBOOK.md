# Jagged Intelligence content run: RUNBOOK

This is the runbook for the scheduled task "Jagged Intelligence daily AI post". It runs **every day at 08:32 UAE time**. Each run finds the single most viral AI story of the last 24 hours, makes one LinkedIn post with a visual, **publishes it immediately** through Buffer (shareNow), and updates the content log. Nothing is queued in advance.

Everything a fresh session needs is in this repo:

| Path | What |
|---|---|
| `toolkit/DESIGN_LANGUAGE.md` | Visual rules (colours, fonts, layouts, video template). Follow it exactly. |
| `toolkit/assets/` | Vevek's headshot (`photo.jpg`) and fonts (Space Grotesk, Inter). |
| `toolkit/cards/make_cards.py` + `toolkit/cards/examples/` | Post image cards, 1080×1350 PNG. Copy the script, replace the `cards[...]` entries, run it. Output goes to `images/`. |
| `toolkit/carousel/example/1..6.html` + `render_carousel.py` | Carousel slides. Copy the example folder to `toolkit/carousel/<NN-topic>/`, edit the slides, then run `python3 toolkit/carousel/render_carousel.py <dir> carousels/<Carousel_N_Topic>.pdf`. |
| `templates/video/engine.py` + `templates/video/specs/` | Videos. Write a new spec next to the others (NAME, TAG, SOURCE, SEED, MUSIC, SCENES), then run `cd templates/video && python3 engine.py <spec> stills` and check the stills in `build/<NAME>/`. Then run `python3 engine.py <spec> full`. Output goes to `videos/<NAME>.mp4`. |
| `toolkit/log/build_log.py`, `add_row.py` | The content log. `python3 toolkit/log/add_row.py '<json list of 10 fields>'`, then `python3 toolkit/log/build_log.py`. This writes `logs/Vevek_LinkedIn_Content_Log.xlsx` and `logs/linkedin-content-log.md`. |

Python needs `playwright` (preinstalled with Chromium), `numpy`, `pypdf`, `openpyxl`, `pillow` and ffmpeg. Install whatever is missing with `pip install --break-system-packages`.

## Fixed facts

- **Person:** Vevek Pandian, AI Engineering Leader, UAE.
- **Brand:** "Jagged Intelligence": where AI is brilliant and where it quietly stumbles.
- **Buffer:** organisation "My Organization" `5b505238cd0a06925135162d`, LinkedIn channel `6aff2c55ece6dfde5f21aa24`, timezone Asia/Dubai (+04:00).
- **Posting time:** one post a day, published around 08:45–09:15 UAE time (best LinkedIn window for UAE + India mornings). Buffer queue slots are not used.
- **Holidays:** post every day, including UAE National Day and other public holidays. Don't skip any day.
- **Public media hosting:** this repo. Use the commit-SHA raw URL `https://raw.githubusercontent.com/vevek-pandian/vevek-linkedin/<SHA>/<path>`, not `/main/`, because `/main/` can lag. Check each URL returns 200 before giving it to Buffer.
- **Git:** commit with `git -c user.name="Vevek Pandian" -c user.email="vevek-pandian@users.noreply.github.com" commit ...`, then push with `git -c push.negotiate=true push origin main`.

## Two runs a day

| Run | Starts (UAE) | Posts around | Audience |
|---|---|---|---|
| **Morning** ("Jagged Intelligence daily AI post") | 08:32 | ~09:00 UAE | UAE, GCC, India, Europe |
| **Evening / US** ("Jagged Intelligence US evening post") | 21:07 | ~21:30 UAE = ~12:30pm ET / ~9:30am PT | United States and Canada |

The evening run follows the same steps below, with these differences:
- Research news from the **last 12–24 hours**, favouring what US tech leaders and engineers are talking about (US companies, US research, US policy and markets, Silicon Valley moves).
- **Never repeat the story or angle of that day's morning post** (check the log for today's rows first). If the best story is the same, find a different angle or the next best story.
- UAE stories are not required in the evening run. Skip the "#UAE" tag unless the story is about the UAE.
- Two posts a day is the maximum. If a manual post already went out within the previous 3 hours, still post, but say so in the report.

## Steps for each run (daily)

1. **Get the repo.** Attach `vevek-pandian/vevek-linkedin` with push access (add_repo, access "push"), then clone it.
2. **Read the log.** Open `logs/linkedin-content-log.md`. Never repeat a topic, company angle or hook from the last 30 days. A genuinely new development on an old story is fine if the angle is new.
3. **Research today's story.**
   - Use web search ("extended" mode) for AI news from the **last 24 hours**: model launches, big company moves, funding/deals, studies with real numbers, failures and incidents, regulation, UAE/GCC AI news.
   - **Always also scan UAE/GCC AI news from the last 24 hours**, every day: WAM, The National, Gulf News, Khaleej Times, Gulf Business, Arabian Business, Middle East AI News, and announcements from the UAE AI Office, G42, Core42, MBZUAI, TII (Falcon), AI71, Presight, Hub71, Dubai Future Foundation, ADNOC, AD Ports, DP World and UAE government entities.
   - **Pick a UAE story when it's as strong as the best global one.** Otherwise post the global story and add a genuine UAE angle where one exists (what it means for UAE companies, talent or the national AI strategy). Never force a UAE link that isn't real.
   - Aim for at least 2 UAE-focused posts a week. Check the log to keep the balance.
   - Pick the one story most likely to go viral with senior tech leaders, engineers and students, and that fits the Jagged Intelligence lens (where AI is brilliant vs where it stumbles).
   - Confirm every fact and number from a primary source (company blog, filing, paper) or two reputable outlets. Quote people only with their exact words.
   - Avoid partisan politics and private-life details. No photos of real people, no company logos.
4. **Pick the format for the day.**
   - Default: **text + image card** (1080×1350, `toolkit/cards/`).
   - **Monday, Wednesday and Thursday (morning run):** a 6-slide **carousel** PDF (`toolkit/carousel/`). Build it around a framework, a checklist or a set of real numbers; fall back to an image card only if the story is too thin for 6 slides. Always attach the PDF as a Buffer `document` asset (a real LinkedIn document post), never as text only.
   - **Evening run:** image card by default, but use a carousel whenever the story has a framework or several numbers (aim for 1–2 evening carousels a week).
   - **Friday:** a 25–35 s vertical **video** (`templates/video/`) with its own original calm soundtrack (new key, voice and tempo).
   - **Weekends:** lighter takes are fine, or a student-focused lesson tied to the day's news.
5. **Write the post** in the house style: 2-line hook (statement, then punchline), short paragraphs with the jagged-intelligence framing, 3–5 ✅ points, a one-line key line, practical steps, a specific closing question, ~900–1,800 characters, 5 CamelCase hashtags starting with **#JaggedIntelligence**. No AI-disclosure line, no employer (Greenfield) or past employers, "UAE" never "Abu Dhabi", visual call to action "Follow Vevek Pandian".
6. **Make the visual** per `toolkit/DESIGN_LANGUAGE.md` (blue theme, alternate dark/light). Look at it before using it; fix any overflow.
7. **Push** media to GitHub and check the commit-SHA raw URL returns 200.
8. **Publish now in Buffer** with `create_post`: `mode: shareNow`, `schedulingType: automatic`, channel `6aff2c55ece6dfde5f21aa24`. Image `{image:{url, metadata:{altText}}}`, video `{video:{url, metadata:{title}}}`, carousel `{document:{url, title, thumbnailUrl}}`. Then `get_post` to confirm status "sent" and capture the LinkedIn link.
9. **Update the log**: one row `[today, "YYYY-MM-DD HH:MM (posted now)", format, hook, topic key, companies, pillar, key facts + sources, "Posted via Buffer", "Buffer + <repo path>"]` via `toolkit/log/add_row.py`, rebuild with `build_log.py`, commit and push. If the Projects tool is available, write `logs/linkedin-content-log.md` to project doc `claude/linkedin-content-log.md`.
10. **Report** with SendUserMessage: the hook, format, LinkedIn link, and sources.

If something blocks the run (no strong story, Buffer or GitHub unreachable, publish error), don't guess and don't post something weak: save the draft under `drafts/<date>/` in the repo, push, and report what's waiting.
