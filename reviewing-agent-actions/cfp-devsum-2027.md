# DevSum 2027 CFP — You Cannot Review Every Agent Action

**Status:** DRAFT — NOT SUBMITTED (December 7, 2026)  
**Conference:** DevSum 2027 · 50 minutes including questions  
**Original materials:** [cfp.md](cfp.md) · [talk.md](talk.md) · [reviewing-agent-actions.md](reviewing-agent-actions.md)

## Three titles
1. **You Cannot Review Every Agent Action** — recommended; preserves the original argument.
2. Review the Contract, Not Every Call
3. Who Authorized That? Engineering Autonomous Agent Actions

## Submission-ready abstract

We review code before shipping it. We approve production changes. We inspect logs when something breaks. So what happens when an AI agent takes hundreds or thousands of actions between human check-ins?

There are two tempting answers: put an approval dialog in front of everything, or let the agent run and hope the traces are useful later. Neither gives developers a workable architecture for automation at scale.

In this talk, we'll replace per-action review with three engineering questions: **Could this action have happened at all? On whose authority did it happen? Can we reconstruct what actually happened afterward?** We'll follow a real tool-call design, contrasting a general-purpose shell with a typed operation, tracking the initiating human across subagents, and examining the event record needed to explain an allowed or denied action.

The surprising part is that we still need human judgment—just in different places. Developers review tool contracts, scopes, and tests beforehand, and investigate denials, anomalies, and outcomes afterward. A deterministic rule can faithfully permit a bad decision; an audit log cannot prove a result was correct. We'll cover those limits, too.

You'll leave with an architecture you can apply to your next agent: constrain the actions, preserve the initiator, record the decision, and verify effects in the system where they happened.

## Takeaways
1. Design typed, scoped tools and test their authorization checks before execution, rather than approve routine calls individually.
2. Preserve workload identity, initiating principal, delegation chain and effective permissions across calls and subagents.
3. Build a review process around contracts, negative tests, denials and downstream outcomes instead of an ever-growing approval queue.

## Experience and topics
- **Level:** Intermediate
- **Primary:** Software Architecture
- **Secondary:** AI and Agents; Testing & Automation / Observability & Performance if those are selectable
- **Audience:** Software engineers building CI/CD automation, background agents, tool integrations or production workflows.

## 50-minute outline
| Minutes | Subject | Concrete material |
|---|---|---|
| 0–5 | The impossible review queue | The original talk's scaling dilemma; independently verify external incident statistic before repeating |
| 5–11 | Two bad alternatives | Approve everything versus approve nothing; review contracts instead |
| 11–20 | Could the action happen? | Compare unrestricted shell with scoped deploy_application(app, environment, version) |
| 20–29 | On whose authority? | Human, workload, subagent, scoped delegation; expired permission test |
| 29–38 | Can we reconstruct it? | Trace fields, denial event, correlated downstream result, safe logging |
| 38–44 | What do people actually review? | Contract reviews, exceptions, anomalous outcomes and tests for authorized-but-wrong work |
| 44–50 | Audience questions | CI/CD, application backends, agent orchestration |

## Demonstration requirements and readiness
- **Existing:** Complete Marp talk and source argument in this directory; code-like illustrations of delegated context and typed actions.
- **Not yet verified as end-to-end production example:** The exact audit fields and policy behavior shown in the slides. Confirm from current code and test runs before promising a live demo.
- **Build:** Three synthetic cases using a scoped deployment or refund operation: allowed and successful, denied by policy, allowed but downstream result incorrect.
- **Backup:** Locally captured sanitized traces and recorded run, not real customer data.
- **Accuracy caveat:** A plain digest does not prove a call was safe; short/predictable inputs may be guessed. A keyed digest can help where appropriate, and the system-of-record outcome should be correlated separately. Typed tool schemas also do not eliminate risks behind the implementation.

## Sources and reuse
- Original [CFP](cfp.md), [presentation](talk.md), [long form](reviewing-agent-actions.md).
- Supporting [Anatomy of a Tool Call](../anatomy-of-a-tool-call/cfp.md), [Determinism Boundary](../determinism-boundary/talk.md), [Sandboxes Are Not Guardrails](../sandboxes-are-not-guardrails/talk.md).
- Code to validate: https://github.com/HaikeiLabs/agentware and self-hosting scenario tests in ../agentcon-self-hosting/demo/tests/.
- External incident source given in existing slides: https://huggingface.co/blog/agent-intrusion-technical-timeline — independently verify the 17,600-action statistic before using on stage.
- DevSum precedent: https://www.devsum.se/agenda/ai-agents-in-depth/ and https://www.devsum.se/agenda/death-by-tool-calls-using-codegen-agents-to-solve-the-biggest-problem-with-agentic-ai/

## New work needed
1. Validate incident statistic and dates against original technical report.
2. Verify any framework-specific policy, identity, logging and event field claims in working tests.
3. Capture the demonstration and fallback video.
4. Refocus software-factory phrasing on ordinary engineering systems and remove dated company metadata.
5. Check that the live examples distinguish verified execution from only a model proposal.

## Optional reviewer notes
Vendor-neutral architecture talk grounded in an existing Marp presentation. This is not another explanation of MCP or function calling, both covered at DevSum 2026. It explains how engineers make real actions constrained, attributable and reviewable without approving every invocation. No product pitch.

**Why DevSum:** Combines software architecture, developer tooling, testing and AI at the exact 50-minute format. Developers can apply its tools-and-authority design without adopting any particular agent framework.

**State:** draft, not submitted.
