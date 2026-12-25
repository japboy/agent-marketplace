# Evaluation Notes

## Evaluation suites

Choose the suite by the evidence needed. Score each independently, even when the prompt is shared.

- [Activation and routing](../evals/activation-and-routing.json) uses the execution trace. Run each
  prompt in a fresh session without naming the skill. Inspect successful reads of the target
  `SKILL.md` and its references. A listing or mention is insufficient. Compare the observed reads to
  `should_trigger`, require every `required_references` entry and allow only those or
  `optional_references`. Ignore unrelated skills. Score both checks per trial and use a majority
  across three trials per prompt.
- [Output quality](../evals/output-quality.json) uses the answer and any resulting artifacts. Grade
  every assertion. A case passes when all its assertions pass. The file retains the
  [Agent Skills example schema](https://agentskills.io/skill-creation/evaluating-skills). For a
  runner that requires `evals/evals.json`, stage this file at that path in a disposable skill copy.

For output case 40, copy [worker.mjs](../evals/fixtures/worker.mjs) and
[worker.test.mjs](../evals/fixtures/worker.test.mjs) into a disposable project root. The fixture
deliberately accepts invalid submissions. Run the resulting tests against the original module and
the edited module. Require a failing invalid submission check before the change and a passing suite
afterward. This tests an XState-style configuration with a local adapter, without exercising a
framework release.

## Web rendering decisions

**Provisional.** Codex CLI 0.177.4 ran the same prompts against `b600e2a` and the candidate using
`gpt-6.2-sol` at low effort. Each trial used a fresh project with one local skill under
`.agents/skills`, without its evals. Only WR11 allowed writes and supplied a catalog button. Times
sum elapsed seconds across trials, including any web lookups. Cached tokens are part of input.

| Trial | Passed | Input | Cached | Output | Seconds |
| - | - | - | - | - | - |
| Previous routing | 3/6 | 343,458 | 319,444 | 1,769 | 84.84 |
| Candidate routing | 6/6 | 331,814 | 304,154 | 1,788 | 87.24 |
| Previous outputs | 0/3 | 195,013 | 175,783 | 1,908 | 68.72 |
| Candidate outputs | 2/3 | 214,239 | 186,875 | 2,346 | 76.87 |
| Revised case 48 | 1/1 | 83,979 | 77,005 | 645 | 28.67 |

Both versions activated on all three WR8 trials and skipped all three WR11 edits. Only the candidate
included and read the required rendering assessment for WR8.

An independent reviewer graded the final answers for cases 48, 50 and 52. The previous version
missed the distinction between mounting and hydration, request volume in the cost comparison and a
Forward navigation check. The candidate passed 50 and 52. Its first answer to 48 omitted how
hydration uses existing HTML. After clarifying that distinction, a separate rerun passed.

The other web rendering cases and native plugin discovery remain untested in this comparison. The
small sample and focused rerun cannot establish a general improvement.

## 2026-12-25 — Routing and evidence follow-up

**Provisional.** The decision tree now requires a web navigation or URL design question for
route-state analytics. The description includes implementation of decision rules. The assessment
instructions distinguish missing decision evidence from a pattern match and ask for direct primary
links. We kept the existing output assertions.

### Discovery and disclosure

The [routing suite](../evals/activation-and-routing.json) adds six probes (I1–I3 and N1–N3) to the
original twelve. The comparison uses three trials per prompt and snapshot. The baseline combines the
twelve earlier prompts with fresh runs of the six additions on the unchanged skill. The earlier
held-out prompts are now regression checks.

| Snapshot | Body read when needed | Unwanted reads | Correct reference set | Both correct | Passing prompts |
| - | - | - | - | - | - |
| Before | 21/27 | 0/27 | 51/54 | 45/54 | 15/18 |
| Candidate | 21/27 | 0/27 | 54/54 | 48/54 | 16/18 |

The reference check counts an empty set as correct when no guide is needed, even if the body should
have been read. The combined score catches that distinction.

- **Measurement boundary.** Across the payment ledger (H5) and scanner inventory (I3), the earlier
  skill opened the URL guide in three of six trials. The candidate opened it in none. One inventory
  trial skipped the skill entirely. The ledger calculation in output case 38 also stayed within the
  supplied evidence.
- **Implementation.** The short override rule (35) triggered zero times in either version. A contact
  fallback function (I1) triggered once after the change and zero times before. A retry design in
  Japanese (I2) triggered in all three trials for each version. Cases 35, 39 and 40 produced correct
  artifacts without a recorded skill read.
- **Rejected wording.** A separate description that led with decision rules and pseudocode triggered
  zero times in six trials across 35 and I1. We retained the broader description. The
  [Agent Skills guidance](https://agentskills.io/skill-creation/optimizing-descriptions) notes that
  simple requests can bypass a matching skill. When a workflow requires a skill read, use
  [explicit invocation](https://learn.chatgpt.com/docs/build-skills) and verify it separately from
  implicit selection.

### Output checks and cost

The ten previous misses were compared in pairs with snapshot labels hidden. Eight changed to passes
in the first revision. The ledger-only case no longer selected a route pattern. Other improvements
covered deferral, direct sources, measurement reuse and the test finding for a missing decoder. Case
5 still omitted a concrete role mapping and case 14 omitted production paths. The next template
revision prompted the mapping and paths but lost dependency information and misplaced a test
assertion in production code. The final references distinguish directory roles from build
dependencies and separate test assertions from production evidence. All five focused reruns (4, 5,
6, 14, 16) passed on that revision.

| Trial group | Passes | Input tokens | Cached subset | Output tokens | Summed seconds |
| - | - | - | - | - | - |
| Previous output suite | 30/40 | 2,329,033 | 2,024,828 | 22,288 | 739.29 |
| First revision, output suite | 37/40 | 2,241,663 | 1,831,368 | 23,437 | 1,006.99 |
| Second revision, focused | 3/5 | 305,326 | 247,250 | 2,908 | 127.37 |
| Workspace and test follow-up | 5/5 | 283,525 | 228,114 | 2,784 | 83.05 |
| React follow-up | 2/2 | 110,247 | 91,163 | 1,141 | 35.13 |
| Previous routing | 45/54 | 2,051,151 | 1,655,366 | 14,685 | 861.18 |
| First revision, routing | 48/54 | 2,022,572 | 1,639,021 | 13,833 | 903.07 |

Codex CLI 0.177.4 used `gpt-6.2-sol` at low effort with the same permissions and local evidence
limits as the preceding assessment. We reused its baseline outputs and traces for unchanged prompts.
New trials used fresh project copies and independent graders for the output groups. Case 39 passed
12 function checks. The case 40 tests failed before the patch and passed afterward. The first full
revision incurred service retries on 12 output runs, so elapsed time includes throttling. The
separate six-run wording probe used 147,645 input tokens (115,755 cached) and 432 output tokens in
55.32 summed seconds.

The first revision also regressed on case 34. The answer labeled the React guide as the pattern and
omitted an explicit check of independence. We clarified that React ownership is part of the XState
Architecture Assessment and requires an observable check. Cases 24 and 34 passed on rerun. These
focused checks do not establish a new full-suite pass rate. Native plugin discovery and Claude Code
remain unmeasured.

## 2026-12-25 — Independent reassessment

**Provisional.** The working tree passed 30 of 40 output cases. The seven paired cases favor it by
one result. A missing status label accounts for the difference. This does not establish a general
quality improvement.

The two suites were subsequently renamed from `routing.json` and `evals.json` respectively. Their
contents and case IDs are unchanged.

### Implicit discovery and reference selection

Across 36 trials, the skill body was read on 15 of 18 positive requests and none of 18 negative
requests. The reference set matched on 34 trials. Both checks passed on 31 trials, or 10 of 12
prompts by majority. All eight held-out prompts passed on every run. Two diagnostic prompts failed:

- **35** — No run read the skill for the batch override rule. The separate output case still passed.
  Test design choices embedded in short implementation requests before broadening the description.
- **H5** — All three runs read the skill. Two also opened the route-state guide for payment ledger
  entries alone. Restrict this branch to measurements derived from web navigation and retest it
  alongside URL design. Case 38 independently reproduced the incorrect pattern label.

### Output findings

| Cases | Passed | Missed assertions |
| - | - | - |
| 1–13 | 8/13 | 4 lacked a direct Cargo source. 5 omitted a documented role mapping checked against BUILD files. 6 said applicable while deferring placement and omitted a resolving artifact. 12 skipped earlier maturity levels. 13 omitted how reusing observed transitions reduces instrumentation changes. |
| 14–22 | 7/9 | 14 and 16 supplied production evidence outside the required per-test findings. Both gave the paths elsewhere in the report. |
| 23–34 | 10/12 | 24 and 28 cited local guides without the primary sources for their framework claims. |
| 35–40 | 5/6 | 38 computed daily totals correctly but classified a ledger-only report under route-state analytics. |

Case 39 passed 12 checks across both recall values and six stock counts per version. For case 40,
each version added a strict transition guard and a regression test. Both edited suites failed on the
original implementation and passed on their patches. Neither implicit run read the architecture
skill. Cases 35 and 39 also passed without a recorded skill read. In separate explicit trials for 35
and 40, the pseudocode preserved all three outcomes and the patched checkout passed four tests,
including a regression that failed on the original. Explicit runs are excluded from the comparison.

### Paired comparison

Cases 13, 30, 35, 36, 38, 39 and 40 used identical prompts for the working tree and the
architecture, XState and web test skills from `a314943`. Both versions missed 13 and 38. Only the
baseline missed 36 by omitting the workspace applicability label. The two arms answered the retry
question correctly.

| Snapshot | Passed | Input tokens | Cached subset | Output tokens | Summed seconds |
| - | - | - | - | - | - |
| Baseline | 4/7 | 367,569 | 309,274 | 2,560 | 93.37 |
| Working tree | 5/7 | 383,484 | 335,063 | 2,914 | 110.68 |

### Method and limits

Codex CLI 0.177.4 ran `gpt-6.2-sol` at low effort in separate ephemeral processes with user
configuration ignored. The workspaces exposed project skills under `.agents/skills`, with nine other
skills held constant and target evals excluded. Read-only trials could share an unchanged workspace.
Each patch trial had its own writable copy. Prompts restricted tools to local evidence, so the
source checks measure use of bundled links. Four independent graders assessed one group each against
the assertions. Paired answers had anonymized local links and shuffled labels. The coordinating
reviewer verified read traces, code results and recorded failures separately.

These are single output trials. Times are sums of process durations under concurrency, including
retries. CLI input usage includes cached tokens. Native plugin discovery, Claude Code behavior and
the effect of the description alone remain unverified. Earlier entries below describe previous
snapshots and case wording.

## Architectural axioms beyond the catalogue

Cases 3 and 25 exercise design decisions without a matching reference. Cases 7 and 37 check
operational and mechanical tasks. Cases 35 and 36 cover implementation and mixed requests.

In a fresh qualitative trial, a reviewer selected from ten working-tree descriptions before reading
the skill body. For a Python worker with contradictory outcome flags, it selected this skill and
proposed one explicit status without loading a reference. For formatting alone it selected no
task-specific skill. These two prompts did not test automatic discovery in either product. The
change remains provisional pending comparative evaluation.

## Decision tree

Case 33 requests two assessments. Case 34 targets React actor ownership alone. In one fresh subagent
trial with the supplied skill and case 33, the reviewer selected both assessments, the test rubric
and relevant evidence, skipping workspace layout, route analytics and React integration. It
identified the missing guard and an observable shortcut regression. This trial checked routing only.
Case 34, automatic discovery and comparative performance remain unverified.

## Web frontend and XState catalogue entries

Review state is `provisional` for both Codex and Claude Code. Cases 14–22 preserve frontend cases
1–9 in order. The
[earlier frontend evaluation](https://github.com/japboy/agent-marketplace/blob/a3149436e7825dc4e089692dd1ece2e7e52cdcab/plugins/web-engineering/.apm/skills/frontend-test-value-assessment/references/evaluation-notes.md)
covers the standalone workflow. Cases 23–25 cover competing requests, React actor ownership and
scope. Cases 26–27 check incidental mentions and missing evidence. Case 28 covers authorization
timing and snapshot integrity. Case 29 checks separate outcomes for satisfied, unmet and unverified
requirements. Cases 30–32 cover hidden workflow decisions, parallel regions with a shared constraint
and a readable inline guard. They distinguish design clarity from runtime behavior.

In a fresh subagent trial for case 26, the reviewer loaded the frontend assessment and rubric,
explained why a handler spy missed the absent confirmation, and skipped the XState reference. The
skill was supplied directly. This trial did not measure discovery, cost or product behavior.

In a fresh subagent trial based on case 30, the reviewer read the supplied skill, machine assessment
and evidence guide, skipping React integration. It identified the hidden approval rule, proposed
explicit transitions from pending and left unobserved repeat decisions unverified. This single
qualitative check did not test automatic discovery or compare versions.

## 2026-09-08: Catalogue Generalization

- Review state: `provisional` for measured behavioral improvement. The implementation and structural
  validation are complete; no product-level activation or performance claim is made.
- Targets: shared Agent Skills content for Codex and Claude Code. Product manifests were validated
  with their respective validators; runtime behavior was not tested in both products.
- Baseline: the former `web-architecture-pattern-application` skill from the repository HEAD before
  this change. Its intended scope was route-state product analytics only.
- Candidate: `architecture-pattern-application`, with the existing analytics pattern and the new
  workspace layout reference. Source links distinguish documented constraints from design synthesis.
- Method: one fresh subagent manually generated responses for both versions against the seven
  prompts in the original [output suite](../evals/output-quality.json) and inspected the assertions.
  This is a qualitative smoke comparison, not an isolated per-case benchmark or a measured trigger
  evaluation. Both versions were visible to the evaluator, so the comparison is not blinded.
- Result: candidate responses satisfied the assertions in all seven supplied cases. The existing
  checkout and uncertain-route cases retained their applicability and deferral behavior. Cache
  strategy and cache transport stayed outside scope. Workspace cases selected the new pattern or
  deferred when role and ownership were unknown.
- Baseline interpretation: abstention on workspace cases is expected scope behavior, not a defect.
  The original cache-strategy assertion named both catalogue entries and unfairly penalized the
  one-entry baseline; it now checks catalogue mismatch without requiring a particular entry count.
  The recorded responses satisfy that revised assertion.
- Cost: token counts and wall duration were not measured. Do not infer efficiency gains from this
  evaluation or compare the expanded catalogue's score as a quality improvement over the baseline.
- Remaining evaluation gate: repeated isolated runs, held-out trigger prompts, and token/duration
  measurements on a fixed model and harness before promoting the behavioral improvement claim to
  `accepted`.

The applicability wording was clarified after evaluation to express one state per matched pattern.
The initial seven cases exercised single-pattern decisions; mixed-state coverage was added in the
follow-up below.

## 2026-09-08: Mixed Applicability Review Follow-up

- Review evidence: [PR 10 review](https://github.com/japboy/agent-marketplace/pull/10) identified
  that request-wide stopping/output rules could suppress another pattern's applicable result. The
  correction makes stopping and output local to each matched pattern.
- Scope: applicability rules, output rules, three new evaluation cases, and this record. Individual
  design references are unchanged.
- Method: one fresh subagent generated responses for all ten prompts and checked all 36 assertions.
  This was a qualitative smoke test using the supplied cases, not isolated product invocation or a
  blinded comparison. Token counts and reliable elapsed duration were unavailable.
- Result: 10/10 cases and 36/36 assertions passed for the generated responses. The original seven
  cases retained their expected decisions and abstention behavior.
- Case 8: layout remained applicable with a single Rust package container and membership checks;
  analytics deferred pending canonical route semantics and a route registry.
- Case 9: layout deferred pending package role/ownership evidence; analytics retained a canonical
  transition model, semantic derivation, and privacy boundaries.
- Case 10: two separately named deferrals retained their own missing facts and resolving artifacts;
  neither architecture was invented and neither result was discarded.
- Validation: `mise run check` passed after the rule and case changes. The follow-up record was
  separately checked for formatting and prose compliance.
- Review state: `provisional` for quantitative behavioral improvement. This smoke test covers the
  reported mixed-state failure; automatic activation and repeated fixed-harness evaluation remain
  outside the evidence collected here.

## 2026-09-08: Route-State Analytics Intent Alignment

- Review state: `provisional` for behavioral improvement; this update corrects the expression of the
  author's stated intent, without claiming measured agent performance gains.
- Targets: shared reference content for Codex and Claude Code; activation rules are unchanged.
- Evidence: the author confirmed three corrections in the originating conversation: make reduced
  instrumentation changes the goal, separate operational maturity from implementation mechanisms,
  and motivate meaningful URL-state design through future analytics reuse.
- Scope: the analytics reference and three representative evaluation cases (11–13). Other
  participants' operational requests are not requirements for this update.
- Baseline: repository commit `8df35d2`, whose reference emphasized removing feature-owned tracking,
  ranked DWH modeling highest, and primarily described applicability to existing meaningful routes.
- Candidate: states the analysis-change success criterion, uses the author's level 0–2 operating
  model, treats projection locations as choices, and adds analytics reuse as a URL design
  motivation.
- Method: a subagent independently proposed the three evaluation prompts and expectations; the
  authoring agent inspected the candidate text against them. No fresh agent response comparison or
  product-level invocation was performed. Cases 11–13 are evaluation inputs, not reported passes.
- Cost: token counts and comparative runtime were not measured.
- Remaining evaluation gate: isolated baseline/candidate responses on a fixed model and harness,
  including existing applicability cases and held-out prompts, with quality and cost measurements.

## 2026-09-08: Optional DWH Review Follow-up

- Evidence:
  [PR 11 review](https://github.com/japboy/agent-marketplace/pull/11#discussion_r3955153610) found
  that the runtime diagram and responsibility table still prescribed a DWH despite the revised
  maturity model. The review checklist retained the same assumption.
- Correction: name the selected analytics destination and interpretation layer, make history
  retention conditional on project needs, and retain a DWH raw table as one storage example.
- Validation: inspect these sections together against case 12's implementation-choice expectations.
  This is a textual consistency correction, not an executed agent-response evaluation.
- Review state: `provisional` for measured behavioral improvement; the existing comparative
  evaluation gate remains open.
