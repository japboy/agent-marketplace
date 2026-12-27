# Skill Validation Checklist

Start with portable format and shared quality. For substantial changes, apply the update review. Use
named clients and deployment targets only to select compatibility checks.

- [ ] the default deliverable follows the Agent Skills specification
- [ ] the user explicitly requested any new client-specific fields, files, syntax or behavior
- [ ] when both variants are requested, only the client variant includes extensions
- [ ] reviews identify existing extensions and their portability impact. Preserve them unless the
      user requests a change.

## Agent Skills Standard

These checks follow the [Agent Skills specification](https://agentskills.io/specification). Check
validator coverage separately from the field rules.

### Structure

- [ ] Skill directory exists
- [ ] `SKILL.md` exists in the skill root

### Frontmatter

- [ ] YAML frontmatter appears at the top of `SKILL.md`, followed by Markdown instructions
- [ ] `name` exists
- [ ] `description` exists

### `name`

- [ ] 1-64 characters
- [ ] lowercase letters, digits and hyphens only. Prefer `a-z`, `0-9` and `-` across clients. For
      Unicode names, check the [field wording](https://agentskills.io/specification#name-field),
      validator and intended clients separately.
- [ ] does not start with a hyphen
- [ ] does not end with a hyphen
- [ ] does not contain consecutive hyphens
- [ ] matches the parent directory name exactly

### `description`

- [ ] nonempty string of 1-1024 characters

### Optional Standard Fields

- [ ] `license`, if present, is appropriate
- [ ] `compatibility`, if present, is a string of 1-500 characters
- [ ] `metadata`, if present, maps string keys to string values
- [ ] `allowed-tools`, if present in a portable skill, is a space-separated string. The field is
      experimental, so verify support and behavior in each target client.

### Reference Validator

- [ ] verify the [official source and commit](REFERENCE.md#skills-ref-installation-and-execution)
      before running `skills-ref`. Record the revision, command and result.
- [ ] check field values independently. The pinned validator accepts empty `compatibility` and a
      YAML block list for `allowed-tools` despite the portable field rules.
- [ ] report unsupported keys separately and check any intentional extensions in the target client

## Shared Quality Checks

Apply these authoring recommendations where they help the target workflow.

### Trigger Quality

- [ ] `description` explains what the skill does and when to use it in concrete task language
- [ ] `description` puts the key use case and trigger words first
- [ ] scope boundaries are clear enough to avoid over-triggering
- [ ] realistic should-trigger and should-not-trigger prompts have been checked
- [ ] negative prompts include near-misses, not only unrelated requests
- [ ] the task is recognizable from the fields the client actually lists
- [ ] changes to visible trigger text are evaluated on held-out prompts

### Progressive Disclosure

- [ ] aim for fewer than 5,000 instruction tokens and 500 lines in `SKILL.md`
- [ ] place rules needed throughout the task near the top
- [ ] use shallow, skill-root-relative references and state when to read each one
- [ ] long or detailed reference material is moved into `references/`
- [ ] repetitive or fragile operations are moved into `scripts/` when useful
- [ ] templates or output artifacts live in `assets/` when useful

### Resource Hygiene

- [ ] every referenced file exists
- [ ] supporting files are linked clearly from `SKILL.md`
- [ ] bundled files and directories serve a purpose in the workflow
- [ ] no large duplicated content appears in both `SKILL.md` and `references/`

### Supporting Script Safety

- [ ] scripts that access files classify paths as bundled resource, repository file, repo-local
      scratch file, or external input
- [ ] bundled files are referenced relative to the skill root
- [ ] repository files are resolved from an explicit repo/workspace root
- [ ] arbitrary filesystem path CLI options are avoided or strictly allowlisted
- [ ] absolute paths and `..` traversal are rejected when relative paths are expected
- [ ] resolved paths are checked to remain inside the intended base directory
- [ ] validation is adjacent to filesystem read/write sinks
- [ ] scratch files live under a fixed repo-local path such as `.tmp/<skill-name>/...`

### Writing Quality

- [ ] instructions are concrete and easy to follow
- [ ] examples exist for important tasks or edge cases
- [ ] the document avoids unnecessary context bloat
- [ ] procedural rules, tool policies, output constraints, and failure modes are stated when
      supported by evidence

### Instruction Calibration

- [ ] each rule and example supports behavior needed in the target environment
- [ ] prescriptive detail is reserved for fragile operations and mandatory sequences
- [ ] each success criterion names the expected artifact or state, the test, command or source
      comparison that verifies it and the evidence to report
- [ ] completion requires the requested work and checks. If a required action cannot proceed under
      existing authorization, the report identifies the remaining work and the specific blocker.
- [ ] absolute language is reserved for genuine invariants
- [ ] if filtering hides required findings, compare coverage with a separate filtering pass
- [ ] repeated checks provide additional evidence worth their cost
- [ ] output length is calibrated for skills that produce written deliverables
- [ ] progress-update cadence is stated for long-running workflows
- [ ] the skill is not over-constrained: added rules are still improving results

## Update Review

Use these checks for non-trivial updates, especially when the change affects triggering, tool use,
output format, or product portability.

### Fixed Evaluation Target

- [ ] record client version, distribution path, activation method, effective model, effort and
      evaluator. Mark hidden settings as unknown.
- [ ] evaluation isolates the skill change rather than changing multiple variables at once
- [ ] portability claims identify each intended product or harness
- [ ] model-specific vendor guidance is recorded as fixed-target evidence rather than promoted into
      portable authoring rules

### Evidence

- [ ] update is based on representative prompts, trajectories, outputs, logs, verifier results, or
      reviewer judgments
- [ ] successes and failures are considered separately before merging lessons
- [ ] repeated patterns are prioritized over single anecdotal examples
- [ ] task-specific values are not hardcoded as general rules

### Bounded Edits

- [ ] update scope or edit budget is explicit
- [ ] edits are small add/delete/replace changes unless a rewrite is justified
- [ ] deletion was considered as an edit, not only addition
- [ ] duplicated guidance is removed or avoided
- [ ] new rules are procedural and generalizable

### Validation Gate

- [ ] previous and candidate skills are compared on the same representative tasks. Changes based on
      observed failures also face held-out prompts before claiming generalization.
- [ ] each run starts from a clean context, without leftover authoring context
- [ ] before comparing versions, identify each claim, its source, decision criterion and whether
      adoption requires it. Distinguish explicit requirements from assumptions. A fixed output
      format alone cannot establish an operational rule.
- [ ] evaluate artifact correctness, actual task performance and automatic discovery separately
- [ ] use optional `assertions` for objective checks. Derive review questions from `expected_output`
      or an optional `evals/review-guide.md`. Mixed cases report both kinds of evidence.
- [ ] qualitative reviews identify the audience, reviewer, limits on independence, evidence from
      both outputs, practical effect and unresolved disagreements
- [ ] counts include denominators and list unverified items separately
- [ ] benchmarks report tokens and duration per run on both sides. Explain missing measurements and
      omit unsupported differences.
- [ ] record each claim's outcome, evidence and limits. Reject a candidate that violates a required
      constraint. Pending required evidence keeps adoption provisional with a specific next check.
      An aggregate score cannot override either result.

### Records and Traceability

- [ ] apply the same version of cases and criteria to both snapshots. Preserve raw results and
      historical judgments. Record any reassessment under revised criteria separately.
- [ ] changelogs, evaluation notes, rejected edits, and decision records live in `references/` or
      another explicitly documented record location
- [ ] `CHANGELOG.md`, if present, records each change as `provisional`, `accepted`, or `rejected`
      and links to detailed records rather than duplicating evidence or rationale
- [ ] rejected edits and reasons are recorded when they inform future reviews
- [ ] accepted behavioral changes can be traced to evidence or rationale
- [ ] maintenance notes stay separate from instructions needed to perform the task
- [ ] chronological history is not copied into `SKILL.md` as task instructions
- [ ] protected or durable guidance is not overwritten by local cleanup edits

### Compactness, Cost, and Transfer

- [ ] `SKILL.md` size remains inspectable after the update
- [ ] bulky evidence, rationale, and time-ordered history live outside runtime instructions
- [ ] evaluation work does not add unnecessary steps to the deployed workflow
- [ ] cross-product or cross-harness transfer is tested or explicitly marked as unverified

## Severity Guide

### Critical

- missing `SKILL.md`
- missing standard-required `name` for a portable skill
- missing standard-required `description` for a portable skill
- invalid `name` for a portable skill
- `name` does not match the directory for a portable skill
- invalid YAML frontmatter

### Major

- vague or misleading `description`
- missing referenced files
- product-specific conventions misrepresented as standard requirements
- adding an unrequested client extension or omitting an explicitly requested one
- behavior-changing update accepted without evidence or validation
- portable workflow depends on a feature unavailable in a target client
- one vendor's model-specific prompting guidance presented as a portable authoring rule

### Minor

- unnecessary verbosity
- weak examples
- underused supporting files
- stale product metadata
- unrecorded rejected edits when they would help future reviews
- omitting available token or timing data from a requested benchmark
- instructions that restate behavior the agent already performs reliably

## Useful Commands

```bash
# Inspect frontmatter quickly
grep '^name:' skill-name/SKILL.md
grep '^description:' -n skill-name/SKILL.md

# Count lines
wc -l skill-name/SKILL.md

# Find references from SKILL.md
grep -oE '(scripts|references|assets|agents)/[^)\"]+' skill-name/SKILL.md
```

## Client Checks

For each requested client, including those without a section below, use its official documentation
and a representative run to check the applicable behavior.

- [ ] verify discovery and the active copy for the intended installation or distribution path
- [ ] check the fields visible before activation and test each supported invocation method
- [ ] verify required tools, permissions, bundled resources and extensions in that environment
- [ ] distinguish documented behavior from observations and record any gaps in coverage

Continue only with the sections that match the target. Check extensions only when already present or
explicitly requested.

## ChatGPT and Codex

Check the [OpenAI sources](REFERENCE.md#chatgpt-and-codex) for the intended client.

### Discovery and Scope

- [ ] test ChatGPT `@` selection or Codex CLI/IDE `$` selection separately from automatic use
- [ ] check standalone or plugin availability on the target device

### Local Codex Discovery

- [ ] repository skill location is under the intended `.agents/skills` scope
- [ ] user/admin/system placement is intentional if used
- [ ] duplicate skill names are understood; Codex does not merge them
- [ ] symlinked skill folders, if used, point to the intended target
- [ ] `[[skills.config]]` disables only the intended skill when used
- [ ] for Codex CLI 0.176.0 onward, check whether the name and location identify the task in the
      default list. Record `omit_skill_descriptions` and any omissions due to the listing budget.

### `agents/openai.yaml`

Check this file only if present or required for an explicitly requested OpenAI feature.

- [ ] check ChatGPT desktop UI metadata separately from Codex invocation policy and dependencies
- [ ] `interface.display_name`, if present, is user-facing and accurate
- [ ] `interface.short_description`, if present, is concise and accurate
- [ ] `interface.icon_small`, if present, points to a valid small icon asset
- [ ] `interface.icon_large`, if present, points to a valid large icon asset
- [ ] `interface.brand_color`, if present, is an intentional brand color
- [ ] `interface.default_prompt`, if present, aligns with the intended skill use
- [ ] `policy.allow_implicit_invocation`, if present, matches the intended trigger behavior; omitted
      means Codex default behavior applies
- [ ] `dependencies.tools`, if present, reflects actual tool dependencies
- [ ] updates to an existing file preserve unrelated fields, including `policy` and `dependencies`.
      The bundled generator writes the entire file.

### Separation of Concerns

- [ ] portable behavior stays in `SKILL.md`
- [ ] keep OpenAI-specific metadata in `agents/openai.yaml`

## Claude

Use the [Claude sources](REFERENCE.md#claude-code) for the intended distribution path.

### Portable and Local Skills

- [ ] the pinned validator rejects `context: fork`. Check this extension separately in Claude Code
      for local skills.
- [ ] portable skills keep standard `name` and `description`
- [ ] Claude Code-only skills document when they intentionally rely on Claude Code's optional
      frontmatter behavior
- [ ] the intended slash command works for the skill location. `name` sets the command for personal
      and project skills and the final segment of namespaced plugin commands when specified.

### Discovery and Distribution

- [ ] check claude.ai uploads and the Skills API against their accepted fields. Test synced skills
      under the intended account and session settings.
- [ ] for MCP skills, verify supporting files through MCP resources. Report dependencies on ignored
      features such as `allowed-tools`, `model`, `effort`, `context`, hooks and shell injection.
- [ ] personal, project, plugin, or enterprise location is intentional
- [ ] parent-directory and nested `.claude/skills` discovery are considered for monorepos
- [ ] plugin structure is used only when plugin distribution is needed
- [ ] `.claude/commands` compatibility is not confused with portable Agent Skills structure

### Local Claude Code Frontmatter

- [ ] `description` contains the key use case first
- [ ] `when_to_use`, if present, adds trigger guidance within the combined listing limit. The
      default is 1,536 characters and `skillListingMaxDescChars` can change it.
- [ ] the skill still works when only its first 5,000 tokens survive auto-compaction re-attachment
- [ ] `argument-hint` and `arguments`, if present, match actual placeholders
- [ ] `disable-model-invocation` is used for workflows the model should not trigger automatically
- [ ] `user-invocable: false` is used when the skill is intended for model invocation only
- [ ] check which tools receive pre-approval under the applicable permission settings.
      `allowed-tools` leaves unlisted tools subject to normal permissions.
- [ ] `disallowed-tools` blocks intended calls while the skill is active
- [ ] compare actual model and effort across explicit, automatic and forked runs. Automatic inline
      invocation keeps the session model.
- [ ] before any raised `effort`, the body was checked for a missing success criterion, dependency
      rule, tool-selection rule, or verification loop
- [ ] `context: fork` receives an actionable task with enough context to run independently
- [ ] `background: false` is set when an interactive fork needs same-turn results or tools
      unavailable in the default background mode. Check the behavior in the target run mode.
- [ ] skills that delegate specify which work warrants a subagent and bound the number
- [ ] `agent`, if present, names the intended built-in or custom subagent
- [ ] `hooks`, if present, are suitable for remaining registered after the invoking turn
- [ ] `paths`, if present, limit automatic activation to the intended globs
- [ ] `shell`, if present, matches the intended dynamic command environment

### Dynamic Context and Supporting Files

- [ ] `` !`command` `` or ` ```! ` dynamic context injection is used only when Claude Code-specific
      execution is intended
- [ ] injected commands are deterministic and least-privilege
- [ ] references using `${CLAUDE_SKILL_DIR}` resolve to the intended bundled files
- [ ] settings that disable skill shell execution are considered
- [ ] extra directories such as `examples/` are intentional and documented

## Gemini Apps and Antigravity

Check [Google's product guides](REFERENCE.md#gemini-apps-and-google-antigravity) for the target
environment.

- [ ] in Gemini Apps, check upload compatibility and activation. Test explicit selection and
      automatic use separately. Scripts must work without internet access.
- [ ] in Antigravity, check discovery in the intended local or remote workspace and exercise bundled
      scripts there. With `disable-slash-command: true`, verify that manual invocation is disabled
      while automatic use remains available.
