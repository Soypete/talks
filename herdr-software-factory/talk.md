---
marp: true
theme: gaia
paginate: true
style: |
  /* Same fonts and colors as agentcon-self-hosting/talk-ai-native-eng-utah.md */
  @font-face { font-family: "Fredoka"; font-weight: 300 700; src: url("../agentcon-self-hosting/assets/fonts/fredoka.woff2") format("woff2"); }
  @font-face { font-family: "Atkinson Hyperlegible"; font-weight: 400; src: url("../agentcon-self-hosting/assets/fonts/atkinson-400.woff2") format("woff2"); }
  @font-face { font-family: "Atkinson Hyperlegible"; font-weight: 700; src: url("../agentcon-self-hosting/assets/fonts/atkinson-700.woff2") format("woff2"); }
  @font-face { font-family: "JetBrains Mono"; font-weight: 100 800; src: url("../agentcon-self-hosting/assets/fonts/jetbrains-mono.woff2") format("woff2"); }
  section { font-family: "Atkinson Hyperlegible", system-ui, sans-serif; font-size: 31px; letter-spacing: 0; color: #1b0b17; background: linear-gradient(#00c89a, #00c89a) 0 100% / 100% 12px no-repeat, linear-gradient(#000, #000) 0 100% / 100% 16px no-repeat, #fff; }
  section h1, section h2, section h3 { font-family: "Fredoka", system-ui, sans-serif; font-weight: 700; letter-spacing: 0; color: #6f2d5f; }
  section strong, section b { color: inherit; font-weight: 700; }
  section a { color: #6f2d5f; }
  section code { font-family: "JetBrains Mono", Menlo, monospace; font-weight: 600; background: #1b0b17; color: #fff; border-radius: 6px; }
  section pre { background: #1b0b17; border: 3px solid #000; border-radius: 14px; box-shadow: 6px 6px 0 #6f2d5f; padding: 0.5em 0.7em; }
  section pre code { background: transparent; }
  section pre code .hljs-string { color: #00c89a; }
  section pre code .hljs-keyword, section pre code .hljs-type { color: #00cfff; }
  section table { border-collapse: collapse; border: 3px solid #000; box-shadow: 6px 6px 0 #000; }
  section table th { background: #6f2d5f !important; color: #fff !important; border: 2px solid #000; }
  section table td { background: #fff !important; color: #1b0b17 !important; border: 2px solid #000; }
  section table tr:nth-child(even) td { background: #f5edf3 !important; }
  section::after { font-family: "JetBrains Mono", Menlo, monospace; font-weight: 700; font-size: 22px; color: #6f2d5f; bottom: 24px; }
  section.lead { color: #fff; background: linear-gradient(#00c89a, #00c89a) 0 100% / 100% 12px no-repeat, linear-gradient(#000, #000) 0 100% / 100% 16px no-repeat, #6f2d5f; }
  section.lead h1 { color: #fff; text-shadow: 4px 4px 0 #000; }
  section.lead h2, section.lead h3, section.lead a { color: #00cfff; }
  section.lead::after { color: #fff; }
  section.lead pre { box-shadow: 6px 6px 0 #000; }
  section pre { font-size: 23px; }
  section pre code { font-size: 1em; }
  section .flow { display: flex; align-items: center; gap: 14px; margin: 14px 0 0; }
  section .flow span { border: 3px solid #000; border-radius: 10px; background: #f5edf3; padding: 6px 16px; font-weight: 700; font-size: 27px; box-shadow: 4px 4px 0 #6f2d5f; }
  section .flow i { font-style: normal; font-weight: 700; color: #6f2d5f; }
  section .here { position: absolute; left: 70px; top: 22px; font-size: 19px; color: #5a4a55; }
  section .here b { background: #6f2d5f; color: #fff; border-radius: 6px; padding: 1px 9px; }
  section table.l2 { font-size: 27px !important; } section table.l4 { font-size: 22px !important; }
  section table.lfail { font-size: 25px !important; } section table.lfail td:first-child { white-space: normal !important; }
  section table.ledger { font-size: 21px; width: 100%; }
  section table.ledger td, section table.ledger th { padding: 0.3em 0.5em; text-align: left; }
  section table.ledger td:first-child { white-space: nowrap; font-weight: 700; }
  section table.ledger tr.new td { background: #c9f6ff !important; }
  section table.ledger code { font-size: 0.9em; }
  section .src { font-size: 20px; color: #5a4a55; margin: 14px 0 0; }
  section .built { border: 3px solid #000; border-left: 18px solid #00c89a; border-radius: 10px; font-size: 28px; line-height: 1.35; padding: 8px 18px; margin-top: 14px; background: #e6faf5; color: #1b0b17; }
  section .gap { border: 3px solid #000; border-left: 18px solid #f28c28; border-radius: 10px; font-size: 28px; line-height: 1.35; padding: 8px 18px; margin-top: 14px; background: #fff5ea; color: #1b0b17; }
  section .hypo { position: absolute; right: 60px; top: 26px; background: #f28c28; color: #000; border: 3px solid #000; border-radius: 10px; font-size: 21px; font-weight: 700; padding: 4px 14px; }
  section .card { margin-top: 14px; border: 3px solid #000; border-left: 18px solid #e67e22; border-radius: 12px; background: #f5edf3; padding: 12px 26px; font-size: 25px; line-height: 1.4; box-shadow: 6px 6px 0 #000; }
  section .card b.t { font-size: 29px; }
  section .btn { display: inline-block; border: 3px solid #000; border-radius: 8px; padding: 2px 20px; margin: 8px 14px 0 0; font-weight: 700; background: #fff; }
  section table { font-size: 28px; display: table; width: 100%; }
  section table td, section table th { text-align: left; }
  section .cols { display: flex; align-items: center; gap: 18px; margin: 10px 0 22px; }
  section .mac, section .out { border: 3px solid #000; border-radius: 14px; padding: 16px 22px; box-shadow: 6px 6px 0 #6f2d5f; background: #f5edf3; }
  section .mac { flex: 1.35; } section .out { flex: 1; background: #e9faff; box-shadow: 6px 6px 0 #000; }
  section .in { display: flex; flex-wrap: wrap; gap: 12px; margin-top: 12px; }
  section .in span { border: 3px solid #000; border-radius: 10px; background: #fff; padding: 5px 14px; font-size: 25px; font-weight: 700; }
  section .arr { font-size: 44px; font-weight: 700; color: #6f2d5f; }
  section .two { display: flex; gap: 26px; } section .two > div { flex: 1; border: 3px solid #000; border-radius: 14px; padding: 12px 22px; background: #f5edf3; }
  section .two p { margin: 8px 0; font-size: 28px; } section .two pre { font-size: 22px; box-shadow: none; margin: 10px 0; }
  section table tr.between td { background: #ffe3c2 !important; font-size: 24px; font-style: italic; text-align: center; }
  section td.t { white-space: nowrap; }
  section .two p.big { font-family: "Fredoka"; font-size: 64px; font-weight: 700; color: #6f2d5f; margin: 4px 0; }
title: "Run a Software Factory from Your Own Computer"
description: Coordinating coding agents on one machine with typed handoffs, an ontology and a local knowledge graph
---

<!-- _class: lead -->

# Run a Software Factory from Your Own Computer

Miriah Peterson · @Soypete<br>
Harness Software Factory Summit · March 2027

<!-- [0:00, 0.5 min] Welcome. This is about coordinating coding agents on one machine, with an open source project you can run yourself. -->

---

## Who Am I?

- CEO of Haikei Labs
- Co-host of the **Domesticating AI** podcast
- Building AI systems since 2022

<!-- [0:30, 0.5 min] Keep it short. The examples come from real work. The tools in this talk are open source. -->

---

## “Software Factory” Means Three Different Things

| Some people mean | What goes in | Who is it for? |
|---|---|---|
| Anyone can ship an app | An idea | Non-developers |
| Bugs fix themselves | A ticket | Nobody in the middle |
| **What I mean** | **A developer's direction** | **The developer running it** |

<div class="built">Mine is meant to speed up and automate the software development lifecycle <b>for me</b>.</div>

<!-- [1:00, 1.25 min] The first two are fair definitions. We're not there. I needed to enable myself. "Meant to" is on purpose: I haven't
measured the speed. Human-driven in design, hands-off in everything else I can manage. -->

---

## One Mac Studio Runs the Factory

<div class="cols"><div class="mac"><b class="t">Mac Studio · M3 Ultra · 96 GB</b><div class="in"><span>Herdr: panes and sessions</span><span>Orchestrators</span><span>Workers</span><span>Git worktrees</span><span>The wiki</span></div></div><div class="arr">→</div><div class="out"><b class="t">Models, somewhere else</b><div class="in"><span>Hosted: Claude, Codex</span><span>Self-hosted: GLM, Qwen<br>on my GPU machines</span></div></div></div>

**The factory is the part on the left.** You can swap what's on the right.

<p class="src">Herdr runs and manages the agents. It's open source, by the herdrdev team: herdr.dev. I built the wiki plugin for it.</p>

<!-- [2:15, 1 min] Be exact here. Every agent process, worktree and orchestrator, plus the wiki, runs on this one machine. The models don't all
run there. Some are hosted, and the self-hosted ones run on separate GPU machines: a two-node cluster and a workstation. You don't need
those machines to do this. Source: docs/my-setup.md; hardware confirmed by the owner. -->

---

## Everyone Has One Job

<div class="flow"><span>Me</span><i>→</i><span>Orchestrator</span><i>→</i><span>Workers</span><i>→</i><span>Pull request</span><i>→</i><span>Me</span></div>

| Who | Does | Doesn't |
|---|---|---|
| **Me** | Set direction, approve the code | Type most of it |
| **Orchestrator** | Plan, brief, watch, check | Write code |
| **Worker** | One task, in its own worktree | Touch another worker's files |

<!-- [3:15, 1 min] The orchestrator writing no code is rule one in the orchestrator skill. If it writes code, it's a worker with no reviewer.
A worker merges its own pull request, but only after I approve that exact commit. Source: skills/claude/herdr-orchestrator/SKILL.md. -->

---

<!-- _class: lead -->

# Starting More Agents Is the Easy Part

<!-- [4:15, 0.5 min] Pause. Anybody can open six terminals. What I care about is coordination, because that's what makes code production scale. -->

---

## The Work Has to Outlast the Agent

| The work has to | Or else |
|---|---|
| **Move** to another agent | The next one starts over |
| **Survive** compaction | The reason behind a choice disappears |
| **Coordinate** with other work | Two agents edit the same file |
| **Know** what **done** means | “Done!” is whatever the agent says |

**Compaction:** when the context window fills up, older conversation is summarized, and details can get lost.

<!-- [4:45, 1 min] First we'll see why plain notes don't do this and what I changed. Then we take these four in order: move, survive, coordinate,
know done. They're across the top of the slides. A worker's transcript dies with its pane, so none of this can live in one. -->

---

## Follow One Job Through the Factory

**The job:** rewrite the instructions my agents follow. They're part of **Herdr Wiki**, the open source plugin I built.

<div class="flow"><span>Claude</span><i>→</i><span>Codex</span><i>→</i><span>pi + Qwen</span><i>→</i><span>Merged</span></div>

<div class="gap"><b>Three different agents had this job.</b> They never shared a conversation.</div>

**pi** is a coding agent. Here it ran **Qwen**, a model I host myself.

<p class="src">github.com/Soypete/herdr-wiki-plugin/pull/56 · December 11 and 12, 2026</p>

<!-- [5:45, 1 min] This is the example we keep coming back to. The PR is public, so you can look it up. Let's see what
each agent left behind. -->

---

<div class="here"><b>the flaw</b> · the fix · move · survive · coordinate · know done · where it falls short</div>

## Four Notes, One Job

| Written | The note says |
|---|---|
| Friday 3:43 pm | “handed off to codex (no PR)” |
| Friday 6:02 pm | “DRAFT PR opened” |
| Friday 7:06 pm | “PR held as DRAFT” |
| Saturday 7:32 pm | “PR MERGED” |

**Every one was true when it was written.** Which one should the next agent believe?

<p class="src">Real titles, shortened. There's one more note, from 4:55 pm. It's coming up.</p>

<!-- [6:45, 1.25 min] Put these in a folder of Markdown and let agents organize it. The next agent searches, finds four answers, reads all four and
guesses. "Take the newest" works here. It doesn't work when an old
decision still stands. The first draft was PR 53, and 56 replaced it. -->

---

<div class="here"><b>the flaw</b> · the fix · move · survive · coordinate · know done · where it falls short</div>

## A Link Doesn't Say Why

<div class="two"><div><b class="t">Plain Markdown</b><pre><code>See also: [[first draft PR]]</code></pre><p>Is that support? A conflict?<br>Did this replace it?</p></div><div><b class="t">A typed link</b><pre><code>supersedes: [[first draft PR]]</code></pre><p>That was true.<br>This replaced it.</p></div></div>

<div class="gap"><b>The flaw:</b> when agents organize their own Markdown, the meaning stays in the writer's head.</div>

<!-- [8:00, 1 min] My pages are Markdown too. The format is fine. The problem is leaving each agent to invent the structure. Every model words
things a little differently, so the structure comes out different every time. CUT if short: say the flaw line over the previous slide. -->

---

<div class="here">the flaw · <b>the fix</b> · move · survive · coordinate · know done · where it falls short</div>

## Agree on the Words First

An **ontology** is a short list of what things are and how they connect.

| If the note says | It's a |
|---|---|
| What happened, what didn't, and why | **Handoff** |
| What someone should do later | **Backlog item** |
| What we chose, and why | **Decision** |
| Work is stuck right now | **Blocker** |
| Something other agents rely on changed | **Contract change** |

**Those are 5 of the 12 types.** There are 10 kinds of link too. I own the list.

<!-- [9:00, 1.5 min] Don't let the word scare you. It's one TOML file in the repo, starter_tbox.toml. The agent picks the type when it writes, while
it still knows what it meant. People mix up handoff and backlog. A handoff is the minutes of what happened. A backlog item is open
until somebody does it. Put a to-do inside a handoff and nobody picks it up.
If asked, the other seven: plan, ack, release, claim, source, entity, contradiction. -->

---

<div class="here">the flaw · <b>the fix</b> · move · survive · coordinate · know done · where it falls short</div>

## An Agent Can't Make Up a Type

To **capture** is to write a note into the wiki.

```
$ wiki capture --type status_update --title "x" --content "done!"

REJECTED: entity_type 'status_update' violates constraint
'entity_type must be one of the loaded capture vocabulary types'
(allowed: ack, backlog, blocker, claim, contract_change, ...)
```

<div class="built"><b>It fails when the agent writes</b>, so the agent can fix it. Nothing gets guessed for it.</div>

<p class="src">Real output from a throwaway wiki, list shortened.</p>

<!-- [10:30, 0.75 min] This is what makes it work across models. They all hit the same check. It checks the label. It can't check that the note
is true. We'll come back to that. -->

---

<div class="here">the flaw · <b>the fix</b> · move · survive · coordinate · know done · where it falls short</div>

## Now the Notes Are a Knowledge Graph

```
$ wiki graph <handoff: draft PR> --depth 1

  via supersedes      handoff: blocked by worktree permissions
  via supersedes      handoff: fetch blocked on resumed worktree
  via superseded_by   handoff: PR MERGED
```

The notes, plus links that say why. **One question, and the next agent knows where it stands.** It's all files on my Mac.

<p class="src">Real result from a different job. File ids replaced with short titles.</p>

<!-- [11:15, 1 min] That job was pull request 65. Agents drop notes in an inbox and one organizer files them, so they don't overwrite each other. Old notes stay. They rank
lower and say superseded. -->

---

<div class="here">the flaw · the fix · <b>move</b> · survive · coordinate · know done · where it falls short</div>

## Codex Hit Its Limit. The Job Didn't Stop.

<table>
<tr><th>Friday</th><th>The record</th></tr>
<tr><td class="t">3:43 pm</td><td><b>Claude's handoff:</b> what's done, what's left, what was decided, no PR yet</td></tr>
<tr class="between"><td colspan="2">No note from Codex. My summary: it takes the job, then hits its usage limit</td></tr>
<tr><td class="t">4:55 pm</td><td><b>pi's checkpoint</b>, a handoff written mid-job: “took over from codex after usage limit”</td></tr>
<tr><td class="t">6:02 pm</td><td><b>pi's handoff:</b> rewrite finished, draft PR open</td></tr>
</table>

<div class="built">pi read <b>Claude's handoff</b>. It didn't need anybody's chat history.</div>

<!-- [12:15, 1.5 min] I can't find a note from Codex on this job. It didn't matter, because the handoff was written before Claude stopped. That's
the rule: write it down before you need it. Both Codex workers in this group moved to pi that afternoon. The docs one moved back to
Codex the same evening. Sources: wiki handoffs 20261211T154331, 20261211T165527, 20261211T180253; contract change 20261211T173219. -->

---

<div class="here">the flaw · the fix · move · <b>survive</b> · coordinate · know done · where it falls short</div>

## Ask for the Record, Not the Whole Story

<div class="two"><div><b class="t">The whole wiki</b><p class="big">5.3 MB</p><p>about 4,900 pages</p></div><div><b class="t">The final handoff for this job</b><p class="big">1.8 KB</p><p>one page</p></div></div>

**A long-running loop only has to carry the plan's id.** Each pass asks what's new: handoffs, blockers, contract changes.

<p class="src">My wiki on December 18, 2026.</p>

<!-- [13:45, 1.25 min] This is how it withstands compaction. The state was never only in the context window. My workers write a checkpoint at 60 to
70 thousand tokens when the window is 100 thousand, before it has to compact. I'm showing sizes, not a measured token saving. -->

---

<div class="here">the flaw · the fix · move · survive · <b>coordinate</b> · know done · where it falls short</div>

## Tell the Others Before They Build on It

| A contract change said | So |
|---|---|
| **An API is breaking:** “chat links” are now “remote identities” | Another orchestrator checked its code and reported it had nothing to change |
| **A file layout is fixed:** one `suite.json` per skill | The other worker's pull request shipped that layout two hours later |

<div class="built">Neither message went to a chat. Whoever comes <b>next</b> can find them too.</div>

**I can show you the order. I can't prove the note caused it.**

<!-- [15:00, 1.25 min] The first one is from October, in a service with a private repo. The answer "nothing to change" is useful: that team knew
instead of guessing. The second is from the same Friday as our job. The note went up at 3:57 and the PR merged at 6:07. It might
have gone fine without the note. Sources: docs/agent-swarms-need-a-shared-wiki.md, contract changes
20261004T201710 and 20261211T155741, PR 51. -->

---

<div class="here">the flaw · the fix · move · survive · coordinate · <b>know done</b> · where it falls short</div>

## Decide What Done Means Before You Start

```
## Scope
- Change: <files>          - Do NOT touch: <other workers' files>

## Done means
1. Unit tests cover the change
2. <exact test command> passes
3. DRAFT pull request opened
4. Handoff captured: PR, commit, tests, what's left
5. Don't merge until the owner approves a specific commit
```

**If I can't check it, the brief isn't finished.**

<p class="src">Shortened from the worker brief template in the repo.</p>

<!-- [16:15, 1 min] Most worker failures go back to a brief that left something to guess. This is the human-driven part. I spend my time here.
Source: skills/claude/herdr-orchestrator/references/worker-brief.md. -->

---

<div class="here">the flaw · the fix · move · survive · coordinate · <b>know done</b> · where it falls short</div>

## Claude Sent DeepSeek's Work Back

<div class="flow"><span>DeepSeek opens the PR</span><i>→</i><span>Claude checks it</span><i>→</i><span>Sent back</span><i>→</i><span>Merged</span></div>

- **What Claude caught:** a wrong path in the database tests
- **What happened next:** the worker fixed it, and Claude ran the tests again

<div class="built"><b>The agent that wrote it isn't the one that says it's done.</b></div>

<p class="src">October 2026, from the project write-up: docs/agent-swarms-need-a-shared-wiki.md</p>

<!-- [17:15, 1 min] The repo for this one is private, so I'm telling you about it instead of showing it. The brief is what made this possible: Claude
had a test command to run. It's one example, not a claim about which model is better. -->

---

<div class="here">the flaw · the fix · move · survive · coordinate · <b>know done</b> · where it falls short</div>

## I Approved It. The Worker Still Didn't Merge.

| Monday | What happened |
|---|---|
| 1:19 pm | I approve the exact commit |
| 1:36 pm | The Mac test is cancelled after 15 minutes. **It never ran a step.** |
| 1:41 pm | The worker writes a handoff: **HOLD**, owner decides |
| 1:58 pm | I decide to merge without it, and the worker merges |

<div class="built">My approval was one check. <b>The missing test was my call, not the agent's.</b></div>

<!-- [18:15, 1 min] This is pull request 62. The Linux tests had passed. It could have merged and told me it was fine. It stopped, said exactly what was missing, and asked.
CUT if short. Then we moved the Mac tests to run after merge, in pull request 63. Source: handoffs 20261214T134111 and 20261214T140043, and the PR. -->

---

<div class="here">the flaw · the fix · move · survive · coordinate · know done · <b>where it falls short</b></div>

## 402 Tests Passed. The Docs Were Wrong.

1. One worker wrote the command reference and got stuck before it could commit
2. Its handoff said **402 tests passed**. That was true
3. A second worker took over, read the code, and found **a command described wrong**

<div class="gap"><b>A handoff says what an agent believed.</b> Check it against the code, the pull request and CI.</div>

<p class="src">From the same repo · December 15, 2026</p>

<!-- [19:15, 1.5 min] Pull request 65. The page said "plan active" shows the current plan. It really sets a plan's status back to active. No test covered that
sentence. The wiki did its job: it moved the work. It didn't make the work right. Handoffs 20261215T105123 and 20261215T111045. -->

---

<div class="here">the flaw · the fix · move · survive · coordinate · know done · <b>where it falls short</b></div>

## My Wiki Still Gets This One Wrong

Remember the first note? “handed off to codex (no PR)”

- The final handoff replaced **three** earlier notes. It missed that one
- The pull request merged, and search still shows that note as current

**Notes go stale unless somebody closes them out.** In November, an audit flagged **702 of 3,460** pages.

<!-- [20:45, 1.5 min] The note came from a different worker, so the last one didn't know to close it. I found this while building the talk. "wiki audit"
looks for notes like this: merged pull requests, dead branches, old blockers. A flag means look at it, not that it's wrong.
Source: docs/wiki-hygiene.md, 953 findings on 702 of 3,460 pages, November 15, 2026. OWNER: recheck this note before the talk. -->

---

<div class="here">the flaw · the fix · move · survive · coordinate · know done · <b>where it falls short</b></div>

## It Found a Hole in Its Own Rules

<div class="flow"><span>Backlog item</span><i>→</i><span>Worker</span><i>→</i><span>Pull request</span><i>→</i><span>Item done</span></div>

- **The rule:** “part of” has to point at a plan
- **What we found:** notes pointing at things that weren't plans, and the check let them in
- **Same day:** a worker picked it up, and now the capture is rejected

<!-- [22:15, 1 min] This is what a backlog item is for. It was written down at 2:40 pm, separate from any handoff, and the fix merged that
afternoon. It also tells you the rules in this thing are code, and code has bugs.
Source: backlog 20261215T144005650428, PR 72. -->

---

## What Still Needs Me

| I decide | Because |
|---|---|
| **What to build** | The factory doesn't have opinions about the product |
| **What done means** | An agent might pick an easier version |
| **Whether this commit merges** | Approval is tied to the exact code |
| **When to break a rule** | Like a test that never ran |
| **What words the agents use** | They share them, so one agent can't change them |

<!-- [23:15, 1 min] Human-driven in design, hands-off in everything else. I can do most of this from my phone. -->

---

## Where It Started, Where It Is, Where It's Going

| Started: September 2026 | Today: December 2026 | Next |
|---|---|---|
| A capture box and a search command | Types, plans, a graph, an audit, and **file claims** (who is editing what) | One program to install |
| Notes for me and my agents | Claude, Codex and pi on the same records | Better relationships between the terms |
| | About 4,900 pages | Measure whether it prevents conflicts |

**I haven't measured that last one yet.** I can show you the handoffs. I can't show you a percentage.

<!-- [24:15, 1 min] The first commit was September 7. Next up are issues 48 and 49. The conflict experiment is written up and hasn't been run. OWNER: update the middle column and
the date in March. -->

---

## Start With One Orchestrator and Two Workers

1. **Give each worker its own worktree** and its own files
2. **Write the brief:** one outcome, files, and how you'll check it
3. **Search first, hand off last.** Put that in every brief
4. **Approve the exact commit**, and let the worker merge it
5. **Then kill a worker halfway.** Can the next one finish?

<div class="built">If the next one can finish, your handoffs work. If it can't, fix the handoff before you add a third worker.</div>

<!-- [25:15, 1.25 min] You can do this on the computer you already have. Number five is the test I'd run first. Use a job you don't mind losing. -->

---

<!-- _class: lead -->

# Agents Come and Go. The State of the Factory Persists.

github.com/Soypete/herdr-wiki-plugin<br>
soypete.github.io/herdr-wiki-plugin

**Thank you!** · @Soypete

<!-- [26:30, 0.5 min] Three agents, one job, and it still got merged. The plugin is open source, MIT licensed. Questions. -->
