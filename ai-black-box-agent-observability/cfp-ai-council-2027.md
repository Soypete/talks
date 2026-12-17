# The AI may be a black box but your agent doesn't have to be

**Event:** [AI Council 2027](https://www.aicouncil.com/apply-to-speak), San Francisco, March 23–24  
**Proposed track:** AI Engineering  
**Speaker:** Miriah Peterson  
**Format:** Technical talk, 35–40 minutes of content  
**Status:** Draft; not submitted. Separate from “You Cannot Scale a Sandbox.”

## Abstract

When an agent says “done,” you still need to know what it actually did. A transcript shows what the model said. It doesn’t tell you what the runtime allowed, whether a tool executed, or whether the thing you expected actually changed.

I’ll walk through a tool call from an agent workflow I run: from the model’s proposed action to the policy decision and the downstream result. The model can take a different path on the next run. The boundary is deterministic: given the same identity, operation, scope and policy inputs, the decision doesn’t depend on another model’s judgment. We’ll compare an allowed action with a denied one, and verify both against the destination rather than taking the agent’s word for it.

The point isn’t to make the model predictable or to record everything it sees. It’s to make the parts you own inspectable: what the agent tried, what it was allowed to do, and what changed. You’ll leave with a checklist for instrumenting and governing one consequential action in your own harness.

## Takeaways

- Separate the model’s proposal, the policy decision, tool execution, and the verified outcome.
- Set a deterministic boundary for a covered action without dictating the model’s entire path.
- Collect enough evidence to explain an allow or a deny without recording sensitive inputs by default.

## Demo preparation (not part of the submitted abstract)

Pick one supported workflow that Miriah or Colin can reproduce in a clean test workspace. Capture a real allow and a real deny with synthetic data, and independently verify presence or absence of the expected artifact. Verify the actor, policy decision, and actual tool path before naming a harness or promising a live demo. If a trace is missing, present the missing evidence honestly; it is not proof that nothing ran. No blanket guarantee about actions outside the enforced path.
