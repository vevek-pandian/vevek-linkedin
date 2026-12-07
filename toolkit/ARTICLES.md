# LinkedIn article playbook

Last research refresh: **2 Dec 2026** (refresh with the monthly hook research).

## Can Buffer publish articles?

**No.** Buffer publishes LinkedIn text, image, video, GIF and document (PDF carousel) posts, but not LinkedIn articles or newsletter editions (Buffer Help Centre, "Using LinkedIn with Buffer"). So every article is delivered as a ready-to-paste package that Vevek publishes himself in LinkedIn's article editor.

## Deliverable (one folder per article: `articles/<YYYY-MM>-<slug>/`)

| File | What |
|---|---|
| `article.md` | **The main deliverable, ready to copy and paste.** Publishing notes in an HTML comment at the top (title, subtitle, SEO title, SEO description, image placement with captions, word count), then the article in clean Markdown |
| `article.html` | The same article rendered for **rich copy-paste**: open in a browser, select all, paste into LinkedIn's editor, and headings, bold, lists and links carry over |
| `cover.jpg` | 1920×1080 cover: a beautiful HD **Unsplash photo of people** in the article's situation, never a generated graphic (`python3 toolkit/articles/fetch_photo.py <url> <folder>/cover.jpg cover`) |
| `photo-1.jpg`, `photo-2.jpg` | 2 more Unsplash human photos, 1600×900 (`fetch_photo.py <url> <out> inline`) |
| `<name>.png` | 1–2 Jagged Map graphics, 1600×900, for numbers or a framework only |
| `images.json` | Spec for `python3 toolkit/articles/make_article_images.py articles/<folder>/images.json articles/<folder>` |

Build article.html with Python `markdown` (see the 2026-12-agent-rules folder for the exact script pattern). Send article.md, article.html and all images to Vevek with SendUserFile.

## Best practices (2026)

- **Length:** 1,200–1,800 words (5–8 minutes). Sources agree on 1,000–2,000; under 500 should be a post instead.
- **Title:** under 70 characters (LinkedIn truncates near 100), containing the main keyword, written with the HOOKS.md rules: specific, tension, no question.
- **Opening:** hook the reader in the first 40–60 words with a concrete scene or number, then give a **one-sentence plain definition** of the topic (AI search engines lift these).
- **Structure:** an H2 every 200–300 words, paragraphs of 2–4 sentences, bold key lines, one framework the reader can save, and a practical plan (e.g. "30-day plan").
- **Jagged Intelligence angle:** where AI is brilliant vs where it stumbles, plus one clear expert opinion. Never invent personal anecdotes, meetings, or "teams I've worked with".
- **UAE angle** where genuine.
- **Links are fine inside articles** (no feed penalty there): cite primary sources in a Sources list at the end.
- **SEO:** set the SEO title and description in LinkedIn's publishing settings. Google usually indexes articles within 1–2 days.
- **Close:** a one-line, specific question, plus "Follow Vevek Pandian for more from Jagged Map…".
- **Distribution:** articles reach far fewer people in the feed than posts (around 5x less, per 2026 vendor data), so (a) publish it as a **newsletter edition** where possible, because subscribers get a notification and an email, and (b) let the next few daily posts tease one idea from it, without links.
- **Accuracy:** every fact verified from a primary source or two reputable outlets; exact quotes only.

## Learnings from Medium (from 6 Dec 2026; same rules as medium/MEDIUM_PLAYBOOK.md)

- **Human, in Vevek's voice:** first person, calm, confident, a bit wry; short sentences mixed with longer ones; one clear opinion. It must read like a person wrote it. Strip every AI tell ("delve", "unlock", "in today's fast-paced world", "it's important to note", "game-changer", perfectly parallel groups of three, same-length paragraphs, template-sounding headers, piles of colons and em dashes, summaries that repeat the section). Never invent personal anecdotes.
- **Simple, not technical:** a CFO or marketing director must follow every sentence. No code, no unexplained acronyms, no jargon. One everyday metaphor carries the main idea.
- **The four legs:** a clear position in the title, recent news (last 30 days) as proof, named people, companies and numbers, and something useful to take away.
- **Titles that make people open it:** specific beats curious. Patterns: "I did X. Y happened.", "Big thing happened. Here's the catch.", "Stop X. Start Y.", "We do X now. We just want Y." A one-line subtitle with the twist ("Usage went up. Trust went down.").
- **Shape:** an opening scene or surprising fact in 3–4 very short lines; 4–6 sections with short punchy headers (2–4 words); a "But what about…" section answering the 2–3 strongest objections fairly; 3–4 plain-English rules or one "Monday test"; a short Conclusion, two or three punchy closing lines, then one specific question.
- **3 pull quotes:** the most shareable lines, as bold block quotes (`> **…**`), that work out of context.
- **Images (5–6):** the Unsplash photo cover, 2 Unsplash human photos at two moments in the story, 1–2 Jagged Map graphics. Unsplash rules: the Unsplash connector only (search_photos with landscape, free photos only; call download_asset for every photo used), warm natural unposed-looking photos of real-looking people, no logos or readable brands, never real public figures. Every image gets a written caption: a one-line takeaway, then "Photo by <name> on Unsplash" for photos or the source for graphics. Put each image's placement and caption in the publishing notes and as an italic line under the image placeholder in article.md.
- Backup for the inline photos: Pixabay (`PIXABAY_KEY=... python3 toolkit/pixabay.py get <id> <out.jpg>`, then `fetch_photo.py <out.jpg> ... inline` is not needed: crop with fetch_photo only for Unsplash URLs; for Pixabay files, open and crop to 1600x900 with PIL). Keep the cover on Unsplash (HD). Caption: "Photo by <name> on Pixabay".
- Use Unsplash, Pixabay and any website automatically; never ask Vevek first.

## Notification

Always notify Vevek when article.md is ready: send the files with SendUserFile, a SendUserMessage, and a PushNotification starting with the clear title: `LinkedIn article ready to copy and paste: "<article title>"`, then the subtitle.

## Cadence

One article a week, prepared by the Sunday article run and delivered for Vevek to publish.
