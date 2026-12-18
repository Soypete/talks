# My Voice Agent Heard Me. Should It Act?

**Event:** [AI Product Day 2027](https://www.ai-product-day.com/en/call-for-proposals), March 22, Paris.
**Speaker:** Miriah Peterson | **Format:** 25-minute talk, English | **Level:** Intermediate | **Category:** Designing experiences for humans & agents (AI Products & Experiences) | **Status:** Draft for review.

## Abstract

When I built a voice agent on my Mac, I had to answer a harder question than whether it understood me: what should it be allowed to do after it hears me? A fluent reply can make it sound like the agent did something it couldn't do, or shouldn't have tried. Giving the model better instructions doesn't fix that product problem.

I'll use my small voice-agent build to walk through a spoken request from transcript to tool call to response. I'll show why I started with a narrow tool set and use the public replay fixture to compare an allowed action with one the policy blocks. Then I'll show how I'd make the difference visible to the person who asked, without handing them a raw trace. You'll leave with a way to design and test three states in your own agent: it acted, it was blocked, or it needs you to clarify.

## Supporting material

- [Pedro Talk source and public replay fixture](https://github.com/Soypete/pedro-talk)
- The replay is scripted. Do not describe it as proof of live enforcement or a production deployment.
