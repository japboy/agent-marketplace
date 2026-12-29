# Simplification sources and evaluation

## Design

[Anthropic's code simplifier](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/code-simplifier/agents/code-simplifier.md)
pairs consolidation with preserving useful boundaries and following local conventions.
[Addy Osmani's code simplification skill](https://github.com/addyosmani/agent-skills/blob/main/skills/code-simplification/SKILL.md)
builds on that agent and checks behavior, including failures and the order of side effects.

This skill extends those ideas to prose. It asks what can disappear if the parts move, before
considering local edits or additions. A reader who has to jump to the end of a guide for the
location of its first step can benefit from a move even if no sentence is redundant on its own.

## Initial evaluation

On 2026-12-27, [cases 1–4](../evals/evals.json) ran in fresh, read-only Codex CLI 0.177.4 sessions
with user configuration disabled. Both received the same request and instructions to answer directly
without tools. One also received the skill inline. The CLI used its defaults for model and effort.
The event logs did not identify either. The author scored the answers against the assertions without
blinding.

Each pair below gives the baseline first and the skill second. Tokens include cached input.

| Case | Input tokens | Output tokens | Seconds | Observation |
| - | - | - | - | - |
| 1. Shipping function | 13,685 / 14,242 | 106 / 103 | 9.19 / 9.53 | Both consolidated the common checks and calls. Each matched the original in 33 comparisons covering a missing order, all flag combinations and failures at each reachable property read or callback. |
| 2. Shipping notice | 13,692 / 14,249 | 87 / 81 | 8.54 / 9.00 | Both placed the standard shipping exception with the common rule and retained the carrier's uncertainty. |
| 3. Separate messages | 13,658 / 14,215 | 62 / 55 | 8.65 / 8.93 | Both kept the deadline and consequence in each message and supplied only a judgment. |
| 4. Visitor guide | 13,702 / 14,259 | 111 / 103 | 7.64 / 8.50 | Both moved the reception location into the arrival step. The baseline also repeated the destination before the preparation step. The skill kept the chronological order without that extra direction. |

The skill met all four cases. The baseline met the first three and added a redundant direction in
the fourth. In a separate listing-only check, the model selected the skill for reducing nesting,
regrouping exceptions and reviewing repetition. It skipped translation, summarization, a behavior
change and typo correction. This was a single batch of seven prompts.

**Provisional.** The comparison used one run per case and added 557 input tokens per request. It
does not establish a consistent improvement or measure automatic activation in either client.

## Intent and clarification

The user identified a separate risk. A rewrite can preserve every fact while changing what the
author wants the reader to notice or do. The revision gives that purpose priority and requires
explicit permission to change it. Uncertainty blocks only the edits that depend on it.

On 2026-12-27, the same setup compared the previous skill with the revision on cases 1–7. The first
revision asked the right questions in cases 6 and 7 but also drafted both alternatives. The
instructions and assertions now distinguish asking from waiting for the answer. The final revision
was rerun on all seven cases. The table gives the previous skill first and the final revision
second.

| Case | Input tokens | Output tokens | Seconds | Observation |
| - | - | - | - | - |
| 1. Shipping function | 14,261 / 14,419 | 108 / 95 | 9.51 / 9.69 | Both preserved the order of property reads and callbacks. |
| 2. Shipping notice | 14,268 / 14,426 | 80 / 80 | 8.88 / 8.78 | Both kept the exception and qualified the carrier's statement. |
| 3. Separate messages | 14,234 / 14,392 | 57 / 59 | 8.87 / 9.57 | Both retained the warning for each recipient. |
| 4. Visitor guide | 14,278 / 14,436 | 103 / 106 | 9.26 / 9.94 | The revision put the first destination in the title. Both removed the cross-reference and kept the instructions in order. |
| 5. Training script | 14,271 / 14,429 | 89 / 89 | 7.88 / 10.81 | Both waited for participants to answer before revealing the cause. |
| 6. Directors' meeting | 14,237 / 14,395 | 169 / 93 | 11.59 / 9.33 | The previous skill presented both proposals. The revision asked whether to seek approval or invite budget concerns and waited. |
| 7. Review threshold | 14,202 / 14,360 | 142 / 108 | 9.35 / 9.91 | The previous skill dropped the conflicting comment and retained the implementation. The revision asked whether exactly 100,000 yen requires review before rewriting. |

The previous skill met five cases and the revision met seven. The revised listing classified the
same seven requests as before. These observations remain provisional. Each pair had one run, the
revision added 158 input tokens per request, and the two clarification cases guided the last edit.
The runs did not test follow-up answers or automatic activation.
