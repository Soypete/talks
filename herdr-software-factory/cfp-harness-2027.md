# Run a Software Factory from Your Own Computer

**Event:** [Harness Software Factory Summit](https://www.harness.io/event/software-factory-summit), virtual, March 10, 2027. CFP closes December 31, 2026; speakers hear back January 15, 2027.  
**Speaker:** Miriah Peterson | **Topics:** Agent design and orchestration; verification and evidence | **Status:** Draft; not submitted.

## Abstract

“Software factory” has a lot of definitions. Some people mean a way for non-developers to ship software. Some mean a bug goes in one end and a fix comes out the other with nobody in between. We’re not there. I mean something that accelerates and automates the software development lifecycle for the developer running it. I needed to enable myself, so I built one, and I run it from a single Mac Studio.

I don’t much care about cost per PR. I care about scalable code production, and starting more agents turned out to be the easy part. Work has to move from one agent to the next. It has to survive context compaction. It has to stay coordinated across models, orchestrators, and tasks. And everybody involved has to agree on what “done” means.

I’ll show how I handle all four with Herdr, which runs the agents, and Herdr Wiki, an open source plugin that gives them shared memory in plain Markdown files. Agents don’t just leave each other loose notes. Every message has a type: a handoff says what was done, what wasn’t, and why. A decision says what we chose. A blocker says what’s stuck. A contract change warns everyone building against the old one. The agent that did the work classifies it while it still has the context, and any type outside the vocabulary gets rejected.

Then we’ll follow one task through the factory. I set the direction, an orchestrator writes the brief with a done condition, a worker on a different model picks it up, and a fresh session continues from the handoff instead of the transcript. It ends with a pull request I approve at an exact commit. The design stays human-driven. I’m trying to keep my hands off everything else.

I’ll cover where this started, what runs today, and what still needs me. You’ll leave with a setup you can try on the computer you already have.

## Takeaways

- Define a software factory by the work it takes off a developer, and say plainly which decisions stay with you.
- Classify agent messages when they’re written, so the next agent can find a handoff, decision, blocker, or contract change without reading a transcript.
- Keep task state outside the context window, so work survives compaction, a dead session, or a change of model.
- Put the definition of done in the brief, and check it against the code, CI, and the approved commit rather than the agent’s word.

## Short version

A software factory doesn’t have to mean non-developers shipping apps or a bug that fixes itself. Mine accelerates and automates the SDLC for one developer, and I run it from a single Mac Studio with a mix of models and orchestrators. I’ll show the part that makes it scale: a shared wiki where agents leave typed handoffs, decisions, blockers, and contract changes, so work survives compaction, moves between models, and has a clear definition of done. The design stays human-driven. Everything else is as hands-off as I can make it.

## Preparation (not part of the submitted abstract)

- **“Single computer” wording:** the agents, worktrees, orchestrators, and wiki run on the Mac Studio. The models don’t all run there: some are hosted, and the self-hosted ones run on separate GPU machines. Say so on stage. The abstract says “run it from,” not “every model runs on.”
- **Demo:** one real task, showing the brief, claim, handoff, a fresh session resuming from that handoff, and the approval at an exact commit. Use a public repo and record a backup.
- **Show a miss too:** the wiki records what an agent believed and when. That doesn’t make it true, so workers still check the code, the PR, and CI.
- **Don’t claim** fewer merge conflicts, a measured speedup, or lower cost. None has been measured. “19x” in the write-up is a joke, and the write-up says so.
- **Not a company pitch:** the examples come from real work, but the talk is about the method and the open source tools.

**References:** [Workflow write-up](https://soypetetech.substack.com/p/run-a-software-factory-on-your-mac) (partly paywalled) · [Herdr Wiki plugin](https://github.com/Soypete/herdr-wiki-plugin) · [Herdr Wiki docs](https://soypete.github.io/herdr-wiki-plugin/)
