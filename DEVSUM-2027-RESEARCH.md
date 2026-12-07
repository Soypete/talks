# DevSum 2027 — Conference Research, Selection and Submission Checklist

**Updated:** December 7, 2026  
**Status:** Research + CFP drafts, **NOT SUBMITTED**  
**CFP:** https://sessionize.com/devsum-2027/  
**Branch:** cfp/devsum-2027-drafts  
**Deadline:** December 8, 2026, 23:59 CET = **December 8, 2026, 15:59 MST** (UTC-7). Confirm on live form before submitting.

## Conference facts (current)
- DevSum 2027: May 27–28, Södra Teatern, Stockholm; workshops Wednesday May 26.
- 50-minute sessions including questions; 09:00–17:00 preconference full-day workshops.
- English; levels Introductory, Intermediate, Advanced; up to five submissions; high-resolution photo and brief bio.
- Speaker travel/accommodation covered.
- Organizer invites technical depth, real experience, practical takeaways, novel perspectives and unusual sessions.
- Audience: software developers, architects, tech leads; .NET/cloud heritage plus AI/Agents, architecture, security, developer experience and testing.
- Source: https://sessionize.com/devsum-2027/ and https://www.devsum.se/

## Historical comparison and confidence

### 2026: specific source-backed sessions
| Actual session | Speaker | Editorial lesson |
|---|---|---|
| [AI Agents In-Depth: Function Calling, MCP and Tool Use Under the Hood](https://www.devsum.se/agenda/ai-agents-in-depth/) | Alan Smith | Fundamental tool-calling and MCP mechanics **already taught**; avoid repeating introduction. |
| [Death by Tool Calls: Using CodeGen Agents to Solve the Biggest Problem with Agentic AI](https://www.devsum.se/agenda/death-by-tool-calls-using-codegen-agents-to-solve-the-biggest-problem-with-agentic-ai/) | Jeff Prosise | Contrarian architectural thesis plus proposed implementation; don't copy codegen-as-solution argument. |
| [The 60-Minute Agent — Fast Web Prototyping with AI in the Loop](https://www.devsum.se/agenda/fast-web-prototyping-with-ai-in-the-loop/) | Jocelynn Hartwig | Audience appreciates a live build with honest prototype-versus-production caveats. |
| [Dream Machines and Walled Gardens](https://www.devsum.se/agenda/dream-machines-and-walled-gardens/) | Anders Norås | Historical/cultural discussion of developer control is a legitimate session style; coding-agent proposal should add measurable engineering decisions, not another manifesto. |
| [Panel: Current State and the Future for AI and Development](https://www.devsum.se/agenda/current-state-and-the-future-for-ai-and-development/) | Multiple speakers | General future-of-AI commentary is covered; a focused practitioner checklist differentiates. |
| [GitHub Copilot in the Enterprise], [Vibe Coding in Practice], [Vibe Coding Live], [The Agentic Developer] | Esteban Garcia, Fredrik Carleson, multiple, Debbie O'Brien | These appear in the [archived 2026 agenda](https://www.devsum.se/agenda/). Productivity/orchestration is heavily represented; ask what choices those tools transfer to providers. |

**2026 depth inference:** The examples mix code-forward demos, architectural critique, foundational explanations and reflective talks. Titles tend to state a concrete problem or promise, often using a sharp question or vivid phrase. Abstracts typically establish a problem, explain what attendees will see, and specify a learning result. Developer-centered, non-vendor narrative is stronger than abstract claims about governance.

### 2025
[DevSum 2025 Sessionize CFP](https://sessionize.com/devsum-2025/) verifies the June 12–13 dates, 50-minute format, breadth of suggested technologies, and emphasis on engaging practical talks. **A reliably verifiable complete session-by-session 2025 program was not recovered in this research.** Do not claim that an exact 2025 session has been reviewed.

### 2024
No reliably verifiable session-by-session 2024 archive was recovered. **Coverage gap:** Re-check an official archive if needed; don't invent sessions, speakers or omissions.

### CFP/editorial inference
- A concrete scenario is more persuasive than generic AI vocabulary.
- Show source code, a test, a failure or a measured decision. Don't manufacture performance benchmarks or claim an unfinished demonstration.
- Mix technical architecture and creative building with reflective engineering critique: three distinct contribution types.
- A 50-minute talk is best budgeted at 42–45 minutes of material plus 5–8 minutes of questions.

## Existing repository and conventions
Source: https://github.com/Soypete/talks

- Existing talk directories house Marp talk.md plus cfp.md and explanatory docs. Generated talk.html and PDF are not edited.
- [reviewing-agent-actions](reviewing-agent-actions/cfp-devsum-2027.md) contains the established argument and slide deck. Extend through a conference-specific CFP; don't overwrite the original.
- [agentcon-self-hosting](agentcon-self-hosting/cfp-devsum-2027-voice.md) and [local-ai](local-ai/talk.md) provide model-serving, hardware and developer hosting experience. The voice talk reuses this infrastructure material without claiming the full voice pipeline was present in those decks.
- A substantively new [coding-agent-sovereignty](coding-agent-sovereignty/cfp-devsum-2027.md) directory is warranted: different question from tool-call authorization, determinism and self-hosting.
- The previous [SUBMISSIONS.md](SUBMISSIONS.md) records earlier events and statuses; preserved unchanged on the draft branch. No DevSum entry was made in this shared historical map until a submission decision is made.
- README and repo-wide slides are untouched.

## Actual voice implementation verification
The originally requested talk didn't appear in the talk repo as a complete voice demo. Another owned repository has **code**, not proof of a complete voice assistant:

- Browser MediaRecorder, microphone permission and upload-to-transcription UI: https://github.com/Soypete/PedroCLI/blob/main/pkg/web/static/js/voice.js
- Go whisper.cpp /inference client: https://github.com/Soypete/PedroCLI/blob/main/pkg/voice/client.go
- ffmpeg audio conversion to WAV: https://github.com/Soypete/PedroCLI/blob/main/pkg/voice/converter.go
- Kubernetes service/deployment manifests for Whisper: https://github.com/Soypete/PedroCLI/tree/main/ops/helm/pedrocli/templates

**Not proven by this read:** Complete STT → LLM with tools → TTS → speaker, live interruption or streaming ASR. The CFP's stage demonstration is **conditional on build/test** and describes remaining work. A voice demo needs to succeed reproducibly before advertising a live end-to-end performance.

## Current category material: authoritative versus working
- [Sovereign AI Manifesto](https://app.notion.com/p/41f158a721a181f696fec59196cc90ec) (November 27 page content) puts trust, accountable data use, model decisions, delegated authority and the ability to change course first.
- [Sovereignty Posture — Definition and Worked Examples](https://app.notion.com/p/422158a721a18188a371fcc9f8e43cc9): workload-specific required control, accepted dependencies, observable tests, findings of **demonstrated / unmet / unknown**. Has a hypothetical PR example.
- [Category Vocabulary](https://app.notion.com/p/41c158a721a181e1838adfce4107d958) is explicitly **working, not fully approved**; use definitions only where compatible with manifesto and posture, not as public copy.
- [Category POV](https://app.notion.com/p/41d158a721a181b5a43bc460a76492f1) and [website working brief](https://app.notion.com/p/41e158a721a181a3a3b9fb5a099a33f5): provider portability and builder independence, no self-host-everything claim.
- Legacy "Sovereign Context Layer" descriptions and older "Haikai Labs" spellings in talks repo are **not current brand copy**. Do not propagate them into submitted bio.
- Sovereignty is introduced through developer decisions, not corporate category jargon. Replacing infrastructure without rebuilding the business is a useful test, **not an absolute promise**.

## Proposed selection
| Rank | Proposal | Readiness | Decision |
|---|---|---|---|
| 1 | [You Cannot Review Every Agent Action](reviewing-agent-actions/cfp-devsum-2027.md) | Original complete CFP and Marp presentation exist; demo/API claims still need validation | **Submit after review** |
| 2 | [Building and Hosting Your Own Voice Agent](agentcon-self-hosting/cfp-devsum-2027-voice.md) | Actual transcription-related code exists; TTS and spoken-response loop not verified | **Submit with transparent demo plan; build required** |
| 3 | [What Are You Delegating When AI Writes Your Code?](coding-agent-sovereignty/cfp-devsum-2027.md) | Concept and evidence-based framework backed by repo + Notion; illustrative tests not yet built | **Submit after review, keep demonstration commitments conditional** |

### Additional candidates evaluated, not recommended now
- **Your AI Agent Does Not Have Memory:** Existing [beyond-ai-memory](beyond-ai-memory/cfp.md), [agentcon-memory-talk](agentcon-memory-talk/cfp.md), and [herdr-wiki-shared-memory](herdr-wiki-shared-memory/cfp.md) support a strong independent session, especially the running Herdr wiki. However the three selected talks already span agent design, building and coding practice, and existing memory CFPs overlap each other. Consider it **alternate #4** if Miriah wants another submission and verifies the demo, not a required fourth.
- **Build a Sovereign Company Brain — full-day workshop:** Current workshop planning and sources are spread across external docs, not an established all-day, reproducible eight-hour lab with a completed setup and materials in this repository. The CFP is tomorrow; **do not submit an unproven full-day workshop merely to fill a slot**. Revisit after an actual lab and exercises have been tested. No fictitious workshop agenda is being represented as an approved submission.

## Final review checklist before December 8 at 3:59 p.m. MT
- [ ] Confirm exact Sessionize topic selectors; topic names are from the public suggested list, not authenticated form fields.
- [ ] Confirm concise speaker bio and current company spelling: **Haikei Labs**. Existing older bios incorrectly say "Haikai" and older category terms.
- [ ] Upload high-resolution profile photo (not accessed or modified).
- [ ] For review talk, validate primary incident source and demo claims; may omit statistic.
- [ ] For voice talk, disclose TTS/full pipeline work as planned—not shipped.
- [ ] For coding talk, avoid claiming actual provider-change tests already ran.
- [ ] Check abstract text length against any authenticated Sessionize form limits (not published on public CFP).
- [ ] Submit each proposal manually only after Miriah reviews; do **not** change statuses to submitted until verified.
- [ ] After submission, record exact form title, submitted timestamp, Sessionize evidence and decision in SUBMISSIONS.md.

## No external actions
These repository drafts **are not CFP submissions**, speaker contact, publishing, organizer outreach, calendar blocks or slide changes.
