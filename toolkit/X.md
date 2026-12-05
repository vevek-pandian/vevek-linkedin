# X (Twitter) playbook: @vevek_pandian

Every LinkedIn post that goes out (morning run and evening run) is also published to X, at the same moment, with the same design. Researched December 2026; refresh this file on the first Sunday of each month (weekly review).

## Channel

- Buffer X channel: `6b13b7678541f09ecb520833` (@vevek_pandian), organisation `5b505238cd0a06925135162d`, timezone Asia/Dubai.
- **Free X account (no Premium): 280 characters per post.** Long-form single posts need Premium, so on this account depth comes from threads.
- Publish with `create_post`: `channelId 6b13b7678541f09ecb520833`, `mode shareNow`, `schedulingType automatic`. Confirm with `get_post` that it was sent and capture the X link (`externalLink`).

## What works on X in 2026 (research summary)

- **Replies are the strongest signal**, far above likes; the first 30–60 minutes decide most of the reach. Every post ends with a question that is easy to answer.
- **The hook is the strategy.** Readers decide within the first ~90–120 characters, so line 1 must land alone.
- **Hashtags: 1–2, never more.** More than two looks spammy and cuts reach; zero is fine for strong posts.
- **No external links. Ever.** Link posts from free accounts get near-zero engagement. No link in the post or in a reply.
- **Native media helps.** Upload images/video directly. Text and image posts lead engagement on X.
- **Threads:** 5–9 posts is the sweet spot; below 4 a thread does worse than a single post. Each post one idea; first post must stand alone; last post is the question + follow call.
- **Format reality for a free account:** single posts for daily rhythm; threads for the deepest story of the day on set days.
- **Image carousels:** X switched multi-image posts from a 2x2 grid to a swipe carousel (iOS from July 2026, rolling out to Android and web), and raised the limit from 4 to 20 images per post (Nov 2026). Swipeable slide posts are a fast-growing format on X, so reuse the LinkedIn carousel slides as-is. Keep the cover slide strong: it's the only slide most people see before swiping.

## What to post, per LinkedIn post

| LinkedIn format | X format |
|---|---|
| Text + image card | **Single post** + the same 1080×1350 card |
| Carousel PDF | **Single post with the slides as a swipeable image carousel.** X can't show PDFs, but since mid-2026 it shows multi-image posts as a horizontal swipe carousel, and since Nov 2026 a post can hold up to 20 images. Attach all the slide PNGs in order (1.png first). If Buffer rejects more than 4 images, retry with 4: the cover plus the 3 strongest data/framework slides. |
| Video | **Single post** + the same MP4 (native video) |
| Wednesday and Saturday morning post (any format) | **Thread of 6 posts** instead of a single post (cover card or slide 1 on post 1, a framework slide on post 4 or 5) |

Same design: reuse the exact image/slides/video already rendered for LinkedIn (design language v2). Never make a separate X design.

## Writing the single post (≤280 characters, count them in code)

```
<Line 1: the LinkedIn hook line 1, tightened, ≤ 90 characters, specific number or named company>
<Line 2: the rehook or the sharpest fact>

<One-line take: the jagged-intelligence key line>

<Closing question, answerable in one word or a choice>
#JaggedIntelligence #<one topic tag>
```

- Rewrite for X; don't truncate the LinkedIn text. Short lines, white space.
- 1–2 hashtags (default `#JaggedIntelligence` + one topic tag; on GITEX/UAE posts the event or `#UAE` tag replaces the topic tag). Never 3+.
- Mentions: only plain-text names of companies/people in the story; @handles only if verified from an official profile in search results. Never guess a handle.
- No "Follow Vevek Pandian" text in single posts (the card already carries it); no AI-disclosure line; no Greenfield or past employers; "UAE", never "Abu Dhabi".
- Validate: `len(text) <= 280` (X counts emoji as 2; avoid emoji except a single ✅ list if needed).

## Writing the thread (6 posts, each ≤280 characters)

1. **Hook** (stands alone): the LinkedIn hook + one line of stakes. Image: the card or carousel slide 1.
2. **What happened**: the verified facts and the number.
3. **Why it matters**: the jagged-intelligence angle (brilliant at X, stumbles at Y).
4. **The framework**: 3 short ✅ lines. Image: the framework slide if there is one.
5. **What to do**: 2–3 practical steps for leaders/engineers.
6. **Close**: the key line, the question, "Follow @vevek_pandian for Jagged Intelligence", and the 1–2 hashtags (hashtags only on the last post).

In Buffer: set `text` to post 1 and `metadata.twitter.thread` to all 6 items (`{text, assets}`), with post 1's text identical to `text`. Assets use the top-level shape.

## Log and report

- In the content-log row, set "Delivered in" to `Buffer LinkedIn + X (single)` or `Buffer LinkedIn + X (thread)` plus the repo path.
- Include the X link next to the LinkedIn link in the SendUserMessage and the PushNotification.
- If the X publish fails but LinkedIn succeeded, keep the LinkedIn post, save the X text under `drafts/<date>-x/`, and say so in the notification. Never let X block LinkedIn.

## Sources (Dec 2026)

- Buffer, X algorithm 2026 and links-on-X analysis: https://buffer.com/library/twitter-timeline-algorithm/ , https://buffer.com/resources/links-on-x/
- Threads vs singles: https://www.autotweet.io/x-features/threads , https://reachmore.co/blogs/how-to-promote-x-threads-2026 , https://opentweet.io/blog/x-algorithm-secrets-2026
- X carousels: https://circleboom.com/blog/twitter-carousel/ , https://digitaltrends.com/social-media/x-now-lets-you-share-up-to-20-photos-and-videos-in-a-single-post
- Hooks: https://metadatareactor.com/blog/how-to-go-viral-on-x-twitter-2026/
- Hashtags: https://www.unfollr.com/blog/how-to-use-hashtags-on-x , https://metricool.com/how-many-hashtags-to-use/
