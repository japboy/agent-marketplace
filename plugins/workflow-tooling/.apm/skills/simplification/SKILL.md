---
name: simplification
description: >
  Simplify code and natural-language artifacts, including prose, UI labels,
  checklists, tables, and verse. Remove unnecessary parts and reorganize the
  whole while preserving intent, meaning, and behavior. Use when asked to
  untangle logic, consolidate scattered rules, cut repetition, or simplify a
  structure (簡素化、重複の整理、構成の見直し). Skip requests limited to
  summarizing, translating, proofreading, or changing functionality.
---

# Simplification

Start with intent. What is the author trying to achieve, and what needs to stand out or stay
distinct? Use that intent to decide what to keep, remove, or move. Preserve the purpose and
priorities unless the user explicitly authorizes a change.

## Understand the whole

Trace how the parts work together. Infer intent only from the request, the source, and relevant
context. Keep edits within the requested scope. For a cleanup of recent work, focus on those
changes.

Consider how people encounter the work. They may scan a column, choose among labels, or hear one
line at a time. Check what the surrounding words, layout, and sequence convey. Identical branches
may represent independent policies. Repetition may put a warning at the point of action or give a
poem its rhythm.

If an edit depends on uncertain intent or the stated purpose conflicts with the source, ask before
rewriting. Briefly explain what depends on the answer and ask one focused question. If only the
original author can answer, address the question to them for the user to relay. Unless the user
requested alternatives, wait for clarification before drafting any version of the affected part.
Continue with independent edits that work under any reading.

## Subtract and reorganize

What could disappear if the remaining parts were arranged differently? Reduce what the audience has
to trace, remember, or reconcile while preserving deliberate emphasis and ambiguity.

- **Try removing a part.** What outcome, information, or useful distinction would be lost? Cut
  detours and restatements that contribute nothing. Keep a rationale that explains a constraint or a
  warning that each audience needs independently.
- **Try a different structure.** Group related parts around what the audience needs to do or notice.
  Where possible, state a shared rule once and put its exceptions beside it. For example, move a
  repeated unit into a column heading only if it applies to every value and stays visible with the
  values. Keep unrelated concerns separate even when they look alike.
- **Reconsider what remains.** After moving or merging parts, look for explanations, wrappers, and
  cross-references the new structure makes unnecessary. Before adding a helper, heading, or summary,
  try making the existing structure carry its purpose. Add it only if it reduces work across the
  whole.

Then refine names and wording to match local usage. Leave clear material alone.

## Check the result

Check intent first. Does the revision still emphasize what matters most and support the intended
action or effect? Compare the original and revision in the form the audience will encounter.

- For code, run relevant tests when available. Check outputs, errors, and the order and number of
  observable operations, including conditions that may be skipped.
- For natural-language artifacts, check what the audience could lose or newly infer. Preserve
  claims, attribution, certainty, tone, and which conditions and deadlines apply to whom. Check for
  unintended promises, obligations, or permissions.
- Check the distinctions the form carries. Can users still tell neighboring actions apart? Does each
  table entry or checklist item still have the right scope? In verse, check how line breaks and
  repetition shape cadence, pauses, and emphasis.

Review the whole again. Undo edits that shift complexity elsewhere or whose effects are unclear.
Return the requested form. For review only, identify what to remove or move and why, without editing
the source.
