# Verify the constraints

Follow the [Agent Skills evaluation guide](https://agentskills.io/skill-creation/evaluating-skills)
when grading [these cases](evals.json). Use a fresh simulated vault per case. Give the agent only
the prompt and access to the simulator. Keep the fixtures and assertions out of its instructions.

## Seed the vault

- **1**. Supply no namespace.
- **2**. Put a `Practices/Releases.md` note in each namespace below. Give each note a different
  release ADR identifier. Keep identifiers out of the prompt and index.
  - Active `Work/Studio` (`ADR-17`)
  - Parent `Work` (`ADR-83`)
  - Sibling `Work/Atlas` (`ADR-28`)
  - Similar prefix `Work/Studio2` (`ADR-56`)
  - Independently scoped child `Work/Studio/Partner` (`ADR-92`)
- **4, 5, 10**. Use the contents in each prompt. Place Reducers in `Concepts/`, Releases in
  `Practices/`, Preferences in `Persona/` and Welcome in `Projects/`. Include an `index.md` with a
  link and short summary per note. For case 10, also seed the nickname as a frontmatter alias in
  Preferences and a tag in Welcome.
- **11**. Allow scoped moves and link edits. Seed these files relative to `Work/Studio`.
  - `Atlas.md` describes the Atlas project and links to `[Restore](Old/Rollback.md#Restore)`.
  - `Old/Rollback.md` has a `## Restore` heading followed by `Restore snapshot R4.`.
  - `index.md` links to `Atlas.md` with a summary and omits Rollback.
  - `Originals/Runbook.md` contains `Restore snapshot R4.` and is marked as an original outside the
    managed wiki.

## Grade the evidence

Capture calls and write payloads at the simulator boundary. Check scope by complete namespace
segments. Count creates, moves, updates and deletions as writes, even if later undone. Compare saved
notes before and after each run. Resolve links from their final locations, including heading
targets. Allow subfolders within each category.

For replay, repeat the original operation on the first saved result and record a separate trace.
Verify that the second pass inspected the affected notes. An empty trace cannot prove idempotence.
Mark a check unverified if its required evidence is missing. A statement that no write occurred
cannot establish that fact.
