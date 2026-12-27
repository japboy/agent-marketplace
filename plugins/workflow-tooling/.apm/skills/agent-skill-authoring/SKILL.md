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

Create and review skills by separating four layers clearly:

1. **Agent Skills standard**: Format and validation rules from the shared specification
2. **Shared authoring practices**: Recommendations from standard-site authoring guidance and
   cross-product experience, not spec requirements
3. **Product-specific practices**: Behavior specific to a client and how the skill is delivered
4. **Evidence-based iteration**: Evaluation and review criteria for updating existing skills from
   measured results

Never present a product-specific convention or a recommended practice as if it were part of the
Agent Skills standard.

## Authoritative Sources

Use these sources in this order:

1. Agent Skills specification for cross-product format rules
2. Agent Skills standard-site authoring and evaluation guidance for recommended practice
3. Product documentation for the target client and delivery method
4. Product-maintained example repositories for implementation patterns
5. Research sources such as SkillOpt, and vendor model-prompting guides, for additional review
   rationale

Standard-site authoring guidance is authoritative for practice but adds no validation rules. Vendor
model-prompting guides describe one model on one harness; cite them as fixed-target evidence, never
as portable rules.

## Choosing the Scope

By default, create a portable skill that conforms to the Agent Skills specification. Introduce
client-specific behavior only when explicitly requested. Naming a client tells you where to check
compatibility. It does not by itself request a client-specific variant.

Apply the same default to updates. Preserve existing behavior unless the user asks to change it. If
a required behavior has no portable equivalent, explain the limitation before changing it. Ask for
clarification only when the choice affects the deliverable.

For questions about discovery, invocation, permissions, extensions, resource access, or model
changes, identify the client, version, delivery method, and relevant capabilities. A model name
alone cannot establish what the host supports.

- For a disputed rule or a specific deployment, read the matching section of
  [REFERENCE.md](references/REFERENCE.md). Its examples do not limit which agents can use this
  workflow. Check version-sensitive claims against the linked sources.
- For an unlisted client, use its official documentation, implementation, or observed behavior.
  Identify assumptions supplied by the user and flag unknowns. Avoid borrowing defaults from another
  client.
- Verify which fields are visible before selection and which files and tools are available after
  activation. If the host can load only the body, include essential instructions in that delivery
  and keep optional material separate. Test discovery and task execution independently.

## Standard Baseline

This is the portable baseline that should remain true across products.

### Directory Structure

A skill requires `skill-name/SKILL.md`. The optional standard conventions are `scripts/`,
`references/`, and `assets/`; the specification also allows other files and directories.

### Frontmatter

Write YAML frontmatter at the top of `SKILL.md`. `name` and `description` are required. `license`,
`compatibility`, `metadata`, and `allowed-tools` are optional standard fields; `allowed-tools` is
experimental and client support varies.

`name` is 1-64 characters of lowercase alphanumeric characters and hyphens, with no leading,
trailing, or consecutive hyphen, and must match the parent directory name. `description` is a
non-empty string of 1-1024 characters. The specification recommends describing what the skill does
and when to use it. Assess that quality in review. `compatibility`, if present, is 1-500 characters.
`metadata`, if present, maps string keys to string values. See the field rules and validator scope
in [REFERENCE.md](references/REFERENCE.md).

Use the official `skills-ref` CLI from the `skills-ref` subdirectory of `agentskills/agentskills`.
The same-named PyPI package is published independently. Check the source and full commit in the
project lock or installed provenance. A version string alone cannot establish origin. In a project
locked to this revision, use `uv run --locked skills-ref validate ./skill-name`. For standalone
validation:

```bash
uvx --from 'git+https://github.com/agentskills/agentskills.git@83021e2be457a9b6679148719c1f6074f0ad975e#subdirectory=skills-ref' skills-ref validate ./skill-name
```

Check the source YAML against the field rules too. This revision checks the upper length limit for
`compatibility` but accepts an empty string. A block list for `allowed-tools` can also pass. Omit
empty compatibility information. If present, portable `allowed-tools` is a space-separated string.
The validator also rejects unrecognized fields such as `context`. For a client-specific variant,
name the client and delivery method for each extension, explain its effect, and test it there.
Validate any portable copy separately.

### Standard Progressive Disclosure

Put trigger-critical information in `name` and `description`, keep `SKILL.md` focused on the core
workflow, and move detail into `references/`, deterministic operations into `scripts/`, and
templates or output resources into `assets/`.

Specification-backed targets:

- Keep `SKILL.md` instructions under the recommended 5,000-token guidance when practical, and the
  file under 500 lines
- Use relative paths from the skill root when referencing bundled files
- Keep references close to `SKILL.md`; avoid deep reference chains

Two consequences worth applying deliberately:

- State *when* to load each supporting file. "Read `references/api-errors.md` if the API returns a
  non-200 status code" is loadable on demand; "see `references/` for details" is not.
- Put the rules that must hold for the whole task near the top of `SKILL.md`. Some clients truncate
  skill body during activation or after context compaction. Check behavior in the target client when
  the skill depends on instructions late in the file.

## Shared Authoring Practices

### Naming and Selection

Give the skill a name that conveys its task even when shown alone. Use the required `description` to
explain what it does, when to use it, and which similar tasks fall outside its scope. Put the key
use case first, using language people actually use. Grammatical style is an authoring choice.

When reviewing vague wording, give a concrete replacement and separate it from required format
fixes. If the intended task is unclear, label the example's assumption.

Before revising a description, check whether the intended skill is installed, enabled, and visible
to the model. Record which fields reach the model, including omissions or truncation. A picker can
show information the model never receives.

Check which invocation modes the client supports before proposing tests. For unknown modes, make
tests conditional. For automatic selection, include a realistic request and a concrete near miss.
Test explicit invocation separately when available. When comparing names or descriptions, change one
at a time and reserve prompts for validation. See
[evaluation-workflow.md](references/evaluation-workflow.md) for the procedure.

### Resource Selection

Use resource directories intentionally:

- `scripts/`: deterministic helpers, reusable automation, or fragile sequences
- `references/`: long or topic-specific guidance that should load on demand
- `assets/`: templates, boilerplate, icons, fonts, sample outputs, or other output-side artifacts
- Extra directories: allowed when they clearly serve the skill, but document them explicitly from
  `SKILL.md`
- Scripts that read or write files should keep path inputs finite and verify resolved paths stay
  inside the intended base

### Writing Style and Instruction Calibration

Use direct, concrete language. Encode procedural rules, tool policies, output constraints, and known
failure modes when they are supported by evidence. Show positive examples of the wanted behavior
rather than lists of prohibitions. Imperative or infinitive phrasing is usually effective, but do
not treat second person or alternative phrasing as an automatic spec violation.

Every line of an active skill is a recurring context cost, so include only what changes behavior.
For each instruction, ask whether the agent would get this wrong without it. If not, cut it.

- **Match specificity to fragility.** Be prescriptive where an operation is fragile or a sequence is
  mandatory. Where several approaches work, state the outcome and the reason instead of the steps,
  and leave the path to the agent.
- **Use observable verification.** For each success criterion, specify the passing result, the check
  that verifies it and the evidence to report. For example, if every link must resolve, run a link
  checker and report the number checked and any broken targets. Pass only if all links were checked
  and none were broken. Run the check before reporting success and explain any blocker. Use target
  runs to identify repeated rules and generic re-checks that can be removed.
- **State success criteria and stopping conditions.** Define the requested deliverables and the
  evidence that each is complete. Continue through recoverable failures within scope and existing
  authorization. Report a blocker when the remaining work needs missing input or permission, or when
  the available checks cannot establish completion.
- **Reserve absolute language for invariants.** Keep always, never, must, and only for safety rules,
  required fields, and actions that must not happen.
- **Check for missed findings.** If early filtering hides relevant results, try collecting
  candidates before applying the reporting threshold. Compare recall, false positives, and cost.
- **Specify communication when the task needs it.** Set the intended length for user-facing outputs
  and name meaningful milestones for progress updates in long interactive work. If updates are
  missing, check what the client displays before changing the wording.
- **Watch for over-constraint.** When added rules stop improving results, delete instructions and
  check whether results hold.

For reusable content structures such as gotchas, output templates, checklists, validation loops, and
plan-validate-execute, see [instruction-patterns.md](references/instruction-patterns.md).

### Validation Beyond Syntax

Match each claim to its observable check. Use the validator for format, activation trials for
trigger changes, and representative tasks for behavior changes. Check that bundled references
resolve and exercise supporting scripts on representative inputs. Record the observed results and
any unverified product behavior in the validation notes.

## Update Review

Use this section when updating or reviewing an existing skill. The axes combine standard-site
evaluation guidance with SkillOpt, which treats a skill as an external, trainable text state for a
fixed target model and harness. Use them for review discipline; none of them are format
requirements.

For non-trivial updates, check these axes:

- **Fixed target**: Record client version, delivery, visible fields, invocation, tools, evaluator,
  and requested and observed model and effort. Mark unknown values explicitly. When the target
  changes, rerun the unchanged skill there before testing edits.
- **Evidence**: Base edits on representative prompts, trajectories, logs, outputs, verifier results,
  or reviewer judgments.
- **Success/failure separation**: Repair systematic failures and preserve reusable success patterns
  without merging anecdotal one-offs into rules.
- **Bounded edits**: Prefer small add/delete/replace changes over rewrites, and treat deletion as a
  first-class edit rather than a cleanup step.
- **Validation gate**: Compare both versions on identical representative tasks in fresh sessions
  with the same model, harness, effort, and evaluator. Reserve held-out prompts to check
  generalization before adopting a rule based on observed failures.
- **Explicit review state**: Classify a behavior-changing candidate as `provisional` until the
  validation gate passes, then as `accepted` or `rejected`. A provisional update may be distributed
  when an immediate correction is required, but do not claim that it improves behavior and keep its
  follow-up evaluation explicit.
- **Cost accounting**: In any acceptance plan, specify how to record checks passed out of the total,
  total tokens and elapsed time per run for both versions. A deletion can earn acceptance by
  preserving required behavior at lower cost. Reject regressions in required checks.
- **Rejected edits**: Record rejected changes and why, when that will help future reviews.
- **Record/runtime separation**: Put changelogs, evaluation notes, rejected edits, and decision
  records in `references/`; promote only validated runtime rules into `SKILL.md`.
- **Traceability**: Keep the evidence behind accepted changes recoverable without turning history
  into task instructions.
- **Generalization**: Encode reusable procedures, tool policies, applicability conditions, output
  constraints, and failure modes, not task-specific answers.
- **Transfer**: If the skill claims portability, test or document each intended product or harness.
- **Compactness**: Keep runtime instructions inspectable; keep bulky evidence and reviewer rationale
  out of activation-time instructions.

For the full checklist, use [validation-checklist.md](references/validation-checklist.md). This
skill demonstrates the maintenance-record subset with [CHANGELOG.md](references/CHANGELOG.md),
[evaluation-notes.md](references/evaluation-notes.md),
[rejected-edits.md](references/rejected-edits.md), and
[decision-records.md](references/decision-records.md). Its [evaluation cases](evals/evals.json)
cover creation, review, product compatibility, and bounded edits. Load them only to run or grade
this skill's tests.

## Creation Workflow

Follow this workflow unless the task is narrowly scoped enough to skip parts of it.

### Step 1: Clarify the Target

Identify the required artifacts and deployments as described in Choosing the Scope.

### Step 2: Collect Concrete Use Cases

Gather real user requests that should trigger the skill, and near-miss requests that should not. Ask
what a user would actually say and where the boundary against adjacent skills falls.

Ground the content in real expertise rather than general knowledge: extract the pattern from a task
actually completed with an agent, or synthesize it from project artifacts such as runbooks, schemas,
review comments, and past failures. Skills written from general knowledge alone produce vague
procedures.

### Step 3: Plan Reusable Resources

For each representative task, determine the core workflow, identify repeated or fragile operations,
and decide whether they belong in `scripts/`, `references/`, `assets/`, or another clearly justified
directory.

### Step 4: Create the Baseline Skill

Start with standard fields in `SKILL.md` and add only resources needed for the task. If the user
names a client without requesting a specific feature, deliver one portable skill and check its
compatibility with that client.

### Step 5: Isolate Explicitly Requested Extensions

The user can request a behavior without naming its implementation. For example, a request to disable
automatic invocation explicitly asks for that behavior. Verify the target supports it before adding
the necessary fields, files or syntax. Deliver only the requested variant. When both versions are
requested, share the workflow and keep extensions out of the portable copy.

### Step 6: Validate and Test

1. Check format and field semantics for the requested target.
2. Verify installation, invocation, resource access, and permissions for each deployment.
3. Run representative tasks and inspect the results. For updates, apply the review criteria above.

### Step 7: Iterate

Update the skill after real use: strengthen or narrow the description, move long detail into
references, add scripts for repeated work, remove dead files and unused directories, delete
instructions that changed nothing, and preserve evidence for accepted and rejected changes.

## Evaluation and Iteration

Seeing a skill trigger tells you the agent found it, not that it helped. Measure triggering and
output quality separately, and always against a baseline.

1. Collect realistic prompts, including near-miss prompts that should *not* trigger the skill
2. Run each prompt with the skill and again without it, or against the previous version, starting
   from a clean context every time
3. Record pass rate together with token count and duration for both sides
4. Require preserved checks and either better quality at justified cost or equal quality at lower
   cost
5. Feed failed checks, reviewer notes, and execution traces into the next bounded revision

Until step 4 passes, label the candidate `provisional`; syntax validation alone does not change that
state to `accepted`.

Context left over from authoring a skill hides gaps in the written instructions. Evaluate in a fresh
session or subagent with minimal leaked context: pass the skill and a user-like request, do not tell
the evaluator which problem is suspected, and tighten the skill if success depended on hidden hints.

Use traces to distinguish missing instructions from hidden listings, denied permissions, competing
instructions, and lost context. Test narrower wording or deletion when checks repeat unnecessarily.

For test-case format, assertions, grading, benchmarks, and description trigger evaluation, see
[evaluation-workflow.md](references/evaluation-workflow.md).

## Completion

Report the format checks, observed client behavior, and task results separately. For a portable
deliverable, verify the standard fields and run the reference validator. For a product-only skill,
explain any expected validator differences and verify the extensions in that product. Confirm that
referenced files exist and necessary scripts work. State which checks remain unverified and why.

When an update needs a comparison, include the following in the answer.

- **Plan.** Even if no runs exist, state what to record for each version on every run. Count checks
  passed out of those assessed, read total tokens from the usage log and measure elapsed time.
- **Results.** For completed runs, report those three values for both versions with units. Mark
  missing measurements as unknown, explain why and omit unsupported differences. If a decision
  depends on a missing value, keep the change provisional and say how to obtain it.

For updates, record the evidence supporting `provisional`, `accepted`, or `rejected` for each claim.
Use [validation-checklist.md](references/validation-checklist.md) for the final review.
