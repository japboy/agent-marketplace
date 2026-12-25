# React ownership checks for the XState Architecture Assessment

Report these checks under the XState Architecture Assessment when actor or subscription lifetime
affects the requirement. Include an observable verification step for the proposed ownership
boundary. Verify implementation details against the installed dependencies when relevant.

**Who should share the same state?** When two forms must be independent, send an event to one and
check that only its state changes. Identify the owner whose lifetime matches each form.
[React bindings](https://stately.ai/docs/xstate-react) can tie an actor to a
[component](https://github.com/statelyai/xstate/blob/00028118f60bc98d659eb71002956b3b5d4be496/packages/xstate-react/src/useActorRef.ts#L87-L96)
or share it among descendants through a
[provider per form](https://github.com/statelyai/xstate/blob/00028118f60bc98d659eb71002956b3b5d4be496/packages/xstate-react/src/createActorContext.ts#L27-L54).

**When should a listener stop responding?** Unmount the listener and check that it stops receiving
[emitted events](https://stately.ai/docs/event-emitter). Remount it and verify that one event causes
one response. Trace
[subscription cleanup](https://github.com/statelyai/xstate/blob/00028118f60bc98d659eb71002956b3b5d4be496/packages/core/src/createActor.ts#L468-L488)
if responses persist or repeat.
