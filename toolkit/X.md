# X (Twitter) playbook: @vevek_pandian

Read `toolkit/VIRAL.md` too: how X ranks posts in 2026 and the pre-publish checklist.

Every LinkedIn post that goes out (morning run and evening run) is also published to X, at the same moment, with the same design. Updated 5 Dec 2026 for X Plus (long posts). Researched December 2026; refresh this file on the first Sunday of each month (weekly review).

## Channel

- Buffer X channel: `6b13b7678541f09ecb520833` (@vevek_pandian), organisation `5b505238cd0a06925135162d`, timezone Asia/Dubai.
- **X Plus subscriber since 5 Dec 2026** (blue checkmark): posts up to **25,000 characters**, Articles, edit, advanced analytics, boosted visibility for verified accounts.
- **Check Buffer sees it first:** call `get_channel` on the X channel. If `metadata.subscriptionType` is still `"None"` (descriptor "X Free Profile"), Buffer will cap posts at 280 characters: post the short version (≤280) and mention in the notification that Vevek should refresh the X channel in Buffer. If a long post is rejected for length, retry once with the short version.
- Publish with `create_post`: `channelId 6b13b7678541f09ecb520833`, `mode shareNow`, `schedulingType automatic`. Confirm with `get_post` that it was sent and capture the X link (`externalLink`).

## What works on X in 2026 (research summary)

- **Replies are the strongest signal**, far above likes; a real back-and-forth is worth far more. The first 30–60 minutes decide most of the reach. Every post ends with a question that's easy to answer.
- **The hook is the strategy.** Readers decide within the first ~90–120 characters. In a long post only the first ~280 characters show before "Show more", so the hook and the stakes must land there.
- **Verified accounts get much more distribution**, and replies from verified accounts rank higher in conversations. Use it: the post is shown more widely, so the hook matters even more.
- **Long single posts now beat threads** for opinion and analysis (dwell time is scored on the whole post). Threads still work for step-by-step lists, but 5–9 posts minimum.
- **Hashtags: 1–2, never more.** Zero is fine for strong posts.
- **No external links in the post.** Links are still downranked. If a source link is genuinely needed, put it in a reply, never the main post.
- **Refresh 6 Dec 2026:** posts are first tested with ~5–15% of followers. A reply is ~27x a like, and an author-answered reply ~150x. Premium gets ~10x the reach per post, and regular accounts mostly stay under ~100 impressions. Weekday mornings are strongest ([Buffer 2026](https://buffer.com/library/twitter-timeline-algorithm/)). Our first 2 days: 4 posts, 22 impressions, 0 replies. Buffer now reads the channel as Premium (`subscriptionType: Premium`, checked 6 Dec), so long posts are fine.
- **Native media helps.** Upload images/video directly. Multi-image posts show as a swipe carousel (up to 20 images).

## What to post, per LinkedIn post

| LinkedIn format | X format (Plus) |
|---|---|
| Text + image card | **Long single post** + the same 1080×1350 card |
| Carousel PDF | **Long single post + all slide PNGs in order (1.png first)** as a swipe carousel. If Buffer rejects more than 4 images, use the cover plus the 3 strongest slides. |
| Video | **Long single post** + the same MP4 (native video; Plus allows longer, 1080p video) |
| Saturday morning (Lab) | **Thread of 6–7 posts** (the one weekly thread, a step-by-step format test), slides spread across the posts |

Same design: reuse the exact image/slides/video already rendered for LinkedIn (design language v2). Never make a separate X design.

## Writing the long single post (600–1,400 characters)

Rewrite the LinkedIn post for X; don't paste it. X readers want it faster and sharper.

```
<Line 1: hook, under 90 characters, a precise number or named company, no question>
<Line 2: the rehook / stakes>
                                  <- everything above must fit in the first ~250 characters (before "Show more")
<2–3 short lines: what happened, with the verified number>

<The Jagged Map take: brilliant at X, stumbles at Y. One clear opinion.>

<3–4 ✅ lines: what leaders/engineers should do>

<Key line>

<Closing question, answerable in one word or a choice (A or B?)>

#JaggedMap #<one topic tag>
```

- Hook workshop: reuse the winning LinkedIn hook, then tighten it for X (shorter, sharper). If an alternative from the top-3 scored candidates is clearly punchier for X, use it.
- Short lines, white space, no walls of text. 600–1,400 characters (count in code). Never over 25,000.
- 1–2 hashtags (on GITEX/UAE posts the event tag or `#UAE` replaces the topic tag).
- GITEX week (7–11 Dec 2026): morning X post = GITEX for the UAE audience (`#GITEX2026 #UAE`); evening X post = the day's most viral non-GITEX AI story. See RUNBOOK "GITEX GLOBAL 2026 week".
- Mentions: plain-text names by default; an @handle only if it was verified from an official profile in search results. Never guess a handle.
- No AI-disclosure line, no Greenfield or past employers, "UAE" never "Abu Dhabi". No "Follow" line in single posts (the card already carries it).
- If Buffer still sees the channel as free, use the short version: hook (2 lines), key line, question, 1–2 hashtags, ≤280 characters.

## Writing the Saturday thread (6–7 posts)

1. **Hook** (stands alone, ≤280 visible): the hook + one line of stakes. Image: slide 1.
2. **What happened**: verified facts and the number.
3. **Why it matters**: the Jagged Map angle (brilliant vs breaks).
4. **The framework / levels**: one level or rule per line. Image: the framework slide.
5. **How to apply it**: 2–3 practical steps.
6. **Close**: key line, the question, "Follow @vevek_pandian for more from Jagged Map", and the 1–2 hashtags (hashtags only here).

In Buffer: set `text` to post 1 and `metadata.twitter.thread` to all items (`{text, assets}`), with post 1's text identical to `text`. Assets use the top-level shape. With Plus each thread post may run past 280 characters, but keep each one tight.

## Engagement routine for Vevek (in every notification, one line)

- Reply to every reply in the first 60 minutes, with a real follow-up (a question or a fact), not "thanks".
- Spend 10 minutes a day replying thoughtfully to 3–5 big AI/tech accounts' fresh posts. Verified replies are boosted, and it is the fastest way to grow a new account.
- Pin the best-performing post of the week to the profile (the weekly review names it).

## Log and report

- In the content-log row, set "Delivered in" to `Buffer LinkedIn + X (single)` or `Buffer LinkedIn + X (thread)` plus the repo path.
- Include the X link next to the LinkedIn link in the SendUserMessage (daily posts send no PushNotification).
- If the X publish fails but LinkedIn succeeded, keep the LinkedIn post, save the X text under `drafts/<date>-x/`, and say so in the notification. Never let X block LinkedIn.

## Sources (Dec 2026)

- Buffer, X algorithm 2026 and links-on-X analysis: https://buffer.com/library/twitter-timeline-algorithm/ , https://buffer.com/resources/links-on-x/
- Threads vs singles: https://www.autotweet.io/x-features/threads , https://reachmore.co/blogs/how-to-promote-x-threads-2026 , https://opentweet.io/blog/x-algorithm-secrets-2026
- X carousels: https://circleboom.com/blog/twitter-carousel/ , https://digitaltrends.com/social-media/x-now-lets-you-share-up-to-20-photos-and-videos-in-a-single-post
- Hooks: https://metadatareactor.com/blog/how-to-go-viral-on-x-twitter-2026/
- Hashtags: https://www.unfollr.com/blog/how-to-use-hashtags-on-x , https://metricool.com/how-many-hashtags-to-use/

## Photos
Use a beautiful, relevant Unsplash human photo whenever one fits (rules in DESIGN_LANGUAGE.md "Photos (Unsplash)"): as the photo_card background, or attached as the first image with the card after it. Never real public figures, no logos.
