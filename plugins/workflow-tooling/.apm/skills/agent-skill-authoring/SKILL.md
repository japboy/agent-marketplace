---
name: agent-skill-authoring
description: >
  Create, update, review, and validate Agent Skills. Use when writing SKILL.md,
  choosing a skill name or description, organizing bundled resources, diagnosing
  missed or unintended activation, checking portability across agents, or
  comparing skill versions.
---

# Agent Skill Authoring

## Purpose

Use the first three perspectives to create a skill or review an existing one. Add the fourth when
the task has a meaningful quantitative goal.

1. **Agent Skills standard** — Does the skill meet the portable format requirements?
2. **Shared authoring practices** — Can an agent recognize the task, do the work and tell when the
   result meets the user's intent?
3. **Product-specific practices** — Does the skill depend on a particular client or delivery method?
   Keep it portable by default. Add extensions only on explicit request.
4. **Quantitative evaluation** — What measurement would show whether the skill meets its goal?

## Start with the user's task

Find a real request, the intended result and a similar request outside the skill's scope. Use
examples, existing procedures and past corrections to identify decisions the agent needs help
making. Ask for missing details only when they would change the result.

- **Creating a skill** — Draft the smallest useful `SKILL.md`. Prefer a noun phrase that names the
  capability. Describe what the skill does and when to use it in the user's vocabulary. Explain what
  to inspect, which decisions matter, what to produce and how to check it.
- **Reviewing a skill** — Trace a request through the existing instructions and resources. Identify
  what works and what could go wrong. For each finding, cite the relevant passage or observed
  result, explain the effect and suggest a concrete correction. Distinguish format errors from
  advice and client limitations.
- **Updating a skill** — Preserve behavior outside the requested change. Check the affected example
  and a case that should still work. If a required feature has no portable equivalent, explain the
  tradeoff before removing it.

## Agent Skills validation checklist

### 1. Check the portable format

- [ ] The skill directory contains `SKILL.md` with YAML frontmatter followed by Markdown.
- [ ] `name` matches the directory, uses 1–64 lowercase letters, digits or hyphens and has no
      leading, trailing or consecutive hyphens.
- [ ] `description` is a nonblank string of at most 1,024 characters.
- [ ] Optional fields follow the [specification](https://agentskills.io/specification). Check
      `license`, `compatibility` (1–500 characters), `metadata` (string keys and values) and
      experimental `allowed-tools` (a space-separated string).
- [ ] For a file deliverable, run the official `skills-ref validate <skill-directory>` and inspect
      the source YAML. See
      [validator setup and limits](references/REFERENCE.md#skills-ref-installation-and-execution)
      for the pinned source and checks the validator can miss.

### 2. Review the instructions against a real example

- [ ] Can someone distinguish the intended task from its near miss using the name and description?
      For vague wording, propose a replacement and explain the boundary.
- [ ] Do the instructions address the decisions that matter? Give exact steps for fragile
      operations. Where several approaches work, explain the outcome and why it matters. Keep
      constraints and known pitfalls close to the relevant step.
- [ ] Can the agent tell when it has finished? Name the deliverable, what to compare it with and how
      to handle missing inputs, failed checks or actions requiring permission.
- [ ] Can the agent find the resources it needs? Keep the core workflow in `SKILL.md`. Link directly
      to optional detail in `references/`, reusable automation in `scripts/` or templates in
      `assets/` when useful. Say when to use each file. Resolve paths from the skill root and verify
      the links.
- [ ] For scripts, test representative inputs and failure paths. Check that resolved paths stay
      within the intended directories. Validate proposed changes before destructive operations.

For readability, keep short YAML values inline. In any field with long prose, prefer `>` to wrap
text across lines. Use `|` when line breaks carry meaning.

For example, save the following as `meeting-decision-extraction/SKILL.md`.

```markdown
---
name: meeting-decision-extraction
description: >
  Extract agreed decisions and open questions from meeting notes. Use when
  preparing a decision summary after a meeting.
---

Summarize each agreed decision with the passage that supports it. Put proposals that lack agreement
under Open questions. Include owners only when the notes assign them. Before returning the summary,
check each decision and owner against the cited passage.
```

To review this example, try “Mina suggested Friday. We agreed to decide next week.” A summary that
calls Friday the deadline turns a proposal into a commitment. Explain that distinction using the
passage. For a near miss, try a request to schedule the next meeting.

### 3. Check the delivery context

- [ ] Would the skill work without client-specific features? Naming a client identifies where to
      check compatibility. It does not by itself request a specialized skill.
- [ ] If a client matters, check its version, delivery method, permissions and accessible resources.
      For an explicitly requested extension, explain its effect and test it in that environment.
      Validate any portable copy separately.
- [ ] For selection problems, confirm installation, visibility and which fields the model sees
      before rewriting the description. Test automatic selection with an intended request and a near
      miss where supported. Check explicit invocation and task execution separately.

Consult [client guidance](references/REFERENCE.md#optional-client-guidance) for deployment
questions. For other clients, use their documentation, implementation or observed behavior. A model
name alone cannot establish client capabilities.

### 4. Define a measure when the task has a quantitative goal

If a number would change the decision, use
[quantitative evaluation](references/evaluation-workflow.md) to define the measure, cases and
limits. For example, measure how often the skill mislabels proposals as decisions when the user
needs to reduce that error rate. Review wording and reasoning on their own merits. Check fixed
output requirements such as “give three examples” directly. Ordinary creation and review can finish
after the first three checks.

## Deliver the result

Return the requested files, review findings or proposed changes. State what you checked, what the
evidence shows and what remains unverified. A format check alone cannot establish selection or
output quality. When comparing versions, show how each handles the same request and explain the
practical difference.
