# Web Rendering Evidence

## Rendering terminology

The [rendering matrix](../../assets/rendering-paths.svg) illustrates design choices. Badge dots
encode the portion of the UI each environment handles. They cannot establish elapsed time, balanced
load or framework support for a combination.

- [Static site generation (SSG)](https://nextjs.org/docs/pages/building-your-application/rendering/static-site-generation)
  produces HTML at build time. The diagram uses
  [web.dev’s definition of prerendering](https://web.dev/articles/rendering-on-the-web#terminology)
  for capturing a client app as HTML at build time.
- [Partial prerendering (PPR)](https://nextjs.org/docs/app/guides/ppr-platform-guide) combines a
  prebuilt shell with regions rendered on request. Those regions can differ from the client islands
  that hydrate independently.
- [Incremental static regeneration (ISR)](https://nextjs.org/docs/app/guides/incremental-static-regeneration)
  refreshes prebuilt output. Choose the update policy separately from hydration.

## Compare implementations against the baseline

Use the same task and freshness requirements for each comparison. For example, the description and
current member price must be readable on first load. Only the optional chart below the fold needs
script. Keep private prices out of shared responses. Use
[Microsoft WebUI](#microsoft-webui-framework) as a worked example of the baseline. Treat the other
systems as comparisons, never as defaults.

| System and scope | How it can meet the baseline | Where to check for a gap |
| - | - | - |
| WebUI Framework | Render both values from server state and activate chart behavior on the existing DOM. | Check whether delayed activation preserves the first action. |
| [Astro](#astro-islands-architecture) | Render the price on request and hydrate only the chart as a client island. | A deferred server island would move the required price out of the initial response. |
| [Next.js App Router](evidence-react.md) | Keep price data access on the server and put the client boundary around the chart. | Inspect the RSC payload, client imports, and hydration work. Go request routing alone changes none of these requirements. |
| [AWS Amplify](evidence-react.md) | Limit the client wrapper to an interactive control. Verify that hosting preserves the intended delivery. | Check the deployed response for buffering and the client bundle for unrelated imports. |
| [OpenNext and Upwind adapters](evidence-react.md) | Serve the Next.js route and check the initial response for the required values. | Test cross-instance invalidation and chart interaction. HTML markers alone establish neither. |

## Microsoft WebUI Framework

[WebUI's rendering phases](https://microsoft.github.io/webui/learn/how-it-works/) separate template
compilation from rendering with request data. The build compiles templates into `protocol.bin`. At
request time the server can render the description and member price together. Supply the price
through server state because the server does not run the component's TypeScript initializers. Keep
personalized HTML out of shared caches.

The browser adopts the rendered DOM and attaches bindings and listeners. A page made entirely of
scriptless components needs no WebUI client runtime. For the chart, render a readable summary up
front and consider `w-hydrate="lazy"` for its controls. The
[hydration coordinator](https://github.com/microsoft/webui/blob/1ebd233b3ba17f2c1a8a9f8dc7e2405362a16167/packages/webui-framework/src/lazy-hydration-coordinator.ts)
observes visibility and captures early interactions. Test the first keyboard action while activation
is pending. Measure module loading separately from listener attachment.

The
[protocol schema](https://github.com/microsoft/webui/blob/1ebd233b3ba17f2c1a8a9f8dc7e2405362a16167/crates/webui-protocol/proto/webui.proto)
records component metadata and ordered fragments for markup, components, loops, conditions and
bindings. This intermediate representation belongs to WebUI. A host that can serve the resulting
HTML still needs a compatible renderer to interpret the compiled artifact.
[Host integrations](https://microsoft.github.io/webui/build/integrations/) such as Go and Node.js
use the Rust renderer. The host supplies request state, HTTP responses and assets. For a public
catalog with no request-specific data,
[WebUI Press](https://microsoft.github.io/webui/reference/webui-press/) can
[render static pages at build time](https://github.com/microsoft/webui/blob/1ebd233b3ba17f2c1a8a9f8dc7e2405362a16167/crates/webui-press/src/build.rs).

With [partial navigation](https://microsoft.github.io/webui/build/routing/) enabled, the host
returns the binding's partial response for router requests and HTML for direct visits. If caching is
enabled, tag product responses with `cache-tags` and declare matching `invalidates` on mutation
routes. With [`routeActions()`](https://microsoft.github.io/webui/build/routing/#mutation-actions)
enabled, a completed
[route action](https://github.com/microsoft/webui/blob/1ebd233b3ba17f2c1a8a9f8dc7e2405362a16167/packages/webui-delivery/src/actions.ts#L98-L126)
evicts matching entries from the
[router's navigation cache](https://github.com/microsoft/webui/blob/1ebd233b3ba17f2c1a8a9f8dc7e2405362a16167/packages/webui-delivery/src/cache.ts).
For other writes, call `router.invalidateTags()` after success. Handle persistence and any server or
CDN invalidation separately.

The [official benchmarks](https://microsoft.github.io/webui/reference/benchmarks/) compare specific
configurations of a todo app. Server throughput and browser memory or paint timings come from
separate runs. Use the
[publisher's benchmark harness](https://github.com/microsoft/webui-benchmarks) to inspect payload
and transport differences. Recheck each relevant metric on the target workload before choosing a
renderer.

## Astro Islands Architecture

[Astro islands](https://docs.astro.build/en/concepts/islands/) illustrate two independent decisions
on the same page.

- **Client island.** Keep the description as HTML. For a server-rendered chart,
  [`client:visible`](https://docs.astro.build/en/reference/directives-reference/#clientvisible)
  delays loading and hydrating the interactive component until it approaches the viewport. The
  [client directive](https://github.com/withastro/astro/blob/828cedfc8053dff8adc671cd2b62734de5cfa228/packages/runtime/src/internal/client/visible.ts)
  uses an intersection observer. Check whether the controls are ready when reached.
- **Server island.** If the price can arrive later, a
  [`server:defer` component](https://docs.astro.build/en/guides/server-islands/) can keep the
  surrounding page cacheable. The
  [generated browser script](https://github.com/withastro/astro/blob/828cedfc8053dff8adc671cd2b62734de5cfa228/packages/runtime/src/internal/server/render/server-islands.ts)
  fetches separately rendered HTML. Provide a useful fallback if the request fails or scripts are
  unavailable. If the price must appear in the initial response, include it in request-time HTML
  instead.
