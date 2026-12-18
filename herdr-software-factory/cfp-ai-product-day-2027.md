# What Happens When the Next Agent Doesn't Know Why?

**Event:** [AI Product Day 2027](https://www.ai-product-day.com/en/call-for-proposals), March 22, Paris.
**Speaker:** Miriah Peterson | **Format:** 25-minute talk, English | **Level:** Intermediate | **Category:** The AI-SDLC (Building With AI) | **Status:** Draft for review.

## Abstract

I built a software factory for myself, and the part I kept having to fix wasn't getting agents to write code. It was getting the next agent to understand why the previous one made a decision. My agents could leave each other Markdown notes, but a link couldn't tell the next worker whether it pointed to a current decision, a contradiction, or something we'd already replaced.

I'll walk through how I changed that in Herdr Wiki, the open-source tool I use to coordinate coding agents. We'll follow a handoff where the next worker has to find the current decision without rereading the whole conversation. I'll show what I now record, what the wiki still can't prove, and why I check the PR and CI instead of treating an agent's handoff as evidence that the work is done. You'll leave with a small handoff format you can try with two agents, even if they use different models.

## Supporting material

- [Herdr Wiki source and installation](https://github.com/Soypete/herdr-wiki-plugin)
- [How I run my software factory](https://soypetetech.substack.com/p/run-a-software-factory-on-your-mac)
