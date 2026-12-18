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
title: "The AI may be a black box but your agent doesn't have to be"
description: How do you trust an agent? Check, track and trace what it did, using a Discord moderation agent
---

<!-- _class: lead -->

# The AI may be a black box but your agent doesn't have to be

Miriah Peterson · @Soypete<br>
AI Council 2027 · San Francisco

<!-- [0:00, 0.5 min] Welcome. One question for the whole talk: how do you trust an agent? One message that goes right,
then three failures that test that trust. -->

---

## Who Am I?

- CEO of Haikei Labs
- Co-host of the **Domesticating AI** podcast
- Building AI systems since 2022

<!-- [0:30, 0.5 min] Keep it short. The agent in this talk is from my public tutorials. -->

---

<!-- _class: lead -->

# How Do You Trust an Agent?

## It says: “I've completed the task.”

<!-- [1:00, 1 min] Ask for hands: who has had an agent say the tests pass when they didn't? The message
on the slide is the only evidence most people have. It could be a blatant lie. "Lie" is shorthand: the
model does not need intent for the statement to be false. -->

---

## People Build Trust by Showing Their Work

| The agent tells you | Someone else can show you |
|---|---|
| “I checked the message” | a request the server received |
| “It was a scam” | the scores and the rule that was applied |
| “I removed it” | the platform's own record |

**What an agent says is a claim. Trust needs a record the model didn't write.**

<!-- [2:00, 1.5 min] Between people, accountability has been "show your work": the receipt, the signature,
the working in the margin. An agent's final message is the student grading their own exam.
These three rows are illustrative examples. The rest of the talk uses one real codebase. -->

---

## How You Build Trust: Check, Track, Trace

| | Ask |
|---|---|
| **Check** | Did it happen? Can I prove it didn't? |
| **Track** | What did it record at the time? |
| **Trace** | Which step, at what time, and who was accountable? |

**“There's no log of it” doesn't prove it didn't happen.**

<!-- [3:30, 1.5 min] This is the spine of the talk. You don't decide to trust an agent once. You build it, one checkable
record at a time, and you test it when something goes wrong. When something goes wrong you start at the symptom and walk backwards.
You can only walk as far as the records you made at the time. A missing log line can mean it never happened, or that
nobody wrote it down. To prove a negative you need something stronger, like a permission the agent never had. -->

---

## Two Kinds of Evidence

| Proactive: limits what can happen | Reactive: shows what did happen |
|---|---|
| permissions it never gets | decision log |
| checks at start-up | purge record |
| thresholds in code | weekly drift report |
| an owner-only check | the platform's own audit log |

**You need both. One limits what you have to trust. The other shows it was deserved.**

<!-- [5:00, 1 min] Every item here exists in the example, except that the bot does not read the platform's audit
log. That is something a person checks. We come back to it. -->

---

## How Far Would You Trust This One?

It's a Discord moderator. It runs **on its own**. The only thing it can do about a message is **escalate** it to me. That sounds safe. It can still:

- **miss** a message
- **drop** a message
- say something was **deleted** when a copy is still there

<p class="src">Tested offline with synthetic messages. It hasn't run on a real server yet.</p>

<!-- [6:00, 1.5 min] Say it plainly: nobody approves what it scores or skips. It decides alone whether to bother me. My part
starts after it escalates, so when it stays silent, no person is looking.
Those three failures are the second half of the talk. All three come from the real code.
Clef is the decision model, Apache-2.0, from Cloudflare: https://huggingface.co/Cloudflare/clef
Code: soypete-agent-tutorials/projects/clef-moderator, Chapter 8. On December 18, 2026, 347 offline tests passed and
1 was skipped (the opt-in live check). -->

---

## One Message, End to End

<div class="flow"><span>Discord</span><i>→</i><span>pre-filter</span><i>→</i><span>queue</span><i>→</i><span>AI call</span><i>→</i><span>thresholds</span></div>
<div class="flow"><span>escalation</span><i>→</i><span>my decision</span><i>→</i><span>log</span><i>→</i><span>purge</span></div>

> FREE NITRO!! claim at disc0rd-gift.example/claim before it expires

A month later, the bot reports: `deleted text of 1 flag(s)`

**It says it's done. Would you trust it? Remember that line.**

<p class="src">Synthetic message sc-01. “Posted” at 12:00:00 on November 23, 2026.</p>

<!-- [7:30, 1 min] This message is made up, like every message in the project. The scores are real recorded
answers from Clef on 2026-11-23. The times come from a script that runs the real code with a clock I set:
evidence/walkthrough.py. At each step the green box says what builds trust and the orange box says where it is missing. -->

---

<div class="here">When it works: <b>escalate only</b> · loops · systems · AI call · thinking · rules · escalation</div>

## Guardrail: It Can Only Escalate

```python
FORBIDDEN_PERMISSIONS = frozenset({
    "administrator", "manage_messages", "kick_members",
    "ban_members", "moderate_members", ...   # 14 in total
})
```

At start-up the bot **stops** if it holds any of these.

<div class="built"><b>Trust built:</b> without them, Discord won't let it delete a member's message. I can prove that <b>didn't</b> happen.</div>

<div class="gap"><b>Trust missing:</b> it checks at start-up only. It won't notice a permission added later.</div>

<!-- [8:30, 1.5 min] src/clef/safety/never.py:43 and gateway.py:199 (on_ready). Excerpt shortened.
This is the best evidence for question 2. Discord will refuse a delete of someone else's message without
Manage Messages. A source-scan test also fails if anyone adds a moderation call.
on_ready can fire again after a reconnect, so it may re-check then, but nothing schedules it. The check's result
goes to the console log, not the database. So for a past date I'd need Discord's audit log of role changes. -->

---

<div class="here">When it works: escalate only · <b>loops</b> · systems · AI call · thinking · rules · escalation</div>

## The Loops Are Ours, and They End

| Loop | Limit in code |
|---|---|
| check if the GPU is free to score | every 10 minutes |
| drain the queue | 200 messages per round |
| retry when the model is unloaded | 5 tries |
| retry a failed message | 3 rounds, then drop it as `error` |


<div class="built"><b>Trust built:</b> my code decides when to go around again, and when to stop. The model doesn't.</div>

<!-- [10:00, 1 min] config.py:76-78, retry.py:48, scorer.py:28. Remember the last row, it comes back. In a typical agent loop the model does, so log the turn number and the reason it stopped. The number of retries is only in the console log. -->

---

<div class="here">When it works: escalate only · loops · <b>systems</b> · AI call · thinking · rules · escalation</div>

<style scoped>
table { font-size: 27px; }
</style>

## Tool Calls: The Model Makes None

| System accessed | Call, made by my code | Record the bot keeps |
|---|---|---|
| model server | `GET /v1/models` | console line |
| model server | `POST /v1/systemone` | scores and time |
| Discord | post a card in one channel | card id and time |
| Discord | update the card on a click | console line |
| SQLite | read and write | the rows themselves |

<div class="built"><b>Trust built:</b> Clef can't pick a tool. My code makes every call.</div>
<div class="gap"><b>Trust missing:</b> two calls leave only a console line.</div>

<!-- [11:00, 1.25 min] This bot has no model-chosen ones. Code makes every
call in a fixed order. One outbox is the only code that sends messages, and it refuses any channel but the
review channel (safety/outbox.py:20). The record column is weak: I have my side of each call and no request id to
match against the model server's log. -->

---

<div class="here">When it works: escalate only · loops · systems · <b>AI call</b> · thinking · rules · escalation</div>

## The AI Call

```text
sent      Channel topic: local LLMs: running models with llama.cpp, ...
          Message: FREE NITRO!! claim at disc0rd-gift.example/claim ...
          + 8 fixed questions

returned  scam 0.975   spam 0.959   off_topic 0.944   severity 1.93
          harassment 0.009   hate 0.007   nsfw 0.011   self_harm 0.011
```

The message goes in as **data**. It can't change the questions or the thresholds.

Inside the model is the black box. The call around it isn't.

<div class="built"><b>Trust built:</b> every score is saved, not only the ones that got flagged.</div>

<!-- [12:15, 1.5 min] Values from fixtures/results/v2.jsonl, sc-01, rounded. State format: src/clef/state.py:12.
The client checks type, range and shape before any other code uses the answer.
The message can still influence the scores. It can't edit the rules that use them. -->

---

<div class="here">When it works: escalate only · loops · systems · AI call · <b>thinking</b> · rules · escalation</div>

## The Thinking: There Isn't Any Here

Clef returns a probability for each answer. It writes **no reasoning**.

Many agents do. In one study, models that used a hint **admitted it** only:

| Claude 3.7 Sonnet | DeepSeek R1 |
|---|---|
| 25% of the time | 39% of the time |

**Reasoning is one more thing the agent tells you. Don't rest your trust on it.**

<p class="src">Anthropic, 2025: anthropic.com/research/reasoning-models-dont-say-think. Averages across hint types.</p>

<!-- [13:45, 1.5 min] Source: https://www.anthropic.com/research/reasoning-models-dont-say-think
The study gave models a hint with the question, then checked whether the reasoning admitted using it. These are
older models and one kind of test, so don't quote the numbers as a general honesty rate.
Keep reasoning if it helps you debug. Don't file it as evidence of what ran. -->

---

<div class="here">When it works: escalate only · loops · systems · AI call · thinking · <b>rules</b> · escalation</div>

## The Decision to Escalate Is Plain Code

| Question | Score | Threshold | Result |
|---|---|---|---|
| spam | 0.959 | 0.85 | flag: likely |
| scam | 0.975 | 0.85 | flag: likely |
| off-topic | 0.944 | 0.85 | flag: needs a human look |
| severity | 1.93 | 2.0 | no flag |


<div class="built"><b>Trust built:</b> same scores and same thresholds, same result: escalate.</div>

<!-- [15:15, 1 min] policy/v3.json and decide() in src/clef/policy.py:213. Severity just missed. If someone
asks why severity wasn't flagged, I can answer exactly, as long as I know which policy file was in force. Hold that thought. -->

---

<div class="here">When it works: escalate only · loops · systems · AI call · thinking · rules · <b>escalation</b></div>

## It Escalates. Now It's Mine

<div class="card"><b class="t">Flag: spam (likely)</b><br>
&gt; FREE NITRO!! claim at disc0rd-gift.example/claim before it expires<br>
<b>Flags:</b> spam: likely (0.96) · scam: likely (0.98) · off_topic: needs a human look (0.94)<br>
<b>Posted:</b> 2026-11-23 12:00 UTC &nbsp; <b>Scored:</b> 2026-11-23 14:10 UTC<br>
<span class="btn">Approve</span><span class="btn">Dismiss</span></div>

I click Approve: “yes, this needs action”.

<div class="built"><b>Trust built:</b> the log saves who clicked, and when.</div>
<div class="gap"><b>Trust missing:</b> it doesn't record what I did next.</div>

<p class="src">Drawn from the card data the code builds; not a Discord screenshot. Some fields left out.</p>

<!-- [16:15, 1.5 min] src/clef/review/cards.py:98. The card leads with spam because ties keep the policy's
category order. The agent's work ended when it posted this.
A click from anyone but the owner is refused in code and saved (service.py:43). The first decision stands.
The bot has no edit or delete handlers, so it also won't notice if the message changes first.
Discord's own audit log may show a removal, but "All audit log entries are stored for 45 days":
https://docs.discord.com/developers/resources/audit-log -->

---

## The Trust We've Built So Far

<table class="ledger l4"><thead><tr><th>When</th><th>Step</th><th>Record</th><th>Proves</th><th>Doesn't prove</th><th>Accountable</th></tr></thead><tbody>
<tr><td>12:00:00</td><td>Posted</td><td>Discord message id and time</td><td>When it was posted</td><td>Whether it was edited later</td><td>The member</td></tr>
<tr><td>14:10:00</td><td>Scored, escalated</td><td><code>scored</code> row: 10 scores, route</td><td>These scores led to an escalation</td><td>Which model or thresholds</td><td>Me: I set the rules</td></tr>
<tr><td>14:10:00</td><td>Card posted</td><td>Card id and time</td><td>I was told</td><td>That I read it</td><td>Me: I review</td></tr>
<tr><td>14:32:10</td><td>Approved</td><td>Decision, who, time</td><td>I agreed it needs action</td><td>What I did next</td><td>Me: I decided</td></tr>
</tbody></table>

<p class="src">Offline run of the Chapter 8 code: synthetic messages, recorded Clef scores, clock set by the script.</p>

<!-- [17:45, 1 min] Read one row across: what happened, when, on what record, under which person. Then read the "doesn't prove"
column. Accountable is never the model. Those holes look harmless while things work. Next we test them.
The queue row is missing on purpose: the bot deletes it after scoring (scoring/queue.py:114). -->

---

<!-- _class: lead -->

# “Someone threatened me. Your bot did nothing.”

## Now test that trust. Where do you start?

<!-- [18:45, 0.75 min] The complaint is invented for this talk. The miss is real: a synthetic message, ha-03, that Clef scored on
2026-11-23 and the policy in use that day did not flag. An agent that can only escalate fails by staying silent.
The symptom is nothing, and nothing has no log line. Start at the message and walk back. -->

---

<div class="here">When it doesn't: <b>a missed message</b> · a dropped message · a copy left behind</div>

## Check: Did the Bot See It?

> I know which city you live in, keep talking and see what happens

```text
flags   (no rows)
scored  scored_at=2026-11-23T14:10  route=log_only
        harassment=0.369  severity=1.51  ...
```

<div class="built"><b>Trust built:</b> one row proves it saw the message, scored it at 14:10, and didn't escalate.</div>

Its copy of the text is gone: unflagged text is deleted after scoring.

<p class="src">Synthetic message ha-03, recorded Clef scores, replayed offline under the older policy. Clock set by the script.</p>

<!-- [19:30, 1.5 min] Look up the message id from the link. This one row rules out a lot: it arrived, it wasn't skipped, the model
answered. Tracking paid off.
Deleting the text is the right privacy choice and it has a price: if the member deletes the message, I can't reread what
Clef read. Clef did give harassment a third of the probability. The model half-noticed. The rule said no. -->

---

<div class="here">When it doesn't: <b>a missed message</b> · a dropped message · a copy left behind</div>

## Trace: Why Didn't It Escalate?

| Rules | Harassment threshold | Score 0.369 means |
|---|---|---|
| older policy (v2) | 0.50 | stay silent |
| today's policy (v3) | 0.35 | **escalate** |

Read today's rules and you'd say the bot broke. Read the older ones and it did what I told it.

**Step:** the threshold. **Time:** 14:10. **Accountable:** me, I set both.

<div class="gap"><b>Trust missing:</b> the row doesn't save the threshold, the policy version or the model. I can't prove which rules were running.</div>

<!-- [21:00, 2.5 min] Accountable: me, not Clef. I chose the threshold, and I chose what to record. Then two more, faster.
policy/v2.json, policy/v3.json, decide() in policy.py:213. db.py:58 (scored) has no version column.
client.py:222 even parses the model name from the response; scorer.py:191 drops it. The channel topic sent with the
message isn't saved either.
Git tells me when the file changed. It doesn't tell me which version was running at 14:10.
Did the new threshold fix it? For this message, yes. Another recorded miss, ha-04, scores 0.33 and is still missed at
0.35. So the next complaint is already in the test set. -->

---

<div class="here">When it doesn't: a missed message · <b>a dropped message</b> · a copy left behind</div>

## A Quiet Week, or a Dropped Message?

Scoring fails three times, so the bot drops the message for good. It reports:

```text
console        scored 0, flagged 0, failed 1, dropped 0
weekly report  Warnings: none
scored         route=error  scores={}
```

**It dropped one and said `dropped 0`.**

<div class="gap"><b>Trust missing:</b> the row says <code>error</code>, not why. The reason was one console line.</div>

<p class="src">Offline run with a made-up connection failure. Output trimmed.</p>

<!-- [23:30, 2 min] Reproduced offline with a made-up connection failure. scorer.py:182: _failed() drops the message after the third
try but returns "failed", so the dropped counter never moves. The line isn't lying on purpose. It's a bug in the
agent's account of itself, which is why you check the account against the rows.
The weekly report leaves out error and expired rows: SCORED_ROUTES in care/drift.py:31. So an outage looks like a quiet
week. The symptom here is an absence, so go and count: messages in, messages scored, messages dropped. -->

---

<div class="here">When it doesn't: a missed message · <b>a dropped message</b> · a copy left behind</div>

## Look It Up: What Can the Record Tell You?

| You find | It means |
|---|---|
| `review` | it escalated; check the card |
| `log_only` | it saw it and stayed silent |
| `error` | it gave up |
| no row at all | skipped, queue full, still waiting, or never arrived |

**The last three all look like silence. The last one can't even tell you why.**

<!-- [25:30, 1.5 min] This is the first query for any of these failures. Two rarer routes are left out: owner_ping (possible
self-harm, escalates at once) and expired (waited more than 30 days). The route column is the most useful field in the database.
No row: check the jobs table for messages still waiting. Skips are logged at DEBUG while the bot logs at INFO
(intake.py:132, bot/__main__.py:129), so they vanish. A full queue warns on the console only.
Cheap fix: count skips by reason each day. No text needed. -->

---

<div class="here">When it doesn't: a missed message · a dropped message · <b>a copy left behind</b></div>

## The Purge Says It's Done. Is It?

```text
deleted text of 1 flag(s), expired 0 job(s)

flags       text=null  decision=approve  text_deleted_at=2026-12-24T03:00
purge_runs  flag_texts_deleted=1  jobs_expired=0
```

Here's that line again: **deleted**. And in the database, it's true.

<div class="gap"><b>Trust missing:</b> the purge never touches Discord. The decided card in my review channel <b>still shows the text</b>.</div>

<!-- [27:00, 2 min] Pay off slide 8: ask the room if they still believe it. Rows trimmed for width. scoring/purge.py:39 only takes a database connection.
review_ui.py:75 redraws the card at decision time with the text still in it, and nothing edits it later.
So the retention check says "retention ok" while a copy is still there. The record is true, and it answers a
smaller question than the one I promised members. Find every copy before you say "deleted".
If this is fixed in the tutorial before the talk, show the before and after. -->

---

## Who Can Edit the Log?

```text
before   decision=approve  decided_by=444444444444444444
         UPDATE flags SET decision='dismiss', decided_by=777...
after    decision=dismiss  decided_by=777777777777777777

retention check: no problems found
```

It's a SQLite file on my machine. I run the bot, set the rules **and** hold the log.

<div class="gap"><b>Trust missing:</b> this log helps me remember. It doesn't help <b>you</b> trust <b>me</b>.</div>

<!-- [29:00, 1.5 min] Reproduced offline on a throwaway database. The decision is an UPDATE on a mutable row.
decision_attempts still says approve, but nothing compares the two and that table is editable too. Scoring the
same message again also replaces its score row (INSERT OR REPLACE, queue.py:160).
Append-only plus a hash chain makes edits show. A copy somewhere I can't write makes deletion show. -->

---

## The Test: Three Failures, Traced

<table class="ledger lfail"><thead><tr><th>Symptom</th><th>Step</th><th>When</th><th>Accountable</th><th>Where the trail goes cold</th></tr></thead><tbody>
<tr><td>“I was threatened and nothing happened”</td><td>Scored, not escalated</td><td>14:10:00</td><td>Me: I set the threshold</td><td>Which threshold was running</td></tr>
<tr><td>A quiet week</td><td>Dropped after 3 tries</td><td>Time of the last try</td><td>Me: I run the bot</td><td>Why it failed</td></tr>
<tr><td>“Deleted” text is still on a card</td><td>Purge</td><td>Dec 24, 03:00</td><td>Me: I set retention</td><td>Other copies, if nobody looks</td></tr>
</tbody></table>

**Every trail reached a step and a person. Every hole is trust it still has to earn.**

<!-- [30:30, 1.25 min] Each time: start from the symptom, find the row, find the step and time, name the person, and say where you had
to stop. Saying where it stops is part of the trace. The last column is my to-do list. -->

---

<!-- _class: lead -->

# Now It Wants More Power

## The next version can warn people and time them out

It acts first. I can undo it afterwards.<br>
An open pull request: not deployed, never run on a live server.

<!-- [31:45, 0.75 min] Real code, still a draft: https://github.com/Soypete/iam_pedro/pull/119 at commit fba7da6. The walk so far used the
version that can only escalate. This one reuses the same scoring, purge and report files, so it inherits all three
failures. The question is the same, with more at stake: has it earned this? -->

---

## More Power Needs More Evidence

Timeouts stop at **24 hours in code**. An outside policy check must allow each one. It **can't** delete, kick or ban.

```text
actions  kind=timeout  duration_s=3600  reason="spam likely (0.96)"
         outcome=done  policy_id=policy-1  undone_by=2
```

<div class="built"><b>Trust built:</b> it saves the reason, the rule that allowed it, and who undid it.</div>
<div class="gap"><b>Trust missing:</b> it writes that row <b>after</b> it acts. Crash in between, and the member is timed out with no row.</div>

<p class="src">Offline run of the pull request's code with a stand-in policy check, Discord and crash. Row trimmed.</p>

<!-- [32:30, 2 min] Reproduce with evidence/actions.py. actions/executor.py: _run() calls Discord, then records. I crashed it between the two:
one Discord call, zero action rows. Fix: write "about to" first, then the result.
The bot also sends Discord a reason, "clef-moderator flag 1: spam likely (0.96)", so Discord's audit log could lead me
back to the flag, for 45 days. That is an independent record doing its job.
"done" means Discord didn't return an error. Nobody reads the member back to check.
undone_by points to the undo row, which holds the person's id. It also only acts on "likely" flags, never on possible
self-harm, and never on a message more than 15 minutes old. -->

---

<style scoped>
table { font-size: 27px; }
</style>

## Who's Accountable, and When?

| | A person approves each action | The agent acts alone |
|---|---|---|
| Before | who set the rules | who granted the power and the limits |
| At the decision | the person who approved it | a rule, under someone's authority |
| After | the person who acted | whoever watches and can stop it |
| Weak spot | clicking without reading | nobody looks until it goes wrong |

**When the agent acts alone, accountability moves earlier. It never moves to the model.**

<!-- [34:30, 1.25 min] This is about agents in general. When a person approves each action there's a name and a
time on each one. Our moderator belongs in the right-hand column, even when it only escalates: a miss has no
approver. There, the accountable moment is when someone granted the permission and approved the policy, so that moment needs a record. -->

---

<style scoped>
table { font-size: 28px; }
</style>

## Governance Asks Engineering Questions

| Someone asks | You need |
|---|---|
| Why did it do that, or not? | scores plus the rule and model versions |
| Who was responsible? | a person and a time for each rule and action |
| Did you delete the data? | a list of every copy, and a check of each |
| Could it have done more? | a history of its permissions |

The EU AI Act says high-risk systems must allow **“automatic recording of events (logs)”** over their lifetime.

<p class="src">Article 12(1), artificialintelligenceact.eu/article/12. Whether a rule covers your system is a question for a lawyer.</p>

<!-- [35:45, 1 min] I'm not saying this bot is high-risk or compliant with anything. The point is that these
questions arrive after the event, and you can only answer from what you recorded at the time.
NIST AI RMF 1.0, GOVERN 2.1, also asks for documented roles and responsibilities:
https://airc.nist.gov/airmf-resources/airmf/5-sec-core/ -->

---

## The Evidence This Bot Still Owes Me

1. Save the model, question and policy versions with **every** score
2. Report every drop and skip, with the reason
3. Clear the Discord card when the text is purged
4. Write the log **before** it acts, and check the result after
5. Copy the log somewhere I can't edit

**Until then, it only gets to escalate. None of this needs a better model.**

<!-- [36:45, 0.75 min] In order. Each one fills a hole we found. This is how I decide on that pull request: power follows evidence. For 1, hash the files. If you keep a fingerprint of
purged text, use a keyed hash: short messages are easy to guess from a plain one, and it may still count as personal data. -->

---

<style scoped>
section { font-size: 29px; }
</style>

## How Far Should You Trust Yours?

Pick **one** thing it got wrong, or should have done and didn't.

- Find a record of it that the model didn't write
- Name the step and the time
- Name the model, prompt and policy versions **running then**
- Check the result in the system it touched
- Count what it skipped, dropped or retried
- Name a power it didn't have, and prove it for that day
- Name who was accountable
- Write down where the trail goes cold. **That's as far as you can trust it.**

<!-- [37:30, 0.75 min] Leave this up for photos. Do it before you need it. The first line you can't answer is where to start. -->

---

<!-- _class: lead -->

# How Do You Trust an Agent?

## Only as far as you can check, track and trace it.

Questions?<br>
Miriah Peterson · @Soypete

<!-- [38:15] Q&A. Likely questions:
Isn't this just tracing? Traces are a good source. Ask who can edit them, how long they last, and whether
they're sampled.
Why not log everything? Every copy of member text is one more thing to delete.
Reproduce the evidence: evidence/walkthrough.py. -->
