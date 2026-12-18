# The AI may be a black box but your agent doesn't have to be

**Event:** [AI Council 2027](https://www.aicouncil.com/apply-to-speak), San Francisco, March 23–24  
**Proposed track:** AI Engineering  
**Speaker:** Miriah Peterson  
**Format:** Technical talk, 35–40 minutes of content  
**Status:** Draft; not submitted. Separate from “You Cannot Scale a Sandbox.”

## Abstract

When an agent says it has completed a task, how do you trust that it’s actually been done? Between people, accountability has always meant showing your work. So how does an agent show its work, besides just telling you, when what it tells you could be a blatant lie?

There are several ways to ensure the work was done. Some are proactive: permissions the agent never gets, checks before it starts, limits written in code. Some are reactive: decision logs, deletion records, and the audit logs of the systems it touched.

I’ll walk one synthetic message through a Discord moderation agent I built. We’ll go through its steps: the guardrails, the thinking, the loops, the tool calls, the AI calls and the systems it accessed, all the way to the audit logs. At each step we’ll ask what we can prove was done, what we can prove wasn’t, and who was accountable at that point in time. Some steps leave gaps in the evidence, and I’ll show you those in the code.

This agent has a human in the loop: it flags a message and a person decides. I’ll compare it with a hypothetical autonomous version that deletes messages on its own, and look at what governance and compliance need from each. You’ll leave with a checklist for finding the gaps in your own agent’s evidence.

## Takeaways

- Treat what an agent says it did, including its stated reasoning, as a claim. Check it against records the model didn’t write.
- Use proactive controls to limit what can happen and reactive records to show what did happen. Know which one supports each statement you make about your agent.
- Trace an outcome back to a specific time, the model and rules in force, the systems accessed, and an accountable person, for both human-in-the-loop and autonomous agents.

## Demo preparation (not part of the submitted abstract)

- Use the [Clef Discord moderator](https://github.com/Soypete/soypete-agent-tutorials/tree/main/projects/clef-moderator) with synthetic messages only. It flags messages for a person and never takes a moderation action.
- Most of it has been tested offline, not on a live server. Say so, and don’t present offline output as production data.
- Label the autonomous version as hypothetical every time it appears.
- Missing evidence isn’t proof that nothing happened. Show the gaps as gaps.
- Not a company pitch. No legal advice and no claim of compliance.
