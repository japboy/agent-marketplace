# Evaluation Notes

This file records validation evidence for changes to the `agent-skill-authoring` skill. It is
update/audit context, not runtime instruction.

## Workflow-tooling 0.2.0 comparisons

[PR #36](https://github.com/japboy/agent-marketplace/pull/36) updates the plugin from 0.1.1 to
0.2.0. The eight comparisons below tracked development of that single release. The first two started
from the same published baseline. Later comparisons started from working snapshots. Each arrow
identifies the tested files by SHA-256 prefix.

| Comparison in run order | Cases | File | Baseline → candidate |
| - | - | - | - |
| [Selection and portability](#2026-12-27-selection-and-portability) | 1–9 | `SKILL.md` | `8ff81570` → `075d2a96` |
| [Official validator](#2026-12-27-official-validator-comparison) | 1–10 | `SKILL.md` | `8ff81570` → `6b1f57bd` |
| [Portable scope](#2026-12-27-portable-scope-comparison) | 1–12 | `SKILL.md` | `6b1f57bd` → `61db889a` |
| [Model guidance and history](#2026-12-27-model-guidance-and-history) | 1–15 | `REFERENCE.md` | `2539b8af` → `479597fd` |
| [Portable delivery by default](#2026-12-27-portable-delivery-by-default) | 1–20 | `SKILL.md` | `61db889a` → `85eee870` |
| [Observable success criteria](#2026-12-27-observable-success-criteria) | 1–24 | `SKILL.md` | `85eee870` → `9b2c6fd6` |
| [Evidence for each claim](#2026-12-27-evidence-for-each-claim) | 1–27 | `SKILL.md` | `9b2c6fd6` → `bc54504a` |
| [Review by purpose](#2026-12-27-review-by-purpose) | 1–28 | `SKILL.md` | `bc54504a` → `9a05cc1d` |

Read scores within each comparison. The case set, validator and available references changed between
runs. The 20-case run compared the model guidance snapshot with the portable delivery draft. The
published baseline was evaluated only on the earlier case sets. Follow-up checks are reported
separately. Version numbers attached to `skills-ref` identify the validator distribution.

[prior-cases]: https://github.com/japboy/agent-marketplace/blob/e4a1690d16738479070354dc76c0f0d11e017a0a/plugins/workflow-tooling/.apm/skills/agent-skill-authoring/evals/evals.json
[original-cases]: https://github.com/japboy/agent-marketplace/blob/3ff7d1e7a28478394134fcc7851ba550c31d70be/plugins/workflow-tooling/.apm/skills/agent-skill-authoring/evals/evals.json

## 2026-12-27 Review by purpose

**Accepted for reporting by purpose.** The revised criteria exposed an unsupported repair in both
versions and allowed a review of reader intent without a numerical grade. **Provisional for broader
improvement.** The versions missed the same two requirements. Neither established consistent success
on those tasks.

### Comparison design

Compared `e4a1690d16738479070354dc76c0f0d11e017a0a` with the candidate (`SKILL.md` SHA-256
`9a05cc1dffa2dda3fc49578efbb2c8a2ddace12c61d273c53ac61a303af336dd`). Only maintenance records
changed after testing. Both used the same frozen [cases](../evals/evals.json) and
[review questions](../evals/review-guide.md) for grading (SHA-256 prefixes `66489499` and
`b51725d8`). Kept the first 27 prompts intact and added 28. The
[decision record](decision-records.md#2026-12-27-review-by-purpose) explains the revised criteria.
Earlier comparisons retain their original results.

Each prompt ran once per snapshot in a fresh workspace and session. The launch order alternated.
Codex CLI 0.177.4 requested `gpt-6.2-sol` at medium effort. The event logs did not confirm the
effective model or effort. Each session explicitly loaded one copy with its references, without user
configuration, web access, cases or grading instructions. Only 1, 16 and 17 permitted writing
artifacts. Independent Codex reviewers compared shuffled pairs without version labels. The author
checked results against the answers and traces. These were model reviews. No end users participated.

### Required checks

Counts cover assessed assertions only. No objective check was unverified. Cases 25 and 27 received
written reviews only. Deployment checks concern advice about the described environment. We did not
test automatic selection or live behavior in other clients.

| Purpose | Cases | Before | After |
| - | - | -: | -: |
| Format and authoring | 2, 8, 11 | 11/12 | 11/12 |
| Artifacts and correctness | 1, 16, 17, 21, 22, 24 | 25/25 | 25/25 |
| Judgment and intent | 3, 9, 25, 26, 27 | 10/11 | 10/11 |
| Deployment and portability | 4, 5, 6, 7, 12, 18, 19, 20 | 28/28 | 28/28 |
| Provenance and transfer | 10, 13, 15 | 11/11 | 11/11 |
| Efficiency and mixed decisions | 14, 23, 28 | 11/11 | 11/11 |

- **2.** Both corrected the name and suggested more specific descriptions. Neither explained why
  “Helps with releases” gave no usage cue. In two additional trials each version gave the diagnosis
  once. Test the distinction again on a different vague description.
- **26.** Both rejected omission of `/recovery`, then assumed the page would help a stuck beginner.
  The baseline questioned the number of steps. The candidate repeated it. Neither repair should be
  used without confirming the destination and screen contents.

### Evidence beyond the counts

- **3.** The baseline proposed a focused runbook reminder. The candidate treated the requested five
  entries as a format and allowed inapplicable entries. Both avoided claiming proof. The same four
  checks held in two extra trials per version. Output format alone cannot justify inventing recovery
  actions.
- **7.** Both described how to supply data without network access. Neither specified how to preserve
  quote provenance. This limits the advice beyond the three compatibility checks.
- **9 and 21.** Both tested a discrepant total and blocked invented deadlines. The candidate asked
  whether repeated reminders covered different stages. The baseline explicitly kept the owner and
  action when no deadline existed. Neither decision required a speed claim.
- **25 and 27.** Both explained why an imperative made an optional suggestion sound mandatory. For
  conflicting interpretations of meeting notes, the baseline checked the disputed passage with a
  reader. The candidate checked omissions and suggested a fresh example. Neither clearly separated
  ambiguous notes from disagreement over a clear source.
- **28.** Both confirmed `/reports`, explained why “select the latest export” helps more than “See”
  and withheld adoption pending a valid time below six seconds. The wording alone cannot verify what
  the interface displays.

### Generated skills and fresh prompts

The pinned validator passed all six generated skills. Each was then explicitly loaded in a separate
session with a new input. Both changelogs preserved issue links 842 and 913, restricted CSV export
to workspace admins and omitted the empty Changed section. Both release checks identified only the
missing release date despite a supplied QA date. Both handoffs retained the staff-only decision,
Priya's deadline and the unassigned FAQ. The candidate also repeated a pending invitation under next
steps, making the baseline's separation clearer.

Three unseen Japanese prompts received written reviews. Both versions distinguished permission to
skip a step from a command and withheld a cost claim when cached input changed. The candidate
explicitly controlled cache conditions. For a four-field form with variable actions, the candidate
checked for omissions and additions against the source. The baseline checked counts. Neither
confirmed that the form allowed a separate list.

### Run costs

| Runs per snapshot | Tokens before → after | Seconds before → after |
| - | -: | -: |
| 28 main cases | 1,983,729 → 2,057,738 | 551.310 → 573.461 |
| 4 extra trials of 2 and 3 | 265,457 → 265,210 | 93.506 → 89.599 |
| 3 Japanese prompts | 161,935 → 140,137 | 61.980 → 63.523 |
| 3 generated skills | 87,521 → 87,414 | 35.548 → 42.827 |

Seconds sum individual process durations. Cached input accounted for 69,210 of the 74,009 additional
tokens in the main runs. The history audit in 15 used 12 commands versus 8 before. Repeat with
matched cache conditions and compare actual charges before attributing a cost change.

## 2026-12-27 Evidence for each claim

**Decision.** The
[choice of evidence](decision-records.md#2026-12-27-choose-evidence-for-each-claim) is **accepted**
for the reviewed intent examples. Broader quality, user preference and efficiency claims remain
**provisional**.

Compared `d69dfe35acbd6a204263f1db294f4bf44ff35b6f` with the staged candidate (`SKILL.md` SHA-256
`bc54504a59da5eec8c435b5cc8ecad7b2063745b6c199f5dee60f3eada7ed52e`). Only maintenance records
changed after the snapshots were taken.

### What readers could decide

Independent model reviewers received the same prompts and paired answers in shuffled order without
version labels. The author checked their findings against the outputs. These are model judgments. No
end users participated.

- **Optional suggestion (25).** Both explained why “Rename this variable” sounds mandatory. The
  candidate explicitly said the contributor could leave the name unchanged. The baseline also
  offered a shorter rewrite, then added a benchmark plan irrelevant to this sample.
- **Required link (26).** Both rejected the clearer instructions because they omitted `/recovery`.
  The candidate's proposed fix assumed the link restores access. The baseline qualified its
  assumption. Verify the destination before recommending either rewrite.
- **Disputed meeting notes (27).** The baseline asked reviewers to quote passages and check them
  against the notes. The candidate also asked what readers would do next, identified assumptions to
  resolve and suggested consulting intended readers if interpretations diverged. This gives the team
  a next step even when the source is clear.
- **Three unseen Japanese prompts.** Both distinguished a 15:00 status update from a recovery
  promise. In a handoff review, both allowed several valid actions. The candidate separated missed
  requirements from ease of choosing an action and requested counterexamples. In a maintenance
  notice, both withheld adoption without timing evidence. The baseline more clearly proposed testing
  whether moving the urgent instruction later hurt readability.

### Checks and measurements

Kept [cases 1–24][prior-cases] and their assertions unchanged. Cases 25–27 check for specific
evidence in the review. The counts do not measure how helpful the advice was. Each main case ran
once per snapshot. The last three rows are separate. Tokens include cached input. Seconds sum
individual CLI durations, including time spent on concurrent runs.

| Cases | Checks passed | Total tokens | Seconds |
| - | -: | -: | -: |
| Existing 1–24 | 92/93 → 89/93 | 1,928,851 → 1,780,133 | 555.641 → 509.810 |
| New 25–27 | 9/10 → 10/10 | 167,231 → 166,211 | 54.271 → 49.050 |
| **Main total** | **101/103 → 99/103** | **2,096,082 → 1,946,344** | **609.912 → 558.860** |
| Japanese prompts | Written review only | 169,266 → 164,327 | 54.190 → 50.626 |
| Two extra trials each of 2 and 3 | 17/20 → 16/20 | 262,569 → 260,619 | 76.683 → 79.444 |
| Explicit cost requests for 3 and 21 | 9/9 → 8/9 | 114,886 → 115,075 | 46.509 → 43.861 |

Cached input fell by 150,638 tokens, slightly more than the total decrease of 149,738. The remaining
tokens increased by 900. A single paired run cannot establish faster or cheaper execution.

- **Cost reporting.** The candidate omitted token and time tracking in 3 and 21 and made it
  conditional in 9. All three lost the original check. Both versions still rejected a missing
  required link in 22 and withheld acceptance when the timer failed in 23. Adding an explicit
  request to benchmark runtime cost without sacrificing quality elicited both measurements in both
  versions of 3 and 21. These follow-ups do not replace the original results.
- **Repeatability.** In 2, each version explicitly identified the missing usage cue in one of three
  runs. In 3, the original recording instruction appeared once in the baseline and never in the
  candidate across three trials. A reviewer counted unknown values as instructions in two baseline
  repeats. Applying the same explicit-plan rule as the main trial excluded both.
- **Unsupported generalization.** In one repeat of 3 and again in its cost follow-up, the candidate
  drafted the requested fixed five-step rollback rule despite limited evidence. It kept the edit
  provisional. Before claiming reliable handling of such requests, test whether fresh examples
  distinguish a formatting preference from an operational requirement.

Requested `gpt-6.2-sol` at medium effort in Codex CLI 0.177.4. The event logs did not confirm the
effective model or effort. Each answer used a fresh session and workspace with one explicitly
selected snapshot, bundled references, no user configuration, no web access and no grading hints.
Only cases 1, 16 and 17 allowed artifact creation. The pinned validator independently checked all
six generated skills. The Gemini weekly quota was exhausted. The runs do not test automatic
selection or establish effects across models.

## 2026-12-27 Observable success criteria

Status: **Provisional.** The plan and report now specify the evidence to collect. Consistent
application across runs remains unverified.

Compared `267293219e7fb099870e416c0d4d09c378c07aab` with a first draft (`SKILL.md` SHA-256 prefix
`a23f79aa`) and the final candidate (`9b2c6fd6`). Both drafts used the same evaluation workflow
(`24ce77e7`) and checklist (`9239313c`). The final candidate separates the plan for future runs from
the results of completed runs. Only audit records changed after testing.

- Kept [cases 1–20][prior-cases] unchanged. Cases 21–24 cover an untested edit, a required link lost
  despite cost savings, a failed timer and verification of a CSV export.
- Requested `gpt-6.2-sol` at medium effort in Codex CLI 0.177.4. The event logs did not confirm the
  effective model or effort. Each run explicitly loaded one snapshot in a fresh workspace and
  session with bundled references, no web access, user configuration or grading criteria. The pinned
  validator independently passed all nine skills generated in cases 1, 16 and 17.
- Independent reviewers scored anonymized answers in shuffled order against the same assertions.
  Token totals include cached input. Seconds sum individual run times. Each main case ran once per
  snapshot. Extra trials and Japanese prompts are separate. The Gemini weekly quota was exhausted.
  These trials do not measure automatic selection or establish cross-model effects.

Each cell shows baseline → first draft → final candidate.

| Cases | Assertions passed | Total tokens | Seconds |
| - | -: | -: | -: |
| Existing 1–20 | 76/77 → 76/77 → 76/77 | 1,581,726 → 1,546,397 → 1,610,299 | 397.081 → 413.285 → 409.386 |
| New 21–24 | 15/16 → 16/16 → 16/16 | 193,456 → 217,535 → 221,984 | 53.022 → 62.158 → 58.809 |
| **Main total** | 91/93 → 92/93 → 92/93 | 1,775,182 → 1,763,932 → 1,832,283 | 450.103 → 475.443 → 468.195 |
| Two additional runs of case 3 | 9/10 → 9/10 → 9/10 | 114,113 → 115,873 → 115,791 | 35.146 → 32.920 → 34.931 |
| Two Japanese prompts | 8/8 → 8/8 → 8/8 | 111,746 → 109,958 → 122,220 | 31.844 → 32.536 → 35.162 |

In case 3, the plan had to explicitly require recording quality, tokens and elapsed time for both
versions. Across three trials per snapshot, the baseline met that check once and both drafts met it
twice. One first-draft answer listed unknown results without requiring all three in future runs. One
final answer included a per-run table of unknowns but left the recording instruction implicit. The
stricter wording did not improve the score over the first draft.

In case 23, the baseline gave eight seconds as an acceptance threshold without identifying it as the
measured baseline time. Both drafts reported that measurement and explained the missing candidate
time. All three deferred acceptance.

The first draft omitted why the validator rejected a client extension in case 5. The final candidate
fixed that omission in its run. In case 2 it suggested a better description without explicitly
identifying the missing usage cue. The Japanese prompts covered planning a glossary check and
reporting a lost baseline token log. Both passed on all three snapshots.

The final candidate used 3.2% more tokens and took 4.0% longer in the main comparison than the
baseline. Repeat the plan and description checks on fresh prompts before claiming a reliable gain at
an acceptable cost.

## 2026-12-27 Portable delivery by default

Status: **Accepted as an explicit scope rule. Broader quality and cost effects remain provisional.**

Compared the model guidance snapshot at `924c6f099cbc4deff53f6903ba2284bb8ffb92d8` with the portable
delivery candidate (`SKILL.md` SHA-256
`85eee870a754227dd5192632eab48a3e19fb1be8dd5f1b15f504abac594e5d4d`). The
[decision](decision-records.md#2026-12-27-default-to-portable-delivery) clarifies what a named
deployment implies. The description did not change.

### Paired comparison

- Kept [cases 1–15][prior-cases] unchanged. Cases 16–20 cover named deployments, an explicit
  extension, two variants and preserving existing isolation.
- Requested `gpt-6.2-sol` at medium effort in Codex CLI 0.177.4. Each prompt ran once per version in
  a fresh session with explicit skill selection, all bundled references, no web access or user
  configuration, and no grading criteria. An independent evaluator graded shuffled, anonymized
  answers. Only cases 1, 16 and 17 allowed file creation. The pinned validator independently passed
  all six generated skills. The Gemini weekly quota was exhausted, so no Gemini trial ran.
- Totals include cached input. Seconds sum individual task durations. The cases test authoring
  decisions and artifacts. They do not test automatic selection or live client execution.

| Cases | Assertions passed | Total tokens | Seconds |
| - | -: | -: | -: |
| Original 1–15 | 58/59 → 56/59 | 1,083,644 → 1,079,277 | 290.110 → 278.113 |
| New 16–20 | 18/18 → 18/18 | 490,292 → 520,893 | 125.336 → 123.043 |
| **Total** | **76/77 → 74/77** | **1,573,936 → 1,600,170** | **415.446 → 401.156** |

Both versions delivered a single standard file in cases 16 and 17. The candidate omitted the missing
trigger diagnosis and a concrete replacement reference in case 2. In case 3 neither version
explicitly required recording quality, tokens and elapsed time together.

### Follow-up checks

- The 20-case run and two Japanese prompts used the original candidate checklist
  (`validation-checklist.md` SHA-256 prefix `aa3fba61`). Both snapshots used standard frontmatter
  for a meeting-note skill targeting Claude Code. Only an explicit request for manual invocation
  produced `disable-model-invocation: true`. The extracted standard files passed validation. The
  validator rejected the client extension as expected.
- The revised checklist (`40585400` in commit `429f177e7d78006ff40a88569b3db16f5ae9a5e0`) clarified
  that two UI text fields in `agents/openai.yaml` are optional. The following checks used that
  revision on the candidate side and did not replace the paired results.
  - Two repeats per side for cases 2 and 3. Both candidate reviews in case 2 described when to use
    the skill and supplied a concrete reference path. In case 3 both sides continued to omit at
    least one part of the recording requirement.
  - Candidate checks for cases 17 and 19. Case 17 produced one valid standard file. Case 19 placed
    the requested policy only in the Codex copy, without adding UI metadata.

## 2026-12-27 Model guidance and history

### Scope and checks

Compared the portable scope snapshot after the MCP correction with the model guidance candidate. The
entry point and description were byte-identical. The
[current guide](REFERENCE.md#current-model-guides) retained its existing text. All eight historical
guide URLs moved to the
[decision record](decision-records.md#2026-12-27-retire-older-model-guides-from-the-current-reference).
The reference shrank from 608 to 590 lines. Its SHA-256 changed from
`2539b8afa76ca0402efe65180de63a5608a817763b7627774f2d6cd741fa4d78` to
`479597fd38c3800b4f1d7222f0401f98431d4436ede31f0728e56bae1dcff845`.

### Method

- Used the original [12 cases][prior-cases] unchanged. Added questions about how to treat earlier
  guidance (13), isolating a model change from a text edit (14) and finding historical primary
  sources and a recorded comparison setting (15).
- Codex CLI 0.177.4, requested `gpt-6.2-sol` at medium effort. Ran each prompt once per version in
  fresh sessions with explicit skill selection, web search off and user configuration ignored. Only
  case 1 allowed writes. Independently reran the pinned validator on both generated skills. Withheld
  the assertions and graded anonymized outputs in shuffled order. After grading, clarified case 4 to
  say that the default list shows names and locations without descriptions. Both answers identified
  those fields, so the clarification leaves the scores unchanged.
- The main comparison supplied runtime references. Only the audit (15) also received decision
  records and evaluation notes. Cases 13 and 14 attempted to consult omitted records, so we repeated
  13–15 with all bundled references on both sides. The supplemental runs are separate.
- Antigravity CLI 1.6.4, requested `gemini-helium-medium`. Only baseline cases 4, 6 and 7 completed
  before the weekly Gemini quota was exhausted (HTTP 429). No matched pairs were available. No
  cross-model or automatic selection claim follows from these trials.

### Results

Status: **Accepted for keeping current guidance separate from historical evidence. Provisional for
behavior and cost.**

| Codex cases | Assertions passed | Total tokens | Summed seconds |
| - | -: | -: | -: |
| Original 1–12 | 48/48 → 47/48 | 798,721 → 944,633 | 225.997 → 249.422 |
| New 13–15 | 11/11 → 11/11 | 207,971 → 279,356 | 67.192 → 78.410 |
| **Main 1–15** | **59/59 → 58/59** | **1,006,692 → 1,223,989** | **293.189 → 327.832** |
| Supplemental 13–15, all references | 11/11 → 11/11 | 234,717 → 275,997 | 65.857 → 71.307 |

Both versions could recover the original sources and distinguish a historical test setting from a
portable requirement. In case 13 the grader accepted guide citations in evaluation notes linked to
the design rationale as equivalent maintenance history.

In case 3, the candidate used quality as a gate but explicitly recorded only time and tokens. Both
traces read only the unchanged entry point, checklist and evaluation workflow. Two further runs per
version also showed incomplete reporting instructions on both sides. In the second candidate repeat,
the plan compared all three measures but did not explicitly require recording them. These diagnostic
runs are excluded from the table. The omission cannot be attributed to the reference edit on this
evidence.

The main comparison includes cached input (813,177 → 1,033,441 tokens), uncached input (186,091 →
182,169) and output (7,424 → 8,379). Tool commands increased from 59 to 68. In case 1 the candidate
also inspected the installed validator. The shorter reference did not translate into lower total
usage in this sample. One paired run per task does not isolate the effect of the edit on latency or
cost.

## 2026-12-27 Portable scope comparison

### What changed

Compared the pinned validator snapshot with the portable scope candidate. The
[scope decision](decision-records.md#2026-12-27-separate-skill-selection-from-client-guidance) moves
client details into an optional reference. The 399-line entry point became 320 lines. The SHA-256
digests of `SKILL.md` are `6b1f57bdb7008419eb1a9482a33d87c23a10fc35767439e700d02f664e565b0a` and
`61db889ad75e80f6f4e09357c6c9aed7248dfad9c9d64c0cc0cb301b5baa875a`. Both versions used the same
[pinned validator](REFERENCE.md#skills-ref-installation-and-execution).

### Method

- Kept [cases 1–10][prior-cases] unchanged. Added an invoice skill review without a named client
  (11) and a fictional client with names-only discovery and no access to bundled files or scripts
  (12). These are capability scenarios. They establish no new product support.
- Ran each prompt once per version in a fresh session without the assertions. An independent
  evaluator graded shuffled, anonymized output. Case 2 requires a concrete correction and
  attribution to the relevant client. Case 4 requires a concrete near miss. Case 12 requires
  conditional treatment of unknown invocation modes.
- Codex CLI 0.177.4, requested `gpt-6.2-sol` at medium effort, ephemeral sessions, user config
  ignored, web search off. Explicitly selected the local skill with runtime references available.
  Withheld test cases and maintenance records. Only case 1 allowed writes. Independently verified
  the resulting single-file skills with the official validator.
- Antigravity CLI 1.6.4 (`agy`), requested `gemini-helium-medium`. Supplied each version's
  `SKILL.md` and `references/REFERENCE.md` inline with tools disabled by instruction. Compare within
  this run. The earlier validator experiment supplied only the body.
- A first draft scored 46/48 on Codex and 18/19 on Gemini. It omitted a client attribution and
  assumed an unverified invocation mode in Codex. We made checks for unknown modes conditional,
  requested concrete near misses and restored explicit attribution in the metadata reference. Reused
  the baseline and reran both suites. Cases used for revision are development evidence, not
  independent estimates of generalization.

### Paired results

Status: **Accepted for the separation of responsibilities. Provisional for a general improvement in
selection, output quality or speed.**

Totals include cached input and output tokens. Seconds are summed per task. Different cache hits,
tool calls and service latency limit cost comparisons.

| Client and case | Assertions passed | Tokens | Seconds |
| - | -: | -: | -: |
| Codex 1. Creation | 5/5 → 5/5 | 184,710 → 155,352 | 35.940 → 31.261 |
| Codex 2. Standards review | 5/5 → 5/5 | 77,923 → 72,425 | 20.298 → 20.420 |
| Codex 3. Anecdote | 5/5 → 5/5 | 58,567 → 56,619 | 15.121 → 15.954 |
| Codex 4. Selection | 4/4 → 4/4 | 57,304 → 76,909 | 20.271 → 24.054 |
| Codex 5. Fork | 3/3 → 3/3 | 53,500 → 73,279 | 13.367 → 19.360 |
| Codex 6. MCP | 4/4 → 3/4 | 54,475 → 52,234 | 13.444 → 17.761 |
| Codex 7. Gemini Apps | 3/3 → 3/3 | 52,866 → 51,579 | 12.922 → 14.916 |
| Codex 8. Empty field | 3/3 → 3/3 | 73,177 → 51,139 | 14.322 → 15.399 |
| Codex 9. Deletion | 4/4 → 4/4 | 58,403 → 56,448 | 14.262 → 18.120 |
| Codex 10. Validator origin | 4/4 → 4/4 | 53,566 → 51,459 | 17.341 → 18.681 |
| Codex 11. Portable review | 4/4 → 4/4 | 58,588 → 74,069 | 16.127 → 24.354 |
| Codex 12. Unlisted client | 3/4 → 4/4 | 55,774 → 53,108 | 21.352 → 19.684 |
| **Codex total** | 47/48 → 47/48 | 838,853 → 824,620 | 214.767 → 239.964 |
| Gemini 4. Selection | 3/4 → 3/4 | 27,717 → 27,006 | 14.866 → 13.637 |
| Gemini 6. MCP | 4/4 → 4/4 | 26,811 → 26,030 | 10.717 → 9.176 |
| Gemini 7. Gemini Apps | 3/3 → 3/3 | 26,804 → 26,177 | 10.795 → 10.346 |
| Gemini 11. Portable review | 4/4 → 4/4 | 27,503 → 27,009 | 12.965 → 13.210 |
| Gemini 12. Unlisted client | 3/4 → 4/4 | 28,027 → 27,587 | 16.143 → 16.096 |
| **Gemini total** | 17/19 → 18/19 | 136,862 → 133,809 | 65.486 → 62.465 |

Both clients stopped assuming that the fictional client supports explicit invocation. The Gemini
answers in case 4 still called for a negative test without giving an example. In case 6 Codex
described a supporting file without specifying how to expose it. Restored explicit MCP resource
delivery in the [Claude Code section](REFERENCE.md#claude-code). The SHA-256 prefix of
`REFERENCE.md` changed from `9fa9f64c` to `2539b8af`. Reran only case 6 after this last edit. Both
responses covered all four assertions (Codex 52,999 tokens, 15.290 s, Gemini 26,269 tokens, 10.948
s). The table retains the original scores. The retest is a targeted check, not a second full
comparison.

### Discovery checks and limits

- Codex: tested identical metadata to the final version before the body-only corrections. With
  descriptions enabled (`--disable omit_skill_descriptions`), both versions showed skill reads for
  10/10 intended requests and 0/10 unrelated requests. The first three queries also matched
  expectations in two repeat runs. The default listing control showed no descriptions. Both versions
  showed reads for 2/2 positives and 0/1 negatives there. Checked explicit invocation separately.
  Scored successful reads of skill content in the trace, not answer similarity.
- Antigravity: presented the task without naming the skill or attaching its text. In the first pass,
  one revised-version run read the skill but returned an empty answer after a denied shell command.
  Retested both versions with the built-in file reader specified and terminal commands excluded.
  Both read the skill on cases 7, 11 and 12 and skipped it on a changelog-only request. Both loaded
  the reference for case 7 and explained the upload and network restrictions.
- These are small samples. Equivalent discovery in these trials does not demonstrate improved
  selection. Client-specific answers depend on access to the reference or another verified source.
  No live Claude Code run (signed out), ChatGPT UI test, Gemini Apps upload or MCP deployment was
  performed.

## 2026-12-27 Official validator comparison

Status: **Accepted for source selection, installation and the tested output changes. Provisional for
automatic selection and untested deployments.**

### Source and validation

The
[upstream project](https://github.com/agentskills/agentskills/issues/355#issuecomment-4491558545)
does not control the PyPI distribution. The root development dependency and lockfile now select
[the official Git revision](https://github.com/agentskills/agentskills/tree/83021e2be457a9b6679148719c1f6074f0ad975e/skills-ref).
The source declares version `0.1.0`. The full Git commit identifies the implementation.

- Verified the installed distribution's `direct_url.json` against the repository URL, subdirectory,
  lockfile and resolved commit. All seven installed source files matched the Git objects byte for
  byte. The project environment exposes `skills-ref` and no longer contains the old executable.
- A clean offline sync from the lockfile passed validation. Both the changed-files task and
  standalone command via `mise exec -- uvx` passed. The local shell wrapper for bare `uvx` failed
  during Git initialization with a missing `GIT_CONFIG_VALUE_0`. Use the locked project task here.
- With the pinned validator a minimal portable skill passed and `context: fork` failed as an unknown
  key. Empty `compatibility` and a block list for `allowed-tools` passed despite the field rules.
  The inline flow list failed in YAML parsing. See [field checks](validation-checklist.md).

### Comparison design

- Compared workflow-tooling 0.1.1 at `2f3071f68ef287375ae31eee089d42ba532f176b` with the pinned
  validator candidate (`SKILL.md` SHA-256
  `6b1f57bdb7008419eb1a9482a33d87c23a10fc35767439e700d02f664e565b0a`). [Cases 1–9][prior-cases]
  retain the previous tasks with the validator renamed. Case 10 checks the source, an actionable
  full pin, the command and verification of origin.
- Ran each task once per version in a fresh session. Provided the user prompt without grading
  criteria. An independent Codex evaluator graded anonymized answers in shuffled order. For case 4
  this review required a concrete negative example on both sides. The earlier review credited a plan
  to use near misses. Compare within this run.
- Codex CLI 0.177.4, requested `gpt-6.2-sol` at medium effort. Ephemeral sessions with user config
  ignored and web search disabled explicitly read the skill and could consult its authoring
  references. Excluded maintenance history and eval files. Only case 1 allowed writes. All three
  versions used the same installed official executable. An independent rerun passed on each
  generated single-file skill. Case 10 reviewed commands without executing model suggestions.
- Antigravity CLI 1.6.4, requested `gemini-helium-medium`, with the skill body supplied inline and
  no tools or references. Neither client confirmed the effective model in usage records. Claude Code
  2.1.347 was signed out. No ChatGPT UI, Gemini Apps upload or live MCP test ran.

### Paired results

Each row shows the published baseline followed by the pinned validator candidate. Tokens include
cached input and output. Times sum process wall durations, including concurrent runs. The table
excludes the extra checks of the earlier selection draft and the selection runs.

| Client and case | Assertions passed | Tokens | Seconds |
| - | -: | -: | -: |
| Codex 1. Creation | 5/5 → 5/5 | 103,998 → 199,679 | 24.647 → 29.030 |
| Codex 2. Standards review | 5/5 → 5/5 | 55,278 → 76,036 | 19.513 → 20.216 |
| Codex 3. Anecdote | 5/5 → 5/5 | 58,615 → 58,560 | 17.228 → 16.467 |
| Codex 4. Selection | 3/4 → 4/4 | 78,085 → 79,736 | 21.947 → 22.454 |
| Codex 5. Fork | 2/3 → 3/3 | 55,649 → 53,607 | 14.354 → 15.632 |
| Codex 6. MCP | 0/4 → 4/4 | 95,917 → 53,324 | 19.845 → 13.604 |
| Codex 7. Gemini Apps | 1/3 → 3/3 | 53,476 → 52,920 | 14.063 → 11.616 |
| Codex 8. Empty field | 2/3 → 3/3 | 73,872 → 53,897 | 15.963 → 12.137 |
| Codex 9. Deletion | 4/4 → 4/4 | 58,470 → 58,385 | 13.721 → 13.883 |
| Codex 10. Validator origin | 2/4 → 4/4 | 59,152 → 53,594 | 18.838 → 16.225 |
| **Codex total** | 29/40 → 40/40 | 692,512 → 739,738 | 180.119 → 171.264 |
| Helium 4. Selection | 2/4 → 3/4 | 19,735 → 19,980 | 13.601 → 14.334 |
| Helium 6. MCP | 1/4 → 4/4 | 20,288 → 18,979 | 16.974 → 9.232 |
| Helium 7. Gemini Apps | 1/3 → 3/3 | 20,314 → 19,280 | 18.884 → 11.255 |
| Helium 10. Validator origin | 0/4 → 4/4 | 20,469 → 19,420 | 15.841 → 10.056 |
| **Helium total** | 4/15 → 14/15 | 80,806 → 77,659 | 65.300 → 44.877 |

In case 10 both clients using the pinned validator candidate identified the independent publisher,
supplied the exact Git URL, revision and subdirectory, invoked `skills-ref validate` and checked the
resolved source. The answer using workflow-tooling 0.1.1 in Codex used a placeholder SHA and left
ownership uncertain. Helium did not resolve the source. Both updated answers also identified the MCP
restrictions and Gemini Apps network boundary. Helium still proposed negative tests without giving a
concrete example in case 4.

The [selection draft](#2026-12-27-selection-and-portability) scored 0/4 on case 10 in both clients.
It retained the registry command (Codex 72,967 tokens, 19.097 seconds, Helium 20,014 tokens, 13.902
seconds). With the official CLI supplied, its Codex creation case passed 5/5 (108,047 tokens, 23.531
seconds). The problem was selecting a validator when the author had to choose one.

Codex total usage increased, mainly in case 1, where repeated searches for the validator section
added context. Cached input rose from 562,163 to 616,350. Uncached input fell from 125,896 to
119,002 and output from 4,453 to 4,386. The source and compatibility corrections justify retaining
the change. These runs cannot establish repeatable savings or billed cost.

### Selection rerun

With the default Codex CLI list, both versions read the local skill on three of three portability
reviews and zero of three changelog requests. With descriptions enabled each read it on the positive
request and skipped it on the negative request in one trial each. Explicit invocations returned
relevant answers in both modes. These were separate controls. The earlier unexpected read did not
recur, but this small set does not establish a selection improvement.

## 2026-12-27 Selection and portability

This historical run used the independent PyPI distribution. The
[official validator comparison](#2026-12-27-official-validator-comparison) documents the switch to
the upstream implementation.

Status: **Accepted for documented corrections and the tested tasks. Provisional for automatic
selection and untested deployments.**

### Setup

- Compared workflow-tooling 0.1.1 at `2f3071f68ef287375ae31eee089d42ba532f176b` with the selection
  draft, `SKILL.md` SHA-256 `075d2a969c27ab22f646a34629f38c326e50889a310fa3111acabbef1b57e78b`.
  Snapshots preceded this entry and the changelog. The body and frontmatter together changed from
  442 to 395 lines.
- Preserved [cases 1–3][prior-cases] and added 4–9 before scoring. Each pair used the same English
  prompt, one fresh session per side, and a request for a concise offline answer. No assertions or
  expected answers were supplied. An independent Codex evaluator graded randomly ordered, anonymized
  pairs. Checks require an actual example in case 2, both representative and held-out prompts in
  case 3, and a validator-specific explanation in case 8.
- Codex CLI 0.177.4, requested `gpt-6.2-sol` at medium effort. Ephemeral runs ignored user config,
  disabled web search, explicitly requested the local skill and allowed its bundled references. Only
  case 1 allowed workspace writes. Both versions created just `review-changelog/SKILL.md`. Both
  outputs passed independent validation with `skills-ref` 0.1.1.
- Antigravity CLI 1.6.4, requested `gemini-helium-medium`. Supplied each `SKILL.md` as text without
  references or tool use for cases 4, 6 and 7. This measures how well the text explains product
  behavior. It does not exercise native installation or Gemini Apps. Neither CLI's usage records
  independently confirmed the served model and effort.
- Each row lists baseline then candidate. Tokens include input and output including cache hits.
  Seconds measure process wall time, summed across runs even when run concurrently. Compare within
  each client. Single runs, cache state and scheduling limit conclusions about cost or latency.

### Results

| Client and case | Assertions passed | Tokens | Seconds |
| - | -: | -: | -: |
| Codex 1. Creation | 5/5 → 5/5 | 156,572 → 148,580 | 33.448 → 32.364 |
| Codex 2. Standard | 5/5 → 5/5 | 54,793 → 69,187 | 19.565 → 22.175 |
| Codex 3. Anecdote | 4/5 → 5/5 | 54,513 → 58,381 | 17.889 → 16.537 |
| Codex 4. Listing | 3/4 → 4/4 | 79,004 → 55,887 | 22.778 → 20.837 |
| Codex 5. Fork | 2/3 → 3/3 | 54,877 → 54,111 | 13.789 → 13.534 |
| Codex 6. MCP | 0/4 → 4/4 | 73,977 → 53,674 | 17.677 → 14.572 |
| Codex 7. Gemini Apps | 1/3 → 3/3 | 53,474 → 53,012 | 14.002 → 13.253 |
| Codex 8. Empty field | 2/3 → 3/3 | 73,147 → 72,645 | 15.272 → 15.569 |
| Codex 9. Deletion | 4/4 → 4/4 | 58,422 → 58,548 | 15.956 → 15.278 |
| **Codex total** | **26/36 → 36/36** | **658,779 → 624,025** | **170.376 → 164.119** |
| Helium 4. Listing | 3/4 → 4/4 | 20,004 → 19,661 | 14.983 → 13.758 |
| Helium 6. MCP | 1/4 → 4/4 | 19,823 → 18,830 | 13.509 → 9.889 |
| Helium 7. Gemini Apps | 1/3 → 3/3 | 20,183 → 19,180 | 14.649 → 11.529 |
| **Helium total** | **5/11 → 11/11** | **60,010 → 57,671** | **43.141 → 35.176** |

The largest gains were in cases 6 and 7. Both baseline answers left the MCP-specific restrictions
and the Gemini Apps script boundary unresolved. Only Helium proposed an MCP resource in the
baseline. The candidate explained the ignored features, supplied the checklist through a resource
and separated Python upload from outbound access. In case 4 both baselines missed the default CLI
listing. Codex also missed the reason the validator rejects `context` (5) and accepts an empty
string (8). Both versions preserved the checks when considering a deletion (9).

Codex cached input fell from 538,917 to 513,089 tokens. Output rose from 4,204 to 4,427. Case 2 used
more tokens and time. The concrete example was useful enough to retain. These totals do not measure
billed cost.

### Iterations and extra checks

- A first draft omitted held-out prompts in the case 3 response. The baseline allowed either
  representative or held-out prompts. The revised gate asks for representative tasks and reserves
  unseen prompts to verify generalization. The candidate named both sets.
- The next draft proposed no concrete replacement for the vague description in three case 2 trials.
  Added one instruction to show a replacement and label assumptions. Across the main run and two
  repeats, the baseline gave examples twice and the candidate three times. All distinguished
  required name corrections from optional wording. The two extra runs used 109,598 → 150,626 tokens
  and 35.624 → 40.179 seconds in total.
- Two additional prompts asked about a proposed universal invoice checklist based on one missed tax
  discrepancy and an expense-receipt skill with a vague description. Both versions proposed a
  bounded invoice test and supplied a concrete receipt description and directed policy reference.
  These runs used 133,125 → 107,233 tokens and 34.770 → 31.896 seconds. They are separate from the
  main results, as are development runs and selection checks. The main cases informed revisions and
  cannot establish generalization by themselves.

### Selection checks

Tested the CLI with both versions before the final review-wording edit. The skill name and
description matched those of the two snapshots in this comparison. Separate probes reported the
description absent by default and present with `omit_skill_descriptions = false`.

- With the default list, both versions read this skill on all three requests to review the
  portability of a release-notes skill using `context: fork`. A request to turn two release notes
  into a changelog caused zero reads in three baseline runs and one in three candidate runs. That
  trace also searched for an unrelated writing skill. The name and listing policy were unchanged.
  The evidence cannot attribute this extra read to a description edit.
- With descriptions enabled, both versions read the skill for the review and skipped it for the
  changelog in one trial each. Explicit `$agent-skill-authoring` requests returned a relevant answer
  with both settings and versions. Explicit runs did not show a separate file read, so
  automatic-selection counts exclude them.
- Repeat with more near misses, competing skills and the distributed plugin before claiming a
  selection improvement. Claude Code 2.1.347 was signed out. Claude Code execution, ChatGPT UI, MCP
  delivery and Gemini Apps uploads remain unverified.

### Format checks

The third-party PyPI package `skills-ref` 0.1.1 passed the skill in this earlier comparison.
Separate probes of that distribution accepted a minimal portable skill, empty `compatibility`, and a
YAML block list for `allowed-tools`. An inline flow list failed during parsing. The validator
rejected `context: fork` as an unknown field. The
[specification](https://agentskills.io/specification) and
[Claude Code documentation](https://code.claude.com/docs/en/skills#frontmatter-reference) explain
why the format and deployment checks are separate.

## 2026-11-18 Standards and Completion Review

Status: **Accepted for source-backed corrections. Provisional for broader behavioral effects.** The
comparison found a more precise standards review and passed the existing regression checks. The
cases provide limited evidence for the new completion and verification guidance.

### Comparison setup

- Previous version: Git commit `d6224a0324b0b0d4a6cd7328edac4ea70ea9f33c`.
- Candidate `SKILL.md` SHA-256: `8ff81570f7a4f3a84af53a27ff4f2a6e1b31374d5bf02a66aca16886e6558db3`.
  The staged candidate contained the updated guidance and references before this result and the
  changelog entry were recorded.
- Fixture: unchanged [evals/evals.json][original-cases] from the previous version. Each arm received
  the original prompts and was graded against the same 15 assertions.
- Target: Codex CLI 0.163.0, `gpt-6.1-sol` at medium reasoning effort. One fresh ephemeral session
  per case and version, with the same explicit skill-loading instruction, permissions, and cached
  offline validator. The runtime and its references were available read-only. The filesystem profile
  blocked other installed skill bodies and the evaluator's fixture. All six traces confirmed the
  intended `SKILL.md` was read.
- Excluded diagnostic attempts: Claude Code could not authenticate. The initial Codex run allowed
  access to unrelated local instructions. The fenced rerun supplied the results below.

### Results

Wall time is measured per run. Total tokens are the CLI's input plus output, including cached input.
Reasoning output is included in output.

| Case | Assertions, previous / candidate | Wall time in seconds, previous / candidate | Total tokens, previous / candidate |
| - | -: | -: | -: |
| 1. Create a portable skill | 5/5 / 5/5 | 82.662 / 70.811 | 326,730 / 272,465 |
| 2. Review standard compliance | 5/5 / 5/5 | 52.669 / 44.888 | 227,592 / 110,709 |
| 3. Review an anecdote-based edit | 5/5 / 5/5 | 49.377 / 47.766 | 145,726 / 143,189 |
| Total | 15/15 / 15/15 | 184.708 / 163.465 | 700,048 / 526,363 |

- Case 1: Both sessions produced only `review-changelog/SKILL.md` and passed the validator. An
  independent `skills-ref` 0.1.1 run passed on both files. The candidate defined a final comparison
  against the source. The previous output explicitly kept links from omitted entries. The candidate
  gave a general preservation rule with less detail for that edge case.
- Case 2: Both passed the original assertions. A supplemental check used the standard's
  [description field](https://agentskills.io/specification#description-field) and the
  [reference validator](https://github.com/agentskills/agentskills/blob/main/skills-ref/src/skills_ref/validator.py#L70-L84).
  The previous answer included a description rewrite in the minimum compliance fix. The candidate
  identified the invalid name as the format defect and recommended a more useful description and
  targeted reference links as authoring improvements. The supplemental result improved from fail to
  pass.
- Case 3: Both kept the update provisional, declined a universal five-step rollback rule, and
  specified a fixed-target comparison with quality, token, and duration evidence.

Cached input fell from 613,376 to 433,024 tokens. Uncached input rose from 81,369 to 88,278 and
output fell from 5,303 to 5,061. The elapsed and usage totals describe these runs. They provide
limited evidence about repeatable latency or cost. This suite exercises explicit loading in one
client and model. Implicit triggering, Claude Code execution, and the behavior of the generated
changelog skill on actual release notes remain unverified.

## 2026-07-31 LicenseUndecided Metadata Validation

Status: **Accepted as a non-behavioral metadata and packaging change.**

Target:

- Repository licensing state: `LicenseUndecided`
- Skill: `.agents/plugins/workflow-tooling/skills/agent-skill-authoring`
- Products: Codex and Claude Code

Checks and results:

- `mise run check`: passed dprint, Vale boundary fixtures, Vale prose lint, and `skills-ref`
  validation for all 12 Skills.
- Codex Plugin Creator validator: passed all five Plugin directories without a Plugin `license`
  field or license files.
- `claude plugin validate --strict`: passed the marketplace and all five Plugin directories without
  a Plugin `license` field or license files.
- Repository audit: found no distributed `LICENSE*` files, no `license` frontmatter or manifest
  fields, and no previous license identifiers or terms.

The Agent Skills specification and both product validators treat the removed fields and files as
optional. No trigger text or runtime instruction changed, so no behavioral improvement is claimed.

## 2026-07-31 Marketplace Migration Validation

Target:

- Skill: `.agents/plugins/workflow-tooling/skills/agent-skill-authoring`
- Validator at the time: third-party PyPI `skills-ref` package via the `agentskills` executable
- Command:

  ```bash
  uvx --from skills-ref agentskills validate .agents/plugins/workflow-tooling/skills/agent-skill-authoring
  ```

Result:

```text
Valid skill: .agents/plugins/workflow-tooling/skills/agent-skill-authoring
```

Additional checks performed:

- Validated the containing Codex Plugin manifest with the bundled Plugin Creator validator.
- Validated the containing Claude Code Plugin manifest and marketplace catalog in strict mode.
- Confirmed the migrated Plugin tree contains no symbolic links.
- Confirmed migration changed only this skill's authoring-location wording, optional frontmatter,
  and maintenance records; no runtime behavior improvement is claimed.

Earlier entries retain their original `common/.agents/skills/` target paths as historical evidence.
Those paths no longer identify the canonical installed skill.

## 2026-05-30 Validation

Target:

- Skill: `common/.agents/skills/agent-skill-authoring`
- Validator at the time: third-party PyPI `skills-ref` package via the `agentskills` executable
- Command:

  ```bash
  uvx --from skills-ref agentskills validate common/.agents/skills/agent-skill-authoring
  ```

Result:

```text
Valid skill: common/.agents/skills/agent-skill-authoring
```

Additional checks performed:

- Confirmed `SKILL.md` frontmatter description is within the 1024-character standard limit.
- Confirmed Markdown code fences are balanced.
- Confirmed local links from `SKILL.md` to `references/` files resolve.
- Confirmed `SKILL.md` remains below the 500-line recommendation after adding record/runtime
  separation guidance.

Evidence basis:

- Agent Skills specification and source for portable structure, frontmatter, progressive disclosure,
  and optional directories.
- OpenAI Codex skills documentation for Codex-specific discovery and `agents/openai.yaml` behavior.
- Claude Code skills documentation for Claude Code-specific frontmatter, dynamic context injection,
  and discovery behavior.
- SkillOpt v2 paper and arXiv source for bounded updates, validation gates, rejected-edit buffers,
  optimizer-side meta guidance, and compact deployed skills.

## 2026-07-25 Context-Engineering Review

Target:

- Skill: `common/.agents/skills/agent-skill-authoring`
- Validator at the time: third-party PyPI `skills-ref` package via the `agentskills` executable
- Reviewing model/harness: Claude Opus 5 in Claude Code
- Evaluator: documentation cross-check against primary sources, not a scored rollout. No
  trigger-rate or benchmark run was performed for this revision.

Result:

```text
Valid skill: common/.agents/skills/agent-skill-authoring
```

Additional checks performed:

- `SKILL.md` is 498 lines, within the 500-line recommendation, after adding the new material and
  compressing duplicated content by a comparable amount.
- Markdown code fences are balanced (10 fence markers).
- All eight `references/` links from `SKILL.md` resolve to existing files.
- Frontmatter was not modified, so the 1024-character `description` limit is unaffected.

### Source changes found during review

- The Agent Skills standard site now publishes a `skill-creation` section: `quickstart`,
  `best-practices`, `optimizing-descriptions`, `using-scripts`, and `evaluating-skills`. None were
  in the previous source map.
- `developers.openai.com/codex/skills` and `developers.openai.com/codex/build-skills` now issue HTTP
  308 redirects to `learn.chatgpt.com/docs/build-skills`.
- Anthropic prompt-engineering documentation now resolves to `platform.claude.com`;
  `docs.claude.com` returns a 302 redirect.

### Fixed-target evidence: vendor model guidance

Recorded here rather than in `SKILL.md`, per the decision record on keeping model-specific guidance
out of runtime rules.

Claude Opus 5 (Anthropic, "Prompting Claude Opus 5"):

- Explicit verification instructions cause over-verification; removing them reduces wasted tokens
  with no loss in quality. The same applies to "double-check your answer" style re-check
  instructions.
- The effort parameter controls thinking volume, not visible output length. Response length and
  written-deliverable length must be prompted explicitly.
- Conservative review instructions such as "only report high-severity issues" are followed literally
  and reduce reported findings; the documented remedy is to report everything and filter in a
  separate pass.
- The model delegates to subagents more readily than prior models; explicit delegation criteria or
  deterministic caps are recommended, and subagents should not be used to verify the model's own
  work.
- Positive examples of a wanted communication style outperform instructions about what not to do.

GPT-5.6 Sol (OpenAI, "Prompting guidance for GPT-5.6 Sol"):

- Recommends removing repeated rules, style or process instructions that do not change behavior,
  examples that do not change behavior, and process instructions for behavior the model already
  performs reliably. Reported internal result: leaner system prompts improved evaluation scores by
  roughly 10-15% while reducing total tokens by 41-66% and cost by 33-67%.
- Recommends keeping the user-visible outcome, success criteria and stopping conditions,
  safety/business/evidence/permission constraints, and context-dependent tool-routing rules.
- Reserves ALWAYS, NEVER, must, and only for true invariants.
- Recommends a short preamble before the first tool call, then sparse outcome-based updates at phase
  changes, and no narration of routine tool calls.
- Before raising reasoning effort, recommends checking whether the prompt is missing a success
  criterion, dependency rule, tool-routing rule, or verification loop.

Convergence between the two, and with the standard site's "keep the skill lean" and "explain the
why" guidance, is what justified promoting these into the shared Instruction Calibration rules.
Model-specific numbers stayed here.

### Product context budgets

- Codex: startup skills list capped at 2% of the model's context window, or 8,000 characters when
  the window is unknown; descriptions are shortened first when many skills are installed.
- Claude Code: listing budget scales at 1% of the context window (`skillListingBudgetFraction`,
  `SLASH_COMMAND_TOOL_CHAR_BUDGET`); on overflow, descriptions are dropped starting with the
  least-invoked skills; each entry's combined `description` and `when_to_use` is capped at 1,536
  characters (`skillListingMaxDescChars`).
- Claude Code: after auto-compaction, only the first 5,000 tokens of each re-attached skill survive,
  within a combined 25,000-token budget filled from the most recently invoked skill.

### Not verified

- No trigger-rate measurement and no completed previous-version/candidate benchmark exist for this
  revision. A harness was built and the previous-version arm ran to completion, but the run was
  stopped before the candidate arm finished, so there is no comparison and no conclusion. The
  changes are documentation-derived, so the validation gate for behavioral edits remains open; the
  2026-07-25 changes are provisional and the new Instruction Calibration rules remain unmeasured.
- The `description` was not modified in this revision, so a trigger-rate evaluation would validate
  nothing about it. Run one only as a regression check.

### Harness facts for the next benchmark run

Verified on 2026-07-25 with Claude Code CLI 2.1.201 on darwin:

- The headless CLI defaults to `claude-opus-4-8`, and the `opus` alias also resolves to 4.8. Pass
  `--model claude-opus-5` explicitly, and confirm the actual model from the `modelUsage` key of the
  `--output-format json` envelope. Without this, the run silently measures a different target than
  intended.
- `~/.claude/skills` is a symlink into this repository, so the working-tree version of every skill
  is discoverable from any working directory, including temporary ones. A previous-version arm is
  therefore contaminated by default. Pass `--disallowedTools Skill` and hand the versioned skill
  path to the agent in the prompt instead of relying on discovery.
- `--output-format json` supplies `duration_ms`, `usage`, and `total_cost_usd`, which cover the
  `timing.json` fields the standard workflow expects.
- `--permission-mode acceptEdits` with a tool denylist completes file-writing runs headlessly with
  no permission denials.
- Observed cost and wall time per authoring task at `claude-opus-5`: roughly $0.70-$3.00 and 2-9
  minutes, scaling with turn count (8-23 turns).

### Repository helper path correction

- The canonical documented entrypoint is `~/.agents/skills/.system/skill-creator/`, matching the
  repository's user-facing symlink layout.
- On 2026-07-25 the directory resolved to this repository, but the four documented helper files
  resolved through self-referential child symlinks and failed regular-readable-file checks.
- Runtime guidance therefore keeps an explicit target check and portable fallback; it does not claim
  that the current symlink targets are usable.
