# Decision Records

This file records durable maintenance decisions for the `agent-skill-authoring` skill. These
decisions explain why the skill is shaped a certain way, but they are not runtime instructions
unless they are promoted into `SKILL.md`.

## 2026-07-31: Keep Installed Skills Independent of Authoring Location

Decision:

- Keep runtime instructions independent of the repository or dotfiles layout from which the skill
  was authored.
- Resolve an optional Skill Creator helper from a product-provided location when available, and
  retain the portable manual workflow as the fallback.
- Keep previous source paths in dated maintenance records as historical evidence, while identifying
  the Plugin-owned path as canonical in current records.

Rationale:

- A Plugin can be installed into product-managed cache or user-selected locations, so an
  authoring-repository path is not a stable runtime contract.
- Explicit helper discovery plus a documented fallback is deterministic across Codex and Claude Code
  without making either product layout part of the Agent Skills portable format.
- Preserving dated evidence maintains auditability without turning obsolete paths into active
  instructions.

## 2026-05-30: Keep Standard, Product, and Review Layers Separate

Decision:

- Keep Agent Skills standard rules separate from Codex extensions, Claude Code extensions, and
  SkillOpt-informed review practice.

Rationale:

- The Agent Skills specification defines portable structure and validation.
- Codex and Claude Code add product behavior that should not be presented as portable standard
  behavior.
- SkillOpt informs evidence-backed update practice, not file-format syntax.

## 2026-05-30: Store Maintenance Records Under `references/`

Decision:

- Store changelogs, evaluation notes, rejected edits, and durable maintenance decisions under
  `references/`.
- Treat `CHANGELOG.md` as an index of accepted changes, not as the place for detailed evidence,
  rationale, or rejected alternatives.
- Keep `SKILL.md` limited to current runtime instructions and concise navigation to maintenance
  records. If an urgent correction ships before comparative evaluation, mark it provisional and do
  not claim improvement.

Rationale:

- Agent Skills progressive disclosure loads `SKILL.md` on activation, while resources are loaded
  only when needed.
- SkillOpt separates compact deployed skills from optimizer-side state, rejected-edit buffers, and
  edit trace reports.
- A record/runtime boundary keeps the skill inspectable and prevents historical notes from becoming
  accidental task instructions.
- A changelog provides a fast audit entry point while detailed records remain in the files that own
  the evidence, rationale, and negative feedback.

## 2026-05-30: Prefer `uvx --from skills-ref agentskills`

Superseded by [the official validator pin](#2026-12-27-pin-the-official-reference-validator). The
May decision used the PyPI distribution's `agentskills` entry point to avoid a global installation.

## 2026-07-25: Treat Standard-Site Authoring Guidance as Its Own Source Layer

Decision:

- Insert Agent Skills standard-site authoring and evaluation guidance
  (`agentskills.io/skill-creation/*`) as source layer 2, above product documentation and above
  research sources.
- Demote SkillOpt from primary source for evaluation practice to supplementary rationale, and rename
  the `SkillOpt-Informed Review` section to `Update Review`.

Rationale:

- The standard site now publishes `quickstart`, `best-practices`, `optimizing-descriptions`,
  `using-scripts`, and `evaluating-skills`. The skill previously attributed evidence-based iteration
  only to a research paper, which understated the authority of the published procedure and left
  concrete artifacts such as `evals/evals.json` and benchmark deltas undocumented.
- These pages are recommendation, not syntax. They rank above product docs for *practice* but add no
  validation rules, so the layer boundary the skill already enforces still holds.
- SkillOpt retains vocabulary the standard pages do not provide, notably rejected-edit buffers and
  optimizer/runtime separation, so it stays cited.

## 2026-07-25: Keep Model-Specific Prompting Guidance Out of Runtime Rules

Decision:

- Record vendor model-prompting guidance as fixed-target evidence under `references/`, and promote
  into `SKILL.md` only the model-agnostic authoring rule that two or more independent vendors
  document convergently.
- Never write a model name, context window size, API parameter, or recommended effort default into
  `SKILL.md` as an authoring rule.

Rationale:

- A skill that encodes one model's behavior stops being a portable Agent Skill and silently becomes
  a tuning document for that model.
- SkillOpt's fixed-target axis already requires stating the target model and harness for any
  evidence. `references/` is where that statement belongs.
- Convergence across independent vendors is the available signal that an observation reflects
  instruction-following in general rather than one model's quirk.

## 2026-07-25: Move Instruction Patterns and Evaluation Procedure to `references/`

Decision:

- Add `references/instruction-patterns.md` and `references/evaluation-workflow.md`, and keep only
  the decision rules and entry points in `SKILL.md`.

Rationale:

- The new material would have pushed `SKILL.md` to roughly 570 lines, past the 500-line
  specification recommendation.
- Templates, checklists, eval file formats, and benchmark schemas are needed at specific moments,
  not on every activation, which is exactly the case progressive disclosure is designed for.
- Compressing `SKILL.md` by the same amount that was added applied the skill's own new
  over-constraint rule to itself.

## 2026-12-27: Review by Purpose

The [previous comparison](evaluation-notes.md#2026-12-27-evidence-for-each-claim) exposed two
problems. Cases 3, 9 and 21 made routine advice depend on benchmark reporting. Case 26 passed every
check even though the suggested repair assumed what an undocumented link did.

Keep the 27 prompts for continuity. Freeze the [criteria](../evals/evals.json) and
[review questions](../evals/review-guide.md) before a comparison. The six groups organize this suite
by the decisions an author makes. They are local conventions. The
[official evaluation guide](https://agentskills.io/skill-creation/evaluating-skills#writing-assertions)
supports objective assertions alongside human review.

Check the preservation of required behavior directly. For 3, a requested number of fields can
coexist with fewer applicable actions. For 9 and 21, require evidence for claimed savings and test
the underlying task even when there is no efficiency claim. For 26, check the proposed repair as
well as the release decision. For 25 and 27, keep the review in words. Case 28 asks which
conclusions remain possible when only one required measurement is missing.

Record results under the criteria actually applied. Historical scores cannot establish the effect of
changing the criteria. Use the [paired comparison](evaluation-notes.md#2026-12-27-review-by-purpose)
to assess both snapshots on the same basis.

## 2026-12-27: Choose Evidence for Each Claim

The [SkillOpt paper](https://arxiv.org/abs/2605.23904v2) uses improvement on a held-out score to
select edits during optimization. We retired that framework from general authoring guidance. It
remains part of the history of earlier reviews. The
[Agent Skills evaluation guide](https://agentskills.io/skill-creation/evaluating-skills#writing-assertions)
reserves assertions for objective checks and recommends human review for qualities that resist a
pass/fail test.

Use the [evaluation workflow](evaluation-workflow.md#choosing-evidence) to distinguish required
behavior, judgments about usefulness and measured claims. A review can establish which sample gives
clearer directions without timing data. It cannot establish a speedup. A missing required step still
rules out the edit. Keep comparable inputs, independent review and evidence for decisions, including
conflicting results. The review states are local maintenance conventions.

## 2026-12-27: Default to Portable Delivery

A deployment name identifies where to check compatibility. Use the
[Agent Skills specification](https://agentskills.io/specification) for the default artifact even
when the user names a single client. This is an authoring policy. The specification defines the
portable format and leaves delivery choices to authors.

For example, a skill used in Claude Code can have standard frontmatter even when the user requests a
project-local installation. If the user also requests manual invocation only, the
[client's invocation controls](REFERENCE.md#claude-code) become relevant. A request for an outcome
is sufficient. The user does not need to know the configuration key. Preserve intentional behavior
in existing skills and explain any trade-off before changing it.

## 2026-12-27: Separate Skill Selection from Client Guidance

The [specification](https://agentskills.io/specification#progressive-disclosure) assigns different
roles to metadata, instructions and on-demand resources. Describe the task and when to select it in
the metadata. Keep the portable workflow and the conditions for checking a deployment in the body.
Consult [client guidance](REFERENCE.md#optional-client-guidance) for product behavior, with its
sources and limits. The examples are not a list of supported agents.

For an unlisted client, establish what the agent sees before activation and what it can access
afterward. Check each proposed invocation method. A deployment that cannot open references needs a
self-contained copy of essential instructions. Claims about a product still require the appropriate
reference or independent verification.

## 2026-12-27: Pin the Official Reference Validator

Use the
[official source](https://github.com/agentskills/agentskills/blob/83021e2be457a9b6679148719c1f6074f0ad975e/skills-ref/pyproject.toml)
for both standalone and project validation. The
[upstream contributor](https://github.com/agentskills/agentskills/issues/355#issuecomment-4491558545)
confirmed that the PyPI distribution is outside the project’s control. Pinning the commit and
`skills-ref` subdirectory identifies the implementation behind each result. When updating it, review
the validator, update both
[commands and source links](REFERENCE.md#skills-ref-installation-and-execution) and the project pin
together, and rerun validation. Earlier runs retain their original provenance.

## 2026-12-27: Retire Older Model Guides from the Current Reference

Keep [the reference](REFERENCE.md#model-and-harness-guidance-sources) focused on current targets. Do
not automatically retain the previous generation. A release date alone cannot tell authors which
instructions still help on their tasks. Preserve the reasons for authoring decisions here and keep
dated observations and measurements in [evaluation notes](evaluation-notes.md).

The earlier guides informed three decisions.

- **Define completion and authority.** The GPT-6.2 Astra and Sol guides for
  [Codex](https://learn.chatgpt.com/guides/prompting-gpt-6-2-astra) and the
  [API](https://developers.openai.com/api/docs/guides/latest-model?model=gpt-6.2-astra#prompting-best-practices)
  informed how authors describe review criteria, independent work an agent can delegate and
  decisions reserved for the user. The API guide also recommended retesting style and process
  instructions after migration.
- **Retest instructions after migration.**
  [Claude Opus 5.5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5)
  informed how to reassess effort and check for unfinished work before allowing an unattended agent
  to continue for a limited number of turns.
  [Claude Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2)
  suggested testing inherited instructions when an agent stopped early, requested unnecessary
  approvals or delegated excessively. Missing progress updates also warranted checking how the
  client displayed API messages.
- **Keep checks that improve results.**
  [Claude Opus 5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5)
  and [GPT-5.6 Sol](https://developers.openai.com/api/docs/guides/prompt-guidance-gpt-5p6.md)
  supported removing redundant instructions. Reports of skipped checks at lower effort in
  [Sonnet 5.5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-sonnet-5-5#verification-on-coding-tasks)
  and
  [Haiku 5.5](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-haiku-5-5#tell-coding-agents-to-verify-their-changes)
  explained when to name an executable check and ask the agent to report any check it could not run.
