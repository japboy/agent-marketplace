# Rendering cache contracts

Trace one screen from its data source to a restored browser view. For each layer in use, record the
representation, reuse key, permitted audience, freshness limit, allowed stale behavior, and who
invalidates it after a change. Include prefetched routes and service workers when present. Carry the
original data age through layers so each copy cannot restart the budget.

## Example: product detail page

Assume a public description may lag publication by five minutes, a member price is confidential and
valid only until its server-issued expiry, and checkout requires current stock and price. This
example permits a pending price during navigation. When a price must appear in the initial HTML,
authorize and include it in a private response. Reuse only public fragments inside that response.

| Layer | Reuse contract | Refresh and invalidation owner |
| - | - | - |
| Server data cache | Key public descriptions by product, locale and revision. Read the authorized quote separately. | The publisher changes the revision and expires dependent data. |
| Static artifacts and rendered fragments | Reuse public HTML by route, locale, template version and input revision. Exclude member data. | The build or rendering service replaces affected artifacts on publication or template change. Bypass stale artifacts if regeneration exceeds the freshness limit. |
| CDN and browser HTTP cache | Include product and locale in the URL or vary on the locale header used. Limit public reuse to the remaining five-minute budget. | The origin sets freshness and validators. The CDN purges affected variants on publication. Browser copies expire or revalidate independently. |
| Application data and router cache | Reuse the public shell by route and variant. Keep member quotes out of shared HTML and prefetch payloads. Return quotes with `Cache-Control: no-store`. | The client discards the displayed quote on variant, account, or permission changes. Ignore late responses from an earlier selection or session. |
| Restored document | Preserve scroll position, selected variant, and unsent quantity where valid. Mask confidential fields before suspension and keep them hidden until access is confirmed. | On a back/forward cache restore (`pageshow` with `event.persisted` true), the page checks the session and fetches a fresh quote. |

[HTTP caching](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching) governs HTTP
responses. A cache key or `Vary` cannot grant access.
[Authorize every protected request](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html#validate-the-permissions-on-every-request),
including mutations. On revocation or logout, clear affected application copies and pending work
across tabs. A new `no-store` response cannot erase earlier copies.

## Check transitions and failures

- On navigation, show the destination shell with pending price and stock. Prevent a previous
  product's quote from appearing under the new title. On a return to the same screen, preserve
  keyboard focus where valid. A background refresh should leave edits and focus intact.
- Distinguish
  [tab visibility from window focus](https://developer.mozilla.org/en-US/docs/Web/API/Page_Visibility_API)
  and [history restoration](https://web.dev/articles/bfcache). On renewed visibility or focus,
  coalesce pending checks and refresh expired data. On refresh failure, keep only content within its
  permitted age, show a retry, and disable actions requiring a verified quote.
- At checkout, the server verifies access, price, and stock. After a successful write, invalidate
  affected inventory and cart entries. On rejection, undo optimistic changes and retain the user's
  input. If the outcome is unknown, reconcile with the server before retrying.

Test a warm cache across account switches, revocation in another tab followed by Back, rapid variant
changes with out-of-order replies, and failed refresh or checkout. Verify the visible values, focus,
allowed actions, and requests at each step.

## Verify history restoration

[HTTP freshness and browser history](https://httpwg.org/specs/rfc9111.html#history.lists) are
separate. Report what each check establishes.

- A passing Playwright `page.goBack()` checks history navigation.
  [Playwright disables BFCache by default](https://playwright.dev/docs/navigations#backforward-cache-bfcache)
  and does not support testing restores even when explicitly enabled.
- A simulated event tests the handler's response to its inputs. It cannot establish that a browser
  restored the document.
- In a regular browser, navigate away and back. Count a BFCache restore only when the browser fires
  `pageshow` with
  [`event.persisted === true`](https://developer.mozilla.org/en-US/docs/Web/API/PageTransitionEvent/persisted).
  Verify that the page rechecks the member price and stock while preserving valid input, focus and
  scroll position. If the signal is absent, report the restore path as unverified.
