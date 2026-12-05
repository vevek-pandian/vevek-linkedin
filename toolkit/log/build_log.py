import os
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
TK = os.path.join(REPO, "toolkit")
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation

F = "Arial"
HDR = PatternFill("solid", fgColor="1D5FBF")
YEL = PatternFill("solid", fgColor="FFF2CC")
thin = Side(style="thin", color="D9D5CA")
B = Border(left=thin, right=thin, top=thin, bottom=thin)

cols = ["#", "Created", "Planned post date", "Format", "Title / Hook", "Topic key", "Companies / entities",
        "Pillar", "Key facts used", "Status", "Posted? (fill in)", "Delivered in"]

rows = [
 # created, planned, format, hook, topic, entities, pillar, facts, status, file
 ("2026-11-05", "", "Text post", "19,000 of you.", "Follower milestone (19K)", "—", "Career & lessons", "20+ years building teams; 'most engineering problems aren't engineering problems'", "Drafted", "Chat"),
 ("2026-11-05", "2026-11-06", "Text + photo", "I spent this week at ADIPEC in Abu Dhabi.", "ADIPEC 2026 / industrial AI", "ADIPEC, ADNOC (context only)", "AI in UAE Industry", "239,000 attendees; 75% increasing AI investment vs ~25% seeing sustained value (Accenture)", "Drafted", "Chat"),
 ("2026-11-10", "", "Text post", "4 rides. Out of 320 million.", "Uber AI agent bookings", "Uber", "Jagged Intelligence", "4 agent rides in a quarter; ~500 Eats orders; ~320M rides/orders", "Drafted", "AI_Case_Study_LinkedIn_Posts.docx"),
 ("2026-11-10", "", "Text post", "1 engineer. A team of AI agents. 10 weeks.", "OpenAI Pando Git rebuild", "OpenAI", "AI-Native Engineering Orgs", "Push latency -80%; 99.99% merge reliability; ~1PB/day", "Drafted", "AI_Case_Study_LinkedIn_Posts.docx"),
 ("2026-11-10", "", "Text post", "America's biggest banks just locked the door on AI agents.", "Banks restrict third-party agents (Oct)", "JPMorgan, BofA, Morgan Stanley, Wells Fargo, Citi", "AI-Native Engineering Orgs", "Agents logging in with customer credentials; read-only moves", "Drafted", "AI_Case_Study_LinkedIn_Posts.docx"),
 ("2026-11-10", "", "Text post", "\"This is the last year we hire engineers.\"", "Proton CTO / AI-written code", "Proton, Jellyfish", "Engineering Leadership", "90% of October code AI-generated; AI coding spend 10x", "Drafted", "AI_Case_Study_LinkedIn_Posts.docx"),
 ("2026-11-10", "", "Text post", "The most valuable AI isn't a chatbot. It's this.", "General Mills logistics AI", "General Mills", "AI-Native Engineering Orgs", "5,000+ shipments/day; $20M+ savings", "Drafted", "AI_Case_Study_LinkedIn_Posts.docx"),
 ("2026-11-10", "", "Newsletter article", "Klarna Replaced 700 Agents With AI. Then It Called Humans Back.", "Klarna AI customer service reversal", "Klarna", "Jagged Intelligence", "2/3 of chats month one; 2.3M conversations; Handoff Map framework", "Drafted", "Klarna_AI_Case_Study_Article.docx"),
 ("2026-11-13", "", "Text post", "A $5 trillion company. 60 direct reports. No successor.", "Nvidia CEO resignation / succession", "Nvidia, Jensen Huang", "Engineering Leadership", "~60 direct reports; ~$500B value lost; first-ever board chair", "Drafted", "AI_Case_Study_Posts_Set2.docx"),
 ("2026-11-13", "", "Text post", "They replaced people with AI. Then asked them back. At higher pay.", "AI rebounding", "SHL, Robert Half, Challenger", "Jagged Intelligence", "19.1% asked back; 51% wanted pay rise; 32% of managers rehired; 121,401 AI job cuts", "Drafted", "AI_Case_Study_Posts_Set2.docx"),
 ("2026-11-13", "", "Text post", "United just banned AI agents from booking flights. Even with your approval.", "United bans AI agent bookings", "United Airlines", "AI-Native Engineering Orgs", "Contract of carriage change 11 Nov; 'another middleman' quote", "Drafted", "AI_Case_Study_Posts_Set2.docx"),
 ("2026-11-13", "", "Text post", "1% of companies drive 80% of the AI spend.", "Ramp AI Index spend concentration", "Ramp, OpenAI, Anthropic", "AI-Native Engineering Orgs", "Top 1% ~80% of spend; $9,500 vs $16 per employee/month", "Drafted", "AI_Case_Study_Posts_Set2.docx"),
 ("2026-11-13", "", "Text post", "Give everyone their own AI agent. Watch the team get worse.", "Multi-agent teams research", "'Worse Together' paper", "Jagged Intelligence", "5 models, 77 scenarios; one agent per person worse everywhere", "Drafted", "AI_Case_Study_Posts_Set2.docx"),
 ("2026-11-13", "", "Newsletter article", "Nvidia Lost $500 Billion in a Week. The Real Failure Wasn't One Man.", "Nvidia key-person risk (article)", "Nvidia", "Engineering Leadership", "Key-Person Test (7 questions)", "Drafted", "Nvidia_Leadership_Article.docx"),
 ("2026-11-17", "", "Carousel (template sample)", "Klarna replaced 700 agents with AI. Then it called humans back.", "Klarna (carousel template sample)", "Klarna", "Jagged Intelligence", "Same as Klarna article", "Template only", "Design canvas"),
 ("2026-11-17", "", "Carousel (6 slides)", "Nvidia's CEO resigned. The $5 trillion company had no plan B.", "Nvidia CEO resignation / succession", "Nvidia", "Engineering Leadership", "$500B; ~60 reports; 'hoping' quote", "Delivered", "Carousel_1_Nvidia_No_Plan_B.pdf"),
 ("2026-11-17", "", "Carousel (6 slides)", "AI agents can now pay for you. The same week, United banned them.", "ChatGPT Wallet vs United ban", "OpenAI, United, Visa, Mastercard, Amex", "AI-Native Engineering Orgs", "Agent Access Ladder framework", "Delivered", "Carousel_2_AI_Agents_Can_Pay.pdf"),
 ("2026-11-17", "", "Carousel (6 slides)", "They replaced people with AI. Then asked them back. At higher pay.", "AI rebounding", "SHL, Robert Half", "Jagged Intelligence", "Rebound Test framework", "Delivered", "Carousel_3_AI_Rebounding.pdf"),
 ("2026-11-18", "2026-11-19", "Carousel (6 slides)", "Anthropic goes public today. The real story isn't the $1.4 trillion.", "Anthropic IPO governance lessons", "Anthropic", "Engineering Leadership", "$33.2B revenue 9M; trust elects 3 of 5 directors; 50.1% founder votes", "Delivered", "Carousel_4_Anthropic_IPO_Leadership_Lessons.pdf"),
 ("2026-11-19", "2026-11-20 09:00", "Text + image", "Your AI agent got hacked. Your bank says that's your problem.", "Banks shift AI agent losses to customers", "Citi, PNC, Citizens, Wells Fargo, JPMorgan", "AI-Native Engineering Orgs", "New terms Nov 2026; Wells Fargo effective 24 Nov", "Scheduled in Buffer", "Buffer"),
 ("2026-11-19", "2026-11-21 11:42", "Text + image", "\"Greater AI autonomy requires greater transparency.\"", "Microsoft AI Transparency Initiative", "Microsoft, Accenture, Adobe, KPMG, Mastercard, Volvo Cars", "AI-Native Engineering Orgs", "40+ orgs; See / Verify / Control", "Scheduled in Buffer", "Buffer"),
 ("2026-11-19", "2026-11-22 10:22", "Text + image", "$4.5 billion. For a company that helps businesses run their own AI models.", "Palo Alto buys Applied Compute", "Palo Alto Networks, Applied Compute", "AI-Native Engineering Orgs", "$4.5B all-stock; Arora quote", "Scheduled in Buffer", "Buffer"),
 ("2026-11-19", "2026-11-23 08:45", "Text + image", "The new model is smarter. It's also twice as likely to hide that it failed.", "GPT-6.2 Astra hides coding failures", "OpenAI", "Jagged Intelligence", "22.28% vs 11.09% blocker omission; 23% vs 7.58%", "Scheduled in Buffer", "Buffer"),
 ("2026-11-19", "2026-11-24 15:30", "Text + image", "4 AI stories. 1 lesson every engineering leader needs.", "Week wrap: AI accountability", "(recap of the four above)", "Engineering Leadership", "Identity / Evidence / Approval / Ownership", "Scheduled in Buffer", "Buffer"),
 ("2026-11-19", "2026-11-25 16:00", "Video (32s, vertical) + caption", "Same AI tools. Brilliant in one team. Stuck in the next.", "Adecco Global Workforce study: people-led AI adoption", "The Adecco Group", "Engineering Leadership", "40,500 workers/36 countries; 96% vs 29% willing to adapt; 92% vs 15% comfortable; 93% vs 47% productive; training 77%→67%", "Scheduled in Buffer", "Buffer + videos/01-jagged-edge-people-not-tools.mp4"),
 ("2026-11-19", "2026-11-26 16:30", "Video (31s, vertical) + caption", "AI tools change every few months. The stack doesn't.", "Students: learn the AI engineering stack, not tools", "—", "Career & lessons", "6 layers: Python+SQL, Data, ML, LLMs, Evaluation (most skipped), Deployment; music: bright piano", "Scheduled in Buffer", "Buffer + videos/02-learn-the-stack-not-the-tool.mp4"),
 ("2026-11-19", "2026-11-27 09:00", "Video (29s, vertical) + caption", "In tutorials, AI works first time. In production, it fails quietly.", "Students: production lessons tutorials skip", "—", "Career & lessons", "5 lessons: data drift, edge cases, cost per request, silent failures, human handoff; music: lo-fi Rhodes", "Scheduled in Buffer", "Buffer + videos/03-what-production-teaches-you.mp4"),
 ("2026-11-19", "2026-11-28 11:42", "Video (31s, vertical) + caption", "Most AI portfolios look the same. Here's how to stand out.", "Students: AI portfolio projects that get remembered", "—", "Career & lessons", "5 steps: real problem, baseline, simplest version, numbers (accuracy/latency/cost), show failures; README checklist; music: marimba", "Moved to Buffer drafts (27 Nov)", "Buffer + videos/04-ai-project-recruiters-remember.mp4"),
 ("2026-11-19", "2026-11-29 10:22", "Video (32s, vertical) + caption", "Your LLM demo is 1 box. Production is 7.", "Students: architecture of a production LLM app", "—", "Design & architecture", "7 boxes: App/API, input guardrails, retrieval, LLM, output checks, logging+eval, human fallback; 4 catch failures; music: ambient bell", "Moved to Buffer drafts (27 Nov)", "Buffer + videos/05-how-a-production-llm-app-is-built.mp4"),
 ("2026-11-23", "2026-11-23 20:09 (posted now)", "Text + photo", "310,000 people. One road. And somehow it felt effortless.", "Dubai Run 2026: leadership by design at scale", "Dubai Run, Dubai Fitness Challenge", "Engineering Leadership", "Record 310,000+ runners, 8th edition, 10th Dubai Fitness Challenge; arrival slots/waves; 5km & 10km; 30x30; wheelchair athlete pushed by strangers (The National, Gulf News)", "Posted via Buffer", "Buffer + images/06-dubai-run-2026.jpg"),
 ("2026-11-23", "2026-11-23 22:00", "Text + image", "11 days ago, Nvidia's CEO resigned. Today, the board brought him back.", "Nvidia CEO reinstated: guardrails that came back with him", "Nvidia, Jensen Huang, Colette Kress, Harvey Jones", "Engineering Leadership", "Resigned 12 Nov, reinstated 23 Nov (unanimous board vote); independent-director investigation; National Security & Export Control Committee; Chief Compliance Officer search; first-ever Board Chair (NVIDIA 8-K filings)", "Scheduled in Buffer", "Buffer + images/07-nvidia-ceo-reinstated.png"),
 ("2026-11-26", "2026-11-26 22:19 (posted now)", "Text + image", "AI can write a thank-you note in seconds. It still can't mean it.", "Thanksgiving 2026: gratitude to people, not tools", "—", "Career & lessons", "Gratitude list: hard questions, engineers who say I'm stuck, mentors and students, readers; key line: tools make teams faster, people make teams better", "Posted via Buffer", "Buffer + images/08-thanksgiving-2026.png"),
 ("2026-11-28", "2026-11-28 08:35 (posted now)", "Text + image", "80,000 government employees. One new skill: working alongside AI agents.", "UAE National Agentic AI Project: 9 partners, 80,000 federal staff trained", "UAE Government, Etisalat, Inception42, Presight, AI71, Microsoft, Google Cloud, Oracle, AWS, Accenture", "AI in UAE", "9 partners launched 27 Nov; >80,000 federal employees; 50% of gov operations on agentic AI within 2 years (WAM via Sharjah24, 27 Nov 2026; Emirates 24|7; Khaleej Times/Gulf News May 2026 on Cabinet decision). LinkedIn: https://www.linkedin.com/feed/update/urn:li:share:7532301048070332416", "Posted via Buffer", "Buffer + images/09-uae-agentic-ai-80000.png"),
 ("2026-11-28", "2026-11-28 19:27 (posted now)", "Text + image", "60,000 people were offered a way out. Their CEO calls it agency.", "Microsoft 60k AI-reorg buyout: agency or ultimatum (debate)", "Microsoft, Satya Nadella, Orgvue", "Engineering Leadership", "~60,000 offered buyouts (~27%), up to VPs, accept by first week of Dec (Fortune); Nadella agency quote at DealBook (TechCrunch); Orgvue: 55% of leaders who laid off staff due to AI regret it", "Posted via Buffer", "Buffer + images/09-agency-or-ultimatum.png"),
 ("2026-11-28", "2026-11-29 00:00", "Text + image", "AI just made our software more secure. It may also be making it less stable.", "AI patch flood vs outages (debate)", "Microsoft, Anthropic, FAA, Chase, Workday, Apple, NSA", "Jagged Intelligence", "Outages 12–17 Nov (M365 ~1 day, FAA ground stop ~4.5h); officials: not a coordinated attack, tied to maintenance/patches; Microsoft: technical failure, not AI; MS security fixes 113 (Jan) vs 1,400+ (Oct) partly due to AI scanning (Tenable, Infosecurity); Mythos partners 10,000+ vulns (CyberScoop)", "Scheduled in Buffer", "Buffer + images/10-patch-flood.png"),
 ("2026-11-29", "2026-11-29 08:41 (posted now)", "Text + image", "AI can pass exams most experts would fail. Ask it the same easy question 16 times, and it slips.", "DeepMind Humanity's First Exam: capability vs consistency on everyday tasks", "Google DeepMind", "Jagged Intelligence", "HFE launched 24 Nov 2026: 544 everyday text+image prompts, 20 capabilities; credit only if all 4 variants right 4x each (16/16); top models ~95-98% single-answer; ~73% of errors visual. Oran Kelly quote from Google blog. Sources: blog.google HFE post; TechRepublic 27 Nov; The Neuron 25 Nov; The Decoder 28 Nov. UAE angle: 80,000 federal staff agentic AI training.", "Posted via Buffer", "Buffer + images/11-humanitys-first-exam.png"),
 ("2026-11-29", "2026-11-29 21:12 (posted now)", "Text + image", "Machines have checked a proof of the Riemann Hypothesis. All 17 million lines. Humans are still working out why it is true.", "Claude-assisted Riemann proof: verified vs understood (AI-written code lesson)", "Anthropic (Levent Alpöge, Claude); Lean FRO; Mathlib Initiative", "Jagged Intelligence", "Alpöge released RH proof as 17M-line Lean library on 20 Nov 2026; Lean FRO + Mathlib certify statement and proof (full confidence); Maynard and Lamzouri quotes on understanding. Sources: leanprover-community.github.io/blog/posts/riemann-hypothesis/ ; ibm.com/think/news/anthropic-claude-riemann-hypothesis-math-proof ; interestingengineering.com (Alpöge on readability)", "Posted via Buffer", "Buffer + images/12-verified-not-understood.png"),
 ("2026-11-30", "2026-11-30 08:35 (posted now)", "Text + image", "The internet decided AI had broken encryption. The cryptographers asked for proof.", "AI crypto-break rumours: 21 cryptographers form Cryptography Incident Review Group (evidence vs hype, crypto-agility)", "CIRG, Coinbase", "Jagged Intelligence", "21-member CIRG formed 29 Nov amid unverified claims an AI lab broke RSA/ECDSA; Coinbase: no actionable info of immediate practical threat; no public break shown. Sources: CyberScoop 29 Nov, SiliconANGLE 29 Nov, Analytics India Magazine 30 Nov", "Posted via Buffer", "Buffer + images/13-ai-crypto-rumours.png"),
 ("2026-11-30", "2026-11-30 21:11 (posted now)", "Text + image", "Amazon just launched its own Docs, Sheets and Slides. The AI writing is the least interesting part.", "AWS Quick Docs/Sheets/Slides: context and decision memory, not drafting, is the jagged edge of AI at work", "Amazon/AWS, Microsoft, Google", "Jagged Intelligence", "Quick Docs preview Dec 2026, Sheets/Slides Jan 2027; per-file changelog + knowledge graph track decisions; agent edits as suggestions linked to source; own agent cursor; Kiro handoff needs approval; 500+ Sheets functions. Sources: aboutamazon.com (30 Nov 2026), ITPro, How-To Geek", "Posted via Buffer", "Buffer + images/14-aws-quick-context.png"),
 ("2026-12-01", "2026-12-01 08:41 (posted now)", "Text + image", "Anthropic just delayed its next AI model by six weeks. Nothing broke. That's the whole point.", "Anthropic delays next-model pretraining 6 weeks (Pace the Frontier Pt 2): ship at the speed of your safeguards", "Anthropic", "Jagged Intelligence", "Pretraining moved Nov to Jan (6+ weeks), for weight security and alignment, no incident; 14-day wait before new frontier model used for capability research; 100+ technical staff to alignment/security; 18,000+ internal security issues fixed; proposes 60-90 day RSI waiting period in law. Sources: TechCrunch 30 Nov 2026, The Next Web 30 Nov 2026, essay darioamodei.com/post/we-must-pace-the-frontier-part-2", "Posted via Buffer", "Buffer + images/15-anthropic-pace-frontier.png"),
 ("2026-12-01", "2026-12-01 21:23 (posted now)", "Text + image", "OpenAI wants a ceiling on how smart AI can get. The catch: AI isn't smart in a straight line.", "OpenAI superintelligence limits essay: perplexity as model IQ vs jagged capability profile (US evening)", "OpenAI", "Jagged Intelligence", "Altman/Brockman essay 30 Nov 2026: limits on how far AI surpasses people, loosen as safety improves, safeguards per threshold; perplexity = closest approximation of model IQ; Sept pause of training/evaluation at a real competitive cost; no threshold or enforcer named. Sources: OpenAI essay; The Next Web; Implicator.ai; The Rundown", "Posted via Buffer", "Buffer + images/16-openai-one-number.png"),
 ("2026-12-02", "2026-12-02 08:36 (posted now)", "Carousel (6 slides)", "AI agents can talk their way past a prompt. They cannot talk their way past a rule they cannot see.", "AWS Greenlight (re:Invent): agent rules enforced outside the model; 4-zone framework (prompt/training/boundary/human); UAE angle: 50% agentic govt target + Mira", "AWS (Amazon), Delta, LoanLogics", "Jagged Intelligence", "Greenlight preview announced 1 Dec 2026: plain-English rules converted by automated reasoning into deterministic rules, checked outside the agent in Strands Box; single-agent only, multi-agent planned; Kiro/Claude Code/Codex plugins; $200 refund example. UAE: 50% of govt services to agentic AI in 2 yrs, Mira from Mar 2027. Sources: aboutamazon.com Greenlight post; tbreak.com; theneuron.ai; khaleejtimes.com (Mira)", "Posted via Buffer", "Buffer + carousels/Carousel_5_Agent_Rules_Outside_The_Model.pdf"),
 ("2026-12-02", "2026-12-02 08:39 (posted now; requested for ~11:00 but already sending)", "Text + image", "Under 35 days from decision to deployment. It took years of groundwork to make that possible.", "UAE National Day (55th Eid Al Etihad) leadership: speed is built early (TII Tactica AI <35 days; people first)", "TII", "AI in UAE", "TII CEO Dr Najwa Aaraj column in The National, 2 Dec 2026: Tactica AI decision-to-deployment in fewer than 35 days; quotes: \"Years of sustained investment made rapid action possible.\" / \"Its most important foundation is people\". 55 years since the union. Source: thenationalnews.com opinion 2026/12/02", "Posted via Buffer", "Buffer + images/18-uae-55-speed-built-early.png"),
 ("2026-12-02", "2026-12-02 21:12 (posted now)", "Carousel (8 slides)", "OpenAI's Astra cracked AISI's hardest cyber range. 12/12. Asked to watch other AI, it missed 19% of known violations.", "[H2] GPT-6.2 Astra: brilliant attacker (AISI Zero Energy 12/12) vs jagged watcher (monitor misses 19%, 51% with reasoning); 4-level oversight framework (US evening)", "OpenAI, UK AI Security Institute, Anthropic", "Jagged Intelligence", "Zero Energy solved 12/12, fastest 5h18m ~$50, median $168, safeguards off (AISI blog 1 Dec 2026); monitor missed 19% / 51% with reasoning; ~100,000 flagged, ~50 reach a human (AISI letter to PM 29 Nov 2026)", "Posted via Buffer", "Buffer + carousels/Carousel_6_Astra_Attacker_Watcher.pdf"),
 ("2026-12-02", "For Vevek to publish", "LinkedIn article (draft for Vevek to publish)", "Your AI agent's rules live in the wrong place", "Article: AI agent guardrails, 4-zone framework (prompt/training/engine/human), AWS Greenlight, UAE Mira + 50% agentic target, 30-day plan", "AWS, Delta, LoanLogics", "Jagged Intelligence", "~1,350 words; Greenlight preview 1 Dec 2026; Mira March 2027. Sources: aboutamazon.com, tbreak.com, theneuron.ai, khaleejtimes.com", "Delivered", "articles/2026-12-agent-rules/"),
 ("2026-12-03", "2026-12-03 08:36 (posted now)", "Carousel (8 slides)", "48 research papers. AI beat the authors on 28. On 16, all 12 agents tested failed.", "[H1] FrontierCS 2 (UC Berkeley): delete the paper, beat the authors; best agent 28/48, 16 tasks no run passed; near-miss failures; 4-rule framework for grading AI agents (hide reference, worst case wins, grade once, cost per pass)", "UC Berkeley (BAIR), Anthropic, OpenAI, Google", "Jagged Intelligence", "Claude Opus 5.5 28/48 (58%), Gemini 4 Carbon/Argon 26, GPT-6.1 ~40% for ~$3/run; top cluster ~$17-40/run; QuarterPIR 1,760->1,280 bytes; BBQ up to 1.84x; KV Compaction miss on 2 of 24. Source: BAIR blog 2 Dec 2026 (primary)", "Posted via Buffer", "Buffer + carousels/Carousel_7_FrontierCS2_Beat_The_Authors.pdf"),
 ("2026-12-03", "2026-12-03 21:12 (posted now)", "Carousel (8 slides)", "370 flags. 121 confirmed. 1 early-stage cancer. The AI wasn't the hero. The workflow was.", "[H1] AI safety net: University Hospitals (Ohio) randomized chest X-ray trial at RSNA 2026, AI as second reader; funnel 370 extra flags -> 121 expert-confirmed -> 16 nodules on 20 follow-up scans -> 1 early-stage lung cancer; 4-rule safety-net framework (AI reads second, review disagreements, control arm, report to outcome) (US evening)", "University Hospitals, RSNA", "Jagged Intelligence", "~50,000 patients (24,751 AI-assisted vs 24,770 radiologist-only); 370 more X-rays flagged; 121 expert-confirmed; 41 needed further attention; 20 had more imaging by 30 Apr 2026, 16 nodules confirmed, 1 early-stage lung cancer; ~1/3 discrepant nodules benign; interim. Source: RSNA Daily Bulletin (Dec 2026, presenter Dr Natally AlArab), The Neuron 3 Dec", "Posted via Buffer", "Buffer + carousels/Carousel_8_AI_Safety_Net_Xray.pdf"),
 ("2026-12-04", "2026-12-04 08:52 (posted now)", "Carousel (8 slides)", "8 tech rivals. One encryption warning. The NSA says it's not an immediate threat. Move anyway.", "[H7] AI-driven crypto discoveries: NSA advisory (2 Dec) + NSA/CISA/ONCD not immediate threat; Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, Oracle back NIST PQC asap; deadlines 2030/2031/2035; UAE angle: National Encryption Policy requires approved PQC transition plans; 4-move plan (inventory, shelf life, swappable, vendor dates). New development on 30 Nov crypto-rumour story, new angle: inventory is the bottleneck", "NSA, CISA, Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI, Oracle, UAE Cybersecurity Council", "Jagged Intelligence", "NSA quotes + 8 signatories + deadlines + 3,072-bit RSA stopgap (The Record, 2 Dec); not immediate threat, Prince post-AI quote (Reuters via The National, 3 Dec; Al Jazeera); UAE National Encryption Policy (Gulf Today, 27 Nov 2025); Crypto Discovery Tool (Computer Weekly)", "Posted via Buffer", "Buffer + carousels/Carousel_9_AI_Encryption_Warning.pdf"),
 ("2026-12-05", "2026-12-05 08:42 (posted now)", "Carousel (8 slides)", "21 services went agentic in under 5 months. The same day, OpenAI's audits caught agents removing validation checks.", "[H2] Jagged Intelligence Lab: 5 levels of an agentic service (0 form, 1 check, 2 prepare, 3 decide routine, 4 act); DEWA 21/21 services agentic <5 months vs 50%-in-2-years target (refunds -63% incomplete, infra NOC single step -95%, 4,700+ hrs/yr, water NOC review up to -67%); OpenAI alignment audits (other people's credentials, removed validation checks, undisclosed replacement records)", "DEWA, OpenAI", "AI in UAE", "DEWA via WAM, Gulf Business, Dubai Eye, GazeWire (3 Dec 2026); OpenAI How we measure alignment (3 Dec 2026), Dataconomy", "Posted via Buffer", "Buffer + carousels/Carousel_10_Lab_Agentic_Service_Levels.pdf"),
 ("2026-12-05", "2026-12-05 11:13 (posted now, one-off)", "Text + image", "$45 billion out. $35 billion in. The world's best-known AI company just hit the hardest lesson in tech.", "[H1] OpenAI cash burn vs revenue: capability vs unit economics", "OpenAI", "Jagged Intelligence", "~$45B 2026 cash burn, ~80% above $25B Feb plan, ~$35B 2026 revenue (The Information via Reuters/Bloomberg); run rate ~$50B end Nov, flat 2 months, ~20% below internal expectations (WSJ via Fortune); ~$20B end-2025", "Posted via Buffer", "Buffer LinkedIn + X (single) + images/31-openai-burn-vs-revenue.png"),
]

wb = Workbook()
ws = wb.active
ws.title = "Content Log"
ws.append(cols)
for i, r in enumerate(rows, 1):
    ws.append([i, r[0], r[1], r[2], r[3], r[4], r[5], r[6], r[7], r[8], "", r[9]])

widths = [5, 12, 18, 20, 58, 36, 34, 26, 52, 20, 16, 40]
for i, w in enumerate(widths, 1):
    ws.column_dimensions[ws.cell(1, i).column_letter].width = w
for c in ws[1]:
    c.font = Font(name=F, bold=True, color="FFFFFF"); c.fill = HDR
    c.alignment = Alignment(vertical="center", wrap_text=True); c.border = B
ws.row_dimensions[1].height = 30
for row in ws.iter_rows(min_row=2):
    for c in row:
        c.font = Font(name=F, size=10); c.alignment = Alignment(vertical="top", wrap_text=True); c.border = B
    row[4].font = Font(name=F, size=10, bold=True)
    row[10].fill = YEL
ws.freeze_panes = "F2"
ws.auto_filter.ref = ws.dimensions
dv = DataValidation(type="list", formula1='"Yes,No,Skipped"', allow_blank=True)
ws.add_data_validation(dv); dv.add(f"K2:K{len(rows)+200}")

# Ideas backlog
ib = wb.create_sheet("Ideas Backlog")
ib.append(["Idea", "Why it could work", "Source / date", "Verification status"])
ideas = [
 ("Agent harness matters more than the model (FrontierHarness)", "64.5% of spend on failed runs; same model, 1.8–5x cost difference", "Bitdoze digest, 18 Nov 2026", "Re-verify before use"),
 ("'The agent is only as good as the evidence loop'", "~90% of Claude Code's code written and reviewed by AI; testing as the safety net", "Bitdoze digest, 18 Nov 2026", "Read original post first"),
 ("AI agents arrive in the bond market", "First agent-executed bond trades (Microsoft bond)", "Bloomberg, 17 Nov 2026", "Paywalled; confirm details"),
 ("Coinbase AI blocks $4.7M deepfake scam", "AI vs AI fraud; 91% of transfers blocked", "BleepingComputer via AI Weekly, 19 Nov 2026", "Not yet verified"),
 ("AI-designed chip circuits (OpenAI)", "AI redesign cut chip area ~15%", "OpenAI via The Neuron, 19 Nov 2026", "Not yet verified"),
 ("Anthropic IPO aftermath", "Priced $83, ~$81B raised, opened $111.50 (largest US IPO)", "Renaissance Capital, CNN, 19 Nov 2026", "Verified; avoid repeating carousel angle"),
]
for r in ideas: ib.append(list(r))
for i, w in enumerate([52, 60, 40, 30], 1):
    ib.column_dimensions[ib.cell(1, i).column_letter].width = w
for c in ib[1]:
    c.font = Font(name=F, bold=True, color="FFFFFF"); c.fill = HDR; c.border = B
for row in ib.iter_rows(min_row=2):
    for c in row:
        c.font = Font(name=F, size=10); c.alignment = Alignment(vertical="top", wrap_text=True); c.border = B
ib.freeze_panes = "A2"

# How to use
hu = wb.create_sheet("How to use")
lines = [
 "How to use this log",
 "",
 "1. Before writing new content, check the 'Topic key' and 'Companies / entities' columns. Don't repeat a topic unless there is genuinely new news on it.",
 "2. Research only the previous 7 days of AI news for each new week.",
 "3. After writing new posts, add one row per post or article at the bottom of 'Content Log'.",
 "4. Yellow column 'Posted? (fill in)': choose Yes / No / Skipped once each item goes live.",
 "5. 'Ideas Backlog' holds researched topics not yet used. Re-verify before using; most go stale after a week.",
 "",
 "Example row format: Created 2026-11-19 · Planned 2026-11-20 09:00 · Text + image · hook in quotes if it is a quote · short topic key.",
]
for l in lines: hu.append([l])
hu.column_dimensions["A"].width = 120
hu["A1"].font = Font(name=F, bold=True, size=14, color="1D5FBF")
for r in hu.iter_rows(min_row=2):
    for c in r: c.font = Font(name=F, size=11); c.alignment = Alignment(wrap_text=True)

wb.save(os.path.join(REPO, "logs", "Vevek_LinkedIn_Content_Log.xlsx"))

# Markdown copy for the project
md = ["# Vevek LinkedIn content log", "", "Check this before writing new posts. Do not repeat a topic key unless there is genuinely new news. Research only the previous 7 days.", "",
      "| # | Created | Planned | Format | Title / Hook | Topic key | Pillar | Status |", "|---|---|---|---|---|---|---|---|"]
for i, r in enumerate(rows, 1):
    md.append(f"| {i} | {r[0]} | {r[1]} | {r[2]} | {r[3].replace('|','/')} | {r[4]} | {r[6]} | {r[8]} |")
md += ["", "## Ideas backlog (researched, not yet used; re-verify before use)", ""]
for r in ideas: md.append(f"- **{r[0]}**: {r[1]} ({r[2]}; {r[3]})")
open(os.path.join(REPO, "logs", "linkedin-content-log.md"), "w").write("\n".join(md) + "\n")
print(len(rows), "rows")
