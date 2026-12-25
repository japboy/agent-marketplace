# Web Rendering Architecture Assessment

Use [Rendering on the web](https://web.dev/articles/rendering-on-the-web#conclusion) as a starting
point. Identify the bottleneck and check whether static or request-time HTML plus minimal JavaScript
meets the user's needs. Reconsider this preference for each route and independently usable region. A
fast first paint alone cannot establish that a control works.

## Establish applicability

Identify what users must see and do on direct navigation, which data determines that experience, and
when that data becomes available. Inspect route definitions, templates, loaders, interaction
handlers, and delivery constraints, or use explicit requirements for a new design.

Choose `defer` if a missing fact could reverse the requested decision. For example, an unknown
freshness requirement for a displayed price may require the pricing contract. A performance
diagnosis may require a trace of the affected interaction. For a design proposal without
measurements, state what to measure and leave performance gains unclaimed.

## Decide what runs where

1. **Initial content.** Prefer prebuilt HTML when the URL set, build cost, freshness window, and
   audience permit reuse. For request-specific data, render the affected region on the server when
   it must appear in the initial response. Specify who may reuse the result and what invalidates it.
   Consider streaming when the rest of the page is useful while an independent region loads. Define
   its fallback and failure behavior.
2. **State.** Name the owner of each initial value, transient interaction, and persisted change.
   Compute derived values from that source. Transfer only values the browser needs and its user may
   see. Specify how to reconcile displayed and persisted values after a failed write.
3. **Interaction.** Start with
   [native links and forms where they satisfy the essential task](https://developer.mozilla.org/en-US/docs/Glossary/Progressive_Enhancement).
   For each remaining behavior, identify the client code required and when it must respond.
   Browser-only data, offline editing, or tightly coupled interactions can justify a client-rendered
   region or application. Decide separately what HTML can still help on first load. A client mount
   creates the region's DOM. Hydration attaches behavior to existing HTML. Neither determines how
   much of the DOM a later action changes.
4. **UI updates.** Choose how each action updates the page independently of initial rendering and
   hydration. The paired pink badges show alternatives. A sort link can load a new document, or a
   client-side control can reorder just the list. Both options apply after a client mount or partial
   or full hydration. The None row assumes native sort links only.

![Initial rendering and hydration matrix. The native links in the None row load a full document. CSR and every partially or fully hydrated example offer a choice between document navigation and an in-place DOM update.](../../assets/rendering-paths.svg)

## Trace delivery across boundaries

For each relevant region, describe the path from build inputs to the user's next action. Record what
can be compiled ahead, which data and permissions the request resolves, when HTML, CSS, scripts and
data arrive, what the browser can show immediately, and what changes after an action. Identify who
verifies the whole journey across UI, server and delivery teams.

- Map URLs to views, layout and transitions in the UI contract. Separately identify the HTTP
  handler, API or backend for frontend, domain operation and delivery policy. These roles can share
  a process. Make each dependency and its failure behavior visible.
- Check the first response with scripts delayed. A styled shell may still leave the task blank.
  Specify the useful content and critical styles it needs. For Web Components,
  [declarative shadow DOM](https://developer.mozilla.org/en-US/docs/Web/API/Web_components/Using_shadow_DOM#declaratively_with_html)
  can expose encapsulated markup before custom behavior starts. Verify support and fallback. SSR
  alone creates no requirement to hydrate the whole page.
- For reuse, mutation or history decisions, apply [Rendering Cache Contracts](assessment-cache.md).
  Specify the visible outcome of pending, success, failure and retry independent of the state
  library or DOM update mechanism.

## Islands Architecture

[Islands Architecture](https://jasonformat.com/islands-architecture/) embeds independently
initialized interactive regions in meaningful HTML. Each client island can become usable without
starting a page-wide application or waiting for unrelated islands. Deferring a single application
root changes startup timing but preserves that dependency.

For each candidate, record its HTML fallback, state inputs, emitted changes, and activation trigger.
Activate essential controls promptly. Delay optional work until visibility, idle time, or user
intent only when the first action still succeeds, including by keyboard. If two regions share
frequent synchronous updates, compare one cohesive boundary with the coordination and duplicate
runtime costs of separate islands.

## Verify the decision

- Inspect the response HTML and test the essential task with JavaScript delayed or unavailable.
  Check the first interaction before hydration finishes and subsequent navigation separately.
- Compare representative devices and networks. Track [FCP](https://web.dev/articles/fcp) alongside
  the time the required content actually appears. Check server work and TTFB against
  [LCP](https://web.dev/articles/optimize-lcp), and client startup and interaction traces against
  [INP](https://web.dev/articles/optimize-inp). Inspect HTML, serialized state, and script bytes for
  duplicated transfers, repeated data fetching, or rebuilding the initial DOM.
- When comparing benchmarks, align workload, versions, transport, payload, cache state and hardware.
  Separate endpoint throughput from complete HTML delivery and first interaction. Identify who ran
  the test. Recheck the boundary when project measurements disagree.

## Check portability when it matters

Compare the same small task across two hosts or implementations. For example, load a product, change
membership, return through history and retry a failed refresh. Replay identical inputs. Compare
visible prices, allowed actions, keyboard focus, URL and recovery at each step. A matching
screenshot cannot establish those properties.

List which templates, build tools, runtime bindings, cache hooks and deployment artifacts had to
change. Distinguish portable HTML output from portable source and runtime behavior. Document the
interface the host must satisfy before proposing a shared intermediate representation. Treat
portability as unverified until the second implementation passes the same checks.

## Report the decision

For implementation comparisons, use the [worked example and comparison table](evidence.md). For
React-specific boundaries and deployment constraints, consult [React evidence](evidence-react.md).

For the project under review, report the matching behavior, any deviation, the requirement that
justifies it, and the observation that would change the decision.
