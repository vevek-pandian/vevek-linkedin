# Hashtags and mentions playbook

Last research refresh: **6 Dec 2026**. Refresh with the monthly hook research (first Monday of each month).

## 1. What the data says

| Finding | Evidence | Source |
|---|---|---|
| **Fewer hashtags do better.** Median likes: 0 tags 32, 1 tag 35, 2 tags 30, 3 tags 23, 4 tags 19, 5 tags 15. Measured against each creator's own average, 1–3 tags show no clear reach effect either way. | 1.2M posts | MagicPost, 2026 |
| Hashtags now act as **topic labels**, not reach engines. Post text and early engagement decide distribution. | Several 2026 algorithm guides | SocialPilot; LinkedIn algorithm write-ups |
| **Tagging helps only when the tagged person or page is genuinely in the story and likely to engage.** Mass-tagging, or a list of names at the end, reads as spam and can cap reach. Keep it to 1–3. | Practitioner guidance (no hard data) | LinkedIn tagging guides, 2026 |
| **Our data, 6 Dec 2026:** among image cards over 5 weeks, the 2-tag card (224 impressions) sat level with 3-tag cards (median 236) and above 4–5-tag cards (141). There is no sign that fewer tags hurt, which agrees with 2026 guides advising 1–3. | Buffer, 26 image cards | logs/weekly/2026-12-06.md; [SocialPilot](https://www.socialpilot.co/?p=694640) |
| Buffer can tag **company pages** (via the page URL in its composer) and **profiles** (via @ search; only people Vevek is connected with). Through the API, a mention needs the exact LinkedIn URN/ID. | Buffer Help Centre | support.buffer.com |

## 2. Hashtag rules

- **2 hashtags by default:** `#JaggedMap` plus **one specific topic tag** that names the story's real subject, e.g. `#AIAgents`, `#AIGovernance`, `#LLMOps`, `#AIinUAE`. Prefer specific over generic (`#AIAgents`, not `#AI` or `#Technology`).
- **Max 3** for UAE or event posts: add `#UAE`, or the event tag (`#GITEX2026`).
- **GITEX week (7–11 Dec 2026):** `#JaggedMap #GITEX2026 #UAE`. Use `#GITEXGLOBAL` instead of `#UAE` when the story is a global company's announcement, and `#ExpandNorthStar` for startup stories.
- Put hashtags on the final line only. Never mid-sentence, never more than 3.
- Per post: research the topic's live tag in 1 search (what the company, event or community actually uses, e.g. the event organiser's own tag) instead of guessing.

## 3. Mention rules

- **Who qualifies:** only a company, organisation or person **named in the story itself** (the company that made the announcement, the lab that published the paper, the official event page). Never tag someone just for their following.
- **How many:** 1–3 per post, woven into the sentence where they appear, with a reason ("G42's announcement shows…"), never as a list at the end.
- **People:** tag a person only if they are publicly quoted in the story **and** Vevek is connected with them. The routine can't check connections, so it never auto-tags people. It lists them under "Suggested tags" in the report for Vevek to add himself.
- **Company pages:** auto-tag through Buffer `metadata.linkedin.annotations` **only** when the page is in the verified registry below (exact numeric organisation ID, vanity name and page URL). Otherwise write the name in plain text and list the page under "Suggested tags" in the report.
- **Never guess an ID or vanity name.** A wrong mention tags the wrong page, which is worse than no tag.

## 4. Verified mentions registry

Add a page here only when its numeric organisation ID has been confirmed (e.g. Vevek provides it from the page's admin or `linkedin.com/company/<id>` URL, or a reliable source shows the URN). Format for Buffer: `{"id": "<numeric>", "entity": "urn:li:organization:<numeric>", "vanityName": "<vanity>", "localizedName": "<Display Name>", "link": "https://www.linkedin.com/company/<vanity>/", "start": <index of the name in the text>, "length": <length of the name>}`.

| Display name | Vanity name | Organisation ID | Verified by / date |
|---|---|---|---|
| *(none verified yet)* | | | |

## 5. Report format

Every run's report includes:
```
Suggested tags (add on LinkedIn if you want them):
- G42 (company page): named in the post
- <Person name> (profile): quoted in the story; tag only if you're connected
```
