# DevSum 2027 CFP — What Are You Delegating When AI Writes Your Code?

**Status:** DRAFT — NOT SUBMITTED · 2026-12-07  
**Conference:** DevSum 2027 · 50 minutes including questions  
**This is a new talk.** Distinct from deterministic authorization and software-factory review presentations.

## Three titles
1. **What Are You Delegating When AI Writes Your Code?** — recommended.
2. Faster Code, Fewer Choices? A Developer's Guide to AI Dependencies
3. Your Code, Your Agent, Whose Decisions?

## Submission-ready abstract

I like having AI help me write code. I also like knowing what my tools are doing—and being able to change my mind about them.

A coding agent doesn't just suggest the next line. Depending on how we configure it, it may read the repository, send context to a model provider, run shell commands, install dependencies, change tests, open pull requests, and sometimes attempt much more. We talk a lot about how much faster that makes us. We talk less about the decisions we're delegating along the way.

Let's pull apart a familiar coding task and ask three questions. **What information leaves our development environment? Who chooses the model and the infrastructure? What actions may the agent take in our name?** We'll explore how these questions change across a weekend side project, a team codebase and a sensitive production system. I'll introduce a practical way to describe the control we actually have—our sovereignty posture—without treating self-hosting as a moral requirement or cloud services as the enemy.

We'll walk through an engineering checklist: inspect data paths and retained context, identify provider and configuration dependencies, define the action boundary, and run two small experiments—revoke an action and switch a model endpoint without sacrificing a repository approval rule. Some controls can be demonstrated; others depend on provider statements or are simply unknown. That's useful information, too.

The goal is not to stop using AI coding assistants. It's to use them deliberately: move faster when it helps, keep the ability to change tools, and understand what we've traded for convenience.

## Three takeaways
1. Identify the actual decisions delegated by a coding agent: context disclosure, model/provider selection, tool execution, credentials, repository and CI authority.
2. Assess a coding workflow's **data, AI and agent sovereignty** against workload-specific tests with findings **demonstrated / unmet / unknown**—not a simplistic local-versus-cloud score.
3. Perform two portability/authority experiments: revoke an agent's permission before an action, and change its approved model endpoint while preserving branch protection and the human merge rule.

## Experience and topics
- **Level:** Intermediate.
- **Primary:** Software Craftsmanship & Clean Code / Developer Experience (choose closest actual Sessionize topic).
- **Secondary:** AI and Agents; GitHub, CI/CD & Developer Platforms.
- **Audience:** Software engineers and tech leads using Copilot, Cursor, CLI agents or custom coding harnesses.
- **Not a security lecture:** Focus on decision ownership, portability, development craft, informed tradeoffs and practical agency.

## 50-minute outline
| Minutes | Segment | Detail |
|---|---|---|
| 0–5 | The productivity question | Coding agent moves fast; which decisions moved with it? |
| 5–12 | Follow one coding task | Read files → build context → infer → modify → test → PR; map choices, data and tools |
| 12–21 | Three forms of control | Data: where context goes; AI: which model/compute; Agent: who can perform what |
| 21–30 | Three workloads, three postures | Solo open source, collaborative company repo, sensitive production code; each has different requirements |
| 30–39 | Two falsifiable tests | Change model endpoint preserving approvals; revoke agent write/merge authority and inspect downstream result |
| 39–44 | When AI makes you less independent | Prompt/config portability, provider-only extensions, knowledge trapped in sessions, tests and reproducibility |
| 44–50 | Questions | Audience's own accepted dependencies and migration experiences |

## Demonstration requirements
- **Designed demonstration (NOT claimed existing):** a synthetic repository task and a worksheet capturing what the coding assistant reads, where its inference calls go, which files it edits, which tools execute, who approves merge. Prefer read-only recordings from comparable two-agent configurations.
- **Two test cases:** Attempt unapproved merge (must fail at Git host); configure alternate model endpoint without changing approval rule (must be observed, not merely asserted). If not implemented, use a transparent manual walkthrough and label proposed tests.
- **Three workload cards:** Solo public project: hosted model and broad refactor allowed; company repo: branch-only writes and approved connectors; production/sensitive system: restricted data export and no automatic merge. **These are hypothetical scenarios**, not claims about actual organizations.
- **No fabricated product comparisons:** Inspect current vendor configurations and terms as of presentation; do not assume model switch leaves every workflow unchanged.

## Existing materials and conceptual source
- [Self-Hosting Agents deck](../agentcon-self-hosting/talk.md) — model/backend/hardware independence, deployment tradeoffs and cost; do not reuse it as the new talk.
- [Local AI talk](../local-ai/talk.md) — the developer's local experimentation perspective.
- [Anatomy of a Tool Call](../anatomy-of-a-tool-call/cfp.md) — how coding tools actually execute, supporting detail only.
- [Reviewing Agent Actions](../reviewing-agent-actions/talk.md) — what approval and attribution do; keep this new talk focused on development independence.
- Demonstrated test artifacts in [agentcon self-hosting demo](../agentcon-self-hosting/demo/) include coding scenarios and local model experiments; **not** a completed model-swap sovereignty test.
- Current Notion source: [Sovereign AI Manifesto](https://app.notion.com/p/41f158a721a181f696fec59196cc90ec), [Sovereignty posture worked examples](https://app.notion.com/p/422158a721a18188a371fcc9f8e43cc9), [working category vocabulary](https://app.notion.com/p/41c158a721a181e1838adfce4107d958), [current POV](https://app.notion.com/p/41d158a721a181b5a43bc460a76492f1).
- Historical conference contrast: [Copilot in the Enterprise](https://www.devsum.se/agenda/), [Vibe Coding in Practice](https://www.devsum.se/agenda/), [Vibe Coding Live](https://www.devsum.se/agenda/), [Dream Machines and Walled Gardens](https://www.devsum.se/agenda/dream-machines-and-walled-gardens/).

## Conceptual precision
- **Data sovereignty:** Who is authorized to use the context, what actually leaves, who retains or reuses it, and how can the user change that?
- **AI sovereignty:** Who chooses model/inference location, how is work evaluated and cost observed, and how replaceable are those dependencies?
- **Agent sovereignty:** Who grants and can revoke effective action authority, and what evidence shows the action was stopped or performed?
- **Sovereignty posture:** A **workload-specific, evidence-based assessment** of controls required, accepted dependencies, and what is demonstrated/unmet/unknown. Not a legal conclusion; not a self-hosting ranking.
- **Critical distinction:** Rights to use a service are not the same as practical ability to replace it. A provider-hosted solution can absolutely meet a workload's posture.

## New technical work
1. Build or record a controlled coding-agent example with actual captured data requests, model configuration, shell/tool calls and git operations.
2. Create auditable model-endpoint swap and revocation tests; verify results from host-side repo protection or logs.
3. Compare three development postures with requirements and evidence; label scenario examples hypothetical.
4. Validate up-to-date service-specific behavior, privacy claims and features before presentation.
5. Cut unrelated deterministic-boundary, sandbox and approval-queue material; this talk's core is **developer independence and the work we choose to delegate**.
6. Produce a takeaway worksheet that developers can use with any coding assistant.

## Optional reviewer notes
A new, vendor-neutral software engineering talk developed from actual self-hosted agent and coding-tool work, and an evidence-based workload assessment framework. DevSum 2026 explored productivity, Copilot, vibe coding, and agent frameworks; this offers the missing critical counterpart: how to understand and test the dependencies introduced by those workflows, without rejecting AI tooling.

## Why DevSum
The audience includes developers and technical leads who already use coding assistants. Prior DevSum sessions present accelerated workflows and product capabilities. This adds a distinct software-craft question: what does the developer still control as coding agents become more powerful? It aligns with the CFP's request for fresh perspectives and useful experiments, rather than vendor claims.

**State:** draft, not submitted.
