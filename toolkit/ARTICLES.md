# LinkedIn article playbook

Last research refresh: **2 Dec 2026** (refresh with the monthly hook research).

## Can Buffer publish articles?

**No.** Buffer publishes LinkedIn text, image, video, GIF and document (PDF carousel) posts, but not LinkedIn articles or newsletter editions (Buffer Help Centre, "Using LinkedIn with Buffer"). So every article is delivered as a ready-to-paste package that Vevek publishes himself in LinkedIn's article editor.

## Deliverable (one folder per article: `articles/<YYYY-MM>-<slug>/`)

| File | What |
|---|---|
| `article.md` | Source text: publishing notes in an HTML comment at the top (title, SEO title, SEO description, image placement, word count), then the article |
| `article.html` | The same article rendered for **rich copy-paste**: open in a browser, select all, paste into LinkedIn's editor, and headings, bold, lists and links carry over |
| `cover.png` | 1920×1080 cover (16:9; LinkedIn shows article covers at 1280×720 or larger) |
| `<name>.png` | 1–2 inline images, 1600×900, roughly one every 400–600 words |
| `images.json` | Spec for `python3 toolkit/articles/make_article_images.py articles/<folder>/images.json articles/<folder>` |

Build article.html with Python `markdown` (see the 2026-12-agent-rules folder for the exact script pattern). Send article.md, article.html and all PNGs to Vevek with SendUserFile.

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

## Notification

Always send a PushNotification when the article package is delivered ("This week's LinkedIn article is ready to publish: <title>"), in addition to the SendUserMessage.

## Cadence

One article a week, prepared by the Sunday article run and delivered for Vevek to publish.
