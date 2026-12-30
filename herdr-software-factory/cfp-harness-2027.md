# Run a Software Factory from Your Own Computer

**Event:** [Harness Software Factory Summit](https://www.harness.io/event/software-factory-summit), virtual, March 10, 2027. CFP closes December 31, 2026; speakers hear back January 15, 2027.  
**Speaker:** Miriah Peterson | **Topics:** Agent design and orchestration; verification and evidence | **Status:** Draft; not submitted.

## Abstract

“Software factory” has a lot of definitions. Some people mean a way for non-developers to ship software. Some mean a bug goes in one end and a fix comes out the other with nobody in between. We’re not there. I mean something that accelerates and automates the software development lifecycle for the developer running it. I needed to enable myself, so I built one, and I run all of it from one Mac Studio with 96 GB of memory.

What I care about is coordination, because that’s what makes code production scale. Starting more agents is the easy part. Work has to move from one agent to the next. It has to stay coordinated across models, orchestrators, and tasks. And everybody involved has to agree on what “done” means. This talk is about an open source project that does that on a single machine: the Herdr Wiki plugin, which I built to run with Herdr, the tool that manages my agents.

I think there’s a fundamental flaw in letting agents organize their own Markdown wikis. A link between two files doesn’t say whether one supports the other, contradicts it, or replaced it, so the next agent has to read everything and guess. I’ll show how we solved that with an ontology and a knowledge graph hosted on your own machine. A handoff says what the agent did and what it checked. A backlog item says what still needs to happen. Decisions, blockers, and contract changes have their own types too, and if an agent invents a new one, the capture is rejected. Agents pull in only the records they need, so the work can withstand context compaction, and long-running loops don’t have to carry everything in the context window.

We’ll cover practical examples and experiences, like picking up the work with a different model after both of my Codex workers hit their usage limits, warning other agents about a breaking change, and having Claude review a DeepSeek worker’s pull request and send it back with a problem to fix. Agents come and go. The state of the factory persists.

It’s human-driven in design and hands-off in everything else. I set the direction, and each worker gets a bounded task, files it owns, and acceptance criteria. I review the result before it merges. I’ll cover where this started, what runs today, and what still needs me. You’ll leave knowing how to start with one orchestrator and two workers on the computer you already have.

## Takeaways

- Define a software factory by the work it takes off a developer, and say plainly which decisions stay with you.
- Classify agent messages when they’re written. Keep what happened (a handoff) separate from what still needs to happen (a backlog item), so the next agent doesn’t have to read a transcript.
- Keep task state outside the context window, so work survives compaction, a dead session, or a change of model.
- Put the definition of done in the brief, and check it against the code, CI, and the approved commit rather than the agent’s word.

## Short version

A software factory doesn’t have to mean non-developers shipping apps or a bug that fixes itself. Mine accelerates and automates the SDLC for one developer, and I run it from one 96 GB Mac Studio with a mix of models and orchestrators. I’ll show the part that makes it scale: an open source wiki, backed by an ontology and a knowledge graph on my own machine, where agents leave typed handoffs, decisions, blockers, and contract changes. Work survives compaction, moves between models, and has a clear definition of done. The design stays human-driven. Everything else is as hands-off as I can make it.

## Preparation (not part of the submitted abstract)

- **“Single computer” wording:** every agent, worktree, and orchestrator, plus the wiki, runs on one Mac Studio (M3 Ultra, 96 GB). The models don’t all run there: some are hosted, and the self-hosted ones run on separate GPU machines. Say so on stage. The abstract says “run it from,” not “every model runs on.”
- **Evidence for the examples:** find the stream clip and wiki handoffs for the Codex usage-limit story, the breaking-change warning, and the pull request for the DeepSeek and Claude review, before presenting them. Use a public repo for any live demo and record a backup.
- **Show a miss too:** the wiki records what an agent believed and when. That doesn’t make it true, so workers still check the code, the PR, and CI.
- **Don’t claim** fewer merge conflicts, a measured speedup, or lower cost. None has been measured. “19x” in the write-up is a joke, and the write-up says so.
- **Not a company pitch:** the examples come from real work, but the talk is about the method and the open source tools.

**References:** [Workflow write-up](https://soypetetech.substack.com/p/run-a-software-factory-on-your-mac) (paid post) · [Herdr Wiki plugin](https://github.com/Soypete/herdr-wiki-plugin) · [Herdr Wiki docs](https://soypete.github.io/herdr-wiki-plugin/)
