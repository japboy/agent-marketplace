# References

## Source Hierarchy

Use sources in this order when authoring or reviewing skills:

1. **Agent Skills specification** for portable format and validation rules
2. **Agent Skills standard-site authoring and evaluation guidance** for recommended authoring,
   description-optimization, and evaluation practice
3. **Product-specific documentation**
4. **Product-maintained example repositories**
5. **Research sources** for additional evaluation and iteration rationale

Use the shared specification to assess portable compliance. Use product documentation to explain
behavior in the target product. The standard-site guides describe recommended authoring and
evaluation practices. Research papers can provide additional evidence for those practices.

## Standard Agent Skills Sources

These are the baseline references for any portable skill:

- [Agent Skills Specification](https://agentskills.io/specification) - authoritative shared format
  and validation rules
- [Agent Skills overview](https://agentskills.io/home) - concept overview
- [How to add skills support to your agent](https://agentskills.io/client-implementation/adding-skills-support) -
  client-side integration guidance
- [skills-ref Library](https://github.com/agentskills/agentskills/tree/83021e2be457a9b6679148719c1f6074f0ad975e/skills-ref) -
  reference validator and prompt-generation tooling
- [Agent Skills spec source](https://github.com/agentskills/agentskills/blob/main/docs/specification.mdx) -
  canonical source text for the public spec

### Standard-Site Authoring and Evaluation Guidance

The standard site publishes authoring guidance alongside the specification. These pages are the
primary source for recommended practice, above product documentation and research sources:

- [Quickstart](https://agentskills.io/skill-creation/quickstart) - creating a first skill
- [Best practices for skill creators](https://agentskills.io/skill-creation/best-practices) -
  sourcing skill content from real expertise, spending context wisely, calibrating control, and
  reusable instruction patterns
- [Optimizing skill descriptions](https://agentskills.io/skill-creation/optimizing-descriptions) -
  trigger evaluation, train/validation splits, and description revision
- [Using scripts](https://agentskills.io/skill-creation/using-scripts) - bundling and running
  executable scripts
- [Evaluating skill output quality](https://agentskills.io/skill-creation/evaluating-skills) -
  eval-driven iteration, assertions, grading, and cost/benefit benchmarks

Condensed procedures derived from these pages live in
[instruction-patterns.md](instruction-patterns.md) and
[evaluation-workflow.md](evaluation-workflow.md).

## `skills-ref` Installation and Execution

Use the
[official checkout](https://github.com/agentskills/agentskills/blob/83021e2be457a9b6679148719c1f6074f0ad975e/skills-ref/pyproject.toml)
with Python 3.11 or later. The
[project contributor confirmed](https://github.com/agentskills/agentskills/issues/355#issuecomment-4491558545)
that a third party published the package of the same name on PyPI.

For standalone validation, run the pinned source directly.

```bash
uvx --from 'git+https://github.com/agentskills/agentskills.git@83021e2be457a9b6679148719c1f6074f0ad975e#subdirectory=skills-ref' skills-ref validate ./skill-name
```

In a project that locks this Git revision, use its lockfile.

```bash
uv run --locked skills-ref validate ./skill-name
```

Record the source revision with the result. The
[validator](https://github.com/agentskills/agentskills/blob/83021e2be457a9b6679148719c1f6074f0ad975e/skills-ref/src/skills_ref/validator.py)
checks the field allowlist, NFKC-normalized name and directory match, nonblank description and
length limits. It accepts Unicode alphanumeric characters. The
[parser](https://github.com/agentskills/agentskills/blob/83021e2be457a9b6679148719c1f6074f0ad975e/skills-ref/src/skills_ref/parser.py)
also accepts lowercase `skill.md` and converts metadata map entries to strings. Check the exact
`SKILL.md` filename, nonempty `compatibility` when present, original `metadata` string map and
`allowed-tools` syntax separately. Validate the portable directory separately from client variants.
Test resource access, selection and output quality in the target client.

## Optional Client Guidance

Default to a portable skill that follows the Agent Skills specification. A named client or
deployment target guides compatibility checks only. Add client-specific fields, files, syntax or
behavior only when the user explicitly requests them. If they request both variants, keep extensions
in the client variant and test each separately.

Consult only the sections relevant to the requested deployment. These examples cover
[ChatGPT and Codex](#chatgpt-and-codex), [Claude Code](#claude-code) and
[Gemini Apps and Google Antigravity](#gemini-apps-and-google-antigravity). For any other client,
check its current documentation and implementation for discovery, invocation, permissions, resources
and packaging. Test the delivered skill in the intended environment and record any behavior you
could not verify.

### Client Validation Helpers

The
[OpenAI helper](https://github.com/openai/codex/blob/main/codex-rs/skills/src/assets/samples/skill-creator/scripts/quick_validate.py)
and
[Anthropic helper](https://github.com/anthropics/skills/blob/main/skills/skill-creator/scripts/quick_validate.py)
use ASCII name patterns. The OpenAI helper's allowlist also omits `compatibility`. Check the
installed helper before attributing a rejection to the standard. Lowercase ASCII letters, digits and
hyphens are a conservative choice across these helpers.

### ChatGPT and Codex

[Build skills](https://learn.chatgpt.com/docs/build-skills) covers both ChatGPT and Codex. See
[OpenAI Plugins](https://github.com/openai/plugins) for distribution examples.

- In
  [Codex CLI 0.176.0 and later](https://learn.chatgpt.com/docs/build-skills#skill-descriptions-in-codex-cli),
  the model's initial list defaults to names and locations. The
  [feature default](https://github.com/openai/codex/blob/rust-v0.176.0/codex-rs/features/src/lib.rs#L2296-L2301)
  changes the
  [selection instructions](https://github.com/openai/codex/blob/rust-v0.176.0/codex-rs/ext/skills/src/catalog_prompt.rs#L78-L95)
  to use names. Test whether the name communicates the task alongside competing skills.
- CLI 0.175.0 included descriptions by default. To test that setting on 0.176.0, set
  `omit_skill_descriptions = false` under `[features]` and restart. Record the visible listing.
  [Some render modes](https://github.com/openai/codex/blob/rust-v0.176.0/codex-rs/ext/skills/src/render.rs#L77-L89)
  prefer a short description when descriptions are enabled.
- The
  [initial list budget](https://learn.chatgpt.com/docs/build-skills#context-budget-for-the-initial-skill-list)
  covers names, locations and any included descriptions. The default is 2% of the context window, or
  8,000 characters if unknown. `skills.max_context_tokens` allows up to 10,000 tokens. Overflow
  shortens included descriptions first and can omit entries. This budget ends at selection.
- Use `$` in Codex CLI or the IDE extension and `@` in ChatGPT for explicit selection. Distinguish
  local Codex discovery under `.agents/skills` from plugin distribution and
  [ChatGPT workspace installation, upload scans and admin controls](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).
  Test the installed plugin if users receive one. Check availability before scoring a missed
  selection.
- For [local discovery](https://learn.chatgpt.com/docs/build-skills#where-to-save-skills), Codex
  checks `.agents/skills` from the working directory up to the repository root,
  `$HOME/.agents/skills`, `/etc/codex/skills` and bundled skills. Check symlink targets, disabled
  entries in `[[skills.config]]` and the active listing before changing wording.

#### OpenAI Metadata

[OpenAI metadata](https://learn.chatgpt.com/docs/build-skills#optional-metadata) in
`agents/openai.yaml` is optional. It describes ChatGPT desktop UI fields, Codex invocation policy
and tool dependencies.

Representative structure:

```text
skill-name/
|-- SKILL.md
`-- agents/
    `-- openai.yaml
```

Representative Codex fields:

```yaml
interface:
  display_name: "Optional user-facing name"
  short_description: "Optional user-facing description"
  icon_small: "./assets/small-logo.svg"
  icon_large: "./assets/large-logo.png"
  brand_color: "#3B82F6"
  default_prompt: "Optional surrounding prompt to use the skill with"

policy:
  allow_implicit_invocation: false

dependencies:
  tools:
    - type: "mcp"
      value: "openaiDeveloperDocs"
      description: "OpenAI Docs MCP server"
      transport: "streamable_http"
      url: "https://developers.openai.com/mcp"
```

The file is an optional OpenAI extension. In Codex, `allow_implicit_invocation` defaults to `true`;
setting it to `false` blocks implicit matching while preserving explicit `$skill` invocation.

Generate this file only for explicitly requested OpenAI features. Keep `default_prompt` short and
aligned with the intended invocation. Edit existing files directly to preserve unrelated interface
values, invocation policy and tool dependencies. The bundled
[generator writes the whole file](https://github.com/openai/codex/blob/rust-v0.169.1/codex-rs/skills/src/assets/samples/skill-creator/scripts/generate_openai_yaml.py#L169-L191).

#### Bundled Codex Helpers

For explicitly requested Codex features, use the built-in
[`$skill-creator`](https://learn.chatgpt.com/docs/build-skills#create-a-skill) or its helpers. The
[Codex CLI implementation](https://github.com/openai/codex/blob/rust-v0.169.1/codex-rs/skills/src/lib.rs#L58-L85)
places the bundled skill under:

```text
${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-creator/
```

When these paths resolve to regular readable files, useful files are:

- `scripts/init_skill.py`
- `scripts/generate_openai_yaml.py`
- `scripts/quick_validate.py`
- `references/openai_yaml.md`

Check helper output for unrequested extensions before delivery. If the helpers are unavailable, use
the standard authoring workflow and verify any requested extensions separately.

### Claude Code

Use these for Claude Code-specific behavior:

- [Claude Code skills docs](https://code.claude.com/docs/en/skills) - browser documentation
- [Claude Code skills Markdown](https://code.claude.com/docs/en/skills.md) - same documentation in
  Markdown form
- [Claude Code docs index](https://code.claude.com/docs/llms.txt) - official index for current
  Claude Code docs
- [Anthropic skills repository](https://github.com/anthropics/skills) - Anthropic-maintained skill
  examples
- [Claude Code plugin-dev skills](https://github.com/anthropics/claude-code/tree/main/plugins/plugin-dev/skills) -
  plugin-oriented implementation examples
- [Test plugins with evals](https://code.claude.com/docs/en/plugin-evals) - optional Claude Code
  plugin-level evaluation with an isolated no-plugin baseline

Check where the skill comes from and how the user invokes it:

- [Local and plugin skills](https://code.claude.com/docs/en/skills#where-skills-live) support Claude
  Code extensions. Check reserved names, collisions and plugin namespaces. For
  [direct invocation](https://code.claude.com/docs/en/skills#where-you-write-the-skills-name), start
  with `/name`. After plain text, a standalone `/name` permits invocation for that message without
  forcing it.
  [Invocation controls](https://code.claude.com/docs/en/skills#control-who-invokes-a-skill)
  distinguish manual use (`disable-model-invocation: true`) from model-only use (`user-invocable:
  false`). Check effective settings and visibility as well.
- [Synced skills](https://code.claude.com/docs/en/skills#skills-synced-from-claudeai) download from
  claude.ai. Edit the account copy. Confirm sync in `/skills` before testing. Cowork and cloud
  sessions cannot read your machine's personal skill directory. Desktop Cowork replaces injected
  commands with placeholders. Terminal and cloud execution depends on permissions and settings.
- [MCP skills](https://code.claude.com/docs/en/skills#skills-from-mcp-servers) require the server to
  expose supporting files as MCP resources. Verify each resource can be read. Claude Code ignores
  tool permission fields, hooks, model and effort overrides, fork settings, shell injection and `@`
  file references there. Verify access through the server and session policies.

#### Listing and Compaction

- Once a skill loads, its body stays in context across turns, so every line is a recurring token
  cost
- The startup skill listing budget scales at 1% of the model's context window, configurable with the
  `skillListingBudgetFraction` setting or the `SLASH_COMMAND_TOOL_CHAR_BUDGET` environment variable
- When the listing overflows, Claude Code drops descriptions starting with the least-invoked skills,
  so frequently used skills keep their full text
- Each listing entry's combined `description` and `when_to_use` text defaults to a 1,536-character
  limit, configurable with `skillListingMaxDescChars`
- For supported non-plugin skills, `"name-only"` in `skillOverrides` frees listing budget
- `/doctor` estimates the listing's context cost and its biggest contributors
- After auto-compaction, Claude Code re-attaches the most recent invocation of each skill, keeping
  only the **first 5,000 tokens** of each, within a **combined 25,000-token** budget filled from the
  most recently invoked skill. Older skills can be dropped entirely. Put durable rules first.

#### Frontmatter and Command Names

- Local Claude Code skills accept optional frontmatter and recommend `description`. Portable skills
  require both `name` and `description`.
- For personal and project skill directories, frontmatter `name` sets the command name when
  available, and the directory name still invokes the skill. For plugins, `name` sets the last
  segment within the plugin namespace. See
  [command naming by location](https://code.claude.com/docs/en/skills#how-a-skill-gets-its-command-name)
  for defaults and collision handling.
- Claude Code accepts its own frontmatter extensions. Uploads to claude.ai and the Skills API accept
  the six standard fields. See
  [frontmatter compatibility](https://code.claude.com/docs/en/skills#using-skill-frontmatter-outside-claude-code).

#### Local and Plugin Features

- Check personal `~/.claude/skills/`, project `.claude/skills/`, `<plugin>/skills/` and managed
  locations. Files under `.claude/commands/` can also provide commands.
- For workflows with side effects, check whether automatic invocation is appropriate. Under
  [Claude Code's permission rules](https://code.claude.com/docs/en/skills#pre-approve-tools-for-a-skill),
  `allowed-tools` pre-approves matching calls for the invoking turn. Other tools remain subject to
  policy. Check `disallowed-tools` separately. Use a space-separated string for the
  [standard format](https://agentskills.io/specification#allowed-tools-field).
- [Dynamic context injection](https://code.claude.com/docs/en/skills#inject-dynamic-context) runs
  `` !`command` `` and ` ```! ` fenced commands before Claude receives the skill. Keep commands
  deterministic, verify any `${CLAUDE_SKILL_DIR}` references and check whether the session permits
  shell execution.
- Check that a task using `context: fork` can run without the main conversation history. The
  subagent receives the skill as its prompt. It runs in the background by default. Use `background:
  false` when the result is needed in the same turn or the task requires a tool unavailable in the
  background. See the
  [fork documentation](https://code.claude.com/docs/en/skills#run-skills-in-a-subagent) for
  exceptions, including non-interactive runs.
- A [model override](https://code.claude.com/docs/en/skills#frontmatter-reference) can apply to a
  slash command or a forked agent. Automatic invocation in the main conversation keeps the session
  model. Verify the effective model and effort before comparing results. Check arguments, hooks and
  path filters when the workflow depends on them.

### Gemini Apps and Google Antigravity

- [Gemini Apps import](https://support.google.com/gemini/answer/18977944?hl=en) takes one skill at a
  time. Upload `SKILL.md` alone or place it at the root of a folder or ZIP. Check supported file
  types, count and sizes in a separate upload copy. Python files are supported, but scripts
  requiring internet access or external API calls are blocked at runtime. Supply data as input or
  retrieve it in an authorized environment that supports the request. Report unmet dependencies.
- [Antigravity skills](https://antigravity.google/docs/skills/) use names and descriptions for
  discovery. The client accepts an omitted name and requires a description. Keep both for portable
  skills. `disable-slash-command: true` disables manual invocation while retaining automatic use.
  Check the workspace's `.agents/skills` and test automatic selection and slash invocation
  separately in the intended local or remote deployment. Test long skills against the client’s
  separate per-read, preloaded body and shared listing budgets.

## Research and Evaluation Sources

Use research sources to improve review discipline, not to define syntax.

The standard site now publishes the primary evaluation procedure; see
[evaluation-workflow.md](evaluation-workflow.md). SkillOpt remains useful as supplementary rationale
for *why* that discipline works, and it supplies vocabulary the standard pages do not, such as
rejected-edit buffers and optimizer/runtime separation. It is no longer the primary source for how
to evaluate a skill.

- [SkillOpt: Executive Strategy for Self-Evolving Agent Skills](https://arxiv.org/html/2605.23904v2) -
  arXiv HTML for the May 25, 2026 v2 paper
- [SkillOpt source package](https://arxiv.org/e-print/2605.23904v2) - official arXiv source used to
  verify method and appendix details

SkillOpt-backed evaluation concepts:

- skills are an external text state for a fixed target model and execution harness
- scored rollouts provide evidence for edits
- success and failure trajectories should be analyzed separately before merging candidate edits
- edits should be bounded add/delete/replace changes rather than uncontrolled rewrites
- candidate skills should pass a validation gate before acceptance
- rejected edits are useful negative feedback and should remain traceable
- durable optimizer/reviewer guidance should stay separate from deployed runtime instructions unless
  it is useful to the target model
- final skills should remain compact, inspectable, procedural, and generalizable rather than
  instance-specific
- transfer should be evaluated explicitly when portability across models, harnesses, or products is
  claimed

## Model and Harness Guidance Sources

Vendor prompting guides describe how a *specific* model behaves. Treat them as fixed-target
evidence, not as portable Agent Skills rules. Use them to explain why a shared authoring practice
exists, and record the target model when citing one.

### Current Model Guides

Reviewed December 27, 2026. Record the actual model and settings for each run.

- [GPT-6.3 Astra](https://learn.chatgpt.com/docs/whats-new/gpt-63-astra) is available across
  ChatGPT, Codex and the API. The
  [API migration guide](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.3-astra#prompting-best-practices)
  recommends removing broad instructions one at a time on identical tasks at production reasoning
  settings. Distinguish a change of approach within scope from substituting a different deliverable,
  which requires checking with the user.
- [Claude Opus 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6)
  and
  [Sonnet 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-6)
  in API applications. Recalibrate effort after migration. Track verification at lower effort and
  repeated searches on long tasks. Compare settings separately from text edits.
- [Gemini API models](https://ai.google.dev/gemini-api/docs/models) include Carbon
  (`gemini-4-carbon`), Neon (`gemini-4-neon`) and Helium (`gemini-helium`). Their
  [thinking settings](https://ai.google.dev/gemini-api/docs/thinking) differ. Carbon defaults to
  medium, Neon and Helium to high. Record the effective level and compare each model against its own
  baseline. See [prompting strategies](https://ai.google.dev/gemini-api/docs/prompting-strategies)
  for placement of critical constraints and output requirements.

For general Claude guidance, see
[Claude prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices).

### Migration Checks

Record the requested identifier and the effective model separately. If the provider routes a request
to another model, as in the
[Gemini API routing change](https://aistudio.google.com/docs/changelog#12-15-2026), verify the route
from run metadata or provider documentation. Mark the effective model unknown if the evidence is
inconclusive. Rerun the unchanged skill on the new target before comparing edits. Hold the tasks,
effort, tools and evaluator fixed for that comparison.

Keep observable outcomes, constraints and completion checks in the skill. Test whether repeated
reminders still help on the target. Keep effort settings and client-specific behavior scoped to the
deployment.

For a migration or audit, consult the
[design history](decision-records.md#2026-12-27-retire-older-model-guides-from-the-current-reference)
for the rationale and original sources. Use [evaluation notes](evaluation-notes.md) for the model,
settings and measured results of a particular run.

## Standard Baseline Summary

### Required Files

```text
skill-name/
`-- SKILL.md
```

### Common Optional Directories

```text
skill-name/
|-- scripts/
|-- references/
|-- assets/
`-- ...
```

The spec explicitly allows additional files or directories beyond the common ones above.

### Frontmatter Fields

Required:

- `name`
- `description`

Optional standard fields:

- `license`
- `compatibility`
- `metadata`
- `allowed-tools`

### Validation Rules

`name`

- 1-64 characters
- lowercase Unicode letters, digits, and hyphens
- no leading hyphen
- no trailing hyphen
- no consecutive hyphens
- must match the parent directory name

`description`

- 1-1024 characters
- should explain what the skill does and when to use it, as assessed during content review
- should include specific keywords that help agents identify relevant tasks

`compatibility`

- 1-500 characters if present
- should be included only when the skill has specific environment requirements

`metadata`

- mapping from string keys to string values
- use reasonably unique key names to avoid accidental conflicts

`allowed-tools`

- space-separated string in the standard
- experimental; support varies by client

### Progressive Disclosure

The Agent Skills spec describes progressive disclosure in three layers:

1. metadata for discovery: `name` and `description` (actual initial listings vary by client)
2. `SKILL.md` instructions loaded when the skill is activated
3. bundled resources loaded only when required

Spec recommendations include keeping `SKILL.md` instructions under 5,000 tokens and the main
`SKILL.md` under 500 lines, moving detail into supporting files, and using relative paths from the
skill root.

## Shared Practices

- Choose a task-specific `name` and describe when to use or skip the skill in `description`
- Check which of those fields the target can see, including when the listing exceeds its budget
- Keep `SKILL.md` focused on the core workflow
- Put the rules that must survive a long session near the top of `SKILL.md`
- Remove repeated instructions for behavior the target agent already performs reliably
- State observable success criteria, the check that exercises them, and the conditions that end or
  block the task
- Reserve absolute language for genuine invariants and explain the reason behind flexible rules
- For high-recall reviews, test collecting candidates before filtering by severity
- State output length and progress-update cadence explicitly for skills that produce documents or
  run long workflows
- Use progressive disclosure
- Move detailed material into `references/`
- Put deterministic helpers in `scripts/`
- Put templates and output resources in `assets/`
- Link supporting files directly from `SKILL.md`
- Validate referenced files and executable scripts, not just frontmatter
- For scripts that read or write files, keep path inputs finite: use skill-root-relative bundled
  resources, derive explicit repo/workspace roots, prefer fixed repo-local scratch paths, reject
  absolute or traversal paths, and verify resolved paths stay inside the intended base before
  filesystem access
- For updates, require evidence, bounded edits, validation, and traceability

These are useful practices, not specification requirements unless the standard states them directly.

## Update Review Model

Use this model when evaluating a proposed skill update. It combines the standard-site evaluation
procedure in [evaluation-workflow.md](evaluation-workflow.md) with SkillOpt's review vocabulary:

1. **Fixed target**: Identify the target model/product/harness and evaluator. Do not attribute gains
   to a skill if those variables also changed.
2. **Evidence**: Collect representative successes, failures, traces, prompts, outputs, or verifier
   results.
3. **Pattern extraction**: Prefer recurring patterns over single examples. Separate failure repairs
   from success reinforcements.
4. **Bounded edits**: Use small add/delete/replace changes with explicit scope. Avoid broad rewrites
   unless the existing skill is structurally unsalvageable.
5. **Validation gate**: Compare previous and candidate skills on held-out or at least representative
   prompts before accepting behavior-changing edits, from a clean context each run. Record token
   count and duration alongside quality, and weigh the gain against the added cost rather than
   treating cost as neutral.
6. **Rejected-edit memory**: Record rejected changes and the reason or evidence against them.
7. **Compactness**: Keep the deployed skill auditable; move rationale and bulky evidence out of
   runtime instructions.
8. **Generalization**: Encode procedural knowledge, not one-off answers or benchmark-specific
   artifacts.
9. **Transfer**: If a skill claims portability, test or document each intended product/harness.
10. **Separation**: Keep reviewer/optimizer guidance separate from target-agent runtime instructions
    unless it is useful during task execution.

### Recommended Record Layout

SkillOpt does not prescribe a `CHANGELOG.md` convention, but it does separate the compact deployed
skill from optimizer-side state, rejected-edit buffers, and edit trace reports. In Agent Skills
terms, that maps best to keeping runtime rules in `SKILL.md` and maintenance records in
`references/`.

Recommended structure:

```text
skill-name/
|-- SKILL.md
|-- evals/
|   `-- evals.json
`-- references/
    |-- CHANGELOG.md
    |-- evaluation-notes.md
    |-- rejected-edits.md
    `-- decision-records.md
```

The standard-site evaluation guidance uses `evals/evals.json` as its test-case layout. This is
authoring guidance, not an Agent Skills specification requirement. Eval *results* belong in a
workspace directory outside the skill, so they never enter the skill's activation context.

Use these files as follows:

- `SKILL.md`: current runtime instructions; mark an unevaluated behavior-changing candidate
  `provisional` in maintenance records
- `references/CHANGELOG.md`: high-level chronological index with explicit `provisional`, `accepted`,
  or `rejected` state and links to detailed records
- `references/evaluation-notes.md`: prompts, fixtures, scores, reviewer judgments, and
  validation-gate evidence
- `references/rejected-edits.md`: rejected candidate edits, score drops, and reasons to avoid
  repeating them
- `references/decision-records.md`: durable maintenance decisions that explain why the skill is
  shaped a certain way, but are not task-time instructions

This skill includes test cases in [evals/evals.json](../evals/evals.json). Use
[evaluation-notes.md](evaluation-notes.md) to see which comparisons were run and what they
establish. [CHANGELOG.md](CHANGELOG.md) indexes the maintenance records.

Ordinarily promote a note from `references/` into `SKILL.md` only when it has become a validated,
reusable procedure, tool policy, applicability condition, output constraint, or failure-avoidance
rule. If an immediate local correction must ship before comparative evaluation, record it as
provisional and do not claim improvement. Do not copy time-ordered history into `SKILL.md` merely to
preserve context.

If `SKILL.md` links these files, label them as update/audit references so an agent does not treat
them as required task instructions:

```markdown
## Maintenance References

For skill updates or audits only, see:

- [CHANGELOG.md](references/CHANGELOG.md)
- [evaluation-notes.md](references/evaluation-notes.md)
- [rejected-edits.md](references/rejected-edits.md)
```

## Common Mistakes

1. Requiring `agents/openai.yaml` for portability. It is optional metadata for ChatGPT and Codex.
2. Treating Claude Code frontmatter extensions as standard instead of Claude Code-specific
3. Treating Claude Code plugin examples as if they define the portable standard
4. Claiming `examples/` is forbidden when the standard allows extra files/directories
5. Treating style preferences such as imperative voice as hard spec rules
6. Omitting metadata required for an explicitly requested client feature
7. Accepting skill edits without evidence, bounded scope, or a validation gate
8. Shipping reviewer-only notes, rejected edits, or benchmark details as runtime instructions
   without a clear task-time purpose
9. Treating chronological change history as runtime procedure instead of maintenance records under
   `references/`
10. Treating a single vendor's model-specific prompting guidance as a portable Agent Skills
    authoring rule
11. Measuring only whether a skill improves quality, without recording the token and time cost it
    adds
12. Adding rules to fix every observed failure until the skill is over-constrained, instead of
    testing whether deleting instructions helps
