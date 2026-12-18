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
description: How do you trust an agent? Check, track and trace what it did, using a chat moderation agent
---

<!-- _class: lead -->

# The AI may be a black box but your agent doesn't have to be

Miriah Peterson · @Soypete<br>
AI Council 2027 · San Francisco

<!-- [0:00, 0.5 min] Welcome. One question for the whole talk: how do you trust an agent? We follow one message that goes right,
then three failures that test that trust. -->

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
| “I banned them” | the platform's own record |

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
happen and there is no log of it. -->

---

## Two Kinds of Evidence

| Proactive: limits what can happen | Reactive: shows what did happen |
|---|---|
| tools it is never offered | decision log |
| dry-run mode | the platform's reply to each call |
| limits in code | the platform's own ban list |

**You need both. One limits what you have to trust. The other shows it was deserved.**

<!-- [5:00, 1 min] The agent in this talk has every item except one: it never reads the platform's ban list back.
Get Banned Users: https://dev.twitch.tv/docs/api/reference/moderation -->

---

## How Far Would You Trust This One?

It's a chat moderation agent. It reads a message, picks a tool, and acts. **Nobody approves it first.** It can:

- **warn** someone in chat
- **time them out**: a temporary ban
- **delete** their message

When it's wrong, it's wrong for a real person.

<p class="src">Every message and name in this talk is synthetic. The shipped example config is a dry run.</p>

<!-- [6:00, 1.5 min] Say it plainly: this one acts on its own. It is off unless someone turns it on, and the example config only
pretends to act. Everything you'll see ran offline: the bot's real code, a scripted model and a fake chat platform.
Code: github.com/Soypete/iam_pedro at commit 84386aa. Harness: evidence/pedro_trace_test.go. -->

---

## One Message, End to End

<div class="flow"><span>chat</span><i>→</i><span>quick filter</span><i>→</i><span>AI call</span><i>→</i><span>tool choice</span></div>
<div class="flow"><span>limits</span><i>→</i><span>platform API</span><i>→</i><span>log</span></div>

> FREE FOLLOWERS at https&#58;//spam.example/now

From **loud_larry**. The bot times him out for five minutes and logs `success=true`.

**It says it's done. Would you trust it? Remember that name.**

<!-- [7:30, 1.25 min] At each step the green box says what builds trust and the orange box says where it is missing.
Walk the path once with your finger, then go step by step. -->

---

<div class="here">When it works: <b>guardrails</b> · loops · AI call · thinking · tool call · platform</div>

## Guardrails: What It's Allowed to Do

```yaml
allowed_tools: [no_action, warn_user, timeout_user, delete_message]
dry_run: true
```

<div class="built"><b>Trust built:</b> it's offered 4 tools of 11. If it asks for a permanent ban anyway, the code refuses.</div>
<div class="gap"><b>Trust missing:</b> leave out the <code>dry_run</code> line and it acts for real. The safe setting isn't the default.</div>

<!-- [8:45, 1.75 min] configs/moderation/default.yaml, shortened. The list is checked twice: in getAvailableTools (monitor.go:386) and
again in executeAction (monitor.go:427). I had the scripted model ask for ban_user: no call went out, and no row either.
An empty allowed_tools list means every tool, permanent bans included (ai/moderation_config.go:108).
dry_run: DefaultModerationConfig sets DryRun false (ai/moderation_config.go:83), and the file only overrides what it names.
Start-up does log the dry-run value, to the console. -->

---

<div class="here">When it works: guardrails · <b>loops</b> · AI call · thinking · tool call · platform</div>

## Loops: A Limit in a File Isn't a Limit

| In the config | Used by the code? |
|---|---|
| 10 actions per minute | **yes** |
| 3 timeouts per person per hour | no |
| 5 permanent bans per hour | no |
| 2 warnings before a timeout | no |

<div class="built"><b>Trust built:</b> one message, one AI call, one tool. It can't go around again.</div>
<div class="gap"><b>Trust missing:</b> it timed out the same person 10 times in a minute.</div>

<!-- [10:30, 1.5 min] The model doesn't run this loop. One message in, one model call, and only the first tool call is used
(monitor.go:356). checkRateLimit (monitor.go:500) reads ActionsPerMinute. I searched the repo: nothing outside the config
file's own struct uses the other three. Offline run: 12 spam messages, 10 timeouts, same person.
If you'd asked me, I'd have told you the limit was three. I'd have been reading you the config. -->

---

<div class="here">When it works: guardrails · loops · <b>AI call</b> · thinking · tool call · platform</div>

## The AI Call

```text
sent      channel rules + last 20 messages
          User: loud_larry   Message ID: msg-1
          Content: FREE FOLLOWERS at https://spam.example/now

returned  timeout_user {"username": "loud_larry",
                        "duration_seconds": 300, "reason": "Spam link"}
```

<div class="built"><b>Trust built:</b> the log keeps the message, the model name and the exact tool call.</div>
<div class="gap"><b>Trust missing:</b> not the rules, the prompt, or the 20 messages around it.</div>

<!-- [12:00, 1.5 min] evaluateWithLLM, monitor.go:297; the row is built at monitor.go:529. Inside the model is the black box. The call
around it doesn't have to be. The model's answer here is scripted. "Last 20" is up to 20, this message included.
The text of other people's chat sits in the same prompt as the message being judged. Remember that too. -->

---

<div class="here">When it works: guardrails · loops · AI call · <b>thinking</b> · tool call · platform</div>

## The Thinking: Two Words

```text
llm_reasoning = "Spam link"
```

That's the `reason` the model typed into the tool call. In one study, models that used a hint **admitted it** only:

| Claude 3.7 Sonnet | DeepSeek R1 |
|---|---|
| 25% of the time | 39% of the time |

**Reasoning is one more thing the agent tells you. Don't rest your trust on it.**

<p class="src">Anthropic, 2025: anthropic.com/research/reasoning-models-dont-say-think. Averages across hint types.</p>

<!-- [13:30, 1.5 min] monitor.go:369: the column is called llm_reasoning, and it's a copy of one argument. A warning has no reason
argument at all, so that column is empty for warnings.
Source: https://www.anthropic.com/research/reasoning-models-dont-say-think
The study gave models a hint with the question, then checked whether the reasoning admitted using it. Older models, one
kind of test, so don't quote the numbers as a general honesty rate. Keep reasoning for debugging, not as evidence. -->

---

<div class="here">When it works: guardrails · loops · AI call · thinking · <b>tool call</b> · platform</div>

## The Tool Call: Who Really Decides?

| | The model asks for | The code does |
|---|---|---|
| What | `timeout_user` | checks it's allowed |
| Who | `loud_larry` | uses whoever sent the message |
| How long | 300 seconds | sends it as is |

<div class="built"><b>Trust built:</b> the model can't aim a timeout at someone else.</div>
<div class="gap"><b>Trust missing:</b> there's no cap in code. It asked for two weeks and got two weeks.</div>

<!-- [15:00, 1.5 min] executeTimeoutUser, monitor.go:570. The target is msg.User.Name, the author, not the model's username. That's a
good decision. Hold on to it, because the log doesn't know about it.
Duration: the tool description tells the model the maximum is 1,209,600 seconds, which is also the platform's maximum.
The code doesn't check it. I had the scripted model ask for the maximum and it went straight through. -->

---

<div class="here">When it works: guardrails · loops · AI call · thinking · tool call · <b>platform</b></div>

## The System It Touched Answers Back

```text
POST /moderation/bans   {"user_id": "1001", "duration": 300, ...}

200  user_id=1001  created_at=20:00:00Z  end_time=20:05:00Z
```

<div class="built"><b>Trust built:</b> the log saves this reply. It's the one part the model and my code didn't write.</div>
<div class="gap"><b>Trust missing:</b> nothing compares it with the rest of the row.</div>

<p class="src">Offline run against a fake platform that answers in the documented format. Reply trimmed.</p>

<!-- [16:30, 1.25 min] The reply has broadcaster_id, moderator_id, user_id, created_at and end_time:
https://dev.twitch.tv/docs/api/reference/moderation (Ban User). "success" in my log only means the reply was a 2xx.
A stronger check is to read the ban list afterwards. The bot doesn't. -->

---

## The Trust We've Built So Far

<table class="ledger">
<tr><th>Step</th><th>Record</th><th>Proves</th><th>Doesn't prove</th><th>Accountable</th></tr>
<tr><td>Message</td><td>id, author, text</td><td>What was judged</td><td>What was said around it</td><td>The member</td></tr>
<tr><td>AI call</td><td>model name, tool call</td><td>What the model asked for</td><td>Which rules it was given</td><td>Me: I chose the model and rules</td></tr>
<tr><td>Limits</td><td>nothing when it passes</td><td>Very little</td><td>Which limits were on</td><td>Me: I set them</td></tr>
<tr><td>Timeout</td><td>the platform's reply</td><td>Who, and until when</td><td>That it was the right call</td><td>Me: I gave it the power</td></tr>
</table>

**One good row. Now let's test it.**

<!-- [17:45, 1 min] Read one row across: what's on record, what that proves, what it doesn't, and who answers for it. Accountable is
never the model. This looks decent. It's a better log than most agents have. So let's use it. -->

---

<!-- _class: lead -->

# “Why was I banned? I only posted a link to the docs.”

## Now test that trust. Where do you start?

<!-- [18:45, 0.75 min] The complaint is invented. What the code does with it is real. nice_nora joined chat right after loud_larry's
spam. Ask the room: what's your first query? Most people say: look her up in the log. -->

---

<div class="here">When it doesn't: <b>the wrong name</b> · the missing row · the silence</div>

## Check: Was She Banned?

```text
> actions against nice_nora

  0 rows

> actions against loud_larry

  1 row   timeout_user   300 s   success=true
```

By the log, it never touched her. **The log is wrong.**

<p class="src">Offline run. I scripted the model to answer with the wrong name. This shows what the code does, not how often a model slips.</p>

<!-- [19:30, 1.5 min] That's the repo's own lookup, GetRecentModActions (database/mod_actions.go:77), which searches target_username.
Nothing in the bot calls it yet, so this is what I'd run by hand. If I stop here, I tell her she's mistaken. And "there's
no log of it" doesn't prove it didn't happen.
Why would a model say larry? His spam is in the same prompt, a few lines up. -->

---

<div class="here">When it doesn't: <b>the wrong name</b> · the missing row · the silence</div>

## Track: Follow the Message, Not the Name

```text
trigger_username         nice_nora
trigger_message_content  "the docs are at https://go.dev/doc"
target_username          loud_larry        <- the model said
target_user_id           1002              <- the code looked up
twitch_api_response      user_id=1002  end_time=20:05:00Z
```

**1002 is Nora.** She was banned for five minutes, and the log says it was Larry.

<div class="built"><b>Trust built:</b> the platform's reply settles it. Neither the model nor my code wrote it.</div>

<!-- [21:00, 1.75 min] Search by message id instead. One row, two answers about who was hit. Believe the one that came from outside.
Larry's history is wrong too: he now has a timeout he never got. If the "timeouts before ban" setting were ever wired
up to this lookup, the wrong person would be moving toward a permanent ban. -->

---

<div class="here">When it doesn't: <b>the wrong name</b> · the missing row · the silence</div>

## Trace: One Action, Two Answers

```go
// the action: who sent the message
userID, err := m.helixClient.GetUserIDByLogin(ctx, msg.User.Name)

// the log: who the model said
if username, ok := decision.ToolParams["username"].(string); ok {
    targetUsername = username
```

**Step:** the log write. **Time:** 20:00:00. **Accountable:** me, it's my bot and my log.

<div class="gap"><b>Trust missing:</b> why it picked her. The messages it saw weren't saved, so that trail goes cold.</div>

<!-- [22:45, 2.25 min] monitor.go:582 and monitor.go:523. Two failures here. The model judged a docs link as spam: that's the black box,
and I can't fully explain it. The log recorded a claim as a fact: that's my code, and I can fix it today.
The fix: log the person the code acted on, keep the model's version in its own column, and flag it when they differ.
The time comes from the platform's reply. Accountable: not the model. I run the bot and I own the log. -->

---

<div class="here">When it doesn't: the wrong name · <b>the missing row</b> · the silence</div>

## “Where Did My Message Go?”

```text
DELETE /moderation/chat?message_id=msg-1     204, no body

ERROR  failed to log mod action to database
       invalid input syntax for type json

mod_actions   0 rows
```

**It deleted the message. The log has nothing.**

The platform replies with an empty body. The log column only takes JSON, so the whole row is rejected.

<p class="src">Offline run: real bot code, real Postgres, fake platform. Error shortened.</p>

<!-- [25:00, 2 min] monitor.go:548: the insert fails, the code prints one error line and moves on. The action already happened.
The documented success reply for a delete is 204 No Content: https://dev.twitch.tv/docs/api/reference/moderation
Step: the log write. Accountable: me. I found this while building this talk, by running the code against a real
database instead of reading it. Reading it, I'd have told you deletions are logged.
Tested with Postgres 16 and the repo's own migrations, lib/pq 1.10.9. -->

---

<div class="here">When it doesn't: the wrong name · <b>the missing row</b> · the silence</div>

## So What Actually Gets a Row?

| The agent | Row saved? |
|---|---|
| times someone out | **yes** |
| deletes a message | no |
| warns someone | no |
| decides to do nothing | no |
| runs in **dry-run mode** | no |

Dry run is the safe way to build trust. **It keeps no evidence.**

<!-- [27:00, 1.75 min] Same cause for all four: no reply from the platform to store, so the insert is rejected. The code means to log
every one of these. A dry run is even meant to be saved with success=true and "no action taken" in the error column,
which would be its own trap. Each case leaves an error line in the console, if you keep console logs.
The existing tests pass. None of them writes one of these rows to a real database. -->

---

<div class="here">When it doesn't: the wrong name · <b>the missing row</b> · the silence</div>

## “Moderation Action Executed”

It warned someone in chat, and reported success.

**In this offline run, the chat client had never connected.**

```go
m.ircClient.Say(m.channelName, warningMsg)
return nil
```

<div class="gap"><b>Trust missing:</b> success here means “I called the function”. Nobody checked that the warning arrived.</div>

<!-- [28:45, 1.25 min] monitor.go:566. Say() has no return value. It puts the text in a buffer. In the offline run the client was
created but never connected, and the code still took the success path.
Even when connected, the docs say chat can "silently drop your messages" if you send too fast:
https://dev.twitch.tv/docs/chat/irc/
This is the opening slide again: "I've completed the task." Only this time it's my code saying it, not the model. -->

---

<div class="here">When it doesn't: the wrong name · the missing row · <b>the silence</b></div>

## “They Insulted Me. Your Bot Did Nothing.”

> nobody wants you here, go away

The AI never saw it. A quick filter only passes on links, mass mentions, shouting and repeated letters.

No row can mean: filtered out, AI call failed, over the limit, tool refused, queue full, **or the log write failed**.

<div class="gap"><b>Trust missing:</b> six different stories, and the log tells them all the same way.</div>

<!-- [30:00, 1.5 min] needsEvaluation, monitor.go:212. Zero model calls in the offline run. That filter is a fair choice for cost, and
it means "the AI moderates chat" isn't quite true. Filter skips and a full queue are logged at debug level, and the bot
runs at info by default, so they leave nothing at all. The others leave a console line.
Step: the filter. Time: only the message's own. Accountable: me, it's my filter. -->

---

## The Test: Three Failures, Traced

<table class="ledger lfail">
<tr><th>Symptom</th><th>Step</th><th>When</th><th>Accountable</th><th>Where the trail goes cold</th></tr>
<tr><td>“Why was I banned?”</td><td>Log write: wrong name</td><td>20:00:00, from the platform</td><td>Me: it's my log</td><td>What else the model saw</td></tr>
<tr><td>“Where did my message go?”</td><td>Log write: rejected</td><td>Only in the console</td><td>Me: it's my log</td><td>At the log</td></tr>
<tr><td>“Your bot did nothing”</td><td>Quick filter</td><td>Unknown</td><td>Me: it's my filter</td><td>At the start</td></tr>
</table>

**Only one started with the AI. All three were in code I can open.**

<!-- [31:30, 1.25 min] Each time: start from the symptom, find the row, find the step and time, name the person, and say where you had
to stop. The model misjudged one message. Everything that kept us from finding out was ordinary code. That's the good
news in the title: the AI may be a black box, but the agent doesn't have to be. -->

---

## Who's Accountable, and When?

<table class="l2">
<tr><th></th><th>A person approves each action</th><th>The agent acts alone</th></tr>
<tr><td>Before</td><td>who set the rules</td><td>who granted the power and the limits</td></tr>
<tr><td>At the decision</td><td>the person who approved it</td><td>a rule, under someone's authority</td></tr>
<tr><td>After</td><td>the person who acted</td><td>whoever watches and can stop it</td></tr>
<tr><td>Weak spot</td><td>clicking without reading</td><td>nobody looks until it goes wrong</td></tr>
</table>

**When the agent acts alone, accountability moves earlier. It never moves to the model.**

<!-- [32:45, 1.25 min] This agent is in the right-hand column. Nobody approved Nora's ban. The accountable moment was when I turned it
on and chose the allowed tools, so that moment needs a record too: who, when, and which config. Today it has none. -->

---

## Governance Asks Engineering Questions

| Someone asks | You need |
|---|---|
| Why did it do that, or not? | what it saw, and the rules and model in force |
| Who was responsible? | a person and a time for each rule and power |
| Did it really happen? | the platform's record, not just yours |
| Could it have done more? | a history of its tools and limits |

The EU AI Act says high-risk systems must allow **“automatic recording of events (logs)”** over their lifetime.

<p class="src">Article 12(1), artificialintelligenceact.eu/article/12. Whether a rule covers your system is a question for a lawyer.</p>

<!-- [34:00, 1 min] I'm not saying this bot is high-risk or compliant with anything. The point is that these questions arrive after
the event, and you can only answer from what you recorded at the time. I also own the database, so a copy I can't edit
would help you trust my answer.
NIST AI RMF 1.0, GOVERN 2.1, also asks for documented roles and responsibilities:
https://airc.nist.gov/airmf-resources/airmf/5-sec-core/ -->

---

## The Evidence This Bot Still Owes Me

1. Save a row for **every** action, dry runs included
2. Log who the platform acted on, next to who the model named
3. Record every skip, with the reason
4. Save the prompt and config version with each decision
5. Enforce every limit in the config, and cap the ban length

**Until then, it belongs in dry run. None of this needs a better model.**

<!-- [35:00, 1 min] In order. Number one comes first because without it, dry run can't teach me anything. Power follows evidence: it
gets to act when the log can survive a complaint like Nora's. -->

---

## How Far Should You Trust Yours?

Pick **one** thing it got wrong, or should have done and didn't.

- Find a record of it that the model didn't write
- Name the step and the time
- Name the model, prompt and rules **running then**
- Check the result in the system it touched
- Count what it skipped, dropped or refused
- Test that each limit really stops something
- Name who was accountable
- Write down where the trail goes cold. **That's as far as you can trust it.**

<!-- [36:00, 0.75 min] Leave this up for photos. Do it before you need it. The first line you can't answer is where to start. -->

---

<!-- _class: lead -->

# How Do You Trust an Agent?

## Only as far as you can check, track and trace it.

Questions?

Miriah Peterson · @Soypete

<!-- [36:45] Q&A. Likely questions:
- Has it banned anyone by mistake? Everything here is synthetic. Answer from the platform's own ban records, not from this log.
- Why not have a person approve each action? You can, and then that person needs enough on screen to decide with.
- Isn't this just logging? Logging is one part. The harder part is knowing which record you'd believe, and testing it.
- Would a better model fix it? It might make fewer bad calls. It wouldn't fix the log. -->
