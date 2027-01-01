# Launch kit

Short, concrete posts for sharing Delivery Gate. Adapt the voice, keep the claims honest, and link to the repository:

**https://github.com/shichen521/agent-delivery-gate**

## Hacker News (Show HN)

**Title:** Show HN: Delivery Gate – make AI agents freeze the plan before they act

**Body:**

I kept watching coding agents produce confident deliverables that missed the point: the prompt was vague, the agent started immediately, and the review conversation became a second project.

Delivery Gate is a small workflow I extracted from that frustration:

1. Before acting, write a one-page gate: problem and boundaries, five gate deliverables, the weakest ring in the six-ring skeleton (Trigger → Gather → Process → Verify → Deliver → Record), a 15+1 card set (15 shared skeleton cards + 1 on-demand variant) laid into the six rings, an effort–return curve with a plateau stop point, and acceptance criteria.
2. Grill the plan once with five "are we aligned?" checks.
3. For non-trivial work, run at most 3 parallel lanes, each with explicit output paths.
4. Close with a Record loop: record outputs with evidence, review deviations, upgrade criteria, stop at the plateau.

The repo has copy-paste templates, global rule files for 5 agent platforms (7 written, 5 load-tested headless), a real redacted Record, a case study on 13 candidate configurations, and an explicit limitations section. It is a one-day, self-assessed practice package, not a controlled study. I would especially value counterexamples: where does a gate like this become paperwork or slow a task down?

## Reddit (r/LocalLLaMA, r/ClaudeAI, r/ChatGPTCoding — pick where relevant)

**Title:** I added a "delivery gate" before my AI agent acts — templates + honest limits

I published a small workflow package called Delivery Gate. It asks the agent to freeze the problem, deliverables, acceptance criteria and stop point before touching anything, then close with a short retrospective loop.

Things that may be useful to this community:
- Copy-paste gate and global-rule templates
- Tested global rule paths for DSH, Claude Code, Codex, OpenCode and Hermes
- A 13-set candidate case study with a variant-card table
- A limitations section that says plainly what was not tested

Repo: https://github.com/shichen521/agent-delivery-gate

I am looking for failure stories: when did the gate help, and when did it just add ceremony? Feedback in issues or replies is welcome.

## X / Twitter thread

1/ AI agents are great at producing and bad at asking the right questions first. I packaged a small fix: a **delivery gate** before the agent acts. Templates + platform rules + honest limits: https://github.com/shichen521/agent-delivery-gate

2/ The gate has 5 checks: aligned problem definition, benchmark as acceptance ruler, drawable return curve/architecture, open questions closed or logged as risk, and fixed acceptance + stop conditions. Fill it once, then grill the plan.

3/ For non-trivial tasks: at most 3 parallel lanes, each with explicit output paths; the lead merges and cross-questions. Close with a Record loop — outputs, deviations, upgraded criteria, plateau call.

4/ It ships with global rule paths for DSH, Claude Code, Codex, OpenCode, Hermes, Zed and Gemini CLI. 5 platforms were load-tested headless; limitations are written down, not hidden. Feedback/counterexamples wanted.

## dev.to / Medium outline

**Title:** Your AI agent shouldn't start by coding: a delivery gate for agent work

1. The failure mode: confident output before the problem is pinned down.
2. The gate: five deliverables, the weakest ring, a 15+1 six-ring card table and five alignment checks.
3. The loop: Record → deviations → upgraded criteria → plateau stop.
4. What the package includes: templates, platform rules, case study, evidence.
5. What is not proven: single day, self-assessed, limited platform/model coverage.
6. Call for feedback: counterexamples and platform adaptations.

## LinkedIn short post

Most AI agent failures I see are not model failures — they are **definition failures**. This week I published Delivery Gate, a practical cross-agent workflow that freezes the problem, deliverables, acceptance criteria and stop point before acting, then closes with a Record loop.

It includes copy-paste templates, global rule paths for 7 agent tools (5 headless load-tests), a case study on 13 candidate configurations, and an explicit limitations section.

Repo: https://github.com/shichen521/agent-delivery-gate

If you try it, tell me where it adds ceremony without value — that is the most useful feedback.

## Where to share (choose, do not spam)

- Hacker News (Show HN)
- One or two subreddits: r/LocalLLaMA, r/ClaudeAI, r/ChatGPTCoding
- dev.to / Medium / personal blog
- X/Twitter and LinkedIn
- Chinese communities (translate the core post, link the English repo): Zhihu, Juejin, V2EX, SSPAI
- Relevant awesome lists (read their contribution rules first)
- Direct, personalized notes to 10–20 agent-tool authors who might care

## Hard rules

- Do not buy stars, use bots or send mass unsolicited DMs.
- Do not claim proven productivity gains. Say "one-day practice package" and state limits.
- Link to the repo once; do not paste the same text everywhere; adapt to each community's norms.
- Reply to every substantive comment; log the useful ones as issues.
