# XState Machine Design Evidence

Start with the domain rule and the observable consequence of breaking it. Use Stately's guidance to
explain a modeling choice. The source links illustrate one implementation. Check the project's
installed release only when a conclusion depends on specific runtime behavior.

## Modes and data

**When does the same event mean something different?** If `RETRY` is available only after failure,
make that distinction visible in the chart. The failure message can stay in context. Compare
Stately's [finite states](https://stately.ai/docs/finite-states#identify-distinct-behaviors) and
[context](https://stately.ai/docs/context) with the
[snapshot builder](https://github.com/statelyai/xstate/blob/00028118f60bc98d659eb71002956b3b5d4be496/packages/core/src/State.ts#L374-L385),
which keeps active states and actor data separate.

## Events and transitions

**Can a reader predict what changes when the event arrives?** Trace the source, event, guard,
actions and target in the
[transition definition](https://github.com/statelyai/xstate/blob/00028118f60bc98d659eb71002956b3b5d4be496/packages/core/src/stateUtils.ts#L324-L350).
A [transition](https://stately.ai/docs/transitions) that only records data can intentionally leave
the current mode unchanged.

## Names and implementations

**Does the chart explain the rule in domain terms?** Check that a
[guard](https://stately.ai/docs/guards) named `hasAttemptsLeft` tests the actual retry limit,
including any
[overrides](https://github.com/statelyai/xstate/blob/00028118f60bc98d659eb71002956b3b5d4be496/packages/core/src/StateMachine.ts#L204-L211).
Specific names for [actions](https://stately.ai/docs/actions) and
[invoked work](https://stately.ai/docs/invoke) can make the rule easier to read.
[Setup](https://stately.ai/docs/setup) illustrates how to
[separate implementations from the chart](https://github.com/statelyai/xstate/blob/00028118f60bc98d659eb71002956b3b5d4be496/packages/core/src/setup.ts#L184-L195).
An inline predicate can be just as clear.

When a short name leaves intent ambiguous, consider a
[description](https://stately.ai/docs/descriptions). [Tags](https://stately.ai/docs/tags) can
express a shared property across states. See the
[node definition](https://github.com/statelyai/xstate/blob/00028118f60bc98d659eb71002956b3b5d4be496/packages/core/src/StateNode.ts#L259-L275)
and
[active tags](https://github.com/statelyai/xstate/blob/00028118f60bc98d659eb71002956b3b5d4be496/packages/core/src/State.ts#L377-L385).

## Guard selection

**Can the same inputs produce competing decisions?** Check which rule wins when conditions overlap
and what happens when none apply. [Guards](https://stately.ai/docs/guards) should be pure and
synchronous. The linked
[selection logic](https://github.com/statelyai/xstate/blob/00028118f60bc98d659eb71002956b3b5d4be496/packages/core/src/StateNode.ts#L379-L426)
takes the first enabled alternative. If the decision needs a remote answer, model the wait and the
possible outcomes explicitly.

## Context updates

**Does an earlier snapshot still describe the past?** Check whether an update to
[context](https://stately.ai/docs/context) also changes a previous snapshot. With a
[shallow merge](https://github.com/statelyai/xstate/blob/00028118f60bc98d659eb71002956b3b5d4be496/packages/core/src/actions/assign.ts#L63-L83),
replace changed nested objects to preserve earlier values.

## Invoked work

**Which state owns the work, and what happens when it ends?** If the next state depends on the
outcome, show
[completion and rejection](https://github.com/statelyai/xstate/blob/00028118f60bc98d659eb71002956b3b5d4be496/packages/core/src/stateUtils.ts#L389-L407)
in the chart. See Stately's [invocation guidance](https://stately.ai/docs/invoke) and
[promise actor example](https://stately.ai/docs/promise-actors). When a user cancels, check
[actor shutdown on exit](https://github.com/statelyai/xstate/blob/00028118f60bc98d659eb71002956b3b5d4be496/packages/core/src/stateUtils.ts#L1454-L1462)
and cancellation of the underlying request separately. Verify that the client honors any
[abort signal](https://github.com/statelyai/xstate/blob/00028118f60bc98d659eb71002956b3b5d4be496/packages/core/src/actors/promise.ts#L165-L194)
it receives.
