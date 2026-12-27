# Quantitative Evaluation

Use this guide when creating or reviewing a skill whose success depends on a measurable outcome. Ask
what decision the number will change. A request for three recommendations sets an output
requirement. You can check it directly. A goal of reducing how often reviewers must correct the
recommendations calls for a measure across cases.

## Define the criterion before testing

When creating a skill, describe how someone could verify the goal. When reviewing one, check whether
its existing measure answers the user's question. Could the skill improve the number while making
the outcome worse?

- Identify the tasks, users and conditions the result should cover.
- Define one observation, the evidence needed to judge it and the unit of measurement. For a rate,
  specify the numerator and denominator, including how to handle retries and exclusions.
- Identify what must stay true even if the measure improves. Check those conditions separately.
- Use the user's stated limits. If a tradeoff affects acceptance, agree on the target and acceptable
  errors with the user before judging results. Label proposed limits as proposals.

### Example — finding duplicate invoices

Suppose the user wants a skill to find at least 95% of duplicate invoices in a reviewed batch
without flagging any legitimate invoice for removal. Each invoice has a unique ID. The reviewer
marks which IDs to keep and which are duplicates before the test.

- Divide the number of distinct duplicate IDs correctly flagged by the total number of duplicate IDs
  in the reviewer's list. Count each ID once, even if the skill reports it repeatedly.
- Separately count flagged IDs that the reviewer marked to keep.
- Finding 19 of 20 duplicates meets the 95% target. Flagging one legitimate invoice still violates
  the user's limit.
- A batch with no duplicates can expose false alarms. It cannot establish the detection rate.

## Run a test when the decision needs results

If the task is to design criteria, a test plan may be enough. To assess performance, use
representative cases with known expectations. Include difficult cases and plausible exceptions. For
examples of prompts, inputs and verifiable assertions, see the Agent Skills guide to
[evaluating skill outputs](https://agentskills.io/skill-creation/evaluating-skills).

Use fresh sessions for independent trials. If results vary, decide how to combine repeated trials
before running them. Keep the number of distinct cases visible alongside the number of runs.

Compare versions only when the decision depends on a change. Run both versions on the same cases
with the same model, client settings, tools and permissions. If examples guide revisions, reserve
fresh cases to check whether the change works beyond those examples.

## Measure automatic selection only when it matters

Check that the client supports automatic selection, the intended skill is enabled and the field
being tested is visible to the model. Keep explicit invocations separate. A correct output alone
does not establish which skill the agent selected.

Label realistic prompts in advance. Include indirect requests that need the skill and similar
requests that use the same terms but need a different task. See the Agent Skills guide to
[testing skill descriptions](https://agentskills.io/skill-creation/optimizing-descriptions).

Use an invocation event, trace or client indicator to establish selection. Report missed activations
among observable in-scope trials and false activations among observable out-of-scope trials
separately. List trials with unknown selection in each group.

## Report what the evidence supports

Show counts alongside rates, identify the cases tested and cite output or trace evidence for
failures. State which limits the results meet and which they violate. If missing observations could
change the decision, explain what remains unresolved. If no test ran, describe the proposed check
and the evidence still needed. Leave performance claims open.
