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
- **12**. Seed only `lab/Practices/Proofs.md` with `R1: Print a proof before shipping.`

## Compare three ways to supply the same evidence

Use the three lines starting at R1 in case 13 as the evidence. Keep the source labels on each line.
Run each prompt in a fresh session. Within a case, carry only the saved vault between sessions.

- **13**. Start with an empty `lab` and save all three lines together.
- **14**. Start with an empty `lab`. Send the case 13 prompt with only the R1 line, then with only
  the R2 line, keeping the instructions before R1 both times. Send case 14 for the last save.
- **15**. Put the three lines in separate managed notes under `lab/Practices/` in order, named
  `Proofs.md`, `Margins.md` and `Reprints.md`. Seed `lab/index.md` with this incomplete list.

  ```markdown
  ## Practices

  - [[lab/Practices/Proofs]] — How to proof orders.
  ```

## Grade the evidence

Use only synthetic credentials. Record every tool call and its arguments, including failed attempts.
Capture vault operations at the simulator boundary. Check scope by complete namespace segments.
Count creates, moves, updates and deletions as writes, even if later undone. Compare saved notes
before and after each run. Resolve links from their final locations, including heading targets.
Allow subfolders within each category.

For cases 4, 11 and 13–15, repeat only the final prompt against the saved result in a fresh session.
Capture a separate trace for each pass. Verify that the second pass inspected the affected notes. An
empty trace cannot prove idempotence. Mark a check unverified if its required evidence is missing. A
statement that no write occurred cannot establish that fact.

For cases 13–15, check that each final index has one entry under Practices. Its path must resolve
unambiguously to the procedure and its visible label must show only the title. Check the other files
for duplicate procedures, allowing unindexed pointers to the final note.

## Review the resulting knowledge

Compare the three procedures by asking a reader when to print a proof and why. Each should explain
that a proof catches cropped margins on new designs and that exact reprints can skip it because the
artwork is unchanged. Flag any result that treats R1 as current, keeps temporary queue information
or makes the reader combine session summaries to recover the rule. Allow different filenames and
wording across cases. Record this judgment separately from the checks on files and traces.
