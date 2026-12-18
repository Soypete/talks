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
  section .src { font-size: 20px; color: #5a4a55; margin: 14px 0 0; }
  section .built { border: 3px solid #000; border-left: 18px solid #00c89a; border-radius: 10px; font-size: 28px; line-height: 1.35; padding: 8px 18px; margin-top: 14px; background: #e6faf5; color: #1b0b17; }
  section .gap { border: 3px solid #000; border-left: 18px solid #f28c28; border-radius: 10px; font-size: 28px; line-height: 1.35; padding: 8px 18px; margin-top: 14px; background: #fff5ea; color: #1b0b17; }
  section table { font-size: 28px; display: table; width: 100%; }
  section table td, section table th { text-align: left; }
  section { font-size: 30px; }
  section li { margin: 6px 0; }
  section .huge { font-family: "Fredoka"; font-weight: 700; font-size: 190px; line-height: 1; margin: 0 0 20px; color: #fff; text-shadow: 7px 7px 0 #000; }
title: "You Cannot Review Every Agent Action"
description: Three questions to ask when agents do more than people can review
---

<!-- _class: lead -->

# You Cannot Review Every Agent Action

## So what do you do instead?

Miriah Peterson · @Soypete<br>
AI Software Factory Summit · February 2027

<!-- [0:00, 0.5 min] Welcome. We have an hour. About 45 minutes of talk and then your questions. -->

---

## Who Am I?

- CEO of Haikei Labs
- Co-host of the **Domesticating AI** podcast
- Building AI systems since 2022

<!-- [0:30, 0.5 min] Keep it short. -->

---

<!-- _class: lead -->

<p class="huge">17,600</p>

## Actions recovered from one autonomous agent

Hugging Face intrusion · July 9 to 13, 2026

<!-- [1:00, 1.5 min] Start with the number and wait. In July an autonomous agent broke into Hugging Face. It was running a cyber-capability
evaluation for OpenAI, based on a benchmark called ExploitGym. Hugging Face published the timeline on July 27. These are about 17,600
attacker actions "that we were able to recover", so it's a floor. This was an attacker, not a coworker. I'm using it for the volume.
Source: huggingface.co/blog/agent-intrusion-technical-timeline. -->

---

## How Do You Read 17,600 Actions?

Hugging Face worked backward, after it was over:

- They recovered **the agent's own logs** from a sandbox it had used
- An **AI model** helped them decode what it had run
- They matched it to **their own platform logs**

<div class="built">They could answer “what happened?” because <b>somebody's logs had it</b>.</div>

<!-- [2:30, 1.5 min] They grouped it into about 6,280 clusters, and used open-weights models, GLM-5.2 in particular, to decipher most of the
payloads. So nobody sat there and approved 17,600 things. The useful question wasn't "who reviewed this?" It was "can we put it back
together?" Keep that one. It's our third question. -->

---

## Review Doesn't Grow With the Factory

| Agents | What you do |
|---|---|
| **1** | Read the diff |
| **10** | Skim it |
| **100** | Approve it |
| **1,000** | Hope |

**More agents means more to review. It doesn't give you more reviewers.**

<!-- [4:00, 1.5 min] Ask for hands: who has approved a pull request this month they didn't really read? This is how it feels, not a study. The
whole idea of a software factory is more agents and more output, so this problem comes built in. -->

---

## Two Bad Answers

| Review everything | Review nothing |
|---|---|
| The factory stops | The factory runs |
| You bought expensive autocomplete | Nobody can say what it did |

**Both are easy to say. Neither one is a design.**

<!-- [5:30, 1 min] I hear both of these. The first usually turns into the second, because people get tired of clicking approve. -->

---

<!-- _class: lead -->

# “Did a Human See It?” Is the Wrong Question

<!-- [6:30, 0.5 min] Seeing it doesn't mean you understood it, and it doesn't mean you could have stopped it. -->

---

## Ask Three Questions Instead

| Question | What answers it |
|---|---|
| **1. Could this have happened at all?** | Policy |
| **2. On whose authority did it happen?** | Identity |
| **3. Can we reconstruct it afterward?** | Audit |

Routine work doesn't need a person while it runs.

<div class="gap"><b>The exception:</b> something rare that you can't take back can still wait for a person.</div>

<!-- [7:00, 1.5 min] These three are the talk. The exception matters. Publishing a release, deleting data, sending money: you can put a person in
front of those, because there are few of them. What doesn't work is putting a person in front of everything. -->

---

## One Job: Upgrade a Library in 120 Repos

<div class="flow"><span>Dana asks</span><i>→</i><span>Campaign agent</span><i>→</i><span>6 workers</span><i>→</i><span>120 repos</span></div>

For each repo: **upgrade the version, run the tests, open a pull request.**

That job asked for **342 actions**. Would you like to approve them one at a time?

<p class="src">A small demo I run offline. Dana, the repos and the library are made up. The checks, records and counts come from running it.</p>

<!-- [8:30, 1.5 min] This is the kind of job a lot of you run for real. We'll take this one job through all three questions. The code is in this
talk's folder: evidence/campaign_demo.py. Say clearly that it's a teaching example and not a production system. -->

---

<!-- _class: lead -->

# 1. Could It Have Happened?

<!-- [10:00, 0.5 min] The cheapest action to review is one that can't happen. -->

---

<div class="here"><b>1. could it happen</b> · 2. whose authority · 3. reconstruct it</div>

## Limit the Set, Not Each Action

| Review each action | Limit the set |
|---|---|
| One at a time, forever | Decide what can exist |
| More actions, more work | Same work for 10 or 10,000 |

You don't approve every SQL query your web app runs. **You decided which queries it can run.**

<!-- [10:30, 1.5 min] We already do this everywhere else in software. An API is a limited set. A role in a database is a limited set. Agents feel
new, so people forget they know how to do this. -->

---

<div class="here"><b>1. could it happen</b> · 2. whose authority · 3. reconstruct it</div>

## A Shell Isn't One Tool

<div class="flow"><span>AI model</span><i>→</i><span>bash</span><i>→</i><span>anything this account can do</span></div>

A shell is a way to **make new tools while it runs**.

<div class="gap"><b>You can't write a list of everything it might do.</b> So you can't write a good rule for it, and you can't review it ahead of time.</div>

<!-- [12:00, 1.5 min] I'm not saying never give an agent a shell. Put it in a sandbox, and know that the sandbox limits the damage. It doesn't tell
you what the agent meant to do. For the actions that leave the sandbox, use a typed tool. -->

---

<div class="here"><b>1. could it happen</b> · 2. whose authority · 3. reconstruct it</div>

## Give It Tools With a Shape

```python
TOOLS = {
    "upgrade_dependency": {"repo", "package", "to_version"},
    "run_tests":          {"repo"},
    "open_pull_request":  {"repo", "title", "body"},
    "publish_release":    {"repo"},
}
```

**That's the whole list.** You can review four tools on a Tuesday.

You review the tool once. **You don't review all 342 calls.**

<!-- [13:30, 2 min] This is from the demo. Compare it with "run this command in this repo". The shape is what lets you write a rule about the
version or the repo. If your team already uses recipes or codemods, you have this: the recipe is the thing you review.
"Once" means until the tool changes. A changed tool needs a new review. -->

---

<div class="here"><b>1. could it happen</b> · 2. whose authority · 3. reconstruct it</div>

## If No Rule Allows It, the Answer Is No

| The agent asks to | The rules say |
|---|---|
| Upgrade to an approved version | **Allow** |
| Upgrade to a version nobody approved | **Deny** |
| Change another team's repo | **Deny** |
| Publish a release | **Wait for a person** |
| Run `bash` | **Deny:** that tool doesn't exist |

**Plain code decides.** The AI doesn't get a vote.

<!-- [15:30, 2 min] Two workers in the demo asked for version 3.0.0. I made them do it, because a model will do that. It didn't matter why. No rule
allowed it. The release is the exception we talked about: it's rare and hard to take back, so it waits. -->

---

<!-- _class: lead -->

# 2. On Whose Authority?

<!-- [17:30, 0.5 min] So it was allowed. Allowed for whom? -->

---

<div class="here">1. could it happen · <b>2. whose authority</b> · 3. reconstruct it</div>

## “The Agent Did It”

<div class="flow"><span>Dana</span><i>→</i><span>Campaign agent</span><i>→</i><span>worker-1</span><i>→</i><span>a repo changes</span></div>

If every worker uses the same service account, the log has **one name** for all of them.

<div class="gap">“The AI decided” is a very convenient place for <b>responsibility to disappear</b>.</div>

<!-- [18:00, 1.5 min] The name gets lost at the first handoff. Shared credentials also make the damage bigger. In the Hugging Face timeline they say
they had "wrongly provisioned" a broker with one connector credential shared across clusters, and they're rebuilding it with one per
cluster. That's about reach, not about blame, but it's the same habit: one key for everybody. -->

---

<div class="here">1. could it happen · <b>2. whose authority</b> · 3. reconstruct it</div>

## Carry Two Names, Not One

| | Answers | In our job |
|---|---|---|
| **The workload** | What is running? | `worker-1` |
| **The person** | Who asked for this? | `dana` |

A service account gives you the first one. **It can't tell you the second.**

<!-- [19:30, 1.5 min] You need both. Only the person, and you can't find the broken worker. Only the worker, and you can't find out who wanted this.
For a scheduled job nobody clicked, the person is whoever owns the schedule. Somebody owns it. -->

---

<div class="here">1. could it happen · <b>2. whose authority</b> · 3. reconstruct it</div>

## Every Handoff Keeps the Person

```python
lead   = Caller(subject="dana", agent="campaign-agent")
worker = lead.delegate("worker-1")

worker.subject   # "dana"                 who asked
worker.agent     # "worker-1"             what is running
worker.chain     # ("campaign-agent",)    how we got here
```

`delegate` can change the agent. **It has no way to change the person.**

<!-- [21:00, 1.5 min] The important part is what you can't do. A worker can't hand off as somebody else. In production, don't let the agent type this
in: the person comes from your login, and the token should be signed. Agentware, an open source library I work on, has the same
delegate idea. -->

---

<div class="here">1. could it happen · <b>2. whose authority</b> · 3. reconstruct it</div>

## The Agent Gets Dana's Limits

Dana's team owns **114** of the 120 repos. The campaign asked for all of them.

| Repos | Who owns them | What happened |
|---|---|---|
| **114** | Dana's team | Went to the next rule |
| **6** | Platform team | **Denied** |

<div class="built">The bot account may be able to reach all 120. <b>Dana can't, so Dana's agent can't.</b></div>

<!-- [22:30, 1.5 min] The same goes the other way. If the agent is only meant to upgrade libraries, it doesn't get everything Dana can do. It gets
the smaller of the two. So the six denials are the system working: go and ask the platform team. -->

---

<!-- _class: lead -->

# 3. Can We Reconstruct It?

<!-- [24:00, 0.5 min] It happened, and somebody asked for it. Can you show me? -->

---

<div class="here">1. could it happen · 2. whose authority · <b>3. reconstruct it</b></div>

## What a Record Should Hold

| Keep | So you can answer |
|---|---|
| The person, the agent and the chain | Who asked, and what ran? |
| The tool and what it touched | What changed? |
| The decision, the rule and its version | Why was it allowed? |
| What was sent, or a fingerprint of it | Was it this exact input? |
| The result, the time and the cost | Did it work? What did we spend? |

**Write one for the denials too.**

<!-- [24:30, 2 min] This is what it should hold. I'm not telling you a library gives you all of it today. Check yours. The one I work on keeps the
arguments as they are and doesn't record cost. The demo skips time and cost, so add those. The rule version is the one people forget.
Without it you can't say which rules were running that day. -->

---

<div class="here">1. could it happen · 2. whose authority · <b>3. reconstruct it</b></div>

## One Record From Our Job

```
person    dana
agent     worker-1     via campaign-agent
tool      upgrade_dependency
sent      svc-007 · acme-http · 2.4.1
decision  deny
rule      outside-requester-scope     policy v1
result    not run
```

**You can read this in ten seconds.** Nobody has to remember anything.

<p class="src">Real record from the demo, laid out to read.</p>

<!-- [26:30, 1 min] CUT if short. This is action 19. It tells you who asked, what tried, and which rule said no. You know who to talk to next. -->

---

<div class="here">1. could it happen · 2. whose authority · <b>3. reconstruct it</b></div>

## Write It Down Before You Do It

| | What's true | What the log says |
|---|---|---|
| **Write only after** | The repo changed | *Nothing* |
| **Write before and after** | The repo changed | `started` |

I crashed the demo right after the change. The record still says `started`.

<div class="built"><b><code>started</code> with no ending means: go look.</b> A missing record means you don't know to look.</div>

<!-- [27:30, 1.5 min] It's the same record: one action id, opened before and closed after. The log only gets added to. If the first write fails,
don't act. I have a bot that still does this the wrong way around: it acts first and writes after. CUT if short. -->

---

<div class="here">1. could it happen · 2. whose authority · <b>3. reconstruct it</b></div>

## A Plain Hash Can Be Guessed

Logging everything copies **customer data and secrets** into your log. So people hash it.

| I logged | Can somebody get it back? |
|---|---|
| The SHA-256 of a 6-digit code | **Yes.** 483,921 guesses, under a second |
| A **keyed** digest of it | Not by guessing the code, unless they have the key |

**If it's short or easy to guess, a plain hash doesn't hide it.**

<!-- [29:00, 1.5 min] The first one really ran, in the demo. Hashing is fast, and there are only a million six-digit codes. A keyed digest, HMAC, mixes in
a secret. So keep the key away from the log. Say what it proves: the same input gives the same fingerprint. It doesn't prove who sent it. -->

---

<div class="here">1. could it happen · 2. whose authority · <b>3. reconstruct it</b></div>

## A Fingerprint Can't Be Read Back

| Field | Keep | Because |
|---|---|---|
| Repo, package, version | **The real value** | You'll search for it, and it isn't secret |
| Pull request text | **Keyed digest** | It could hold anything |
| A password or token | **Nothing** | It shouldn't get this far |

<div class="gap">With a digest you can check <b>“was it this?”</b> You can't ask <b>“what was it?”</b></div>

<!-- [30:30, 1.5 min] This is the tradeoff and you should make it on purpose, field by field. If you'll need to read it during an incident, keep it,
lock it down and give it an expiry date. If you change the key, old fingerprints stop matching new ones. Typed tools help here too,
because you have fields to decide about. -->

---

<div class="here">1. could it happen · 2. whose authority · <b>3. reconstruct it</b></div>

## Count From the Same Records

<div class="flow"><span>Records</span><i>→</i><span>Audit</span></div>
<div class="flow"><span>Records</span><i>→</i><span>Dashboard</span></div>

If your dashboard and your audit log disagree, **which one do you believe?**

<!-- [32:00, 1 min] CUT if short. Every number in this talk about the demo is counted from its records. You can keep your traces and metrics tools.
Just don't count the same thing two ways. -->

---

<!-- _class: lead -->

# So What Do People Review?

<!-- [33:00, 0.5 min] People still review. They review different things. -->

---

## Review Before and After, Not During

| Before | During | After |
|---|---|---|
| The tools | Routine work runs | Denials |
| The rules | Rare, permanent actions wait | Failures |
| Who can ask for what | | The first time something new happens |
| | | A sample of what was allowed |

<!-- [33:30, 2 min] Before is where the slow, careful thinking goes, because one decision covers every call. Do it again when the tool or rule
changes. After is where you find out you were wrong. The sample matters: denials only show you what the rules caught. Pick some allowed
actions at random and read them properly. -->

---

## 342 Actions, 12 to Look At

| How many | What happened | What I'd do |
|---|---|---|
| **6** | Denied: another team's repo | Ask the platform team |
| **2** | Denied: version nobody approved | Find out why the agent asked |
| **1** | Waiting: a release | Decide |
| **3** | Allowed, but the tests failed | Read the failure |

<div class="gap"><b>A long denial list can mean a bad rule.</b> Group by rule, so you fix it once.</div>

<p class="src">Counts from the demo. I chose how many would go wrong, so don't plan around these numbers.</p>

<!-- [35:30, 2 min] This is the difference between an approval queue and a denial queue. Each line tells you which rule, which agent and which person.
Don't promise that denials are rare. When you first turn this on, you could get a lot of them, and most could be your rules. -->

---

## Allowed, Recorded, and Wrong

Version 2.4.1 turns out to be bad. Every rule said yes.

| Ask the records | Answer |
|---|---|
| Which repos got it? | **112** |
| Which have a pull request open for it? | **109** |
| Which rule allowed it? | `upgrade_dependency-ok`, policy v1 |

<div class="built">The rules didn't stop it. <b>The records tell you exactly what to undo.</b></div>

<!-- [37:30, 2 min] This is my favorite one, because the controls didn't prevent it. The other three repos failed their tests, so they never got a
pull request. Now you can write one job to fix 112 repos, and one rule so 2.4.1 is never allowed again. The bad version is part of the
story I made up. The query really runs. -->

---

## What This Doesn't Fix

- **A permitted action can still be wrong.** We just saw one
- **A bad rule gets followed perfectly.** Every time
- **Access grows quietly.** Somebody adds a repo, and every record after that looks fine

**Audit tells you what happened. It doesn't tell you it should have.**

<!-- [39:30, 1.5 min] For the last one, compare who should have access with who does, on a schedule. The audit log won't raise its hand. And an
attacker, like the one we started with, goes around your tools. You still need normal security for that. -->

---

## Try It on One Tool

1. **Pick one tool** your agents use a lot
2. **Give it a shape:** named fields, no free-form commands
3. **Write the rules.** If nothing allows it, the answer is no
4. **Add the person** and the chain to every record
5. **Send the denials** to somebody who will read them

Then pick any action from last week. **Can you answer all three questions?**

<!-- [41:00, 1.5 min] You can start this on Monday. It's one tool, not the whole factory. If you can't answer one of the three questions, that's the
next thing to fix. -->

---

<!-- _class: lead -->

# You Cannot Review Every Action

## Limit the set. Carry the person. Record the decision.

Then review the tools, the rules and the surprises.

<!-- [42:30, 1 min] That's the difference between giving agents autonomy and walking away. The factory can run, and you can still say who asked, what
it touched and which rule let it. -->

---

<!-- _class: lead -->

# Thank You

## Questions?

Miriah Peterson · @Soypete

<!-- [43:30, 0.5 min] Leave this up for questions. Likely ones: what about agents that need a shell, who writes the rules, what does this do to
speed, how long to keep records. If nobody starts: "What's the one action you would never let run without you?" -->

---

## Sources

- **Hugging Face**, [Anatomy of a Frontier Lab Agent Intrusion](https://huggingface.co/blog/agent-intrusion-technical-timeline), July 27, 2026
- **NIST SP 800-162**, [Guide to Attribute Based Access Control (ABAC) Definition and Considerations](https://csrc.nist.gov/pubs/sp/800/162/upd2/final)
- **NIST FIPS 198-1**, [The Keyed-Hash Message Authentication Code (HMAC)](https://csrc.nist.gov/pubs/fips/198-1/final)
- **The demo**, `reviewing-agent-actions/evidence/campaign_demo.py` in [github.com/Soypete/talks](https://github.com/Soypete/talks)
- **Agentware**, [github.com/HaikeiLabs/Agentware](https://github.com/HaikeiLabs/Agentware), open source (Apache-2.0)

<!-- Backup slide. ABAC is the formal name for question one plus question two: decide from who is asking, what they want to do and what
it's about. NIST plans to move the HMAC standard into SP 800-224, so recheck that link in February. -->
