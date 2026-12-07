# DevSum 2027 CFP — Building and Hosting Your Own Voice Agent

**Status:** DRAFT — NOT SUBMITTED (2026-12-07)  
**Conference:** DevSum 2027 · 50 minutes including Q&A  
**Reuse:** [Self-hosting agents slides](talk.md); code evidence is in [PedroCLI](https://github.com/Soypete/PedroCLI), not this talk directory.

## Three titles
1. **Building and Hosting Your Own Voice Agent** — recommended.
2. From Microphone to Model: Building a Voice Agent You Control
3. A Voice Agent in Pieces: Speech, Models, Tools and Latency

## Submission-ready abstract

You can talk to an AI assistant in seconds. Building one yourself is a little more interesting. Where does the audio go? When does transcription finish? Who keeps the conversation state? And why does the assistant sometimes take an awkward pause before answering?

We'll take a voice assistant apart and follow the data all the way from a microphone to a model, a tool call, and a response. The starting point is a real implementation: browser audio capture, format conversion and a Go client that sends recordings to a self-hosted whisper.cpp transcription service. From there we'll look at the rest of the agent loop: model inference, tool execution, conversation state, speech synthesis, and the latency budget that makes the difference between a demo and a conversation.

I'll show the tradeoffs between a simple push-to-talk design and streaming audio, and between running components on your own hardware and calling hosted services. You don't need to self-host everything to own your architecture; you do need to understand which components you're depending on and how they connect.

This is a practical, builder-first walkthrough with honest edges: where the implementation works today, where additional pieces need engineering, how to measure the delays, and how to get a small version running without first building an entire voice platform.

## Three audience takeaways
1. Draw and implement the audio capture → STT → model and tools → TTS pipeline, including where state and format conversion live.
2. Diagnose latency by measuring capture duration, STT, model first token, tool execution, TTS first audio and playback; distinguish turn-based from streaming designs.
3. Make deliberate local/hosted choices based on privacy, capacity, operational burden and ease of swapping components rather than assuming self-hosting is always best.

## Experience and topics
- **Level:** Intermediate; introductory walkthrough with implementation tradeoffs.
- **Primary:** AI and Agents.
- **Secondary:** Streaming & Event-driven Systems; APIs & Integration / Cloud-native Patterns.
- **Audience:** App, backend and full-stack developers interested in building actual voice interfaces.

## 50-minute outline
| Minutes | Segment | Practical evidence |
|---|---|---|
| 0–4 | The awkward pause | Ask room what makes voice AI feel conversational; show pipeline |
| 4–12 | Microphone and audio | Browser MediaRecorder, permissions, audio/webm, sample rates |
| 12–20 | Speech-to-text | ffmpeg 16-kHz mono WAV conversion; Go whisper.cpp HTTP client; error handling |
| 20–28 | Model and agent loop | Transcription → inference → limited tool call → response, state ownership |
| 28–36 | Text-to-speech and playback | Compare candidate TTS implementations; only live-demo after built and tested |
| 36–43 | Latency, streaming and deployment | Timing waterfall, turn-based vs streamed audio, hosted vs local, service failures |
| 43–45 | Reproducible starter blueprint | Component checklist, reproducible commands, what to build next |
| 45–50 | Questions | Tradeoffs and alternative architectures |

## Demonstration requirements: evidence versus proposed
**Verified existing code in Soypete/PedroCLI:**
- Browser microphone recording, audio upload to /api/voice/transcribe and insertion into text input: https://github.com/Soypete/PedroCLI/blob/main/pkg/web/static/js/voice.js
- Go HTTP client for whisper.cpp /inference and /health: https://github.com/Soypete/PedroCLI/blob/main/pkg/voice/client.go
- ffmpeg-to-WAV conversion at 16-kHz mono PCM: https://github.com/Soypete/PedroCLI/blob/main/pkg/voice/converter.go
- Helm whisper deployment/service manifests: https://github.com/Soypete/PedroCLI/tree/main/ops/helm/pedrocli/templates
- Local inference tradeoffs and hardware experience: [self-hosting deck](talk.md), [Local AI deck](../local-ai/talk.md).

**Not yet verified:** Real-time streaming speech recognition; speech synthesis/audio playback; interruption/barge-in; full microphone → STT → agent tool call → TTS → speaker production run. No claim of an existing complete spoken conversational agent.

**Planned stage demo:** One push-to-talk request, local/STT transcription, model with one safe read-only tool, synthetic answer, TTS playback, latency breakdown; compare hosted inference as a documented configuration change. If synthesis remains incomplete, show recorded reference audio and explicitly identify it as a prototype/architecture walkthrough rather than a live end-to-end proof.

**Stage fallback:** Recorded successful path plus a short trace and a text-only response if audio, networking or microphone permissions fail.

## New technical work required
1. Locate the server-side /api/voice/transcribe handler and run browser-to-whisper integration tests; verify deployment docs and actual hardware needs.
2. Choose and implement/test a licensed TTS engine or API, output playback and failure handling. Do not commit a vendor choice in the CFP.
3. Attach a bounded, harmless tool to the voice request, carry conversation state across two turns, and confirm exact source with tests.
4. Instrument and record latency stages, separate network from compute time; disclose measurement environment, no invented benchmarks.
5. Decide whether a real streaming variant is achievable; otherwise teach streaming patterns diagrammatically and label the demo turn-based.
6. Capture fallback audio/video; avoid sending identifiable voice recordings into public logs; obtain needed consent for audience capture.
7. Refresh slides with an architecture diagram and exact reproducible repo setup before May 2027.

## Optional reviewer notes
The starting code is real: a browser-based recording flow, ffmpeg converter, Go client and Kubernetes-ready whisper.cpp deployment manifests are already in the speaker's PedroCLI project. A complete voice-output demo is **planned technical work**, not represented as an already shipped implementation. This session is intended as a vendor-neutral educational build, with tested fallback recordings. It emphasizes implementation choices, latency and operational tradeoffs rather than another generic agent-platform demo.

## Why DevSum
2026 included function-calling/MCP introductions, agent frameworks and a fast agentic web prototype, but the voice-specific path—from microphone formats through speech services and end-to-end latency—offers a distinct hands-on systems story. Fits AI/Agents, streaming and software architecture, and offers practical learning independent of model or vendor.

Precedent: https://www.devsum.se/agenda/fast-web-prototyping-with-ai-in-the-loop/ and https://www.devsum.se/agenda/ai-agents-in-depth/

**State:** draft, not submitted.