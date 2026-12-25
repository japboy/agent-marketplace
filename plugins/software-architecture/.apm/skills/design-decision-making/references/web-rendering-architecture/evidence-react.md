# React rendering and deployment examples

Use these examples to trace where HTML is produced, which code runs in the browser, and what the
deployment actually serves. Check the project's framework version and hosting target before applying
a version-specific example. Start with HTML and native controls. Add browser code only for an
interaction that the browser cannot provide on its own.

## React component boundaries

In the
[Next.js App Router](https://nextjs.org/docs/app/getting-started/server-and-client-components),
Server Components produce the React Server Component payload. Next.js uses that payload and Client
Components to generate initial HTML. The browser hydrates Client Components. `"use client"` marks a
module boundary. It alone establishes neither browser-only rendering nor an independently scheduled
island. For read-only content, keep the component on the server and account for the framework
runtime and payload still sent to the browser.

[Amplify UI for React](https://ui.docs.amplify.aws/react/getting-started/usage/nextjs) illustrates
this boundary. Wrap an interactive Amplify UI control in a Client Component and keep surrounding
data access and static content in Server Components where possible. Inspect the wrapper's imports to
check what enters the client bundle. If an HTML form already meets the interaction requirements,
keep the native control and avoid adding a client dependency.

## Data, mutations, and portability

A Next.js Server Component can
[read from a database](https://nextjs.org/docs/app/getting-started/fetching-data) without a browser
fetch. A [Server Action](https://nextjs.org/docs/app/guides/forms) can save a form submission and
[expire tagged data](https://nextjs.org/docs/app/getting-started/revalidating) with `updateTag` so
the author sees the change immediately. For public pages that tolerate stale content,
[incremental static regeneration (ISR)](https://nextjs.org/docs/app/guides/incremental-static-regeneration)
can refresh cached HTML without rebuilding the whole site.

This integration reduces client coordination. When replacing Next.js, account for the form
submission protocol, cache keys, invalidation triggers, and regeneration policy. When changing
hosts, test those behaviors on the target before estimating migration work. The presence of an
adapter alone says little about portability.

- [OpenNext on Cloudflare](https://opennext.js.org/cloudflare/caching) separates incremental
  storage, a queue to deduplicate timed regeneration, and a tag cache for on-demand invalidation.
  Provision the capabilities the route uses. Plain SSR needs no such cache setup.
- In
  [Upwind's custom cache handler test](https://github.com/arkorlab/upwind/blob/main/tools/deploy-tests/REVIEWED.md#a-cache-handler-of-the-applications-own),
  a process-local map misses tag invalidations recorded in a separate cache host. Check that the
  configured handler observes invalidations across instances. Test both the author's next read and
  an independent visitor's cached response.

## Routing and hosting

- [Next.js 16.5's experimental Go support](https://nextjs.org/blog/native-languages-in-nextjs)
  illustrates the separation between request routing and rendering. In the first phase of the `next
  start` rewrite, the Go server handles matching `route.go` requests directly and forwards React
  rendering, Server Actions, and JavaScript or TypeScript routes to Node.js. Measure page rendering
  separately from Go endpoint throughput. Moving routing to Go leaves the page's browser JavaScript
  requirements unchanged.
- For AWS Amplify, check the hosting generation before relying on streaming SSR.
  [Amplify Hosting compute](https://docs.aws.amazon.com/amplify/hosting/userguide/nextjs-isr.html)
  documents a streaming limitation, while the
  [newer Amplify feature matrix](https://docs.aws.amazon.com/amplify/latest/userguide/ssr-supported-features.html)
  lists response streaming. Verify incremental delivery through the deployed URL. If the host
  buffers the response, check whether a complete HTML response meets the latency target before
  adding client fetching.
- The [Upwind Next.js adapter](https://github.com/arkorlab/upwind) provides a
  [deployment fixture](https://github.com/arkorlab/upwind/blob/main/fixtures/next-external-output/README.md)
  that requests a dynamic route and checks server and client markers in the response. With scripts
  delayed, verify that the initial HTML still supports the intended reading and navigation tasks.
  Then exercise the enhanced control after hydration.
