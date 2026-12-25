---
name: architecture-pattern-application
description: >
  Use for software design, implementation, refactoring and review. Apply when writing a
  function, patch or pseudocode that decides which outcome to produce, validates inputs,
  handles edge cases or changes state, even for small code-only requests. Favor declarative,
  self-describing rules, explicit state and predictable behavior in any language. Includes
  guidance on web rendering and hydration, workspace layout, web navigation analytics,
  web frontend tests and XState.
  Skip mechanical edits, translation and tracing existing code without a design decision.
metadata:
  author: "Yu Inao"
  author_email: "84360+japboy@users.noreply.github.com"
  copyright: "Copyright (c) 2026 Yu Inao."
  version: "0.4.0"
---

# Architecture Pattern Application

## Architectural Axioms

Use these questions as default preferences for design choices within the requested work. Weigh them
against the project's requirements, constraints and evidence. Apply them silently during
implementation. Explain the tradeoff when it affects the user's decision or a review finding. Avoid
reciting the checklist or expanding the task into a separate architecture review.

- **Declarative** — Where does the model express the rule that governs behavior?
- **Self-describing and self-documenting** — Can a reader infer roles and boundaries from the names
  and structure?
- **Deterministic** — Do the same inputs and state lead to the same decision?
- **Explicit state** — Which facts affect the outcome, and where are they represented?
- **Finite state** — Which distinct modes matter, and which combinations must be impossible?
- **Exhaustive** — What happens in every relevant case, including failure and missing input?
- **Predictable** — Can a consumer anticipate the observable result and verify it?

## Decision Tree for Optional References

Identify each decision the user requests. Follow the matching branch for each, even when several
apply to the same artifact. Open only the references whose conditions match. A technology mentioned
in passing does not select a branch.

1. **Where should workspace members live?**
   - For directory structure, package roles, ownership or consistency with workspace metadata, read
     [Monorepo / Workspace Layout](references/monorepo-workspace-layout.md).
   - Skip this branch for build tool selection or cache tuning alone.
2. **What should URLs represent, and how should navigation become product measurements?**
   - Read [Route-State-Based Product Analytics](references/route-state-product-analytics.md) only
     when designing product-visible URL states or deriving measurements from web navigation. If the
     metric depends solely on non-navigation events, use the axioms directly. A warehouse or
     reporting requirement alone does not select this branch.
   - Distinguish designing future URL states from adopting an existing route contract. Only the
     latter requires evidence that current routes represent stable product states.
3. **Which web frontend regressions should a test catch, and where?**
   - For coverage, placement, rewriting or retiring a check, start with
     [Web Frontend Test Value Assessment](references/web-frontend-test-value/assessment.md).
   - To justify placement or prepare findings, use the
     [rubric](references/web-frontend-test-value/rubric.md).
   - For terminology, examples or source verification, consult the
     [test evidence guide](references/web-frontend-test-value/evidence.md).
4. **Does an XState model express and enforce the domain rules?**
   - For states, events, decisions, effects or actor lifetimes, start with
     [XState Architecture Assessment](references/xstate-architecture/assessment.md).
   - To verify a modeling recommendation or runtime claim, consult the
     [machine evidence guide](references/xstate-architecture/evidence.md).
   - Only for actor ownership or subscription lifetime in React, read
     [React ownership and subscription checks](references/xstate-architecture/assessment-react.md).
5. **How should a web page deliver content and become interactive?**
   - For static generation or regeneration, SSR, streaming, CSR, Islands Architecture or hydration
     boundaries, start with
     [Web Rendering Architecture](references/web-rendering-architecture/assessment.md).
   - When deciding what a page may reuse across requests, mutations, history or account changes,
     read [Rendering Cache Contracts](references/web-rendering-architecture/assessment-cache.md).
   - For the baseline example and cross-framework comparison, consult
     [Web Rendering Evidence](references/web-rendering-architecture/evidence.md).
   - To compare React component boundaries, routing or hosting with the baseline, consult
     [Next.js, AWS Amplify, OpenNext and Upwind](references/web-rendering-architecture/evidence-react.md).

For each decision outside these branches, use the axioms and project evidence directly. Skip
reference loading and pattern labels for that decision. Complete the requested work in its usual
format. If a missing fact could change the outcome, identify it and how to verify it.

## Resolve Each Selected Branch

For implementation tasks, verify the changed behavior and relevant edge cases where executable.
Preserve the requested output format. Report any blocked verification when reporting results. For
design recommendations and assessments, label each selected pattern with its name and one status,
even when all are deferred. Assess shared evidence separately for each decision.

- **`defer`** — If missing evidence prevents the requested decision, even when the topic matches,
  give only the pattern name, status, reason, missing fact and artifact that would resolve it.
  Continue with independent decisions.
- **`applicable`** — Follow the selected reference's reporting guidance. Where it leaves the format
  open, give the decision, rationale, model, risks and a concrete verification step. Keep individual
  findings and unknowns within that result.

Cite the selected pattern and project evidence. For tool or framework claims, link directly to the
supporting official documentation or implementation alongside the claim. Distinguish documented
requirements from examples and design recommendations.
