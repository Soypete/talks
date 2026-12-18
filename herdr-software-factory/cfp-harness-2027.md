# Run a Software Factory from Your Own Computer

**Event:** [Harness Software Factory Summit](https://www.harness.io/event/software-factory-summit), virtual, March 10, 2027. CFP closes December 31, 2026; speakers hear back January 15, 2027.  
**Speaker:** Miriah Peterson | **Topics:** Agent design and orchestration; verification and evidence | **Status:** Draft; not submitted.

## Abstract

“Software factory” has a lot of definitions. Some people mean a way for non-developers to ship software. Some mean a bug goes in one end and a fix comes out the other with nobody in between. We’re not there. I mean something that accelerates and automates the software development lifecycle for the developer running it. I needed to enable myself, so I built one, and I run all of it from one Mac Studio with 96 GB of memory.

I don’t much care about cost per PR. I care about scalable code production, and starting more agents turned out to be the easy part. Work has to move from one agent to the next. It has to survive context compaction. It has to stay coordinated across models, orchestrators, and tasks. And everybody involved has to agree on what “done” means.

I’ll show how I handle that with Herdr, which manages the agents, and the Herdr Wiki plugin, the open source shared memory I built for them. Everybody wants to hand agents a pile of Markdown and let them self-organize. Mine have to follow a schema. A handoff says what actually happened. A backlog item says what still needs to happen. A decision, a blocker, and a contract change each have their own type too, and if an agent invents a new one, the capture is rejected. That’s how Claude, Codex, and the models I host myself can tell each other about a breaking change in the same way.

Then we’ll follow the work. During a recent livestream, both of my Codex workers hit their usage limits. The branches were still there, but a branch doesn’t tell you what got finished. The handoffs did, so I could start a new session with a different model and keep going. In another task, a DeepSeek worker opened a pull request, and Claude ran the tests, found a problem, and sent it back. I wasn’t involved in that exchange. Agents come and go. The state of the factory persists.

It’s human-driven in design and hands-off in everything else. I set the direction, and each worker gets a bounded task, files it owns, and acceptance criteria. I review the result before it merges. I’ll cover where this started, what runs today, and what still needs me. You’ll leave knowing how to start with one orchestrator and two workers on the computer you already have.

## Takeaways

- Define a software factory by the work it takes off a developer, and say plainly which decisions stay with you.
- Classify agent messages when they’re written. Keep what happened (a handoff) separate from what still needs to happen (a backlog item), so the next agent doesn’t have to read a transcript.
- Keep task state outside the context window, so work survives compaction, a dead session, or a change of model.
- Put the definition of done in the brief, and check it against the code, CI, and the approved commit rather than the agent’s word.

## Short version

A software factory doesn’t have to mean non-developers shipping apps or a bug that fixes itself. Mine accelerates and automates the SDLC for one developer, and I run it from one 96 GB Mac Studio with a mix of models and orchestrators. I’ll show the part that makes it scale: a shared wiki where agents leave typed handoffs, decisions, blockers, and contract changes, so work survives compaction, moves between models, and has a clear definition of done. The design stays human-driven. Everything else is as hands-off as I can make it.

## Preparation (not part of the submitted abstract)

- **“Single computer” wording:** every agent, worktree, and orchestrator, plus the wiki, runs on one Mac Studio (M3 Ultra, 96 GB). The models don’t all run there: some are hosted, and the self-hosted ones run on separate GPU machines. Say so on stage. The abstract says “run it from,” not “every model runs on.”
- **Evidence for the two stories:** find the stream clip and wiki handoffs for the Codex usage-limit story, and the pull request for the DeepSeek and Claude review, before presenting them. Use a public repo for any live demo and record a backup.
- **Show a miss too:** the wiki records what an agent believed and when. That doesn’t make it true, so workers still check the code, the PR, and CI.
- **Don’t claim** fewer merge conflicts, a measured speedup, or lower cost. None has been measured. “19x” in the write-up is a joke, and the write-up says so.
- **Not a company pitch:** the examples come from real work, but the talk is about the method and the open source tools.

**References:** [Workflow write-up](https://soypetetech.substack.com/p/run-a-software-factory-on-your-mac) (paid post) · [Herdr Wiki plugin](https://github.com/Soypete/herdr-wiki-plugin) · [Herdr Wiki docs](https://soypete.github.io/herdr-wiki-plugin/)
