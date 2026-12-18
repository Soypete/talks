# AI Software Factory Summit — CFP Submission

**Event:** AI Software Factory Summit (Moderne)
**Details:** https://moderne.ai/ai-software-factory
**Status:** Accepted. The CFP is closed. Tuesday, February 23, 2027, 10:30 to 11:30 AM Eastern, Trust & Verification track, room Hemisphere ([schedule](https://www.moderne.ai/ai-software-factory/schedule), checked December 18, 2026)

> The title, description and takeaways below are the accepted text, so they are unchanged. The talk is more careful in four places; see "Where the talk differs from this text" at the end.

---

## Session Title

You Cannot Review Every Agent Action

## Session Description

In a July 2026 incident, investigators reconstructed roughly 17,600 actions from
one agent-driven evaluation campaign. Imagine that review queue. Now imagine a software factory
running a hundred agents continuously.

The software factory premise — more agents, more autonomy, more throughput — has a
review problem built into it. Human review does not scale with the thing it is
reviewing. One agent, you read the diff. Ten, you skim. A hundred, you approve. A
thousand, you hope.

There are two common responses and both are bad. Review everything, and the factory
stops; you have built expensive autocomplete. Review nothing, and the factory runs
but nobody can say what it did. Neither is an architecture.

This talk argues that review is the wrong unit, and replaces it with three
questions that do not require a human at execution time. Could this action have
happened at all — which is a question about constraining the set of possible
actions rather than inspecting instances. On whose authority did it happen — which
requires carrying both workload identity and delegated human identity through every
subagent hop, because attribution otherwise dies at the first one and every log
downstream says "the agent did it." And can we reconstruct it afterward — which
requires one append-only record per action carrying the invoking subject,
delegation chain, argument digest, resources touched, policy decision, and cost.

We will also be honest about what this does not solve: a correctly authorized
action can still be wrong, a bad policy is enforced faithfully, and scope drift is
invisible to audit. Audit tells you what happened. It does not tell you it should
have.

## Why this session fits the AI Software Factory Summit

Factories are exactly where this problem bites. The value proposition is autonomous
production at volume, and the governance model most teams carry over was designed
for a world where a human read every change. This session does not argue for
slowing the factory down. It argues for moving human attention upstream to the tool
contract, the policy, and the delegation model — reviewed once, applied to
everything — and downstream to denials, exceptions, and anomalies, which are rare
and self-prioritizing. The middle, routine authorized execution, is the part that
should not need a person.

## What attendees will learn

- Why constraining the set of possible actions scales while reviewing instances
  does not, and why a general-purpose shell makes the set unenumerable.
- Why attribution dies at the first delegation hop, and how to carry workload
  identity and delegated human identity together through subagent spans.
- What belongs in an audit record, and why argument digests rather than arguments —
  an audit trail that leaks what it audits is a liability, not a control.
- How to move human review upstream to contracts and downstream to exceptions.
- Why a denial queue is a better review artifact than an approval queue.

## Key takeaway

You cannot review every action. Constrain the set, carry the identity, record the
decision — then review the contract, the exceptions, and the anomalies rather than
the queue. That is the difference between autonomy and abdication.

The practical exercise is small enough to do after the talk: choose one tool,
write its typed contract and deny-by-default policy, add the invoking subject and
delegation chain to its trace, and route denials to a review queue. The result is a
measurable first control, not a promise to instrument an entire factory at once.

## Audience level

Intermediate. For engineers and engineering leaders operating agents at volume.

## Speaker

- **Name:** Miriah Peterson
- **Title:** CEO, Haikei Labs
- **Email:** captainnobody1@gmail.com
- **Twitter/X:** @Soypete
- **Website:** https://soypete.tech/

## Speaker bio

Miriah Peterson is CEO of Haikei Labs, where she is building a Sovereign Context
Layer for reliable AI. An engineer and educator focused on data engineering and AI
infrastructure, she has built production systems at SchoolAI, Agility Ads, Weave,
Tailscale, MX, and Nav. She created SoyPete Tech, teaches for Boot.dev and
O'Reilly, and hosts the Domesticating AI podcast.

> **Owner: check this bio.** "Sovereign Context Layer" is not current brand copy, according to your DevSum notes. Give the organizers a replacement if they are still using this version.

## Notes for reviewers

Vendor-neutral. The audit record shape shown is from Agentware, which is
Apache-2.0-licensed open source, and appears as one implementation of the pattern rather
than as a product pitch. The incident figures come from Hugging Face's published
technical timeline.

## Where the talk differs from this text

- **"Do not require a human at execution time":** the talk adds an exception. A rare action you can't take back can still wait for a person.
- **"Argument digest":** the talk says keyed digest, because a plain hash of short input can be guessed. It also says what you lose: you can't read the input back.
- **"Rare and self-prioritizing" denials:** the talk doesn't promise that. A long denial list can mean a bad rule.
- **The audit record:** the talk shows what a record should hold. Agentware's core record does not have every field today: it stores raw arguments, and has no resources, token or latency fields.

## Related writing

- *Sandboxes Are Not Guardrails*
- *The Determinism Boundary*
- *The Context Engineering Manifesto*
