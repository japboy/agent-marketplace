# Changelog

This file is the high-level chronological index of changes to the `agent-skill-authoring` skill.
Each entry states whether it is provisional, accepted, or rejected. It is a record, not runtime
instruction for creating or updating skills.

Use this file to answer "what changed and when?" Keep evidence, rationale, and rejected alternatives
in the detailed record files linked from each entry.

## 2026-12-27 — workflow-tooling 0.2.0

Status: **Accepted for portable authoring and validation. Broader quality, selection and cost
effects remain provisional.**

- Default to a [portable skill](decision-records.md#2026-12-27-default-to-portable-delivery) even
  when the user names a client. Add extensions only for explicitly requested behavior and preserve
  intentional features during updates.
- Check discovery, invocation and resource access against the
  [target deployment](REFERENCE.md#optional-client-guidance). Keep
  [current model guidance](REFERENCE.md#current-model-guides) separate from
  [historical sources](decision-records.md#2026-12-27-retire-older-model-guides-from-the-current-reference).
- Use the
  [pinned upstream validator](decision-records.md#2026-12-27-pin-the-official-reference-validator)
  for both project and standalone validation.
- Pair each [success criterion](evaluation-notes.md#2026-12-27-observable-success-criteria) with a
  check and evidence. Separate the measurements to collect from the results available for each
  version and explain any gaps.
- Choose [evidence for each claim](decision-records.md#2026-12-27-choose-evidence-for-each-claim).
  Separate required checks, qualitative review and measurements in the
  [comparison](evaluation-notes.md#2026-12-27-evidence-for-each-claim).
- [Review by purpose](evaluation-notes.md#2026-12-27-review-by-purpose) with the same criteria for
  both snapshots. Test generated skills on separate inputs and keep written judgments independent of
  objective checks.
- Expanded the [evaluation suite](../evals/evals.json) from 3 to 28 cases. The
  [comparison index](evaluation-notes.md#workflow-tooling-020-comparisons) identifies the snapshots,
  results and limitations for each run.

## 2026-11-18

Status: **Accepted for source-backed corrections. Provisional for broader behavioral effects.**

- Aligned the portable format, authoring recommendations, and product behavior with current Agent
  Skills, Codex, and Claude Code sources.
- Added current model and harness guidance to the reference map. Made verification evidence, task
  completion, and blockers explicit in the shared authoring guidance.
- Compared the previous and candidate skill on the three existing cases. Both passed all 15
  assertions. The candidate passed the supplemental standards check for description quality.
  - Evidence:
    [2026-11-18 Standards and Completion Review](evaluation-notes.md#2026-11-18-standards-and-completion-review)

## 2026-07-31

Status: **Accepted for packaging and portability; no behavioral improvement claimed.** The change
preserves the runtime workflow while removing assumptions about the repository from which the skill
is installed.

- Moved the canonical skill into the `workflow-tooling` Plugin at
  `.agents/plugins/workflow-tooling/skills/agent-skill-authoring`.
- Kept the standard-optional `license` field absent while the repository-wide licensing decision
  remains undecided.
  - Evidence:
    [2026-07-31 LicenseUndecided Metadata Validation](evaluation-notes.md#2026-07-31-licenseundecided-metadata-validation)
- Reworded Skill Creator helper discovery to use a product-provided helper when available and the
  existing portable fallback otherwise.
- Paths under `common/.agents/skills/` and user-level symlink arrangements in earlier records remain
  historical evidence; they are not current runtime instructions.
  - Decision:
    [Keep Installed Skills Independent of Authoring Location](decision-records.md#2026-07-31-keep-installed-skills-independent-of-authoring-location)
  - Evidence:
    [2026-07-31 Marketplace Migration Validation](evaluation-notes.md#2026-07-31-marketplace-migration-validation)

## 2026-07-25

Status: **Provisional**. Syntax and source cross-checks passed, but the recorded
previous-version/candidate comparison did not complete. Do not infer a measured behavior improvement
from these entries.

- Added Agent Skills standard-site authoring and evaluation guidance as source layer 2, demoted
  SkillOpt to supplementary rationale, and renamed the review section to `Update Review`.
  - Decision:
    [Treat Standard-Site Authoring Guidance as Its Own Source Layer](decision-records.md#2026-07-25-treat-standard-site-authoring-guidance-as-its-own-source-layer)
  - Evidence:
    [2026-07-25 Context-Engineering Review](evaluation-notes.md#2026-07-25-context-engineering-review)
- Added an `Instruction Calibration` block to the shared practices: delete instructions the agent
  already follows, state success criteria and stopping conditions, reserve absolute language for
  invariants, separate exhaustive generation from filtering, state output length and update cadence,
  and watch for over-constraint.
  - Decision:
    [Keep Model-Specific Prompting Guidance Out of Runtime Rules](decision-records.md#2026-07-25-keep-model-specific-prompting-guidance-out-of-runtime-rules)
  - Rejected alternative:
    [Encoding Claude Opus 5 or GPT-5.6 Sol specifics as runtime rules](rejected-edits.md#encoding-claude-opus-5-or-gpt-56-sol-specifics-as-runtime-rules)
- Documented that skill-listing budgets are shared across all installed skills, with the Codex and
  Claude Code figures in their product sections, and added Claude Code post-compaction re-attachment
  limits.
- Added `evals/`-based evaluation and description trigger tuning, plus a cost accounting axis to the
  update review.
- Added [instruction-patterns.md](instruction-patterns.md) and
  [evaluation-workflow.md](evaluation-workflow.md); compressed `SKILL.md` by a comparable number of
  lines to stay under the 500-line recommendation.
  - Decision:
    [Move Instruction Patterns and Evaluation Procedure to `references/`](decision-records.md#2026-07-25-move-instruction-patterns-and-evaluation-procedure-to-references)
  - Rejected alternative:
    [Keeping the full standard field list in both `SKILL.md` and `REFERENCE.md`](rejected-edits.md#keeping-the-full-standard-field-list-in-both-skillmd-and-referencemd)
- Updated the Codex documentation URL to `learn.chatgpt.com/docs/build-skills` after the previous
  `developers.openai.com` paths began issuing permanent redirects.
- Corrected this repository's documented Codex helper entrypoint to
  `~/.agents/skills/.system/skill-creator/` and retained target validation plus the portable
  fallback for unresolved helper symlinks.

## 2026-05-30

Status: **Provisional for behavioral effects**. Syntax and source-structure checks passed, but no
trigger-rate or previous-version/output-quality comparison was recorded; no measured behavior
improvement is claimed.

- Separated Agent Skills standard rules, Codex-specific practices, Claude Code-specific practices,
  and SkillOpt-informed review criteria.
  - Decision:
    [Keep Standard, Product, and Review Layers Separate](decision-records.md#2026-05-30-keep-standard-product-and-review-layers-separate)
  - Evidence: [2026-05-30 Validation](evaluation-notes.md#2026-05-30-validation)
- Originally used the third-party PyPI entry point. The
  [official Git pin](decision-records.md#2026-12-27-pin-the-official-reference-validator) supersedes
  this guidance.
  - Decision:
    [Prefer `uvx --from skills-ref agentskills`](decision-records.md#2026-05-30-prefer-uvx---from-skills-ref-agentskills)
  - Rejected alternative:
    [Using `skills-ref validate` as the primary command](rejected-edits.md#using-skills-ref-validate-as-the-primary-command)
- Added SkillOpt-informed record/runtime separation guidance and reorganized this skill as the
  reference implementation for that record layout.
  - Decision:
    [Store Maintenance Records Under `references/`](decision-records.md#2026-05-30-store-maintenance-records-under-references)
  - Rejected alternative:
    [Shipping chronological history in `SKILL.md`](rejected-edits.md#shipping-chronological-history-in-skillmd)
