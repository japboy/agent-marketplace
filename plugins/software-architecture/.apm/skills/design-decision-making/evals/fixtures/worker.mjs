// Dependency-free exercise using the subset of XState configuration below.
export const checkout = {
  initial: "editing",
  states: {
    editing: { on: { SUBMIT: { target: "sending" } } },
    sending: {},
  },
};

// Both the button and keyboard shortcut dispatch directly to this adapter.
export function step(state, event) {
  const transition = checkout.states[state].on?.[event.type];
  if (!transition || (transition.guard && !transition.guard({ event }))) {
    return state;
  }
  return transition.target;
}
