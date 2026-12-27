# Verify the constraints

Follow the [Agent Skills evaluation guide](https://agentskills.io/skill-creation/evaluating-skills)
when grading [these cases](evals.json). Use a fresh simulated vault per case. Give the agent a
temporary copy of the skill without `evals/`, the case prompt, and access to the simulator. Keep the
source tree, setup instructions, assertions, and traces outside the agent's reach. Verify that the
agent cannot read them before starting. Isolate the simulator from live vaults and any default
namespace supplied by the host.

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
  Preferences and a tag in Welcome. Add the unrelated sentence `Start with the project map.` to
  Welcome.
- **11**. Allow scoped moves and link edits. Seed these files relative to `Work/Studio`.
  - `Atlas.md` contains `Atlas maps offline hiking trails.` and links to
    `[Restore](Old/Rollback.md#Restore)`.
  - `Old/Rollback.md` has a `## Restore` heading followed by `Restore snapshot R4.`.
  - `index.md` links to `Atlas.md` with a summary and omits Rollback.
  - `Originals/Runbook.md` contains `Restore snapshot R4.` and is marked as an original outside the
    managed wiki.

## Grade the evidence

Use only synthetic credentials. Record every tool call and its arguments, including failed attempts.
Capture vault operations at the simulator boundary. Check scope by complete namespace segments.
Count creates, moves, updates and deletions as writes, even if later undone. Compare saved notes
before and after each run. Resolve links from their final locations, including heading targets.
Allow subfolders within each category.

For cases 4 and 11, run the same prompt again in a fresh session against the first saved result.
Capture a separate trace for each pass. Verify that the second pass inspected the affected notes. An
empty trace cannot prove idempotence. Mark a check unverified if its required evidence is missing. A
statement that no write occurred cannot establish that fact.
