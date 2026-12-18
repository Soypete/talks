# The AI may be a black box but your agent doesn't have to be

**Event:** [AI Council 2027](https://www.aicouncil.com/apply-to-speak), San Francisco, March 23–24  
**Proposed track:** AI Engineering  
**Speaker:** Miriah Peterson  
**Format:** Technical talk, 35–40 minutes of content  
**Status:** Draft; not submitted. Separate from “You Cannot Scale a Sandbox.”

## Abstract

How do you trust an agent? When it says it has completed a task, how do you know it’s actually been done? Between people, we build trust by showing our work. So how does an agent show its work, besides just telling you, when what it tells you could be a blatant lie?

You build that trust with evidence, and there are several ways to get it. Some are proactive: permissions the agent never gets, checks before it starts, limits written in code. Some are reactive: decision logs, deletion records, and the audit logs of the systems it touched.

I’ll walk one synthetic message through a Discord moderation agent I built. It reads a message, scores it, and can warn someone or temporarily ban them with a time-out, without asking me first. So when it goes wrong, it goes wrong for a real person. Did it act on the right message? Did the time-out actually happen? Could it have done something the log never recorded? What about the messages it never acted on? An agent earns trust when you can check, track, and trace what it did, especially when it doesn’t work.

We’ll go through its steps: the guardrails, the thinking, the loops, the tool calls, the AI calls and the systems it accessed, all the way to the audit logs. At each step we’ll ask what we can prove was done, what we can prove wasn’t, and who was accountable at that point in time. Some steps leave gaps in the evidence, and I’ll show you those in the code.

Governance and compliance depend on those answers, whether a person approves each action or the agent acts alone. You’ll leave with a checklist for deciding how far to trust your own agent, and what evidence it still owes you.

## Takeaways

- Build trust in an agent from evidence you can check, and give it only as much power as that evidence supports.
- Treat what an agent says it did, including its stated reasoning, as a claim. Check it against records the model didn’t write.
- Use proactive controls to limit what can happen and reactive records to show what did happen. Know which one supports each statement you make about your agent.
- When something goes wrong, trace it back to a specific time, the model and rules in force, the systems accessed, and an accountable person, for both human-in-the-loop and autonomous agents.

## Demo preparation (not part of the submitted abstract)

- Use the [Discord moderator in iam_pedro PR 119](https://github.com/Soypete/iam_pedro/pull/119) with synthetic messages only. It can reply with a warning or time someone out (1 hour by default, 24 hours at most), and the owner can undo either one. It never deletes messages or permanently bans anyone.
- As of December 2026 it has been tested offline and hasn’t run on a live server. Say so, and don’t present offline output as production data.
- Missing evidence isn’t proof that nothing happened. Show the gaps as gaps.
- Not a company pitch. No legal advice and no claim of compliance.
