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
  section table.ledger { font-size: 21px; width: 100%; }
  section table.ledger td, section table.ledger th { padding: 0.3em 0.5em; text-align: left; }
  section table.ledger td:first-child { white-space: nowrap; font-weight: 700; }
  section table.ledger tr.new td { background: #c9f6ff !important; }
  section table.ledger code { font-size: 0.9em; }
  section .src { font-size: 20px; color: #5a4a55; margin: 14px 0 0; }
  section .gap { border: 3px solid #000; border-left: 18px solid #f28c28; border-radius: 10px; padding: 12px 20px; margin-top: 18px; background: #fff5ea; color: #1b0b17; }
  section .hypo { position: absolute; right: 60px; top: 26px; background: #f28c28; color: #000; border: 3px solid #000; border-radius: 10px; font-size: 21px; font-weight: 700; padding: 4px 14px; }
  section .card { margin-top: 14px; border: 3px solid #000; border-left: 18px solid #e67e22; border-radius: 12px; background: #f5edf3; padding: 12px 26px; font-size: 25px; line-height: 1.4; box-shadow: 6px 6px 0 #000; }
  section .card b.t { font-size: 29px; }
  section .btn { display: inline-block; border: 3px solid #000; border-radius: 8px; padding: 2px 20px; margin: 8px 14px 0 0; font-weight: 700; background: #fff; }
title: "The AI may be a black box but your agent doesn't have to be"
description: Following one message through a Discord moderation agent to find out what we can prove, what we can't, and who was accountable when
---

<!-- _class: lead -->

# The AI may be a black box but your agent doesn't have to be

Miriah Peterson · @Soypete<br>
AI Council 2027 · San Francisco

<!-- [0:00, 0.5 min] Welcome. We follow one message through one agent, and at every step we ask what we
can prove. Total talk: about 37 minutes. -->

---

## Who Am I?

- CEO of Haikei Labs
- Co-host of the **Domesticating AI** podcast
- Building AI systems since 2022

<!-- [0:30, 0.5 min] Keep it short. The agent in this talk is from my public tutorials. -->

---

<!-- _class: lead -->

# “I've completed the task.”

## How do you trust that it's actually been done?

<!-- [1:00, 1 min] Ask for hands: who has had an agent say the tests pass when they didn't? The message
on the slide is the only evidence most people have. It could be a blatant lie. "Lie" is shorthand: the
model does not need intent for the statement to be false. -->

---

## We've Always Said: Show Your Work

| The agent tells you | Someone else can show you |
|---|---|
| “I checked the message” | a request the server received |
| “It was a scam” | the scores and the rule that was applied |
| “I removed it” | the platform's own record |

**What an agent says is a claim. Evidence is a record the model didn't write.**

<!-- [2:00, 1.5 min] Between people, accountability has been "show your work": the receipt, the signature,
the working in the margin. An agent's final message is the student grading their own exam.
These three rows are illustrative examples. The rest of the talk uses one real codebase. -->

---

## Four Questions for Every Step

1. What can we prove **happened**?
2. What can we prove **didn't happen**?
3. What **can't** we prove?
4. Who was **accountable**, and at what time?

**“There's no log of it” answers question 3, not question 2.**

<!-- [3:30, 1 min] Question 2 is the hard one. A missing log line can mean it never happened, or that nobody
wrote it down. To prove a negative you need something stronger, like a permission the agent never had, or
an independent record that would have shown it. -->

---

## Two Ways to Ensure It

| Proactive: limits what can happen | Reactive: shows what did happen |
|---|---|
| permissions it never gets | decision log |
| checks at start-up | purge record |
| thresholds in code | weekly drift report |
| an owner-only check | the platform's own audit log |

**You need both. One limits the damage, the other finds it.**

<!-- [4:30, 1 min] Every item here exists in the example, except that the bot does not read the platform's audit
log. That is something a person checks. We come back to it. -->

---

## The Agent: a Discord Moderator

- Reads watched channels and **flags** messages for one person: me
- **Clef**, a decision model, scores the questions I supply
- Never deletes, times out, kicks or bans
- **Tested offline.** It hasn't run on a real server yet

**Human in the loop: the agent flags, I decide.**

<!-- [5:30, 1.5 min] Code: soypete-agent-tutorials/projects/clef-moderator, Chapter 8. On December 18, 2026,
347 offline tests passed, 1 skipped (the opt-in live check). Clef is Cloudflare's Apache-2.0 model:
https://huggingface.co/Cloudflare/clef
Some of you will say this is a workflow, not an agent. Fine. It is the simplest place to learn what evidence
looks like. I add autonomy at the end. -->

---

## One Message, End to End

<div class="flow"><span>Discord</span><i>→</i><span>pre-filter</span><i>→</i><span>queue</span><i>→</i><span>AI call</span><i>→</i><span>thresholds</span></div>
<div class="flow"><span>flag card</span><i>→</i><span>my decision</span><i>→</i><span>decision log</span><i>→</i><span>purge</span></div>

> FREE NITRO!! claim at disc0rd-gift.example/claim before it expires

A month later, the bot reports: `deleted text of 1 flag(s)`

**It says it's done. By the end, you can tell me if you believe it.**

<p class="src">Synthetic message sc-01. “Posted” at 12:00:00 on November 23, 2026.</p>

<!-- [7:00, 1.5 min] This message is made up, like every message in the project. The scores are real recorded
answers from Clef on 2026-11-23. The times come from a script that runs the real code with a clock I set:
evidence/walkthrough.py. Walk the path once with your finger, then go step by step. -->

---

## Before the Message: Powers It Never Gets

```python
FORBIDDEN_PERMISSIONS = frozenset({
    "administrator", "manage_messages", "kick_members",
    "ban_members", "moderate_members", ...   # 14 in total
})
```

At start-up the bot **stops** if it holds any of these. Without them, Discord won't let it delete a member's message. That's how you prove something **didn't** happen.

<div class="gap"><b>Gap:</b> it checks at start-up, not after. If someone grants a permission on Tuesday, the running bot doesn't notice.</div>

<!-- [8:30, 1.5 min] src/clef/safety/never.py:43 and gateway.py:199 (on_ready). Excerpt shortened.
This is the best evidence for question 2. Discord will refuse a delete of someone else's message without
Manage Messages. A source-scan test also fails if anyone adds a moderation call.
on_ready can fire again after a reconnect, so it may re-check then, but nothing schedules it. The check's result
goes to the console log, not the database. So for a past date I'd need Discord's audit log of role changes. -->

---

<div class="here"><b>intake</b> · queue · AI call · thresholds · card · decision · outcome · purge · log</div>

## The Message Arrives: The Pre-Filter

Plain code skips bots, webhooks, unwatched channels, undisclosed channels and very short messages.

```python
log.info("queued message %s from channel %s", ...)   # shown
log.debug("skipped message %s: %s", ...)             # not shown
```

<div class="gap"><b>Gap:</b> the bot logs at INFO and saves no row for a skip. “Skipped on purpose” and “never arrived” look the same.</div>

<!-- [10:00, 1.5 min] src/clef/bot/intake.py:118-133; logging level in src/clef/bot/__main__.py:129.
Undisclosed means the owner hasn't recorded the date they told members about the bot. A full queue does log a
warning, but only to the console. Cheap fix: count skips by reason per day. No text, no ids needed. -->

---

<div class="here">intake · <b>queue</b> · AI call · thresholds · card · decision · outcome · purge · log</div>

## Evidence So Far: It's in the Queue

<table class="ledger l2"><thead><tr><th>When</th><th>Step</th><th>Record</th><th>Proves</th><th>Doesn't prove</th><th>Accountable</th></tr></thead><tbody>
<tr class="new"><td>12:00:00</td><td>Message posted</td><td>Discord message id and time</td><td>When it was posted</td><td>Whether it was edited later</td><td>The member</td></tr>
<tr class="new"><td>12:00:01</td><td>Queued</td><td><code>jobs</code> row, deleted after scoring</td><td>The bot read it, while the row exists</td><td>How long it waited, once the row is gone</td><td>Me: I run the bot</td></tr>
</tbody></table>

<p class="src">Offline run of the Chapter 8 code: synthetic message, recorded Clef scores, clock set by the script.</p>

<!-- [11:30, 1 min] This table grows with the message. Blue rows are new. The jobs row holds text, channel
topic, posted_at and enqueued_at. After scoring, the row is deleted on purpose, to avoid keeping text. That also
deletes enqueued_at, so later I can show posted and scored times but not when the bot received it.
src/clef/scoring/queue.py:56-71 and 114. -->

---

<div class="here">intake · <b>queue</b> · AI call · thresholds · card · decision · outcome · purge · log</div>

## The Loops Are Ours, and They End

| Loop | Limit in code |
|---|---|
| check if the GPU is free to score | every 10 minutes |
| drain the queue | 200 messages per round |
| retry when the model is unloaded | 5 tries |
| retry a failed message | 3 rounds, then drop it as `error` |

<div class="gap"><b>Gap:</b> the weekly report leaves out <code>error</code> rows. An outage can look like a quiet week.</div>

<!-- [12:30, 1.5 min] config.py:76-78, retry.py:48, scorer.py:28. The model never decides whether to go around
again. In a typical agent loop the model does, so log the turn number and the reason it stopped.
Drift report: SCORED_ROUTES in care/drift.py:31 is log_only, review, owner_ping. error and expired are left
out. The number of retries is only in the console log. -->

---

<style scoped>
table { font-size: 27px; }
</style>

<div class="here">intake · queue · <b>AI call</b> · thresholds · card · decision · outcome · purge · log</div>

## Tool Calls: The Model Makes None

| System accessed | Call, made by my code | Record the bot keeps |
|---|---|---|
| model server | `GET /v1/models` | console line |
| model server | `POST /v1/systemone` | scores and time |
| Discord | post a card in one channel | card id and time |
| Discord | update the card on a click | console line |
| SQLite | read and write | the rows themselves |

**Clef can't pick a tool. Ask the same question of an agent that can.**

<!-- [14:00, 1.5 min] This bot has no model-chosen ones. Code makes every
call in a fixed order. One outbox is the only code that sends messages, and it refuses any channel but the
review channel (safety/outbox.py:20). The record column is weak: I have my side of each call and no request id to
match against the model server's log. -->

---

<div class="here">intake · queue · <b>AI call</b> · thresholds · card · decision · outcome · purge · log</div>

## The AI Call

```text
sent      Channel topic: local LLMs: running models with llama.cpp, ...
          Message: FREE NITRO!! claim at disc0rd-gift.example/claim ...
          + 8 fixed questions

returned  scam 0.975   spam 0.959   off_topic 0.944   severity 1.93
          harassment 0.009   hate 0.007   nsfw 0.011   self_harm 0.011
```

The message goes in as **data**. It can't change the questions or the thresholds.

**Inside the model is the black box. The call around it isn't.**

<!-- [15:30, 1.5 min] Values from fixtures/results/v2.jsonl, sc-01, rounded. State format: src/clef/state.py:12.
The client checks type, range and shape before any other code uses the answer.
The message can still influence the scores. It can't edit the rules that use them. -->

---

<div class="here">intake · queue · <b>AI call</b> · thresholds · card · decision · outcome · purge · log</div>

## The Thinking: There Isn't Any Here

Clef returns a probability for each answer. It writes **no reasoning**.

Many agents do. In one study, models that used a hint **admitted it** only:

| Claude 3.7 Sonnet | DeepSeek R1 |
|---|---|
| 25% of the time | 39% of the time |

**Stated reasoning is a claim about the work. It isn't proof of the work.**

<p class="src">Anthropic, 2025: anthropic.com/research/reasoning-models-dont-say-think. Averages across hint types.</p>

<!-- [17:00, 2 min] Source: https://www.anthropic.com/research/reasoning-models-dont-say-think
The study gave models a hint with the question, then checked whether the reasoning admitted using it. These are
older models and one kind of test, so don't quote the numbers as a general honesty rate.
Keep reasoning if it helps you debug. Don't file it as evidence of what ran. -->

---

<div class="here">intake · queue · AI call · <b>thresholds</b> · card · decision · outcome · purge · log</div>

## The Decision Is Plain Code

| Question | Score | Threshold | Result |
|---|---|---|---|
| spam | 0.959 | 0.85 | flag: likely |
| scam | 0.975 | 0.85 | flag: likely |
| off-topic | 0.944 | 0.85 | flag: needs a human look |
| severity | 1.93 | 2.0 | no flag |

**Same scores and same thresholds give the same route: `review`.**

<!-- [19:00, 1.5 min] policy/v3.json and decide() in src/clef/policy.py:213. Severity just missed. If someone
asks why severity isn't on the card, I can answer exactly, as long as I know which policy file was in force.
That is the next slide. -->

---

<div class="here">intake · queue · AI call · <b>thresholds</b> · card · decision · outcome · purge · log</div>

## Which Rules Were in Force?

The saved row: message id, channel, posted time, scored time, route, scores.

**Not saved:**

- the model name, even though the response includes it
- the question file version
- the policy version, or the thresholds themselves
- the channel topic that was sent with the message

<div class="gap"><b>Gap:</b> change a threshold next month and I can't show from the log why this message was flagged.</div>

<!-- [20:30, 2 min] db.py:58 (scored) and db.py:15 (flags). client.py:222 parses model and input_tokens;
scorer.py:191 (_record) drops them. The files are versioned in git, v2.json and v3.json, but no row says which
commit was running. "clef" is also just a name: the same name can serve different weights, so save a file hash too.
Fix: a run record with the model, hashes of the question and policy files, and the topic. -->

---

<div class="here">intake · queue · AI call · thresholds · <b>card</b> · decision · outcome · purge · log</div>

## The Flag Card

<div class="card"><b class="t">Flag: spam (likely)</b><br>
&gt; FREE NITRO!! claim at disc0rd-gift.example/claim before it expires<br>
<b>Flags:</b> spam: likely (0.96) · scam: likely (0.98) · off_topic: needs a human look (0.94)<br>
<b>Posted:</b> 2026-11-23 12:00 UTC &nbsp; <b>Scored:</b> 2026-11-23 14:10 UTC<br>
<small>No action has been taken. A person decides; the bot never deletes, times out, kicks or bans.</small><br>
<span class="btn">Approve</span><span class="btn">Dismiss</span></div>

**The delay is on the card, so I know how old the evidence is.**

<p class="src">Drawn from the card data the code builds; not a Discord screenshot. Channel, link and source fields left out.</p>

<!-- [22:30, 1 min] src/clef/review/cards.py:98. The card leads with spam because ties keep the policy's
category order. Human in the loop only counts if the human has enough to decide with. -->

---

<div class="here">intake · queue · AI call · thresholds · <b>card</b> · decision · outcome · purge · log</div>

## Evidence So Far: Scored and Shown

<table class="ledger l4"><thead><tr><th>When</th><th>Step</th><th>Record</th><th>Proves</th><th>Doesn't prove</th><th>Accountable</th></tr></thead><tbody>
<tr><td>12:00:00</td><td>Message posted</td><td>Discord message id and time</td><td>When it was posted</td><td>Whether it was edited later</td><td>The member</td></tr>
<tr><td>12:00:01</td><td>Queued</td><td><code>jobs</code> row, deleted after scoring</td><td>The bot read it, while the row exists</td><td>How long it waited, once the row is gone</td><td>Me: I run the bot</td></tr>
<tr class="new"><td>14:10:00</td><td>Scored and routed</td><td><code>scored</code> row: 10 scores, route</td><td>These scores went to review</td><td>Which model or thresholds</td><td>Me: I set the rules</td></tr>
<tr class="new"><td>14:10:00</td><td>Card posted</td><td>Card id and time</td><td>I was shown the flag</td><td>That I read it</td><td>Me: I review</td></tr>
</tbody></table>

<p class="src">Offline run of the Chapter 8 code: synthetic message, recorded Clef scores, clock set by the script.</p>

<!-- [23:30, 1 min] Read the "doesn't prove" column. The AI call is the step everyone worries about, and what is
missing is the boring part: versions. Note who is accountable. Never the model. I chose the thresholds. -->

---

<div class="here">intake · queue · AI call · thresholds · card · <b>decision</b> · outcome · purge · log</div>

## My Decision, and Two That Didn't Count

```text
click flag=1 action=dismiss actor=777777777777777777 outcome=not_owner
click flag=1 action=approve actor=444444444444444444 outcome=recorded
click flag=1 action=dismiss actor=444444444444444444 outcome=already_decided
```

- The owner check is **code**, not a hidden channel
- The first decision stands, with who and when
- Refused clicks are saved too

**A name, a time and a choice: the strongest evidence so far.**

<!-- [24:30, 1.5 min] Real log lines from the offline run with placeholder ids. service.py:43 checks the owner
before anything else; store.py:140 makes the first decision win; every attempt goes to decision_attempts.
It proves the account clicked. It doesn't prove who was holding the phone. -->

---

<div class="here">intake · queue · AI call · thresholds · card · decision · <b>outcome</b> · purge · log</div>

## “Approved” Doesn't Mean “Removed”

Approve records a judgment: this needs a person to act. Then I act in Discord, **outside the bot**.

- The bot doesn't record what I did, or whether I did anything
- It doesn't notice if the message was edited or deleted first
- Discord's audit log may show a removal, but entries last **45 days**

<div class="gap"><b>Gap:</b> the log ends at the decision. The outcome is in another system, for a limited time.</div>

<!-- [26:00, 2 min] review/model.py:17. The bot has no edit or delete handlers: gateway.py only defines
on_message. It scores and shows the text it first saw.
Discord: "All audit log entries are stored for 45 days." Viewing needs VIEW_AUDIT_LOG, which this bot doesn't have.
https://docs.discord.com/developers/resources/audit-log
Discord's Message Delete gateway event has only the message, channel and server ids, not who deleted it:
https://docs.discord.com/developers/events/gateway-events -->

---

<div class="here">intake · queue · AI call · thresholds · card · decision · outcome · <b>purge</b> · log</div>

## The Purge Says It's Done. Is It?

```text
deleted text of 1 flag(s), expired 0 job(s)

flags       text=null  decision=approve  text_deleted_at=2026-12-24T03:00
purge_runs  flag_texts_deleted=1  jobs_expired=0
```

There's the report: **deleted**. And in the database, it's true.

<div class="gap"><b>Gap:</b> the purge never touches Discord. The decided card in my review channel <b>still shows the text</b>.</div>

<!-- [28:00, 2 min] Pay off the question from slide 8: ask the room if they still believe it. Rows trimmed for width. scoring/purge.py:39 only takes a database connection.
review_ui.py:75 redraws the card at decision time with the text still in it, and nothing edits it later.
So the retention check says "retention ok" while a copy is still there. The record is true, and it answers a
smaller question than the one I promised members. Find every copy before you say "deleted".
If this is fixed in the tutorial before the talk, show the before and after. -->

---

<div class="here">intake · queue · AI call · thresholds · card · decision · outcome · purge · <b>log</b></div>

## Who Can Edit the Log?

```text
before   decision=approve  decided_by=444444444444444444
         UPDATE flags SET decision='dismiss', decided_by=777...
after    decision=dismiss  decided_by=777777777777777777

retention check: no problems found
```

It's a SQLite file on my machine. I run the bot, make the decisions **and** hold the log.

**This log helps me remember. It doesn't help you check up on me.**

<!-- [30:00, 1.5 min] Reproduced offline on a throwaway database. The decision is an UPDATE on a mutable row.
decision_attempts still says approve, but nothing compares the two and that table is editable too. Scoring the
same message again also replaces its score row (INSERT OR REPLACE, queue.py:160).
Append-only plus a hash chain makes edits show. A copy somewhere I can't write makes deletion show. -->

---

<style scoped>
section { padding-top: 40px; }
</style>

## The Whole Timeline

<table class="ledger l6"><thead><tr><th>When</th><th>Step</th><th>Record</th><th>Proves</th><th>Doesn't prove</th><th>Accountable</th></tr></thead><tbody>
<tr><td>12:00:00</td><td>Message posted</td><td>Discord message id and time</td><td>When it was posted</td><td>Whether it was edited later</td><td>The member</td></tr>
<tr><td>12:00:01</td><td>Queued</td><td><code>jobs</code> row, deleted after scoring</td><td>The bot read it, while the row exists</td><td>How long it waited, once the row is gone</td><td>Me: I run the bot</td></tr>
<tr><td>14:10:00</td><td>Scored and routed</td><td><code>scored</code> row: 10 scores, route</td><td>These scores went to review</td><td>Which model or thresholds</td><td>Me: I set the rules</td></tr>
<tr><td>14:10:00</td><td>Card posted</td><td>Card id and time</td><td>I was shown the flag</td><td>That I read it</td><td>Me: I review</td></tr>
<tr class="new"><td>14:32:10</td><td>Approved</td><td>Decision, actor, time, 3 clicks</td><td>I approved; a stranger was refused</td><td>What happened to the message</td><td>Me: I decided</td></tr>
<tr class="new"><td>Dec 24, 03:00</td><td>Text purged</td><td>Purge time and count</td><td>The text left the database</td><td>That the text left Discord</td><td>Me: I set retention</td></tr>
</tbody></table>

<p class="src">Offline run of the Chapter 8 code: synthetic message, recorded Clef scores, clock set by the script.</p>

<!-- [31:30, 1 min] Answer slide 8 here: the bot said deleted, and it was half done.
This is "trace it back to a specific point in time". Pick any row and say: this happened,
then, under this person. Then read the fifth column. A timeline with its holes marked is more use in an incident
than a complete-looking one. -->

---

<!-- _class: lead -->

# Now Take Me Out of the Loop

## A hypothetical bot that deletes scams itself

My click was the strongest evidence we had. What replaces it?<br>
The real bot doesn't do this.

<!-- [32:30, 0.5 min] Say it out loud: the real bot holds no moderation permissions. This is a thought
experiment about what changes when the model chooses actions. -->

---

<div class="hypo">Hypothetical</div>

## What the Autonomous Version Must Record

| Step | Evidence to keep |
|---|---|
| the model proposes `delete_message` | exact arguments, run id, model version |
| code allows or denies it | rule, policy version, identity, time |
| the tool runs | request, response, retry number |
| the message is gone | a fresh read from Discord |

**Four separate facts. “Done” squeezes them into one.**

<!-- [33:00, 1 min] This bot would need Manage Messages, so the best proactive control disappears. The records
have to do the work I was doing. Write the intent before the call. If the process dies mid-call, you know to
go and look. -->

---

<div class="hypo">Hypothetical</div>

## Check the Destination, and Its Limits

- Discord returns **204** when a delete succeeds. Save it, then read the message again
- Its audit log names the app that acted, not the model run or the rule
- Delete entries get **merged**, and only the first reason is kept

**Keep your own run id and message id. The platform's log confirms yours; it can't replace it.**

<p class="src">docs.discord.com/developers/resources/audit-log and /resources/message</p>

<!-- [34:00, 1 min] "Returns a 204 empty response on success." Audit log: user_id is the "User or app that made
the changes"; on merged entries, "Only the reason of the first request in the batch is kept."
The docs list the X-Audit-Log-Reason header on bulk delete but not on single delete, so test it before relying
on it. -->

---

<style scoped>
table { font-size: 27px; }
</style>

## Who's Accountable, and When?

| | Human in the loop (today) | Autonomous (hypothetical) |
|---|---|---|
| Before | who set the thresholds | who granted the power and the limits |
| At the decision | the person who clicked | a rule, under someone's authority |
| After | the person who acted | whoever watches and can stop it |
| Weak spot | clicking without reading | nobody looks until it goes wrong |

**Accountability moves earlier. It never moves to the model.**

<!-- [35:00, 1 min] With a human in the loop there's a name and a time on each decision. Without one, the
accountable moment is when someone granted the permission and approved the policy, so that moment needs a record. -->

---

<style scoped>
table { font-size: 28px; }
</style>

## Governance Asks Engineering Questions

| Someone asks | You need |
|---|---|
| Why was this flagged? | scores plus the rule and model versions |
| Who approved it? | identity and time |
| Did you delete the data? | a list of every copy, and a check of each |
| Could it have done more? | a history of its permissions |

The EU AI Act says high-risk systems must allow **“automatic recording of events (logs)”** over their lifetime.

<p class="src">Article 12(1), artificialintelligenceact.eu/article/12. Whether a rule covers your system is a question for a lawyer.</p>

<!-- [36:00, 1 min] I'm not saying this bot is high-risk or compliant with anything. The point is that these
questions arrive after the event, and you can only answer from what you recorded at the time.
NIST AI RMF 1.0, GOVERN 2.1, also asks for documented roles and responsibilities:
https://airc.nist.gov/airmf-resources/airmf/5-sec-core/ -->

---

## What I'd Fix First in This Bot

1. Save the model, question, policy and topic with **every** score
2. Clear the Discord card when the text is purged
3. Link each approval to what happened next
4. Save start-up checks, skips and drops
5. Copy the log somewhere I can't edit

**None of these needs a better model.**

<!-- [37:00, 0.5 min] My list for this bot, in order. For 1, hash the files. If you keep a fingerprint of purged
text, use a keyed hash: short messages are easy to guess from a plain one, and it may still count as personal data. -->

---

<style scoped>
section { font-size: 29px; }
</style>

## Try This on Your Own Agent

Pick **one** action it took last week.

- Find a record of it that the model didn't write
- Name the model, prompt and policy versions in force
- List every system it called, and check the result there
- Find what it skipped, dropped or retried
- Name a power it didn't have, and prove it for that day
- Name who was accountable, and at what time
- Find out who can edit the log
- Find every copy of the data you said you deleted

<!-- [37:30, 0.5 min] Leave this up for photos. The first box you can't tick is where to start. -->

---

<!-- _class: lead -->

# Don't Ask If It's Done

## Make it show its work.

Questions?<br>
Miriah Peterson · @Soypete

<!-- [38:00] Q&A. Likely questions:
Isn't this just tracing? Traces are a good source. Ask who can edit them, how long they last, and whether
they're sampled.
Why not log everything? Every copy of member text is one more thing to delete.
Reproduce the evidence: evidence/walkthrough.py. -->
