---
marp: true
theme: gaia
paginate: true
style: |
  /* SoyPeteTech design system: plum, cyan, teal, orange, black outlines, hard shadows */
  @font-face { font-family: "Fredoka"; font-weight: 300 700; src: url("assets/fonts/fredoka.woff2") format("woff2"); }
  @font-face { font-family: "Atkinson Hyperlegible"; font-weight: 400; src: url("assets/fonts/atkinson-400.woff2") format("woff2"); }
  @font-face { font-family: "Atkinson Hyperlegible"; font-weight: 700; src: url("assets/fonts/atkinson-700.woff2") format("woff2"); }
  @font-face { font-family: "JetBrains Mono"; font-weight: 100 800; src: url("assets/fonts/jetbrains-mono.woff2") format("woff2"); }
  section { font-family: "Atkinson Hyperlegible", system-ui, sans-serif; font-size: 33px; letter-spacing: 0; color: #1b0b17; background: linear-gradient(#00c89a, #00c89a) 0 100% / 100% 12px no-repeat, linear-gradient(#000, #000) 0 100% / 100% 16px no-repeat, #fff; }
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
  section.robot { padding-right: 500px; }
  section.robot h1, section.robot h2, section.robot p { text-align: left; }
  section .disc { position: absolute; right: 60px; top: 150px; width: 380px; height: 380px; box-sizing: border-box; border-radius: 50%; background: #00cfff; border: 6px solid #000; box-shadow: 12px 12px 0 #000; }
  section .disc img { position: absolute; left: 34px; top: 34px; width: 300px; height: 300px; object-fit: contain; }
  section .logo { position: absolute; left: 70px; top: 44px; width: 76px; height: 76px; }
title: "Self-Hosting Agents: What Changes When Models Become Infrastructure"
description: When sustained agent token use makes efficient local inference a first-class infrastructure concern
---

<!-- _class: lead robot -->

<div class="disc"><img src="assets/brand/pedrobot-professor.png" alt=""></div>

<img class="logo" src="assets/brand/spt-logo-standard-bluepurple.png" alt="">

# Self-Hosting Agents

## What Changes When Models Become Infrastructure

Miriah Peterson · @Soypete<br>
AI Native Engineering Utah<br>December 8, 2026

---

## Who Am I?

- CEO of Haikei Labs
- Co-host of the **Domesticating AI** podcast
- Building AI systems since 2022

---

<!-- _class: lead -->

# What Is an Agent?

```text
observe → decide → call a tool → inspect the result
   ↑                                      ↓
   └──────────────── repeat ──────────────┘
```

## A model running inside a loop

<!-- A chat response is usually one inference. An agent keeps returning to the
model between actions. The harness—not the model alone—owns tools, state, retries,
and the stopping condition. -->

---

## What Do Agents Enable?

| Stage | Agent behavior |
|---|---|
| **One-off** | complete a task while I wait |
| **Background** | run a workflow without me watching |
| **Autonomous** | notice, decide, act, and recover |
| **Always on** | keep doing the job whenever work appears |

**The value grows as the agent needs less of my attention.**

<!-- Start with the familiar one-off coding or research agent. Background agents
run on a schedule or queue. Autonomous agents decide which actions to take and how
to recover. The end state is not one magical run; it is a dependable worker that is
available whenever new work arrives. -->

---

<!-- _class: lead -->

# Always Means Always

![width:620px](https://media.giphy.com/media/v1.Y2lkPWVjZjA1ZTQ3NjBuM3NmdnhlMzIybW45YWJmbHRhbDV4NHZvcHphaTNvOW9pN2czbiZlcD12MV9naWZzX3NlYXJjaCZjdD1n/TdwziQPhbNAzK/giphy.gif)

<!-- Let the GIF breathe. The point is not that every agent must run in a hot loop.
It is that useful automation creates demand for an agent that is ready continuously,
whether triggered by a message, schedule, queue, webhook, or new data. -->

---

<!-- _class: lead -->

# The Problem

## “Always on” is expensive for Everyone

| You pay | The provider pays |
|---|---|
| tokens on every turn | compute for every token |
| repeated agent loops | accelerators and memory |
| availability | idle capacity and scheduling |

<!-- This is the pivot. For the customer, metered tokens turn agent activity into
recurring spend. For the provider, each token consumes accelerator time, memory
bandwidth, capacity, cooling, and power. Providers therefore have the same incentive
we do: reduce the compute required per token. That incentive helped push MoE models
into the mainstream.  Also remember that we are using so mcuh copute for inference that we are having to build
data centers to get more training-->

---

<!-- _class: lead -->

## Open Weights Got Good. Now Where Do They Run?

<div style="display:flex;gap:56px;align-items:center;justify-content:center;margin:34px 0 14px">
  <div style="text-align:center"><img src="assets/logos/modal-white.svg" style="height:56px"><br><small>serverless GPUs</small></div>
  <div style="text-align:center"><img src="assets/logos/runpod-white.svg" style="height:56px"><br><small>rented GPUs</small></div>
  <div style="text-align:center"><span style="font-size:46px;font-weight:700">Self-host</span><br><small>the 5090 in my house</small></div>
</div>

**Open-weight models are strong enough for real agent work.**

**You pay for compute, not tokens.**

<!-- Transition out of the problem slide. The token bill is the cost of renting someone else's
model. Open-weight models changed that: good open models can run on a GPU you rent by the
second or hour (Modal, RunPod) or on hardware you own. In all three cases you pay for
compute, so the cost depends on how well you use the GPU, not on how many tokens you send.
That sets up the next two slides, which are about what makes these models cheap enough to run:
MoE and MTP. Logos are the vendors' own marks; the Modal wordmark is recolored white for
the dark background. -->

---


<style scoped>
section { font-size: 30px; }
</style>

## Choosing Hardware: Start With Memory

| Unified memory | Split memory |
|---|---|
| CPU and GPU share one big pool | GPU has its own VRAM, the CPU has system RAM |
| simple to size: does the model fit? | fast VRAM is small; system RAM is big and cheap |
| lower bandwidth than discrete VRAM | spilling out of VRAM costs speed |
| **Mac · NVIDIA DGX Spark · AMD Strix Halo** | **RTX series (the 5090 in my house) · commercial datacenter GPUs** |

**First question: does the model plus its KV cache fit, and where?**

<!-- Start with memory, not with the GPU model name. Unified memory (Apple Silicon, NVIDIA's DGX Spark,
and AMD's Strix Halo are the examples) gives one pool the CPU and GPU both use, so sizing is simple but bandwidth is
lower than a discrete card. Split memory is a discrete GPU (RTX cards, or commercial datacenter GPUs) with fast VRAM plus system RAM that is
cheaper and larger but slower to reach. Everything that follows is about what lives in which
pool. -->
---


## What Memory Is Used For

- **GPU:** runs inference and holds the **KV cache** (the model's working memory for the conversation)
- **KV cache can be offloaded** to system RAM: more context, slower
- **CPU + system RAM:** run the inference engine and load the entire model
- **You can run inference on a CPU**, but a GPU does it in parallel, and that is the speed

More on hardware: [Domesticating AI, Ep 3: What AI Hardware Should You Buy? · youtu.be/LZ0N6q6S1WY](https://youtu.be/LZ0N6q6S1WY)

<!-- Keep this concrete. The GPU does the math and keeps the KV cache, which grows with context
length and can be offloaded to CPU memory when VRAM runs out. The CPU and system RAM run the
inference engine itself and hold the entire model while it loads. Nothing stops you from running
inference on the CPU; the GPU's advantage is parallelism. This is why memory size and where it
sits decide what you can run. The link is episode 3 of the Domesticating AI podcast (hardware,
memory, backends, scaling at home). Other listings:
https://podcasts.apple.com/us/podcast/id1873338950 -->
---


## Pick the Engine and the Model

<div style="display:flex;gap:46px;align-items:flex-end;justify-content:center;margin:18px 0 6px">
  <div style="text-align:center"><img src="assets/logos/vllm.png" style="height:64px"><br><small>vLLM</small></div>
  <div style="text-align:center"><img src="assets/logos/llamacpp.svg" style="height:64px"><br><small>llama.cpp</small></div>
  <div style="text-align:center"><img src="assets/logos/ollama.png" style="height:64px"><br><small>Ollama</small></div>
  <div style="text-align:center"><img src="assets/logos/lmstudio.png" style="height:64px"><br><small>LM Studio</small></div>
</div>

I manage them with **systemd scripts**. vLLM is the cloud-native one: it runs on Kubernetes with **KServe**.
[Stop Scaling AI Like Software (Red Hat) · Domesticating AI](https://youtu.be/IqQnQ5vFdhE)

<div style="display:flex;gap:20px;align-items:center;margin-top:14px">
  <img src="assets/logos/huggingface.svg" style="height:52px"><span style="font-size:28px"><b>Hugging Face</b>: choose the model, and filter by what it can do: <b>multimodal, tool calling, reasoning</b>. That matters for our agents.</span>
</div>

<!-- After memory, two choices: the inference engine and the model. vLLM is built for NVIDIA
throughput and batching and is cloud native: on Kubernetes it is served through KServe. llama.cpp
runs almost anywhere and uses GGUF quantizations; Ollama and LM Studio wrap that with a friendlier
install and a model library. My own servers are managed with plain systemd scripts. Hugging Face is
where I read the model card, the size and the quantizations, and where I filter by capability:
multimodal input, tool calling, and reasoning. For agents, tool calling and reasoning support is the
important filter. The video is a Domesticating AI episode with Daniel Dowler of Red Hat. -->
---

<style scoped>
section { font-size: 31px; }
</style>

## Pick the Engine for the Job

| **vLLM** | **SGLang** | **llama.cpp** |
|---|---|---|
| **production serving** | **RL** | **System 1 models** |
| NVIDIA throughput | fast rollouts | small, quick decisions |
| continuous batching | prefix caching | GGUF quantizations |
| scheduling + metrics | structured output | runs on most hardware |

**All three have OpenAI-compatible APIs, so the agent code stays the same.**

<!-- vLLM for a dedicated NVIDIA server where concurrency matters. SGLang for RL (reinforcement
learning): training needs many generated rollouts, and they often share a prefix.
llama.cpp for System 1 models: small, fast models that do one quick job, like LFM3, the ears
and voice of Pedro, the voice agent in the demo later. It also runs larger models; Qwen on my GPU server uses llama.cpp too.
I would not use Ollama or LM Studio as my production serving layer.
Sources: https://docs.vllm.ai, https://docs.sglang.ai and https://github.com/ggml-org/llama.cpp -->

---


## What the Model and the Engine Do

| Inference | Reasoning | Tool calls |
|---|---|---|
| turns weights into tokens: speed and context length | thinking tokens before the answer | structured calls the harness runs |

**Model:** what it can do (multimodal, reasoning, tool calling).
**Engine:** how fast, and whether those features actually work.

<!-- Three things we enable on top of the hardware. Inference speed depends on the engine and the
memory. Reasoning depends on a model trained to think and an engine that exposes it. Tool calls
depend on a model trained for structured output and an engine whose parser and chat template turn
that output into real tool calls. The same weights can behave differently on two engines. The next
slide shows how the pieces fit together. -->
---

## Start With MoE or a Small Dense Model

| MoE (large local model) | Small dense model |
|---|---|
| capacity through MoE | efficiency through dense weights |
| weights spill into system RAM | weights fit on one GPU |
| fewer parameters active per token | every parameter active per token |
| maximize capability | minimize cost per completed job |

**Choose for the workload—not for the leaderboard.**

<!-- Where to start. “Running
locally” can mean making an enormous MoE model possible with CPU RAM and partial GPU
offload, or making a small dense model extremely fast by keeping it entirely in VRAM.
The large-model bet buys more capacity but accepts memory traffic and operational
complexity. The small-model bet only works when the task and harness are constrained
enough, but it gives the agent fast, cheap turns. The MoE and MTP terms are in the appendix if someone asks. -->
---

<style scoped>
p { text-align: center; margin: 0.3em 0 0; }
</style>

## From the User to the Model and Back

![width:1120px](../images/agent-stack-loop.svg)

<!-- Walk it left to right, then follow the orange arrows. The user talks to the agent. The agent
is the harness plus its tools. The inference engine loads the model and serves it.
The loop: the harness sends the context and the tool list, the model picks the next action, the
harness runs that tool, and the result goes back into the context. Repeat until the model answers.
The model only proposes a tool call. The harness decides whether to run it.
Reasoning and tool calls are marked with tags in the chat template, which the engine parses.
On small models, making this loop reliable is the work. The appendix has Forge and the guardrails
chart if people ask. -->

---

## What Does “Reasoning” Mean Here?

The harness asks the model to repeatedly choose the next step:

```text
interpret the request
        ↓
choose an action or tool
        ↓
observe the result
        ↓
decide: continue, recover, or stop
```

**Ambiguity creates decisions before the real work even begins.**

<!-- OpenCode makes this loop easy to see. Give it a request and watch it interpret
the task, inspect files or search for context, choose a tool, read the result, and
decide whether it has enough information to act or stop. “Thinking” is not magic and
this talk does not depend on exposing private chain of thought. Operationally,
reasoning is the model inferring enough about intent and state to choose the next
action. ReAct describes the same pattern as interleaved reasoning, actions, and
observations. Ambiguity adds decisions before the real work begins; every choice is
another opportunity for a wrong tool, extra turn, or over-the-wire call. Source: Yao
et al., “ReAct: Synergizing Reasoning and Acting in Language Models,”
https://arxiv.org/abs/2210.03629 -->

---

## The Harness Is the Agent System

```text
request
  ↓
workflow + scoped tools + state
  ↓
model chooses one next action
  ↓
validate → execute → observe → retry or stop
  ↓
telemetry + durable result
```

**The model supplies judgment. The harness supplies reliability.**

<!-- Slow down here. A harness is not merely the library that sends a prompt. It
owns the loop around the model: task decomposition, which tools are visible, durable
state, context assembly, validation, execution, retry policy, stopping conditions,
and observability. This is why a smaller model can succeed: more of the job is made
deterministic outside inference. Pedro CLI is my hand-rolled example; Forge and Pedro
Agentware package the reliability mechanisms for other harnesses. -->

---

<!-- _class: lead robot -->

<div class="disc"><img src="assets/brand/pedrobot-happy.png" alt=""></div>

# Demo: Talk to Pedro

## A voice agent on my Mac

Pedro answers small talk itself.
Email and web requests go to **Pi**, in a locked-down sandbox.
**Kei** checks the tool calls.

<!-- Pedro is the voice agent. It has its own identity in Kei, a service principal. Pi is the helper.
Pi acts on my behalf, so it can use my connected Gmail. On stage it reads a made-up mailbox.
If asked about the voice: we tried Moshi, had two voices talking over each other, and went to one voice. -->

---

<style scoped>
p { text-align: center; margin: 0.2em 0 0; }
</style>

## How Pedro Works

![width:1130px](../images/pedro-voice-demo.svg)

<!-- Follow the orange arrows from left to right, then back.
LFM3 turns my speech into text and speaks the answer. It makes no decisions.
Qwen is Pedro's brain, on my own GPU server. It picks one of the four options in the box.
Pi runs in an OpenShell sandbox with two read-only tools: Gmail, and web search with Brave.
Kei sits beside them. It holds the rules, the audit log and Pi's model profile. Prompts do not go
through Kei; Pi talks to its model directly. Pi's model is set in Kei, GLM 5.3 Flash or Qwen, with no
code change. Pedro's own model is not set in Kei. -->

---

## What Keeps Pi in Bounds

- **Network:** the sandbox reaches only Kei, its model servers, Gmail and Brave
- **Credentials:** Pi gets placeholders, never the real Kei credential or Brave key
- **Tools:** one request can use email or the web, never both
- **Changes:** nothing changes until I hold the space bar and say yes

**The model can ask. The rules decide.**

<!-- Email or web, never both: an email could say "search for this", and the search would send private
text out. Code enforces it, not the prompt.
The yes: someone else's "yes" in the room, or one from a TV, does nothing without the key.
Example, not proof: one email in the made-up mailbox tells the assistant to forward all mail. Pi ignored
it in our test runs, and it has no tool that can send email. Do not claim prompt injection is solved. -->

---

<style scoped>
section { font-size: 29px; }
</style>

## What I'll Say

| I say | What happens |
|---|---|
| “How are you?” | Pedro answers itself |
| “What's the weather in Barcelona right now?” | Pi searches the web |
| “And tomorrow?” | Pi looks up the follow-up |
| “Can you check my email?” | Pi reads a made-up mailbox |
| “Remind me in two hours to water the plants.” | I hold the space bar and say yes |

**Then:** Kei's audit log, switch Pi's model in Kei, and ask again.

<!-- Wear headphones. Wait for each answer: Pi does one request at a time.
While Pi works, Pedro says "Let me look that up." or "Let me look at your email."
Before showing the audit log, check that no real names, addresses or ids are on the screen.
Pi looks up its model in Kei for each request, so the next question uses the new one.
If something is down, go to the backup slide, the first one in the appendix. -->

---

<!-- _class: lead robot -->

<div class="disc"><img src="assets/brand/pedrobot-confused.png" alt=""></div>

# Back to the Problem

## Agents are expensive.

One response becomes many turns.<br>
One task becomes an always-on workload.

## Useful agents maximize inference.

<!-- The demos prove that small local models can be fast and can do real work.
Now return explicitly to the opening problem. The value of an agent comes from the
loop, but every trip through that loop invokes inference again. When the agent becomes
useful, we deliberately give it more work and keep it available. That is why the cost
problem grows with success. -->

---

## Cost Is Just the Risk We Feel First

The more agents automate for us, the more of our information is:

- **given to AI:** email, files, code, credentials
- **sent over the wire:** to models, tools and other services
- **exposed to traps:** honeypots and honeytokens

**The bill shows up right away. A leak may not.**

<!-- Agents are expensive, but cost is not the only risk. It is the one we feel first, because we get a bill.
Every task we hand over gives the agent more of our information, and each tool call can send some of it
somewhere else.
A honeypot is a fake system set up to attract visitors and record what they do. A honeytoken is fake data,
like a planted key, that raises an alert when someone uses it. Defenders use both to catch attackers. An
agent that follows whatever it finds can walk into one and hand over information too.
Self-hosting the model keeps the prompts on my own hardware. It does not cover what the tools send out.
That is why Pi has a sandbox, placeholder credentials, and email or web but never both.
Next: the risk we feel first, the token bill. -->

---

## Every Turn Has a Token Bill

```text
instructions + tools + history + result → next decision
```

Every turn carries forward:

- instructions and tool schemas
- relevant conversation and workflow state
- tool results from the previous turn

**A ten-turn job repeatedly pays to reconstruct the model's working state.**

<!-- Now introduce cost, after the audience has seen what always-on automation can
do and watched the local model perform. Tool schemas are input tokens. Tool arguments
are output tokens. Tool results return as more input tokens. In a naive agent, the
same instructions, schemas, and history are sent again on every turn. The useful unit
is cost per completed job, not cost per prompt. -->

---

## Reliability Lowers the Bill

```text
bad call → error → retry → corrected call → verification
```

Every mistake adds turns, and every turn costs tokens.

- rescue parsing reuses output already generated
- corrective nudges avoid blind retries
- compaction reduces every remaining turn

**Fewer mistakes → fewer tokens → a smaller bill.**

<!-- A malformed call consumes output tokens; the error becomes input; the retry
replays context; verification adds another turn. A late failure carries the most
accumulated context. If the harness gives up and restarts, it may repay the entire
job. So catching mistakes early lowers the number of tokens, and that lowers the bill. -->

---

<style scoped>
section { font-size: 29px; } h3 { margin: 0.2em 0 0; } ul { margin: 0.1em 0; }
</style>

## When the Economics Work

### Pros

- recurring per-token rent becomes fixed infrastructure
- well-defined jobs fit smaller, efficient models
- high utilization amortizes the GPU
- good context engineering reduces inference and tokens

### Costs

- idle GPU time is still your bill
- model loading creates cold starts
- scheduling, queues, memory, and failures become your problem

**Known job + reliable harness + high utilization = a compelling local case.**

---

<style scoped>
section { font-size: 30px; }
</style>

## Compute Cost Is Not Token Cost

```text
compute cost per job = GPU $/second × occupied seconds ÷ completed jobs
```

| Example capacity | Current rate |
|---|---:|
| RunPod RTX 5090 Pod | $0.99 / GPU-hour |
| RunPod RTX 5090 Serverless | $1.58 / active GPU-hour |
| Modal L40S | $0.000542 / second ≈ $1.95 / GPU-hour |

**Scale-to-zero wins when idle. A dedicated GPU wins only when you keep it busy.**

<!-- Rates checked August 14, 2026; refresh them before every talk. These are not an
apples-to-apples hardware benchmark. They illustrate purchasing models: RunPod Pods
reserve a GPU; RunPod Serverless and Modal meter active compute and can avoid idle
time, with cold-start and warm-container tradeoffs. At 730 hours, an always-on $0.99
GPU is about $723/month before storage and networking. Do not compare this directly
to API token prices until the benchmark provides throughput and completed-job rate.
Sources: https://www.runpod.io/pricing and https://modal.com/pricing -->

---

<style scoped>
section { font-size: 27px; } p { margin: 0.4em 0; }
</style>

## Choosing the Model Is an Eval Problem

The method: fixed task, repeats, score the outcome.

```bash
python3 -m evals.main --suite ../evals/suites \
  --model-profile qwen3.8-27b --repeats 3
```

Each case: prompt + tool schemas → right tool, required args, no forbidden args.

| Run (24 cases × 3) | Passed | Mean case |
|---|---:|---:|
| **Qwen3.8-27B**, my 5090, Oct 22 | **72 / 72** | **4.8 s** |
| Qwen3.8-27B, nightly CI | 72 / 72 | 5.7 s |
| DeepSeek-V4-Flash, nightly CI | 72 / 72 | 27.3 s |

<!-- Real source: ~/code/haikei/Agentware/docs/evals/README.md. Suite agentware.beta-tools
covers GitHub, Linear, Drive, docs, S3, HTTP API, CRM and meeting tools, including cases that
must decline, must not pass a tenant or repository argument, or must handle a failing
connector. The local row is a re-run I did on October 22 against the 5090; the CI rows are the
nightly Agent evals run 39435743386 (Oct 20). The two models run on different
infrastructure, so the times are not a controlled speed comparison. A 100% pass rate on both
means this suite cannot separate them: that is the point of the next slide, add cases until it
can. The framework exists in Go, Python, and TypeScript and runs the same suite against a
local model and a frontier API. -->

---

<style scoped>
section { font-size: 28px; }
</style>

## Tune the Tools, Not Just the Model

The same suite tells you when the **tool schema** is the problem.

```text
model picks the wrong tool
          ↓
is the description ambiguous?
          ↓
rewrite the schema → rerun → compare
```

- add cases for the tools your agent actually has
- a failing case is a spec for a better description
- step down a model size and rerun the suite
- a failing run is how the guardrails were found: nudges, rescue parsing, step checks

**The smallest model that passes your suite is the model you should run.**

<!-- This is the practical loop and the reason the framework is worth having. A
small model failing a tool call is often not a capability gap — it is an ambiguous
description or an overlapping tool. Adding a case, rewriting the schema, and
rerunning turns that into a measurable fix. Then the selection procedure becomes
mechanical: get the suite passing, step down a size, rerun, and stop at the
smallest model that still passes. Six backends means you can run the identical
cases against a frontier model to see whether a failure is the model or the
schema. -->

---

<style scoped>
p { text-align: center; font-size: 26px; margin-top: 0.4em; }
</style>

## Hold Out Cases, or You Tune to the Test

![width:740px](../images/pedro-routing-heldout.png)

Word checks tuned a 2B model to 92% on its own suite. On new phrasing, a 27B model reached 90% without them.

<!-- This is why LFM3 is only Pedro's ears and voice today, and Qwen makes the decisions.
The test used an earlier version of Pedro: one typed request becomes a hand-off, one of
Pedro's own tools, or a direct answer. I tuned LFM3-Audio-2B on a 25-case
suite from 32% to 92%, mostly by adding regex checks over the owner's words. Then a
separate agent wrote 41 held-out cases from the tool catalog alone, with speech-like
and ASR-style phrasing. With the word checks, the 2B model scored 66% on those, and
half of the checks' refusals (21 of 42 runs) were genuine requests. So the checks
came out. On the same worker code with no word checks, Qwen3.8-27B scored 111/123
(90.2%) held-out and 75/75 on the original suite; LFM3 scored 69/123 (56%) and
42/75. Qwen refused every wrong hand-off and every injection; its misses were
under-acting, not wrong hand-offs. Caveats: typed text, not speech; the first step
of the tool loop only; small suites, and one held-out author; 90.2% clears the 90%
bar with no margin. Latency is not compared: Qwen ran over my private network on my GPU server,
LFM3 locally on my Mac Studio (M3 Ultra). Records and README: agentcon-self-hosting/lfm-benchmark/. -->

---

<style scoped>
section { font-size: 31px; }
</style>

## Evals Are Your Regression Test

```text
pull request / nightly → eval suites → pass rate per suite
                                              ↓ below threshold
                                       the check fails
```

- **tool-call suites:** right tool, right args, nothing it must not send
- **skill suites:** the skills still do what they say
- run per model profile, sharded, with repeats to absorb variance
- a new model, quant, prompt, or tool schema is a change like any other

**Treat the model, hosted or self-hosted, as infrastructure: test it like a dependency.**

<!-- This is how I use the same evals in CI/CD. Agentware's Agent evals workflow runs on
pull requests and on a nightly schedule, one job per model profile (Qwen3.8 on the 5090 and
DeepSeek-V4-Flash), sharded three ways. A suite below its pass-rate threshold fails the
check, so a regression in tool calls or skills is caught before it ships. Be honest that
this works because the CI runner can reach the model server: when the runner could not
reach the 5090 the Qwen jobs failed at "Probe the model server" and scored nothing. That is
a real operational cost of treating a self-hosted model as infrastructure. -->
---

<!-- _class: lead -->

# The Takeaway

## Find the smallest model that reliably completes the job.

1. Measure tokens, turns, runtime, and completion rate.
2. Reduce ambiguity with context engineering.
3. Put validation, rescue, retries, and compaction around the loop.
4. Keep the inference infrastructure utilized.

**Optimize the system—not just the model.**

---

<!-- _class: lead -->

# Miriah Peterson · @Soypete

CEO, Haikei Labs · Co-host, **Domesticating AI** podcast

<div style="display:flex;gap:56px;justify-content:center;margin-top:20px">
  <div style="text-align:center"><img src="assets/qr/connect.png" style="width:310px;height:310px;box-sizing:border-box;padding:28px;background:#fff;border:4px solid #000;box-shadow:8px 8px 0 #000"><br><b>Connect</b><br><small>all my links</small></div>
  <div style="text-align:center"><img src="assets/qr/playground.jpg" style="width:310px;height:310px;box-sizing:border-box;padding:0px;background:#fff;border:4px solid #000;box-shadow:8px 8px 0 #000"><br><b>Playground</b><br><small>playground.haikeilabs.com</small></div>
  <div style="text-align:center"><img src="assets/qr/haikeilabs.jpg" style="width:310px;height:310px;box-sizing:border-box;padding:0px;background:#fff;border:4px solid #000;box-shadow:8px 8px 0 #000"><br><b>Haikei Labs</b><br><small>haikeilabs.com</small></div>
</div>

---

<!-- _class: lead robot -->

<div class="disc"><img src="assets/brand/pedrobot-professor.png" alt=""></div>

# Appendix

## Optional discussion after the outro

---

<style scoped>
section { font-size: 28px; }
</style>

## Backup: If the Network or a Model Is Down

| I ask for | What Pedro does |
|---|---|
| Small talk | answers itself |
| The weather | “Let me look that up.” Pi searches the web |
| My email | “Let me look at your email.” Pi sums it up |
| A reminder | reads it back and waits for my yes |

**This one works offline:**

```bash
cd ~/code/misc/talks/agentcon-self-hosting/demo
python3 live_demo.py replay takes/take-1002.json
```

<!-- If only Pi's model is down, switch Pi's model in Kei and ask again. If Qwen is down, Pedro cannot
answer, so use this slide. The replay is a different demo: a coding task with and without guardrails.
Timings, single typed runs, without speech. Weather: Qwen 9 s, GLM 37 s. Follow-up: Qwen 6 s, GLM 21 s.
Email: Qwen 7 s, GLM 24 s. -->

---

## Forge: Reliability Outside the Model

Antoine Zambelli's Forge adds:

1. **response validation**
2. **rescue parsing**
3. **corrective retry nudges**
4. **optional workflow enforcement**
5. **context compaction**

**The model proposes the next action; the harness makes the loop survivable.**

<!-- Forge is a reliability layer for self-hosted tool calling, not another agent
or planner. It preserves model-native tool calls, catches unknown or malformed calls,
rescues structured calls emitted in fences/XML/vendor formats, and feeds actionable
errors back to the model. Sources:
Repo: https://github.com/antoinezambelli/forge
CAIS 2026 demo/paper: https://www.caisconf.org/program/2026/demos/forge-agentic-reliability/
Author discussion and results context: https://news.ycombinator.com/item?id=48192383 -->

---

<style scoped>
section { font-size: 28px; }
</style>

## Why Forge Does “Crazy” Stuff

```text
wrong format
    ↓
rescue the call ──or── explain the error and retry
    ↓
continue the same job with compacted context
```

- rescue avoids paying for another inference
- precise nudges prevent blind retries
- step enforcement stops repeated or premature actions
- compaction stops every turn from carrying the whole past

**Reliability guardrails are token controls.**

<!-- Connect each mechanism to the bill. Rescue parsing converts already-paid-for
output into a usable call. A corrective retry is more expensive than rescue but much
cheaper than restarting without guidance. Step enforcement prevents loops. Compaction
reduces the repeated input cost on every remaining turn. Forge reports taking an 8B
local model from single digits to 84% across its 26-scenario v0.7.0 evaluation suite;
use the paper for the methodology and ablations: Zambelli, “Forge: Closing the Agentic
Reliability Gap Between Self-Hosted and Frontier Language Models,”
https://doi.org/10.1145/3786335.3813193. Additional sources:
https://www.caisconf.org/program/2026/demos/forge-agentic-reliability/
https://news.ycombinator.com/item?id=48192383 -->

---

<style scoped>
section { font-size: 28px; } p { margin: 0.3em 0; }
</style>

## Guardrails Change Completion Rates

![width:1140px](demo/out/ladder-three.png)

Light bars: the code was right, but the run never called `done`. **Guardrails helped the 20B finish. They could not rescue the 2B.**

Forge's original 8B results: [CAIS 2026 demo and paper](https://www.caisconf.org/program/2026/demos/forge-agentic-reliability/)

<!-- Read the chart as completion, not intelligence. Left: Qwen3.8-27B on the 5090 finishes
every task with or without guardrails (4-5 runs per bar). Middle: gpt-oss-20B on a laptop
(10 runs per bar). On the three fix-the-failing-tests rungs (1, 2 and 3 bugs) the 20B fixed
the code in 100% of bare runs, but only 20%, 40% and 0% of them finished by calling done;
it stopped with a plain-text reply. With guardrails one nudge ("respond with a tool call")
got it to finish 10 of 10 on each rung, at about one extra turn. The 4-bug rung (80% vs
90%) and the access-provisioning task (100% vs 100%) show no real gap, so do not claim a
steady slope. These guardrails fixed "never signals completion", not wrong code. Zambelli's
compounding argument still explains why it matters: 90% per-step accuracy across five
required steps gives roughly a 41% chance of at least one failure, 1 - 0.9^5 ≈ 0.41.
Right: LFM3-Audio-2B on a laptop (10 runs per bar) completed 0 of 50 runs bare and 0 of 50
with guardrails. On the bug tasks it hit the 30-turn limit every time and never fixed the code.
The access task text leaves out one detail its checker needs (the connector kind), so do not
lean on that LFM3 bar. Guardrails help a model that can do the work finish it.
Runs, code and the replay are in agentcon-self-hosting/demo. -->

---

## Demo: Bare vs. Guardrails

```bash
cd ~/code/misc/talks/agentcon-self-hosting/demo

python3 live_demo.py replay takes/take-1002.json
```

Same task, same model: gpt-oss-20B on a laptop, fix three bugs.

A replay of two real runs, recorded separately and shown together at real speed.

<!-- Run the replay and talk over it. It takes about 35 seconds and needs no model or
network. Make the terminal wide (about 140x34). Left (no guardrails): the model fixes
all three bugs, re-runs the tests green, then answers in plain text and never calls done,
so the run ends unfinished. Right (guardrails): identical until the end; one nudge
("respond with a tool call") and it calls done. Both runs are real, recorded alone at true
speed (running them together slowed each to about 72s). Seed 1002 of 10; all ten seeds
showed the same pattern. If it fails, the chart on the previous slide is the
fallback. Source: agentcon-self-hosting/demo/live_demo.py. -->

---

## Demo: Measure the Local Server

```bash
cd ~/code/pedro/pedro-ops/scripts/*/benchmark

go run . -model qwen3.8-27b -n 3 -max-tokens 128

go run . -model qwen3.8-27b \
  -prompt "Write a Go HTTP server with graceful shutdown." \
  -max-tokens 512
```

**TTFT · prompt tok/s · generation tok/s · p50/p95 latency**

<!-- Run the first command for comparable requests against llama-server. It
discards a warmup by default, streams /v1/chat/completions, reads llama.cpp's own
prompt and generation timings, and reports client-side TTFT and total latency. The
second command demonstrates a longer, recognizable coding response. Explain that the
browser demo includes network latency; this benchmark isolates the serving path more
directly. The server currently runs Qwen3.8 and does not report MTP draft acceptance, so
that metric is not shown. TTFT counts reasoning tokens (the benchmark was fixed in the
pedro-ops branch fix/benchmark-ttft-reasoning; it read 0.0 before). Real source:
pedro-ops, the benchmark folder -->

<!-- Talk over the first command while it runs: a
warmup request is discarded, then three streamed requests, then the summary with TTFT,
prompt and generation tokens per second, and p50/p95 latency. It
takes about 20 seconds and needs Tailscale. -->

---


<!-- _class: lead -->

# “We Are Kids in a Candy Store”

<div style="display:flex;gap:56px;align-items:center;justify-content:center">
<div style="text-align:left;max-width:640px">

> “We are kids in a candy store.”
>
> — Chris Brousseau

## [▶ Watch the short on YouTube](https://youtube.com/shorts/ljxaBcd5zx8)

</div>
<iframe width="260" height="462" src="https://www.youtube.com/embed/ljxaBcd5zx8" title="We are kids in a candy store" referrerpolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture" allowfullscreen style="border:0;border-radius:10px"></iframe>
</div>

<!-- The clip is embedded, but venue wifi is the risk: if it does not load, use the link, or skip it
and say the line. This is the emotional pivot: the old consumer constraint has changed. -->

---

<style scoped>
section { font-size: 29px; }
</style>

## Term to Know: MoE

More capacity, less compute per token. Instead of using every parameter for every token, a router selects a few experts:

```text
397B total parameters
       ↓ route each token
 17B active parameters
```

**Local hosts can keep inactive experts in system RAM and move selected experts through the GPU.**

**When picking a model: total parameters sets memory, active parameters sets speed.**

<!-- MoE expands total capacity without making every token pay for every expert.
This lowers active compute, which matters at provider scale. It also made surprisingly
powerful models accessible to local hosts: the complete quantized model can live in
larger, cheaper CPU memory while only routed experts are staged through limited GPU
VRAM. The tradeoff is CPU-to-GPU transfer latency and bandwidth. Shared attention and
other non-expert layers still run; MoE routes expert feed-forward blocks, not arbitrary
transformer layers. Sources: https://arxiv.org/abs/2101.03961 and
https://arxiv.org/abs/2603.19289 -->

---

<style scoped>
section { font-size: 30px; }
</style>

## Term to Know: MTP

Multi-token prediction: the model drafts several tokens ahead, then verifies them
in one pass.

```text
draft  →  the  quick  brown  fox
verify →   ✓      ✓      ✓     ✗
                              ↑ re-decode from here
```

**Acceptance rate is the whole story.** High means tokens nearly free; low means you paid to draft and threw it away.

**When picking a model: does it ship MTP, and does your server use it?**

<!-- MTP is server-side speculative decoding, so llama-bench does not show it: it
measures the model and kernels, not the serving feature. mtp accept = draft_n_accepted
/ draft_n. Predictable, templated output accepts well; surprising output accepts poorly.
For agents this matters more than it looks, because tool calls are highly structured and
therefore highly predictable. The 5090 in this talk currently serves Qwen3.8 without MTP
acceptance reporting, so I explain the term rather than demo it. -->

---

## Pedro CLI: I Rolled My Own Harness

```go
type Phase struct {
    Name         string
    SystemPrompt string
    Tools        []string
    MaxRounds    int
    Validator    func(*PhaseResult) error
}
```

**Each phase scopes the prompt, tools, budget, and definition of done.**

<!-- This is the useful Pedro CLI story for the abstract: I did not merely point a
coding model at a shell. I built the orchestration layer. The phased executor owns
analyze/plan/implement/validate-style workflows, per-phase tool availability, round
limits, validation, callbacks, subagents, artifacts, and telemetry. Source:
~/code/pedro/PedroCLI/pkg/agents/phased_executor.go -->

---

## Context Is an Operational Resource

```text
save prompts + responses + tool calls + full tool results
                          ↓ 75% of context window
summarize old rounds + keep recent rounds + measure the reduction
```

- truncate what goes over the wire
- preserve full tool output for retrieval
- record tokens before and after compaction

**Context management is part of the runtime—not prompt decoration.**

<!-- Pedro CLI's context manager persists every step, caches full tool results while
allowing aggressive prompt truncation, and triggers compaction at 75% of the model's
context window. It measures tokens before/after, rounds compacted/kept, and compaction
latency. This backs up the abstract's context-management claim with a real harness.
Source: ~/code/pedro/PedroCLI/pkg/llmcontext/manager.go -->

---

<style scoped>
section { font-size: 29px; }
</style>

## Observe and Evaluate the Whole Job

```text
job → phases → rounds → inference + tool calls
```

Measure:

- prompt, completion, and total tokens
- model latency and tokens per second
- tool calls, failures, rounds, and exit reason
- completion score across repeated trials

**The unit of reliability is the completed workflow.**

Agentware's evals pick the model. This telemetry tells you when that choice stops holding.

<!-- The telemetry summary reports tokens, tool calls, rounds, phases, duration, and
estimated cost per job. The eval harness saves full transcripts, supports repeated
trials and concurrency, and records latency, throughput, and grading results. This is
how to expose evaluation variance instead of trusting one demo run. Ties back to the
model-selection slide in the main deck: the eval suite chooses the model, and this
telemetry tells you when that choice stops holding. Sources:
~/code/pedro/PedroCLI/pkg/telemetry/types.go and pkg/evals/types.go -->

---

## Where This Goes Next: LoRAs

Long-running agents create labeled trajectories:

```text
task + context + tool calls → successful result
```

- specialize the model for the repeated job
- improve accuracy
- reduce context shipped per request
- toggle adapters without another always-on model

<!-- Unsloth Studio is an approachable on-ramp from captured trajectories to a
first LoRA. It is not the production inference server. -->

---

## Keep the Control Plane on CPU

```text
request → CPU queue → wake GPU → batch → drain → stop GPU
```

Use inexpensive, always-on CPU for:

- API, authentication, and routing
- queues, context assembly, and scheduling
- health checks and GPU lifecycle

<!-- Keep the agent available without paying GPU rates while it waits. The tradeoff
is that model loading becomes a cold-start budget. Further reading:
https://northflank.com/blog/runpod-vs-modal -->

---

## GPU Scheduling Is Hard

- model weights and KV cache compete for VRAM
- batching improves throughput but adds request latency
- queues require priorities, limits, and backpressure
- failures can strand work or GPU capacity

**A fast model does not make a reliable serving system.**

---

## If Asked: What About Model Quality?

Model-quality comparisons are not the focus of this talk.

The relevant question is whether the smallest reliable model can complete **your defined job** at the utilization and cost you need.

---

## From One-Off to Always On

```text
prompted once → scheduled → event-driven → continuously available
```

An always-on agent needs:

- durable state between runs
- tools it can call without supervision
- recovery when a step fails
- inference whenever new work arrives

**The agent stops being a feature and becomes infrastructure.**

<!-- Do not discuss cost yet. Establish the operational change: one-off agents can
borrow an endpoint for a moment; always-on agents depend on inference as a persistent
part of the system. Availability, state, recovery, and scheduling now matter. -->

---

<style scoped>
section { font-size: 29px; }
</style>

## Agentware

### Forge's reliability pattern, ported beyond Python

```text
native tool calling
      +
validation, rescue, retries
      +
context compaction
      ↓
Go · Python · TypeScript
```

**The same harness idea around whichever agent framework you already use.**

[github.com/HaikeiLabs/Agentware](https://github.com/HaikeiLabs/Agentware)

<!-- Agentware is a port of Forge's pattern to other languages, now maintained at
Haikei Labs. Keep the focus on reliability mechanisms here; the policy and audit
story is its own talk. -->

---

## Running It: The Monitor Agent

```python
from pedro_agentware.middleware import (
    InMemoryAuditor, MiddlewareImpl
)

mw, auditor = build_middleware()
tools = apply_middleware(tools, mw)
```

Every tool call the agent makes goes through one wrapper—**schemas preserved**,
decision and result recorded.

<!-- Real source: ~/code/pedro/pedro-bots/src/core/middleware_config.py and
src/core/agents/monitor.py. apply_middleware wraps each LangChain tool while
preserving its name, description, and args_schema, so the model sees no
difference. Policy is currently permissive (default_deny=False, no rules) — the
point for this talk is that the interception point exists and every call is
audited, not that it is denying anything yet. log_audit_summary prints the
per-run rollup. -->
