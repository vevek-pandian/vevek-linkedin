# Weekly Medium steps (read by the Sunday tasks)

Publication: Jagged Map (medium.com/jagged-map). Cadence: 2 stories a week, Tuesday and Thursday at 17:00 UAE (08:00 New York). Every story follows `medium/MEDIUM_PLAYBOOK.md`.

Browser: Medium has no API. Use the built-in browser on Vevek's computer (load all tools with ToolSearch query `mcp__remote-devices__Claude_Browser__`, max_results 64; the tab is usually `seed`, and Vevek is signed in to Medium there). If those tools are missing or can't reach the computer, do every step that doesn't need the browser and say clearly in the notification what still needs doing.

---

## A1. Prepare the week's 2 stories (cloud task, Sunday ~9:30am UAE, no browser needed)

Goal: by 10:55am Sunday, two finished, QA'd stories sit in `medium/ready/<sunday YYYY-MM-DD>/`, ready to paste.

1. **Slots.** Next Tuesday and Thursday 17:00 UAE. Check STORIES in `medium/build_medium_log.py` for stories already scheduled on those dates; prepare only for empty slots.
2. **Pick topics.** For each empty slot, choose the most shareable AI story of the last 7 days for a general professional audience (money, jobs, work, trust, everyday life), framed through the Jagged Map lens (where AI is brilliant and where it breaks; never write "jagged intelligence"). Never repeat a topic from `logs/linkedin-content-log.md` or the Stories sheet in `logs/Jagged_Map_Medium_Stories.xlsx`, and don't copy the week's LinkedIn article. Verify every fact from a primary source or two reputable outlets, and use exact quotes only.
3. **Write** `medium/ready/<date>/story-<n>-<slug>.html`, using the same structure and tags as `medium/story-a-ai-shopping.html`: an h3 title, an h4 subtitle (under 140 characters), `[[image-name|caption]]` placeholders, 3 `<blockquote><strong>` pull quotes, a "But what about…" section, 4 practical rules, a "Conclusion: …" section, a one-line question, Sources, and the end template with the promo banner. Keep the LinkedIn and X links in the footer. Never add an AI-assistance or AI-disclosure line anywhere. Aim for 1,000–1,500 words in plain English. Write the title with the playbook's §4 patterns so people want to click.
4. **Graphics.** In `medium/make_story_images.py`, add 2–3 graphics (no generated cover: the cover is an Unsplash photo, see 4b) (`frame`, `stat`, `col`, `hbar`, `cards`), in the same style as the `a-` and `b-` jobs, with real numbers and the source printed on each. Add them to JOBS, then run `python3 medium/make_story_images.py <names>` and look at every image, fixing any overflow. Commit and push, then check that each commit-SHA raw URL returns 200.
4b. **Photos.** 3 human photos per story: one HD cover (first image, made full width in Medium) and 2 for two moments in the story. If the Unsplash connector is available, use it (search_photos, download_asset, URL + `&w=2000&fit=max`). If not (scheduled runs usually don't have it), use Pixabay for the 2 inline photos (`toolkit/pixabay.py`, key from the task prompt): download into `medium/ready/<date>/`, commit, and use the commit-SHA raw URL. For the cover, write 3 good Unsplash search queries into meta.json (`cover_queries`) plus a Pixabay fallback cover file; the desktop step (A2) swaps in an HD Unsplash cover. Every photo gets a written caption ending "Photo by <name> on Unsplash" or "Photo by <name> on Pixabay".
5. **QA before handing over** (fix everything you find, then re-check):
   - Word count 1,000–1,500; title under 70 characters, subtitle under 140; title uses a §4 pattern.
   - The four legs, a "But what about…" section, 4 rules or a Monday test, Conclusion, closing question, 3 pull quotes.
   - Every number and quote matches a source in the Sources list (re-open each source).
   - No AI tells (playbook §6), no AI-disclosure line, never "jagged intelligence", no employer names, "UAE" never "Abu Dhabi".
   - 6–7 images, all captioned; every raw URL returns 200; look at every image.
   - A CFO could follow every sentence.
6. **Hand over.** Write `medium/ready/<date>/meta.json`: for each story the slot (date, 17:00), file, title, subtitle, 5 topics (specific first, established only), image list with captions, `cover_queries`, word count and a QA line. Commit and push. Do not notify Vevek from this task unless something failed (then a PushNotification starting `Needs attention: "Medium prep failed"`); the 10:58 reminder task sends the ready notification with the titles.

## A2. Schedule in Medium (when Vevek says "Schedule this week's Medium stories" after the Sunday 11am notification; needs his Mac)

1. Pull the repo and read `medium/ready/<latest date>/meta.json` and both story files. Check the Medium Scheduled tab for the slots first; never double-book a slot.
2. **Cover:** with the Unsplash connector, pick a beautiful HD photo of people from `cover_queries` (download_asset, URL + `&w=2400&fit=max`), caption it, and use it instead of the Pixabay fallback. Upgrade an inline photo to Unsplash too if a clearly better one exists.
3. **Paste into Medium.** Expand the placeholders to `<figure><img src="RAW_URL"><figcaption>x</figcaption></figure>`, and use `brand/images/medium-promo-footer-1600x500.png` at commit `7bef9addaa35a12874413389ae21ad652a4e8a6e` for PROMO. Open `https://medium.com/new-story`, then in javascript_tool: focus `.postArticle-content`, run `document.execCommand('selectAll')`, and dispatch a `ClipboardEvent('paste')` whose DataTransfer carries the `text/html`. Medium can't fetch the HTML itself, so put it inline in the JS.
4. **Captions and layout.** Medium drops pasted captions. For each figure: scroll the image into view, click it, replace the figcaption's content with a single text node holding the caption, click the caption, then press `End space BackSpace`. Work out click coordinates from `getBoundingClientRect()` × (800 / innerWidth). Then make the cover full width: click the cover image and click the third layout button in the small toolbar that appears above it (to the right of inset and wide). Reload, then check that every caption, the 3 blockquotes, the image count and the cover's `graf--layoutFillWidth` class survived.
5. **QA in the editor, then schedule.** After the reload check, read the page text once more for typos, broken spacing, and that the title, subtitle and footer links are right. Then click Publish. This opens settings; it does not publish. Then:
   - Add 5 established topics with the combobox `input[aria-controls=tagMultiSelectMenu]`. Put the specific ones first and never pick one marked "(new)".
   - Click Submit and choose Jagged Map.
   - Click Schedule for later, pick the slot date, and set hour 17 and minute 00 (GMT+4).
   - Click Approve and schedule, and confirm the page says "The story is scheduled to be added to Jagged Map on …".
   - Never click a button that publishes now.
6. **Log.** Add each story to STORIES in `medium/build_medium_log.py` (next ID M03, M04…, status Scheduled, edit and live links). Run it, then run the xlsx skill's `recalc.py` on `logs/Jagged_Map_Medium_Stories.xlsx`. Add a content-log row (`toolkit/log/add_row.py` with topic prefix `[Medium]`) and run `build_log.py`. Commit and push.
7. **Notify.** Send a PushNotification that starts with the titles: `Medium stories scheduled: "<title 1>" (Tue) and "<title 2>" (Thu)`, then the times.


## B. Weekly Medium performance review (Sunday review task)

1. Open `https://medium.com/me/stats` and each story's stats page (from `https://medium.com/me/stats/post/<id>` or the stats list). For every Jagged Map story published in the last 4 weeks, collect: views, reads, read ratio, claps, responses, highlights (if shown), followers gained and earnings (if shown). Treat stories under 48 hours old as provisional.
2. If the browser is unavailable, get public claps and responses from each live story page, and record views and reads as missing.
3. Append one row per story to WEEKLY in `medium/build_medium_log.py`: week ending, story ID, views, reads, claps, responses, highlights, followers, earnings and a one-line note. Change STORIES statuses from Scheduled to Published once a story is live. Add 1–3 dated rows to LEARNINGS. Rebuild, recalc, commit.
4. Analyse in Python: rank stories by read ratio and follows, then compare title pattern, topic type (money, jobs, work, trust), length and graphics count. Rewrite `medium/MEDIUM_PLAYBOOK.md` §10 "Our own data". Change the playbook's rules only when a pattern repeats for 2+ weeks, and note the date and evidence. Sync the playbook to project doc `claude/medium-playbook.md`.
5. If a story is under 3% click-through after 48 hours (views ÷ impressions where Medium shows it), suggest a new title in the report. Don't change a live title automatically.
6. Put the Medium headline numbers and the best and worst story in the weekly review file and the report, and attach `logs/Jagged_Map_Medium_Stories.xlsx`.
