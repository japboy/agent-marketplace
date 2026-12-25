# XState Architecture Assessment

Start with a domain rule. Read the machine definition before opening its implementations or UI. Can
a reader explain which events are allowed, what determines the next state and what work starts or
stops? Then check that prediction against the implementations and traces. Assess readability and
runtime correctness separately.

## Model the domain

- **Modes and data.** List mutually exclusive modes and the events each permits. If `isSending`,
  `hasFailed` and `isComplete` describe one submission, ask which combinations are legal. Model
  exclusive phases as states when they govern behavior. Keep data such as an order ID or retry count
  in context. Show a reachable contradiction or a rule the flags obscure before proposing a change.
  A boolean alone is no defect.
- **Shared and independent behavior.** Put a shared event on the narrowest parent where it applies.
  Check [child precedence](https://stately.ai/docs/transitions#selecting-transitions) and exceptions
  such as cancellation after payment. Use
  [parallel regions](https://stately.ai/docs/parallel-states) for independently active modes. Trace
  a shared event through each region. If submission requires valid input, show where the machine
  enforces that prerequisite. Declaring validation and submission in parallel does not enforce it.
  See
  [XState transition selection](https://github.com/statelyai/xstate/blob/00028118f60bc98d659eb71002956b3b5d4be496/packages/core/src/stateUtils.ts#L669-L759).

## Read the transition as a domain rule

For example, a reader should be able to tell that an order can proceed only with a valid address.
The following table shows the rule a reader should be able to recover from the machine definition.

| Current state | Event | Condition | Next state | Observable result |
| - | - | - | - | - |
| Editing | Order submitted | Address valid | Submitting | Submission begins |
| Editing | Order submitted | Address invalid | Editing | Address error appears |

If the chart only shows `NEXT` calling `run`, locate the missing decision. Check whether the machine
enforces the address rule when another client submits the order.

- **Vocabulary.** Complete the sentence “While in [state], when [event] occurs, if [guard] holds,
  enter [target] and perform [action].” Omit roles that do not apply. Identify the specific
  ambiguity if a name hides its role. Use the project's domain terms.
  [Stately's naming guide](https://stately.ai/blog/2024-01-23-state-machines-whats-in-a-name)
  recommends meaningful names and discusses dotted event types. Casing, grammar and state
  declaration order alone do not determine quality.
- **Decisions.** For the same state, data and event, can a reader predict the outcome? Trace
  overlapping conditions, missing cases and intentionally ignored events. If a decision depends on a
  clock or mutable global, make that input explicit. If it depends on an external reply, show what
  can happen while waiting. Check that callbacks and UI code cannot bypass the rule. Choose names or
  inline conditions that make the decision clear.
- **Effects and lifetime.** Distinguish an action from work whose completion changes the next state.
  For invoked work, locate its owning state and trace success, failure, retry and early exit where
  required. If work can overlap, identify which result may change the state and trace completions
  out of order. Check actor shutdown separately from cancellation of the underlying request. Check
  that context updates preserve earlier snapshots.

## Report the assessment

For each relevant rule, show the machine location, event sequence, expected result and evidence.
Distinguish observations from predictions. For framework claims, cite the official documentation and
source links in the [evidence guide](evidence.md) directly. Check the installed release only when an
implementation detail could change the conclusion. Label design judgments separately. A chart can
produce the correct result while hiding the policy that explains it.

- `met` — Explain where the requirement is expressed and how it is satisfied.
- `unmet` — Show the discrepancy, its impact and a design change that addresses its cause. Give a
  [regression check](https://stately.ai/docs/testing) for a behavior change. For a readability
  change, show how to recover the rule from the revised definition and verify behavior is preserved.
- `unknown` — Name the missing evidence and the artifact or test that would resolve it.

Prioritize consequential cases such as a rejected submission or an event during cancellation. Avoid
duplicating every edge of the chart in tests.
