# Knowledge schema

The Skill owns this schema. Apply the layout once, directly under the resolved namespace root,
regardless of how deeply that root is nested. Use the names and capitalization shown here.

```text
<namespace>/
├── index.md
├── Projects/
├── Concepts/
├── Decisions/
├── Practices/
├── Sources/
└── Persona/
```

## Choose one home per managed note

Classify each explanation by the question it answers. Apply the same criteria when adding knowledge
and when reviewing existing notes, including those outside these categories. A note's former path is
only a clue.

| Home | Reader's question | Keep | When to revise |
| - | - | - | - |
| `Projects/` | What is specific to this project? | Purpose, constraints, components, and links to related knowledge | Update the overview when the project changes. Keep local exceptions with their reasons. |
| `Concepts/` | How does this idea work? | Definition, mechanism, and limits that apply across projects | Refine the explanation when evidence clarifies a mechanism or reveals a limit. |
| `Decisions/` | What was decided and why? | Choice, alternatives, rationale, scope, status, and evidence | Update the status when the record confirms approval, rejection, or replacement. Cite that record. |
| `Practices/` | How do I do this? | Prerequisites, steps, checks, and remedies for known failures | Revise the affected step or check when a verified outcome changes how to proceed. |
| `Sources/` | What does this source establish? | An attributed summary of one source, its limits, and a reference to the original | Correct the summary against the source. Distinguish editions when their claims differ. Leave the original intact. |
| `Persona/` | What should future sessions consider about the user? | Stated goals and preferences, facts the user asked to retain, and their scope | Apply corrections and withdrawals to the affected details. Preserve preferences outside that scope. |

Create category folders only when needed. Organize subfolders freely within each category. Keep an
existing valid path when possible. For a misplaced note, preserve its title and use the appropriate
category. Do not duplicate a note to represent multiple topics. Link to related notes and split
independently useful subjects as described in [Knowledge maintenance](knowledge-maintenance.md).

For example, a project's choice to use idempotency keys belongs in `Decisions/`. Link to the general
explanation in `Concepts/` and the steps for investigating duplicate payments in `Practices/`. The
project overview can point to all three.

## Keep a single index

Maintain `index.md` at the root. Group entries by the categories above, in that order, omitting
empty groups. Give each managed content note one link and a short description in its group. Avoid
self-links, duplicate entries, and links to superseded locations.

Keep an unambiguous path to the note in the link target. Use just the note title as the label. For
example, use `[[Work/Studio/Practices/Releases|Releases]]` or, from the namespace index,
`[Releases](Practices/Releases.md)`. Keep the existing link style. If titles coincide, add only the
qualifier needed to distinguish them, such as `Releases (Atlas)`.

Use neutral labels and descriptions for personal notes. If even the target path would disclose
private details, omit the entry until the note can be safely renamed and report the gap.

Keep existing valid summaries and relative ordering. Insert new entries in a consistent order by
target path. Preserve unrelated text and properties. A full reconciliation covers all managed notes.
A local edit maintains only the affected entries. If an index is missing during an update, create it
with the known entries and report any coverage that remains unchecked.

## Respect ownership

The schema governs editable wiki notes and their index. Leave original materials, attachments,
unrelated files, and content of uncertain ownership in place. A source summary can move while the
source it cites stays put. Do not overwrite an unrelated `index.md`, guess a classification, or
delete unrecognized folders to make the tree look complete. Report unresolved items and the reason
each could not be reconciled.
