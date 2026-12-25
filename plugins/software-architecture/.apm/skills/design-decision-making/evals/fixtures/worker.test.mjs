import assert from "node:assert/strict";
import test from "node:test";
import { checkout, step } from "./worker.mjs";

test("a valid address permits submission", () => {
  const event = { type: "SUBMIT", addressValid: true };
  assert.equal(step(checkout.initial, event), "sending");
});
