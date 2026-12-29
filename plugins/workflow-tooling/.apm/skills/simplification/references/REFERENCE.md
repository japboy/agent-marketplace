# Design sources for simplification

## What must be understood together?

Rich Hickey's [Simple Made Easy](https://www.infoq.com/presentations/Simple-Made-Easy/)
distinguishes the structure of a system from how familiar it feels to a particular person. The InfoQ
show notes explain why counting parts tells us little about simplicity (3:34–4:49), why ease varies
by person (8:17), and how intertwined concerns limit what we can reason about in isolation (13:24).
Even separate modules can require us to understand them together (33:08).

The two opening sentences of this skill express our synthesis. First ask which decisions can stand
alone. Then ask how much someone must read, remember, or infer to act on one of them.

## What can be combined safely?

Anthropic's
[Code Simplifier](https://github.com/anthropics/claude-plugins-official/blob/c9308d8f85c0dd11919e9c9620743e5246980241/plugins/code-simplifier/agents/code-simplifier.md#L22-L41)
encourages consolidating related logic while retaining useful abstractions. A shorter function can
be harder to change if it takes on several responsibilities.

Addy Osmani's
[Code Simplification](https://github.com/addyosmani/agent-skills/blob/702dac3bb2282d8c88c003acb15070e21331cd08/skills/code-simplification/SKILL.md#L32-L42)
builds on that guidance with explicit checks for outputs, errors, side effects, and their order. For
example, replacing two reads with a single cached value can change both the result and the number of
observable operations.
