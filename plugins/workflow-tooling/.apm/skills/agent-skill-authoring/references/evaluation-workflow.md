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
unobservable, record it as unknown. Score visible output independently.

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

Loop: evaluate on both sets, identify train-set failures, revise, repeat. Select the iteration with
the best **validation** pass rate. The best description is often not the last one produced, because
later iterations overfit to the train set.

Before revising trigger text, rule out disabled skills, missing entries, truncation and competing
skills. For missed positives, clarify the use case in a visible field. For false activations,
clarify the boundary with adjacent tasks. Generalize beyond individual query wording and keep the
description within 1,024 characters. Stop if held-out performance plateaus.

## Output-Quality Evaluation

### Test cases

Store in `evals/evals.json` inside the skill directory. A test case is a realistic prompt, a
human-readable description of success, and optional input files.

```json
{
  "skill_name": "csv-analyzer",
  "evals": [
    {
      "id": 1,
      "prompt": "I have a CSV of monthly sales in data/sales_2025.csv. Find the top 3 months by revenue and make a bar chart.",
      "expected_output": "A bar chart image showing the top 3 months by revenue, with labeled axes and values.",
      "files": ["evals/files/sales_2025.csv"],
      "assertions": [
        "The output includes a bar chart image file",
        "The chart shows exactly 3 months",
        "Both axes are labeled"
      ]
    }
  ]
}
```

Start with 2-3 cases. Vary phrasing, cover at least one boundary condition, and use realistic
context. Write assertions **after** seeing the first round of outputs; what "good" looks like is
usually not knowable in advance.

### Baseline comparison

Run each case **with the skill** and **without it** to measure the skill's contribution. For an
update, compare snapshots of the **candidate** and **previous version**, including any referenced
files. Record the versions and use the same model, effort, client, permissions, evaluator, case
inputs, and assertions for both.

In the comparison plan, pair each success criterion with an observable check and the evidence that
would show it passed. For both baseline and candidate, specify how to record the number of checks
passed out of those assessed, total tokens and elapsed time per run.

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

Only `evals/evals.json` is authored by hand; the rest is produced during the run.

### Assertions and grading

Good assertions are programmatically or observably verifiable ("The output file is valid JSON", "The
report includes at least 3 recommendations"). Avoid vague ("the output is good") and brittle ("uses
exactly the phrase ...") assertions. Qualities like writing style or visual design are better caught
in human review than decomposed into pass/fail checks.

Grading records PASS/FAIL with evidence that quotes or references the actual output. Require
concrete evidence for a PASS; a section titled "Summary" containing one vague sentence is a FAIL.
Use scripts rather than LLM judgment for mechanical checks.

Score the same assertions in both arms. If a case's expectations conflict with the applicable
specification, record the discrepancy and score any supplemental check separately for both arms. Use
observable task completion as evidence. For example, inspect the delivered artifact and confirm that
the intended validation actually ran when the task requires it.

### Cost and benefit

Report the results for both baseline and candidate. For each run, record the pass count or rate with
the number of checks assessed, `total_tokens` and `duration_ms`. Mark each unavailable value as
unknown, explain why and omit any delta that lacks comparable measurements.

For example, suppose each run has six checks. The skill passes five on average and the baseline
passes two. This `benchmark.json` example converts milliseconds to seconds and subtracts the
baseline mean from the candidate mean for each metric.

```json
{
  "run_summary": {
    "with_skill": {
      "pass_rate": { "mean": 0.83 },
      "time_seconds": { "mean": 35.0 },
      "tokens": { "mean": 3800 }
    },
    "without_skill": {
      "pass_rate": { "mean": 0.33 },
      "time_seconds": { "mean": 22.0 },
      "tokens": { "mean": 2100 }
    },
    "delta": { "pass_rate": 0.50, "time_seconds": 13.0, "tokens": 1700 }
  }
}
```

Judge the change against the task's quality and cost criteria. Include tool calls and repeated
checks when they explain a time or token increase. If required quality or cost evidence is missing,
keep the change provisional and name the measurement still needed.

For version comparison, add a **blind A/B**: present both outputs to a judge without revealing which
version produced them. Two outputs can pass every assertion and still differ in overall quality.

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

Stop when feedback is consistently empty or iterations stop producing measurable improvement.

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
