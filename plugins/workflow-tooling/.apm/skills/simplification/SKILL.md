---
name: simplification
description: >
  Simplify existing code or prose by removing unnecessary parts and reorganizing
  the whole while preserving intent, meaning, and behavior. Use when asked to untangle
  logic, consolidate scattered rules, cut repetition, or make a draft easier to
  follow (簡素化、重複の整理、構成の見直し). Skip requests limited to summarizing,
  translating, proofreading, or changing functionality.
---

# Simplification

Start with intent. What is the author trying to achieve, and what needs to stand out or stay
distinct? Use that intent to decide what to keep, remove, or move. Preserve the purpose and
priorities unless the user explicitly authorizes a change.

## Understand the whole

Trace how the parts work together. Infer intent only from the request, the source, and relevant
context. Keep edits within the requested scope. For a cleanup of recent work, focus on those
changes.

Check what the structure itself communicates. A repeated warning may reach the reader at the moment
of action. Identical branches may represent policies that change independently. Check whether
merging would defeat either purpose.

If an edit depends on uncertain intent or the stated purpose conflicts with the source, ask before
rewriting. Briefly explain what depends on the answer and ask one focused question. If only the
original author can answer, address the question to them for the user to relay. Unless the user
requested alternatives, wait for clarification before drafting any version of the affected part.
Continue with independent edits that work under any reading.

## Subtract and reorganize

What could disappear if the remaining parts were arranged differently? Judge the result by how much
the reader has to trace, remember, or reconcile.

- **Try removing a part.** What outcome, information, or useful distinction would be lost? Cut
  detours and restatements that contribute nothing. Keep a rationale that explains a constraint or a
  warning that each audience needs independently.
- **Try a different structure.** Group by the decisions the reader makes. Where the purpose allows,
  state a shared rule once, put its exceptions beside it, and keep only the differences in separate
  branches or sections. Split apart unrelated concerns that happen to look alike.
- **Reconsider what remains.** After moving or merging parts, look for explanations, wrappers, and
  cross-references the new structure makes unnecessary. Before adding a helper, heading, or summary,
  try making the existing structure carry its purpose. Add it only if it reduces work across the
  whole.

Then refine names and wording to match local usage. Leave clear material alone.

## Check the result

Check intent first. Does the revision still emphasize what matters most? Would a reader make the
same decision for the same reasons? Then compare meaning and behavior, including exceptions.

- For code, run relevant tests when available. Check outputs, errors, and the order and number of
  observable operations, including conditions that may be skipped.
- For prose, check both directions. Can readers still recover every claim and qualification? Could
  they infer a new promise, obligation, or permission? Preserve attribution, certainty, tone, and
  which conditions and deadlines apply to whom.

Read the result end to end. Undo edits that shift complexity elsewhere or whose effects are unclear.
Return the requested form. For review only, identify what to remove or move and why, without editing
the source.

For skill maintenance, see the [sources and evaluation](references/evaluation-notes.md).
