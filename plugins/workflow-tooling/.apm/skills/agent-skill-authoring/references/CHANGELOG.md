# Changelog

This file is the high-level chronological index of changes to the `agent-skill-authoring` skill.
Each entry states whether it is provisional, accepted, or rejected. It is a record, not runtime
instruction for creating or updating skills.

Use this file to answer "what changed and when?" Keep evidence, rationale, and rejected alternatives
in the detailed record files linked from each entry.

## 2026-12-27 Portable delivery by default

Status: **Accepted for scope.**

- Workflow-tooling 0.2.4 treats a named deployment as a compatibility target. Only an explicit
  request for a client feature warrants adding extensions. Preserve existing behavior on updates.
- Added [cases 16–20](../evals/evals.json) and recorded the
  [comparison and limits](evaluation-notes.md#2026-12-27-portable-delivery-by-default).

## 2026-12-27 Model guidance and history

Status: **Accepted for the organization of references. No performance improvement claimed.**

- Workflow-tooling 0.2.3 keeps the
  [current guidance and migration checks](REFERENCE.md#current-model-guides) separate from the
  [rationale and historical sources](decision-records.md#2026-12-27-retire-older-model-guides-from-the-current-reference).
  Existing evaluation settings and observations remain in the dated records.
- Added three [evaluation cases](../evals/evals.json). See the
  [paired results and limitations](evaluation-notes.md#2026-12-27-model-guidance-and-history).

## 2026-12-27 Portable scope

Status: **Accepted for scope and structure. Provisional for broader behavioral claims.**

- Workflow-tooling 0.2.2 describes skill authoring and selection without listing products. The entry
  point explains when to check the deployment and how to handle an unlisted agent.
- Moved client details to [optional guidance](REFERENCE.md#optional-client-guidance). Kept the
  common review and evaluation checks independent of particular clients.
- Added two [cases](../evals/evals.json) and recorded the
  [paired results and targeted retest](evaluation-notes.md#2026-12-27-portable-scope-comparison).

## 2026-12-27 Official validator

Status: **Accepted for the official source and tested tasks.**

- Replaced the independently published PyPI distribution with the
  [pinned upstream validator](decision-records.md#2026-12-27-pin-the-official-reference-validator).
  Use `skills-ref validate` and verify the resolved Git source.
- Added a provenance case and repeated the comparison with the same official CLI for all generated
  skills. See [results and limits](evaluation-notes.md#2026-12-27-official-validator-comparison).

## 2026-12-27

Status: **Accepted for documented corrections and tested tasks. Provisional for automatic selection
and other deployments.**

- Updated selection guidance for name-only listings and separated portable validation from client
  checks. Covered ChatGPT, Codex, Claude Code delivery methods, Gemini Apps and Antigravity.
- Updated model references, added six regression cases and checked two revisions after observing
  missing validation prompts and vague review advice.
- [Comparison and limitations](evaluation-notes.md#2026-12-27-selection-and-portability) cover Codex
  CLI and a text-only Gemini Helium comparison.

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
