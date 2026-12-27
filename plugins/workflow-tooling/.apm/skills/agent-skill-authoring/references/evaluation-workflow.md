# Evaluation Workflow

Evaluate automatic selection and task quality independently. The examples below adapt two authoring
guides. Use the [checklist](validation-checklist.md) for format and client checks.

- [Optimizing skill descriptions](https://agentskills.io/skill-creation/optimizing-descriptions)
- [Evaluating skill output quality](https://agentskills.io/skill-creation/evaluating-skills)

## Trigger Evaluation

### Establish what the client can see

Identify the client, version, distribution path, installed alternatives and permissions. Check which
copy is enabled and which fields the model sees before selection. When a field is hidden, test
changes to that field only in configurations where it is visible. Keep the default configuration as
a separate control.

Test each supported invocation method independently. Use explicit invocation to check that the skill
can load. Run automatic selection trials only when that feature is supported and enabled. For
clients that support only explicit selection, continue with output-quality evaluation.

Look for an invocation event, a skill read in the trace or a client indicator. If activation is
unobservable, record it as unknown. Assess visible output independently.

### Query set

Aim for about 20 labeled queries: 8-10 `should_trigger: true` and 8-10 `should_trigger: false`.

```json
[
  {
    "query": "I've got a spreadsheet in ~/data/q4_results.xlsx with revenue in col C - can you add a profit margin column?",
    "should_trigger": true
  },
  { "query": "whats the quickest way to convert this json file to yaml", "should_trigger": false }
]
```

- Vary phrasing (formal, casual, typos), explicitness (naming the domain vs describing the need),
  detail, and number of steps.
- The most useful positives are ones where the skill helps but the connection is not obvious from
  the query alone.
- The most valuable negatives are **near-misses** that share keywords or concepts but need something
  different. Obviously irrelevant queries test nothing.
- Include realistic context: file paths, personal framing, column names, typos.

### Measurement

Try three clean runs per query. Report observed activations, confirmed misses and unknowns. Compute
trigger rates over observable trials only. Choose a threshold before the run, such as a majority of
three. Leave a query inconclusive if missing evidence could change the verdict. Report missed
positives and false activations separately.

### Avoiding overfitting

Split the query set and keep the split fixed across iterations:

- **Train (~60%)**: the only set used to identify failures and guide edits.
- **Validation (~40%)**: held out, used only to check that changes generalize.

Both sets need a proportional mix of positives and negatives.

Revise using training failures. Compare held-out misses and false activations against the
predeclared criteria for each. If those results guide further edits, use fresh prompts to verify
generalization.

Before revising trigger text, rule out disabled skills, missing entries, truncation and competing
skills. For missed positives, clarify the use case in a visible field. For false activations,
clarify the boundary with adjacent tasks. Generalize beyond individual query wording and keep the
description within 1,024 characters. Stop if held-out performance plateaus.

## Output-Quality Evaluation

### Test cases

Start with representative prompts and a boundary case. In `evals/evals.json`, describe the intended
outcome in `expected_output`. Use it to frame a review question. Add optional `assertions` only for
objective constraints. For recurring questions, an optional `evals/review-guide.md` can record the
audience, source material and questions by case ID. These are authoring conventions.

```json
{
  "skill_name": "csv-analyzer",
  "evals": [
    {
      "id": 1,
      "prompt": "Chart the top 3 months by revenue from data/sales_2025.csv for our sales team.",
      "expected_output": "A chart that lets sales reps identify the leading months and compare their revenues.",
      "files": ["evals/files/sales_2025.csv"],
      "assertions": [
        "The chart shows exactly three months",
        "The months and amounts match the three highest monthly totals in the CSV"
      ]
    }
  ]
}
```

### Choosing evidence

Before comparing versions, list each claim, its source, the evidence needed and how to decide it.
Mark which checks and judgments adoption requires. Trace requirements to the request, applicable
specification or supplied policy. Label inferences and resolve material ambiguities with the owner.
A requested three-column format fixes the layout. An example with three approval steps gives no
authority to require those steps in every case.

| Claim | Evidence |
| - | - |
| The generated skill meets the requested format. | Inspect the delivered files and record validator results and coverage gaps. |
| The skill works when used. | Load the generated copy in a clean session, run a representative task and inspect its output and actions. |
| The client selects it automatically. | Observe activation on positive and near-miss prompts without naming the skill. |
| The result helps the reader act. | Compare passages against the reader's task and source material. |
| The edit reduces latency. | Compare elapsed times and variation across equivalent runs. |

Combine evidence when the task mixes claims. A clearer summary can still omit a required link. Check
the links against the source and report usefulness separately. Keep unseen cases for claims that
extend beyond the examples reviewed.

### Reviewing intent

Ask a reviewer independent of the author and familiar with the audience to apply the same question
to both outputs. Hide version labels where practical. Record the reviewer, any model assistance and
limits on independence. Cite specific passages or actions from each version, explain the practical
effect and identify counterexamples. Label self-review and model judgments explicitly. Claims about
actual user preferences need evidence from those users.

For example, if a contributor must choose where to file a bug, “Open an issue” leaves the repository
unclear. “Open an issue in the affected package's repository” resolves that choice only if the
project accepts reports there. Check the contribution policy before endorsing the advice.

Save feedback with the outputs. For material disagreements, record the disputed assumption and what
evidence from the audience or owner would resolve it. Keep the affected claim provisional.

### Baseline comparison

Run each case **with the skill** and **without it** to measure the skill's contribution. For an
update, compare snapshots of the **candidate** and **previous version**, including any referenced
files. Record the versions and use the same model, effort, client, permissions, evaluator, case
inputs and review criteria for both.

For a benchmark, plan how to capture total tokens and elapsed time per run for each version. Decide
which measurements affect acceptance. When the task only calls for a review of supplied outputs, use
the available evidence and limit conclusions to what it establishes.

Every run must start with a clean context. Leftover context from authoring the skill masks gaps in
the written instructions. Use a fresh session and workspace per run. Verify that discovery or
explicit loading reaches only the intended skill snapshot. Record the activation method.

When migrating a model or client, run the unchanged skill in the new environment first. Record
requested and effective model and reasoning settings separately, including defaults, overrides and
any values the client hides. Compare skill revisions within each fixed environment. Evaluate changes
to effort, permissions or distribution in separate trials.

Workspace layout, one directory per iteration:

```text
csv-analyzer/
|-- SKILL.md
`-- evals/evals.json
csv-analyzer-workspace/
`-- iteration-1/
    |-- eval-top-months-chart/
    |   |-- with_skill/{outputs/,timing.json,grading.json}
    |   `-- without_skill/{outputs/,timing.json,grading.json}
    `-- benchmark.json
```

In this example the author supplies the cases. Store run artifacts and review notes outside the
skill directory.

### Assertions and grading

Apply one version of the cases, required checks and review questions to both snapshots. Record their
revisions alongside the raw outputs, traces, measurements and judgments. If a criterion changes or
conflicts with the specification, document why. Preserve historical results and assess both outputs
again under the revised criteria, rerunning when the evidence is insufficient. Keep exploratory
findings separate.

Record each objective check as pass, fail or unverified with evidence or a reason. Use scripts for
mechanical checks where useful. Match exact wording only when required. For counts, give the
denominator and list unassessed items. A qualitative review can stand alone without a pass count.

### Cost and benefit

For benchmarks, record `total_tokens` and `duration_ms` per run on both sides. Explain material
costs, including retries. Mark missing values unknown, explain why and omit unsupported differences.
A missing timer leaves a speed claim open while a wording comparison can still be conclusive.

Record an outcome for each claim with its supporting evidence and limitations. Accept supported
claims, reject contradicted ones and keep unresolved ones provisional with a specific next check.
Reject a candidate that violates a required constraint. Otherwise keep it provisional until all
required checks and judgments support adoption, including any required cost comparison. Explain the
tradeoff directly. An overall score cannot resolve a missing or failed requirement.

### Pattern analysis

- Keep shared passes that protect required behavior. Report them separately from improvements.
- Investigate shared failures against the task, inputs, available tools and grading rules.
- Trace gains and regressions to specific instructions or scripts. Check variance and outliers
  against execution logs when available.
- For reviews, compare missed findings and false positives. If filtering seems to hide relevant
  findings, test a separate filtering pass with the same reporting criteria.
- If repeated searches or checks yield no new evidence, test removing them and verify that required
  checks still run.

### Iteration

Use failed checks, reviewer feedback and traces to choose one bounded revision at a time.

- **Generalize** beyond the test cases rather than patching specific examples.
- **Keep the skill lean.** Fewer, better instructions often outperform exhaustive rules. If
  transcripts show wasted work, remove the instructions causing it. If pass rates plateau while
  rules accumulate, the skill is likely over-constrained; delete instructions and check whether
  results hold.
- **Explain the why.** "Do X because Y tends to cause Z" is followed more reliably than "ALWAYS do
  X, NEVER do Y".
- **Bundle repeated work** into `scripts/` when runs keep reinventing it.

Stop when further iterations yield no new evidence of improvement.

## Optional Client Examples

Use the [client guidance](REFERENCE.md#optional-client-guidance) only for a matching target. For
example, Codex CLI 0.176.0 defaults to names and locations in the initial list. Test the skill name
under that default and compare description revisions separately with descriptions enabled.

### Claude Code Automation

When evaluating Claude Code, you can automate this loop with the `skill-creator` plugin, which
stores cases in `evals/evals.json`, spawns an isolated subagent per case while recording token count
and duration, writes `grading.json`, aggregates `benchmark.json` for with-skill versus
without-skill, runs blind A/B version comparison, and tunes descriptions against generated
should-trigger and should-not-trigger prompts.

Claude Code v2.1.269 and later also provides
[`claude plugin eval`](https://code.claude.com/docs/en/plugin-evals) for plugin-level comparisons
against a no-plugin baseline. It uses its own per-case directory format with `case.yaml` or
`prompt.md` and graders. Choose it when the complete plugin is the subject of the evaluation. Keep a
fixed previous-versus-candidate comparison when testing a revision of one skill.
