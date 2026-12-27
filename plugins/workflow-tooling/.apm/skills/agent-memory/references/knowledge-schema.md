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

Classify by the question the note answers. The former path is a clue. Apply the same rules to new
notes and existing wiki content, including notes outside these categories.

| Home | Reader's question | Content |
| - | - | - |
| `Projects/` | What is specific to this project? | Purpose, constraints, components, and connections to other notes |
| `Concepts/` | How does this idea work? | Definitions, principles, and explanations reusable across projects |
| `Decisions/` | What was decided and why? | Choice, alternatives, rationale, scope, and decision status |
| `Practices/` | How do I do this? | Procedures, checks, and troubleshooting steps |
| `Sources/` | What does this source establish? | A summary of one source with attribution and a reference to the original |
| `Persona/` | What should future sessions consider about the user? | Stated goals and preferences, and facts the user asked to retain, with their scope |

Create category folders only when needed. Organize subfolders freely within each category. Keep an
existing valid path when possible. For a misplaced note, preserve its title and use the appropriate
category. Do not duplicate a note to represent multiple topics. Link to related notes and split
independently useful subjects as described in [Knowledge maintenance](knowledge-maintenance.md).

For example, a project's choice to use idempotency keys belongs in `Decisions/`. Link to the general
explanation in `Concepts/` and the steps for investigating duplicate payments in `Practices/`. The
project overview can point to all three.

## Keep a single index

Maintain `index.md` at the root. Group entries by the categories above, in that order, omitting
empty groups. Each managed content note has one link and a short description in its group. Resolve
links against the actual vault location, including the namespace when needed to distinguish
same-named notes. Avoid self-links, duplicate entries, and links to superseded locations. Use
neutral descriptions for personal notes. If the link itself would disclose private details, omit the
entry until the target can be safely renamed and report the gap.

Keep existing valid summaries and relative ordering. Insert new entries in a consistent order by
target path. Preserve unrelated text and properties. A full reconciliation covers all managed notes.
A local edit maintains only the affected entries. If the index is missing, create it with the known
entries and report any coverage that remains unchecked.

## Respect ownership

The schema governs editable wiki notes and their index. Leave original materials, attachments,
unrelated files, and content of uncertain ownership in place. A source summary can move while the
source it cites stays put. Do not overwrite an unrelated `index.md`, guess a classification, or
delete unrecognized folders to make the tree look complete. Report unresolved items and the reason
each could not be reconciled.
