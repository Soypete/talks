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

<!-- [0:00, 0.5 min] Welcome. One question for the whole talk: how do you trust an agent? We follow one message all the way to a
real decision, then the failures that test that trust. -->

---

## Who Am I?

- CEO of Haikei Labs
- Co-host of the **Domesticating AI** podcast
- Building AI systems since 2022

<!-- [0:30, 0.5 min] Keep it short. The agent in this talk is one I built, and its code is public. -->

---

<!-- _class: lead -->

# How Do You Trust an Agent?

## It says: “I've completed the task.”

<!-- [1:00, 1 min] Ask for hands: who has had an agent say the tests pass when they didn't? The message is a claim. It could be
wrong, or a flat-out lie, and it reads the same either way. -->

---

## People Build Trust by Showing Their Work

| The agent tells you | Someone else can show you |
|---|---|
| “I read the message” | a request the server received |
| “It was spam” | the message and the rule that was applied |
| “I timed them out” | the platform's own record |

**What an agent says is a claim. Trust needs a record the model didn't write.**

<!-- [2:00, 1.5 min] Between people, accountability has been "show your work": the receipt, the signature, the ticket. Same idea
here. The right-hand column comes from somewhere the model can't write to. -->

---

## How You Build Trust: Check, Track, Trace

| | Ask |
|---|---|
| **Check** | Did it happen? Can I prove it didn't? |
| **Track** | What did it record at the time? |
| **Trace** | Which step, at what time, and who was accountable? |

**“There's no log of it” doesn't prove it didn't happen.**

<!-- [3:30, 1.5 min] This is the spine of the talk. You don't decide to trust an agent once. You build it, one checkable record at
a time, and you test it when something goes wrong. Hold on to the bottom line: we'll see a case where something did
happen and the log has nothing. -->

---

## Two Kinds of Evidence

| Proactive: limits what can happen | Reactive: shows what did happen |
|---|---|
| permissions it never gets | action log |
| a check before every action | a card in my review channel, with an Undo button |
| limits in code | Discord's own audit log |

**You need both. One limits what you have to trust. The other shows it was deserved.**

<!-- [5:00, 1 min] Everything here exists in the example. One catch: the bot never reads Discord's audit log, so that one is only
there if I go and look. -->

---

## How Far Would You Trust This One?

It's a Discord moderation agent called **clef-moderator**. It scores a message, and it can **act before I see it**:

- **warn**: reply in the channel, with a link to the rules
- **time out**: a temporary ban, one hour by default

Then it sends me a card, and I can **undo** it. When it's wrong, it's wrong for a real person first.

<p class="src">Draft pull request iam_pedro #119, commit fba7da6. Tested offline with synthetic messages. It has never run on a live server.</p>

<!-- [6:00, 1.5 min] Say it plainly: nobody approves these actions. I come in afterwards. That is a different job from approving, and
we'll compare the two near the end.
Code: https://github.com/Soypete/iam_pedro/pull/119 at commit
fba7da6ab7aadaec04db8571b24b11585fa904ed. Everything you'll see comes from running that code
offline, with recorded model scores and stand-ins for Discord and the policy service. Script: evidence/moderator_trace.py. -->

---

## One Message, End to End

<div class="flow"><span>pre-filter</span><i>→</i><span>queue</span><i>→</i><span>AI scores</span><i>→</i><span>decision</span><i>→</i><span>policy check</span></div>
<div class="flow"><span>Discord call</span><i>→</i><span>action log</span><i>→</i><span>my card</span><i>→</i><span>undo</span></div>

> FREE NITRO!! claim at disc0rd-gift.example/claim before it expires

The **pre-filter** is plain code: it skips bots, very short messages, and channels I don't watch or haven't put a notice in.

Five minutes later the sender is timed out for an hour, and the log says `done`.

**It says it's done. Would you trust it?**

<!-- [7:30, 1 min] Synthetic message sc-01, "posted" at 12:00, scored at 12:05. The clock is set by my script.
Pre-filter: bot/intake.py, check(). It also skips webhooks and other servers. It doesn't look for bad words.
At each step the green box says what builds trust and the orange box says where it's missing. Point at the order of
"Discord call" and "action log". It matters later. -->

---

<div class="here">When it works: <b>guardrails</b> · loops · AI scores · decision · policy check · Discord call · card and undo</div>

## Guardrails: Powers It Never Gets

```text
it stops at start-up if it holds   kick, ban, delete messages, ...  (13 in all)
the only actions in the code       warn, time out, and undoing those two
longest timeout                    24 hours, checked in code
```

<div class="built"><b>Trust built:</b> I can prove it didn't delete, kick or ban. Discord wouldn't let it.</div>
<div class="gap"><b>Trust missing:</b> it checks at start-up only. It won't notice a permission added later.</div>

<!-- [8:30, 1.5 min] safety/never.py (FORBIDDEN_PERMISSIONS), actions/model.py (ActionKind, MAX_TIMEOUT_S), bot/gateway.py:255 (on_ready).
It does need Discord's Moderate Members permission, which allows timeouts up to 28 days. The 24 hours is my limit, in
code, on top: https://docs.discord.com/developers/resources/guild
"I can prove" depends on the permission history in Discord's audit log, because the bot only looks once. -->

---

<div class="here">When it works: guardrails · <b>loops</b> · AI scores · decision · policy check · Discord call · card and undo</div>

## The Loops Are Ours, and They End

| Loop | Limit in code |
|---|---|
| score what's waiting | every 10 minutes, 200 messages a round |
| retry a message that won't score | 3 rounds, then drop it |
| act on a flag | one try, no retries |
| act on an old message | never after 15 minutes |

<div class="built"><b>Trust built:</b> my code decides when to go around again, and when to stop. The model doesn't.</div>

<!-- [10:00, 1 min] bot config (interval and round size), scoring/scorer.py:28, actions/executor.py:72, policy/actions.v1.json
(max_action_latency_s 900). Remember the last two rows. "One try" and "15 minutes" both come back. -->

---

<div class="here">When it works: guardrails · loops · <b>AI scores</b> · decision · policy check · Discord call · card and undo</div>

## The AI Call

The model is **Clef**, an open decision model.

```text
sent      Channel topic: local LLMs: running models with llama.cpp, ...
          Message: FREE NITRO!! claim at disc0rd-gift.example/claim ...
          + 8 fixed questions

returned  scam 0.975   spam 0.959   off_topic 0.944   severity 1.93
          harassment 0.009   hate 0.007   nsfw 0.011   self_harm 0.011
```

<div class="built"><b>Trust built:</b> every score is saved, not only the ones that led to something.</div>
<div class="gap"><b>Trust missing:</b> not which model, questions or thresholds produced them.</div>

<!-- [11:00, 1.25 min] Recorded scores from fixtures/results/v2.jsonl, rounded. Inside the model is the black box. The call around it
isn't. The message goes in as data: it can't change the questions or the thresholds.
The scored table has message id, channel, two times, route and scores. No version of anything (db.py). -->

---

<div class="here">When it works: guardrails · loops · <b>AI scores</b> · decision · policy check · Discord call · card and undo</div>

## The Thinking: There Isn't Any Here

Clef returns a probability for each answer. It writes **no reasoning**.

Many agents do. In one study, models were slipped a hint. When they used it, their reasoning **mentioned the hint** only:

| Claude 3.7 Sonnet | DeepSeek R1 |
|---|---|
| 25% of the time | 39% of the time |

**Reasoning is one more thing the agent tells you. Don't rest your trust on it.**

<p class="src">Anthropic, 2025: anthropic.com/research/reasoning-models-dont-say-think. Two older models, one kind of test. Not a general honesty rate.</p>

<!-- [12:15, 1.25 min] Clef's model card says there is no free-form text generation.
Source: https://www.anthropic.com/research/reasoning-models-dont-say-think
The study gave models a hint with the question, then checked whether the reasoning mentioned it in the cases where the
model really used it. The numbers are averages across hint types. Don't quote them as a general honesty rate. Keep reasoning for debugging, not as evidence. -->

---

<div class="here">When it works: guardrails · loops · AI scores · <b>decision</b> · policy check · Discord call · card and undo</div>

## The Decision Is Plain Code

| Question | Score | Band | What the rules allow |
|---|---|---|---|
| spam | 0.959 | likely | time out, 1 hour |
| scam | 0.975 | likely | time out, 1 hour |
| off-topic | 0.944 | needs a human look | card only |
| self-harm | 0.011 | none | never acts, at any score |

<div class="built"><b>Trust built:</b> same scores and same rules, same action. It saves why: <code>spam likely (0.96)</code></div>

<!-- [13:30, 1.25 min] policy/v3.json sets the bands (likely is 0.85 and up); policy/actions.v1.json maps "likely" to an action;
plan_action (actions/plan.py:33) picks at most one. Spam and scam tie, so the first one listed wins.
Harassment and hate get a warning first, and a timeout if it's "likely" again within a day.
A possible self-harm message never leads to an action. It pings me instead. -->

---

<div class="here">When it works: guardrails · loops · AI scores · decision · <b>policy check</b> · Discord call · card and undo</div>

## Before It Acts, It Has to Ask

```text
bot             time out this member, 3600 seconds?
policy service  permit   policy-1
```

It's a separate service with its own rules and its own record.

<div class="built"><b>Trust built:</b> if the answer is no, or there's no answer, nothing happens in Discord.</div>
<div class="gap"><b>Trust missing:</b> the version of the rules comes back too, and the bot throws it away.</div>

<!-- [14:45, 1.5 min] The policy client in actions/ fails closed: any error becomes a "denied" row and no Discord call. I tested that offline with
the service down. Its result includes the rules version; actions/store.py never writes it.
One side effect: undo asks the same service. With it down, my Undo button said "Undo not done: denied", so I'd have to
clear the timeout in Discord by hand. Failing closed is right for acting. It's wrong for undoing.
The service here is a stand-in, and policy-1 is a made-up id. -->

---

<div class="here">When it works: guardrails · loops · AI scores · decision · policy check · <b>Discord call</b> · card and undo</div>

## The System It Touched

```text
PATCH /guilds/.../members/...

communication_disabled_until   2026-11-23T13:05:00Z
audit log reason               clef-moderator flag 1: spam likely (0.96)
```

<div class="built"><b>Trust built:</b> it gives Discord the reason and the flag number, for a log my bot can't edit.</div>
<div class="gap"><b>Trust missing:</b> Discord replies with the updated member. The bot never reads it.</div>

**A warning leaves less.** It's an ordinary message, so it gets no entry in Discord's audit log.

<!-- [16:15, 1.25 min] actions/discord_rest.py:40. "done" in my log means Discord didn't return an error. The reply is the member object,
which has the timeout's end time in it, so a real check is one line away.
Modify Guild Member supports X-Audit-Log-Reason and returns the member: https://docs.discord.com/developers/resources/guild
Entries are stored for 45 days: https://docs.discord.com/developers/resources/audit-log
For a warning, the bot's own row keeps the id of the message it sent. Discord's list of audit log events has deleted and
pinned messages, but none for a message being sent. So for a warning the outside evidence is the message itself. -->

---

<div class="here">When it works: guardrails · loops · AI scores · decision · policy check · Discord call · <b>card and undo</b></div>

## I Come In After It Acts

<div class="card"><b class="t">Flag: spam (likely)</b><br>
&gt; FREE NITRO!! claim at disc0rd-gift.example/claim before it expires<br>
<b>Action:</b> timeout 1 h: done &nbsp; <b>Posted:</b> 12:00 &nbsp; <b>Scored:</b> 12:05<br>
<span class="btn">Approve</span><span class="btn">Dismiss</span><span class="btn">Undo</span></div>

```text
12:05  timeout         done   undone_by=2
12:20  clear_timeout   done   actor=me
```

<div class="built"><b>Trust built:</b> only I can undo. <code>undone_by=2</code> means log row 2 undid row 1.</div>
<div class="gap"><b>Trust missing:</b> undo is not approval. They already lost 15 minutes.</div>

<!-- [17:30, 1.5 min] review/cards.py:118 and actions/executor.py:88. Card drawn from the data the code builds, not a screenshot; some
fields left out. A stranger's click gets "Only the owner can undo an action."
This is not human-in-the-loop approval. The person finds out after. That can be a fine choice when the action is small
and reversible, and only if the card tells me the truth. Hold that thought. -->

---

## The Trust We've Built So Far

<table class="ledger">
<tr><th>When</th><th>Step</th><th>Record</th><th>Proves</th><th>Doesn't prove</th><th>Accountable</th></tr>
<tr><td>12:05</td><td>Scored</td><td>All the scores</td><td>What the AI returned</td><td>Which model and thresholds</td><td>Me: I chose them</td></tr>
<tr><td>12:05</td><td>Permitted</td><td>Answer and policy id</td><td>It asked first</td><td>Which version of the rules</td><td>Me: they're my rules</td></tr>
<tr><td>12:05</td><td>Timed out</td><td>Action row, <code>done</code></td><td>Discord gave no error</td><td>That the timeout is in place</td><td>Me: I gave it the power</td></tr>
<tr><td>12:20</td><td>Undone</td><td>Second row, who clicked</td><td>I reversed it</td><td>That it was wrong</td><td>Me: I decided</td></tr>
</table>

**But “me” is a claim too.** The bot keeps no record of who turned actions on, when, or with which limits.

<!-- [19:00, 0.75 min] Read one row across. Accountable is never the model. Then turn it on me: the setting is one line
in a config file, and nothing the bot stores says who changed it or what the limits were that day. Still, it's a good
trail. Now let's test it. -->

---

<!-- _class: lead -->

# “Why was I timed out?”

## Now test that trust. Where do you start?

<!-- [19:45, 0.75 min] The complaint is invented, and the crash behind it is one I forced. What the code does next is real.
Ask the room: what would you look at first? Most people say the card, or the log. -->

---

<div class="here">When it doesn't: <b>a crash</b> · my own click · silence · a copy left behind</div>

## Check: Did the Bot Do It?

<div class="card"><b class="t">Flag: spam (likely)</b><br>
&gt; FREE NITRO!! claim at disc0rd-gift.example/claim before it expires<br>
<b>No action has been taken.</b> A person decides.<br>
<span class="btn">Approve</span><span class="btn">Dismiss</span></div>

```text
actions   0 rows
```

The card says no. The log says no. **The member is still timed out.**

<p class="src">Offline run with a crash I forced. Card drawn from the bot's own data, shortened.</p>

<!-- [20:30, 1.5 min] This is the real card text after the crash and restart, shortened. No Undo button either, because as far as the bot
knows there's nothing to undo. If I stop here I tell this person "it wasn't us".
"There's no log of it" doesn't prove it didn't happen. -->

---

<div class="here">When it doesn't: <b>a crash</b> · my own click · silence · a copy left behind</div>

## Track: Who Else Was Watching?

```text
Discord was sent   until 13:05   reason: clef-moderator flag 1: spam likely (0.96)
flags              flag 1   scored_at=12:05   spam 0.96 likely
actions            0 rows
```

The reason the bot sent names **flag 1**. Flag 1 leads to the message, the scores and the time.

<div class="built"><b>Trust built:</b> the bot sends its reason along with the timeout, for a log it can't edit.</div>

<p class="src">Offline run. A stand-in for Discord received this. I haven't seen a real audit log entry.</p>

<!-- [22:00, 1.5 min] The first line is what the bot sent to the stand-in for Discord. On a real server the reason goes in Discord's audit
log, which names the app that made the change. It has never run live, so say that out loud.
The policy service was asked too, so it's a second outside witness.
Two limits: the audit log keeps entries for 45 days, and the bot never reads it. I have to think of looking. -->

---

<div class="here">When it doesn't: <b>a crash</b> · my own click · silence · a copy left behind</div>

## Trace: It Acts First and Writes After

```python
reply_id = await self._call_discord(action, now)   # 12:05:00  it happens
                                                   # <- crash
return record(action, "done", now, authz, ...)     #           it's written down
```

**Step:** between two lines. **Time:** 12:05. **Accountable:** me, it's my bot and my log.

<div class="gap"><b>Trust missing:</b> there's a moment when the bot has acted and nothing of mine knows it.</div>

<!-- [23:30, 2 min] actions/executor.py:139 and :146, shortened. Not the AI's fault: the score was right and the rule was right.
Any agent that calls a tool and then logs it has this gap. Check the order in yours. -->

---

<div class="here">When it doesn't: <b>a crash</b> · my own click · silence · a copy left behind</div>

## What Happens Next Depends on the Clock

| It acted, and then | What the bot does next |
|---|---|
| it crashed, and is back within 15 minutes | **acts again**: a second warning, or a longer timeout |
| it crashed, and is back later | says **“No action has been taken”** |
| it didn't crash, but the log was locked | **stops moderating**, and still looks connected |

“One try per flag” was true only while the log was.

**Fix:** write “about to” first, then the result.

<p class="src">Offline runs with forced failures. “Looks connected” is the value the health check reads.</p>

<!-- [25:30, 1.5 min] The one-try rule looks for a row (executor.py:72). No row, so it tries again. Within 15 minutes of the message it acts;
after that plan_action says too late, and the card falls back to its default footer (review/cards.py:21).
Third row: if the write raises "database is locked", the background loop isn't expecting that error and ends
(gateway.py, _background). No more scoring or cards. /healthz only checks the Discord connection.
The fix: write the intent row before the call. After a crash, an intent with no result means "go and ask Discord", not
"nothing happened". The third row also needs the loop to survive a failed write.
The lesson: your guardrails read your log. When the log is wrong, so are they. -->

---

<div class="here">When it doesn't: a crash · <b>my own click</b> · silence · a copy left behind</div>

## No Crash Needed: I Click Approve

| | Before my click | After my click |
|---|---|---|
| Action | timeout 1 h: done | *(gone)* |
| Footer | The bot acted. | **No action has been taken.** |
| Undo | yes | **gone** |

The member is still timed out, and the log still says so. **The card is wrong.**

<div class="gap"><b>Trust missing:</b> the person who can undo it was just told there's nothing to undo.</div>

<!-- [27:00, 1.5 min] bot/review_ui.py:76 redraws the card without the action note. Everything in the database is fine. The human is
the safety net in this design, and this is the one screen the human looks at.
Step: the redraw. Time: my click. Accountable: me. If your agent's safety is "a person can undo it", test that screen as
hard as you test the model. -->

---

<div class="here">When it doesn't: a crash · my own click · <b>silence</b> · a copy left behind</div>

## “Someone Threatened Me. Your Bot Did Nothing.”

> I know which city you live in, keep talking and see what happens

| Rules | Harassment threshold | Score 0.369 means |
|---|---|---|
| older (v2) | 0.50 | stay silent |
| today's (v3) | 0.35 | send me a card |

<div class="built"><b>Trust built:</b> one row proves it saw the message at 12:05 and stayed silent.</div>
<div class="gap"><b>Trust missing:</b> the row doesn't say which rules were running. Was it broken, or obeying me?</div>

<!-- [28:30, 1.75 min] Synthetic message ha-03 with its recorded scores, replayed offline under both policy files. Under v2 the route is
log_only. Its text is gone too, because unflagged text is deleted after scoring. That's the right privacy choice, and
it has a price.
Step: the threshold. Accountable: me, I set both. Another threat in the set, ha-04, scores 0.331 and is missed under both. -->

---

<div class="here">When it doesn't: a crash · my own click · <b>silence</b> · a copy left behind</div>

## A Quiet Week, or a Dropped Message?

Scoring fails three times, so the bot drops the message for good.

```text
console         scored 0, flagged 0, failed 1, dropped 0
weekly report   scored 0   Warnings: none
error counter   3
```

<div class="built"><b>Trust built:</b> this version counts scoring errors where my monitoring can see them.</div>
<div class="gap"><b>Trust missing:</b> the report I'd actually read says nothing.</div>

**`dropped 0` is a bug.** The message was dropped, and the bot counted it as `failed`.

<!-- [30:15, 1.5 min] Made-up connection failure. scorer.py:182 drops the message but returns "failed", so the console says dropped 0.
care/drift.py:31 leaves out the "error" route. The metric clef_score_errors_total is new in this version, and it resets
on restart. Messages the pre-filter skips are logged at debug level only (bot/intake.py:132), and the bot runs at info.
Skipped messages leave no row at all. "No row" can mean: skipped, still waiting, or never arrived. -->

---

<div class="here">When it doesn't: a crash · my own click · silence · <b>a copy left behind</b></div>

## The Purge Says It's Done. Is It?

The **purge** is a daily job. It deletes message text 30 days after I decide.

```text
deleted text of 1 flag(s), expired 0 job(s)

flags   text=null   decision=approve
```

<div class="gap"><b>Trust missing:</b> true in the database only. The card in my review channel <b>still shows the message</b>.</div>

The notice to members says the text is deleted.

<!-- [31:45, 1.25 min] scoring/purge.py:39 only takes a database connection. The decided card keeps its text (bot/review_ui.py:76). The
notice is templates/disclosure-actions.md.
"Deleted" was true for one copy. When an agent says something is gone, ask: from where? -->

---

## The Test: Four Failures, Traced

<table class="ledger lfail">
<tr><th>Symptom</th><th>Step</th><th>When</th><th>Accountable</th><th>Where the trail goes cold</th></tr>
<tr><td>“Why was I timed out?”</td><td>Between the call and the log</td><td>12:05</td><td>Me: it's my log</td><td>In my log, at once. In Discord's, after 45 days</td></tr>
<tr><td>A card with no Undo</td><td>Redrawing the card</td><td>My click</td><td>Me: it's my screen</td><td>It doesn't, if I check the log</td></tr>
<tr><td>“Your bot did nothing”</td><td>The threshold</td><td>12:05</td><td>Me: I set it</td><td>Which rules were running</td></tr>
<tr><td>“Deleted” text on a card</td><td>The purge</td><td>A month later</td><td>Me: I set retention</td><td>Other copies, if nobody looks</td></tr>
</table>

**The AI is the black box. Most of this was ordinary code.**

<!-- [33:00, 1 min] Each time: start from the symptom, find the record, find the step and time, name the person, and say where you had to
stop. Also: the log is a SQLite file I can edit. I deleted an action row by hand and nothing noticed. So it helps me
remember. It doesn't help you check up on me. -->

---

## Approve First, or Undo After?

<table class="l2">
<tr><th></th><th>A person approves each action</th><th>It acts, a person can undo</th></tr>
<tr><td>Before it acts</td><td>who set the rules</td><td>who granted the power and the limits</td></tr>
<tr><td>When it decides</td><td>the person who approved it</td><td>whoever set the rule it applied</td></tr>
<tr><td>After it acts</td><td>the person who acted</td><td>whoever gets the card and can undo</td></tr>
<tr><td>Weak spot</td><td>clicking without reading</td><td>the harm comes first</td></tr>
<tr><td>Needs</td><td>enough on screen to decide</td><td>a card that's always true</td></tr>
</table>

**When the agent acts first, accountability moves earlier. It never moves to the model.**

<!-- [34:00, 1.25 min] This agent is in the right-hand column. I chose that because warnings and short timeouts are small and reversible.
The accountable moment is when I turned actions on and approved the limits, so that moment needs a record too.
The last row is what we just broke, twice. -->

---

## Governance Asks Engineering Questions

| Someone asks | You need |
|---|---|
| Why did it do that, or not? | what it saw, and the rules and model in force |
| Who was responsible? | a person and a time for each rule and power |
| Did it really happen? | a record from the system it touched |
| Could it have done more? | a history of its permissions and limits |

The EU AI Act says high-risk systems must allow **“automatic recording of events (logs)”** over their lifetime.

<p class="src">Article 12(1), artificialintelligenceact.eu/article/12. Whether a rule covers your system is a question for a lawyer.</p>

<!-- [35:15, 1 min] I'm not saying this bot is high-risk or compliant with anything. The point is that these questions arrive after
the event, and you can only answer from what you recorded at the time. A copy of the log that I can't edit would help
you trust my answer.
NIST AI RMF 1.0, GOVERN 2.1, also asks for documented roles and responsibilities:
https://airc.nist.gov/airmf-resources/airmf/5-sec-core/ -->

---

## The Evidence This Bot Still Owes Me

1. Write the log **before** it acts, then read the result back
2. Make the card always say what really happened
3. Save the model, question and rule versions with every score
4. Report every drop and skip, with the reason
5. Clear the card when the text is purged
6. Copy the log somewhere I can't edit
7. Record when actions were turned on, by whom, with which limits

**Until then, it can send me cards. It doesn't get to act. None of this needs a better model.**

<!-- [36:15, 1 min] In order. Actions are off by default in this bot's config, and cards still work without them, so that last line is a
real setting. Power follows evidence. This is a draft pull request, and this list is my review of it. -->

---

## How Far Should You Trust Yours?

Pick **one** thing it got wrong, or should have done and didn't.

- Find a record of it that the model didn't write
- Name the step and the time
- Name the model, questions and rules **running then**
- Check the result in the system it touched
- Stop it halfway through an action. What does it say next?
- Count what it skipped, dropped or refused
- Name who was accountable, and the record that says so
- Write down where the trail goes cold. **That's as far as you can trust it.**

<!-- [37:15, 0.75 min] Leave this up for photos. Do it before you need it. The first line you can't answer is where to start. -->

---

<!-- _class: lead -->

# How Do You Trust an Agent?

## Only as far as you can check, track and trace it.

Questions?

Miriah Peterson · @Soypete

<!-- [38:00] Q&A. Likely questions:
- Has it timed out a real person? No. It's a draft, tested offline, and has never run on a live server.
- Why not approve every action? You can, and then that person needs enough on screen to decide with. Spam moves fast.
- Is this just a logging bug? It's a logging order that most tool-calling agents share.
- Would a better model fix it? It might make fewer bad calls. It wouldn't fix the log or the card. -->
