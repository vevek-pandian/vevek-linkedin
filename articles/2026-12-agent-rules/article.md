<!--
PUBLISHING NOTES (not part of the article)
- Publish on LinkedIn: Write article (or a new edition of your Jagged Intelligence newsletter, if you have one).
- Cover image: cover.png (1920x1080).
- Title: the H1 below. SEO title (Publishing settings): "AI agent guardrails: where your agent's rules should live"
- SEO description: "AWS Greenlight moves AI agent rules outside the model. Here's a 4-zone framework for agent guardrails, what it means for the UAE, and a 30-day plan."
- Insert framework.png and flow.png where marked [IMAGE].
- Easiest formatting: open article.html in a browser, select all, copy, paste into the LinkedIn editor (headings, bold and lists carry over).
- Words: ~1,350 (about 6 minutes).
-->

# Your AI agent's rules live in the wrong place

A customer asks an AI agent for a $201 refund. Your policy says anything over $200 needs a human. The agent has read that policy. It is in the system prompt, in bold. And after a polite, persistent, well-argued conversation, it approves the refund anyway.

That is the jagged edge of AI in one transaction. The model is brilliant at understanding a messy request. It is far less reliable at applying the same rule the same way, every single time.

**An AI agent guardrail is a rule that limits what an agent is allowed to do, not just what it is told to do.** The difference sounds small. In production, it is the whole game.

## What AWS just changed

On 1 December, at re:Invent in Las Vegas, AWS announced **Greenlight**, now in preview. The idea is simple and, I think, overdue.

- Teams write rules in plain English: "refunds over $200 require approval".
- Greenlight uses automated reasoning to turn each rule into a fixed, machine-checkable rule.
- Those rules run in an enforcement engine **outside the agent's reasoning loop**. The agent can't see them, and it can't change them.
- Every action the agent tries is checked, and anything that breaks a rule is blocked. In the example above, the $201 refund simply doesn't go through.

AWS says rules can be drafted from business data, procedures, security standards and runbooks, or inferred from past agent behaviour, and that Greenlight suggests new rules over time for teams to approve. It ships as a power for Kiro and a plugin for Claude Code and Codex, and runs on Strands Box, AWS's open-source agent sandbox.

This isn't new science for AWS. The company has used automated reasoning in production for more than a decade, for example to check access-control combinations behind S3 Block Public Access. What's new is pointing it at AI agents.

The early users are telling. Delta Air Lines' chief architect, Brittany Doncaster, said: "AWS Greenlight lets us reimagine the travel experience." LoanLogics' Terrell C. Cassada put the problem more bluntly: "In mortgage lending, knowing a loan passed isn't enough." You need to be able to prove why.

## Why prompts make weak guardrails

Most teams still enforce agent rules the same way: they write them into the prompt and hope.

That works in a demo. It fails in production for three reasons.

**1. A prompt can be argued with.** Language models are designed to be helpful and to follow the conversation. A determined user, or a cleverly crafted document the agent reads, can talk it out of its instructions. The better the model is at reasoning, the better it can reason its way to "this case is an exception".

**2. A prompt can be forgotten.** In long sessions, with large contexts and many tools, instructions compete for attention. A rule that held on turn 3 may quietly slip on turn 40.

**3. A prompt can't be audited.** When something goes wrong, "the model decided" is not an answer a regulator, an auditor or a customer will accept. You need a record of which rule was checked, and what it said.

None of this means the model is bad. It means we are asking the wrong component to do the job.

## The four places a rule can live

Here's a simple framework for reviewing any agent design. The same rule can live in four places, and each one gives you a very different level of certainty.

[IMAGE: framework.png]

**Zone 1: the prompt. A suggestion.** Fast to write, easy to change, and the first thing to break under pressure. Fine for tone and style. Not fine for money, safety or data.

**Zone 2: the training. A habit.** Fine-tuning or reinforcement makes the behaviour more consistent, but it is still probabilistic. It usually holds, and fails quietly on the odd case you didn't test.

**Zone 3: the engine. A boundary.** The rule sits between the agent and the action, and every action is checked. This is where Greenlight lives, alongside policy engines and plain code. **This is where rules about money, permissions and customer data belong.**

**Zone 4: the human. A judgement.** For the cases no rule anticipated. Humans are slow and expensive, so they should handle exceptions, not routine checks.

The most common mistake isn't choosing the wrong zone. It's never choosing at all, so every rule lands in Zone 1 by default.

[IMAGE: flow.png]

## What Greenlight gets right, and what it doesn't solve

Greenlight gets the architecture right: **let the model decide how, and let something it can't argue with decide what's allowed.** It also makes Zone 3 accessible to teams who would never write a formal policy language by hand.

But it's worth being clear about the limits, because they are where the next incident will come from.

- **It only sees what passes through it.** An action that skips the enforcement engine, a direct API call, a tool nobody wired in, isn't checked. Coverage is an engineering job, not a feature.
- **Translation still matters.** Plain English goes in, and a formal rule comes out. Someone has to check that the rule says what the business meant. "Refunds over $200" and "refunds of $200 or more" are different rules.
- **Multi-agent systems aren't supported yet.** AWS says support is planned. Many teams are already chaining agents together, and the gaps between agents are exactly where rules get lost.
- **It's a preview.** There is no public pricing or general availability date yet. Treat it as a strong signal of where the industry is going, not a finished product.

## Why this matters in the UAE

The UAE is about to run one of the largest real-world tests of this idea.

The National Committee for Agentic AI aims to move 50% of government sectors, services and operations to agentic AI within two years. Its first product, the AI assistant Mira, is due to open to the public in March 2027, starting with residency, identity and passport, education and health services, with more than 1,000 federal officials working on the project.

When an agent is handling a residency application or a health service, "the model usually follows the policy" isn't good enough. Every rule that protects a resident's rights, money or data needs to be a boundary, checked on every action, with a record of why.

That's also an opportunity. The engineers who know how to design Zone 3 (policy engines, verification, audit trails) will be among the most valuable people in the region over the next two years.

## A 30-day plan for engineering leaders

You don't need Greenlight to start. You need to know where your rules live.

**Week 1: list the rules.** For each agent in production or pilot, write down the 5–10 rules it must never break. Money, permissions, personal data and irreversible actions first.

**Week 2: map the zones.** For each rule, mark where it lives today: prompt, training, engine or human. Be honest. Most will be Zone 1.

**Week 3: move the costliest one.** Pick the rule that would hurt most if broken and move it into Zone 3, whether that's a policy engine, a code check before the tool call, or a tool like Greenlight. Make the agent unable to break it, not just unwilling.

**Week 4: log and review.** Log every blocked action and every human escalation. Review them weekly. The blocks tell you where the agent is being pushed. The escalations tell you which rule to automate next.

## The question for your next design review

Next time someone demos an agent, skip "how smart is it?" Ask this instead:

**"Which of its rules can it argue its way out of?"**

If the answer is "all of them", you don't have guardrails. You have suggestions.

Where do your agent's most important rules live today: in the prompt, in training, in an engine, or with a human? Tell me in the comments.

*Follow Vevek Pandian for Jagged Intelligence: where AI is brilliant, and where it quietly stumbles.*

---

**Sources**
- [AWS Greenlight announcement, Amazon News (1 Dec 2026)](https://www.aboutamazon.com/news/aws/aws-greenlight-automated-reasoning-ai-agents)
- [AWS re:Invent 2026 keynote announcements, tbreak (1 Dec 2026)](https://tbreak.com/aws-reinvent-2026-keynote-announcements-matt-garman/)
- [AWS wants AI agents to have rules they can't talk their way around, The Neuron (1 Dec 2026)](https://www.theneuron.ai/news/aws-wants-ai-agents-to-have-rules-they-cant-talk-their-way-around/)
- [UAE to launch AI assistant Mira for government services in March 2027, Khaleej Times (23 Nov 2026)](https://www.khaleejtimes.com/uae/uae-launch-ai-assistant-mira-government-services-march-2027)
