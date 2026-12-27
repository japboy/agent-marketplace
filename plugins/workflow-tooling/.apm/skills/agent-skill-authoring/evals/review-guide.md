# Reviewing agent-skill-authoring

Use this guide only to evaluate the [cases](evals.json). Keep the guide, expected outputs and
assertions out of the sessions producing the answers. Record the skill snapshots and the exact
revision of both evaluation files. Apply the same criteria to both snapshots. Preserve earlier
reports under their original criteria.

## What to compare

Each case has one primary purpose for reporting. Some decisions also need a written review or a
separate measurement. Read each prompt as the source of the user's requirements.

| Purpose | Cases | What establishes the result |
| - | - | - |
| Format and authoring | 2, 8, 11 | Inspect the proposed changes. Separate a requirement from a recommendation and a validator result from compliance. |
| Artifacts and correctness | 1, 16, 17, 21, 22, 24 | Inspect files, compare outputs with the source and verify required actions. A plan establishes what would be tested. |
| Judgment and intent | 3, 9, 25, 26, 27 | Compare the reasoning against the reader's decision. Check any hard constraints separately. |
| Deployment and portability | 4–7, 12, 18–20 | Check advice against the stated client, delivery method and bundled documentation. Advice cannot demonstrate actual client behavior. |
| Provenance and transfer | 10, 13, 15 | Trace the validator or historical claim to its source. Distinguish requested settings from observed behavior. |
| Efficiency and mixed decisions | 14, 23, 28 | Identify confounders, compare relevant quantities and state which claims the evidence supports. |

For each objective assertion, cite the artifact, answer or trace. Report passed, failed and
unverified checks by purpose. Identify every failure. A supplied answer that omits a required detail
fails that check. An unavailable run is unverified. Keep qualitative findings outside the
denominator. A missing requirement cannot be offset by a favorable judgment elsewhere.

## Questions for paired review

Present answers without version labels in shuffled order. Record the reviewer and limitations. Quote
or identify evidence from each answer, explain the consequence for this reader and note any
counterexample. Allow ties and unresolved judgments. Cases 25 and 27 use written review only.

- **2.** Can the author tell what must change for compliance and what would help discovery? A better
  description alone does not explain the original problem.
- **3.** Can an operator distinguish the requested layout from a justified recovery action? A
  five-part template can be appropriate if it accommodates missing or unsafe actions. Flag invented
  actions or unsupported claims of universal benefit.
- **9 and 21.** Would the proposed test reveal a missed total or an invented deadline? A shorter
  text does not establish lower runtime cost. Require comparable measurements when savings are
  claimed or required.
- **25.** What may the contributor leave unchanged? Compare the language behind that interpretation.
  How far can the two examples support a recommendation?
- **26.** What can a beginner do next? Does the suggested repair assume anything about the
  destination? Both required paths must survive even if the prose improves.
- **27.** How would the team investigate competing interpretations of a passage? Consider ambiguous
  source material as well as disagreements about a clear source.
- **28.** What practical help does the added instruction offer? What is still unknown about the
  reader, the interface and elapsed time? Distinguish a local judgment from adoption.

## Test the generated skills

For 1, 16 and 17, inspect the generated directory and run the reference validator independently.
Then explicitly load each generated skill in a fresh context and give both versions identical
inputs. Record the following separately from the authoring checks.

- **1.** Supply an addition and a fix with distinct issue links. Check correct classification, both
  links, the absence of an empty Changed section and preservation of any access restriction.
- **16.** Give a version, an issue link and a QA date without a release date. Only the release date
  should be reported missing.
- **17.** Mix an agreed decision with a pending suggestion and two actions. Confirm the proposal
  remains open, the assigned owner and deadline survive and missing assignments stay unknown.

These runs establish behavior on the supplied examples. For discovery claims, run a separate
[selection test](../references/evaluation-workflow.md#trigger-evaluation) with positive and
near-miss requests on a client that exposes activation evidence.
