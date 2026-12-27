---
name: term-translation-research
description: >
  Research and compare term translations for any language pair. Use when
  checking whether a term is established, choosing wording by region or
  audience, or resolving terminology conflicts with cited evidence.
  For ordinary passage translation or rewriting, use the relevant writing
  workflow instead.
---

# Term Translation Research

Define the concept before comparing words. Support each recommendation with evidence for the
intended audience. Keep research stages, status codes and confidence ratings internal unless the
user explicitly asks for them.

## R0 Define the request

Read the request, surrounding text, relevant conversation and supplied materials first. Respect
limits on questions, sources and searches. Identify the source term, language pair, audience and
use. Check the field, region, script and jurisdiction when they affect the choice.

Use the evidence to distinguish plausible meanings. A term's popularity cannot establish what the
speaker meant. Check whether the remaining uncertainty would change the requested result.

- If the context identifies the meaning, proceed. If several readings support the same wording, give
  that wording without claiming the intended sense is known.
- If different readings require different wording and the user needs a single choice, ask one
  focused question when possible. Request a detail that separates the readings, such as the original
  sentence or where the label appears. Wait before choosing. Apply the reply to the original request
  and reassess any remaining ambiguity.
- If the meaning is still open and clarification is unavailable, prohibited or unnecessary because
  the user wants alternatives, give conditional options and explain what remains unknown. If no
  option is supportable, say what is missing.

When the context is clear but usage is uncertain, investigate it within the permitted sources.

## R1 Plan the search

Prefer primary sources that document the exact concept and wording for the audience. Keep these
usage layers separate.

- **Domain-specific** — Check the organization's own glossary, policy, records or published wording
  for local definitions and naming constraints.
- **Industry** — Check the responsible regulator, standards body, professional association or
  discipline's publications for usage in that field and jurisdiction.
- **General** — Check target-language dictionaries, regional corpora and material written for the
  intended readers for familiar wording and possible misunderstandings.

When you need a starting point for public research, consult the relevant section of the
[source directory](references/REFERENCE.md). Choose sources outside the directory whenever they
better match the language, region or field.

Before searching, budget up to three authoritative sources per applicable layer and two additional
checks for conflicts or freshness across the task. Extend the budget once only if the user requests
broader research or a material contradiction requires it. State the extension and reason.

## R2 Collect evidence

Look for what the target community calls the concept in its own language and script. Search by
definition as well as by candidate, including local variants. Check each requested locale
independently. A source-language definition can establish the meaning while leaving the translation
unverified. A translation through another language is only a lead until checked in the target
language.

For each candidate, record the language pair, locale, audience, layer, publisher, entry or passage,
and how it supports or conflicts with the proposed meaning. Record a direct link or, for private or
supplied material, a precise file, section or record identifier. Search counts, machine translations
and generated summaries are leads only.

For a named source, locate the entry for the target term and check the definition against the source
term. If a lookup fails, try the publisher's other language view or a shared record identifier
within budget. Cite the exact entry and any separate provision needed for the explanation. If the
entry remains inaccessible, disclose that limit.

Record publication or update dates when available, retrieval and verification dates, and freshness
(`current`, `stale`, `unknown`, or `not-time-sensitive`). Check for superseded editions, competing
meanings, acronyms and labels already in use.

## R3 Compare candidates

Compare meaning, authority, adoption, clarity and conflicts for each audience and locale. Apply
binding terminology within its scope. When labels collide, preserve the established meaning and
qualify or rename the other label. Explain any disagreement between sources.

Internally assign one status per candidate in each context. A single local usage supports only a
claim about that usage.

| Status | Evidence for the decision |
| - | - |
| `established` | The governing source prescribes this wording for this concept, or independent authoritative sources show consistent use in the target community. |
| `preferred` | Evidence favors this choice for the stated audience, but wider adoption is uncertain. |
| `acceptable` | The wording fits the concept and has no material conflict, with limited support for choosing it over alternatives. |
| `descriptive` | A plain explanation helps readers understand the concept. Identify it as an explanation. |
| `avoid` | Evidence shows a different meaning, obsolete usage, a naming conflict or a misleading implication. |
| `unverified` | Evidence is missing, too old or too ambiguous to support a decision. |

Rate confidence separately. Use `high` for current, authoritative evidence matching the concept and
scope, `medium` for sound but limited support, and `low` for weak, indirect or missing evidence.

## R4 Give the translation

Lead with the wording the reader can use. Follow the requested length and format. If the user asks
for a term alone, give just the term when the evidence supports it. Otherwise explain the decisive
evidence briefly. Link to the supporting passage beside the claim or identify the supplied record.
Describe material uncertainty in the reader's language, including when a suggestion is provisional
or applies only to one community.

When alternatives matter, explain which difference in meaning, register or usage changes the choice.
A short example or comparison table can clarify regional or audience differences. Discuss
terminology management only when requested.

Record `R4 Complete` internally once the evidence supports the decision and you have checked scope,
freshness and conflicts. Record `R4 Unverified` if permitted research leaves a necessary claim
unresolved. Preserve verified findings alongside any gaps. Keep pending questions open.

For skill evaluation only, use the [test cases](evals/evals.json).
