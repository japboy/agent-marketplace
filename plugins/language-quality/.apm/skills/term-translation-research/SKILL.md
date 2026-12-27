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
intended audience. Mark unsupported candidates `unverified`.

## R0 Defined

Identify the source term and language, the target language or languages, the field, the audience and
where the wording will appear. Record the region, script and jurisdiction when relevant. Define the
concept in one sentence and distinguish it from other senses of the same word.

If a missing detail would change the decision, ask one concise question when allowed. Otherwise
state any assumptions and keep unresolved meanings separate.

## R1 SearchPlanned

Respect the user's limits on sources and searches. Inspect supplied material first. Prefer primary
sources that document the exact concept and wording for the audience. Keep these usage layers
separate.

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

## R2 EvidenceCollected

Look for what the target community calls the concept in its own language and script. Search by
definition as well as by candidate, including local variants. Check each requested locale
independently. A source-language definition can establish the meaning while leaving the translation
unverified. A translation through another language is only a lead until checked in the target
language.

For each candidate, record the language pair, locale, audience, layer, publisher, entry or passage,
and how it supports or conflicts with the proposed meaning. Link directly to the evidence beside the
claim. For private or supplied material, use a precise file, section or record identifier when a
link is unavailable. Search counts, machine translations and generated summaries are leads only.

Record publication or update dates when available, retrieval and verification dates, and freshness
(`current`, `stale`, `unknown`, or `not-time-sensitive`). Check for superseded editions, competing
meanings, acronyms and labels already in use.

## R3 CandidatesCompared

Compare meaning, authority, adoption, clarity and conflicts for each audience and locale. Apply
binding terminology within its scope. When labels collide, preserve the established meaning and
qualify or rename the other label. Explain any disagreement between sources.

Assign one status per candidate in each context.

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

## R4 Decision

Lead with the wording the reader can use in the requested context. Give the established term when
one fits. If the evidence supports only a provisional translation, label it as such. If the meaning
is unresolved, show which interpretation each plausible translation would convey.

Explain briefly how the wording preserves the intended meaning for the audience, citing the decisive
evidence. Give the status and confidence for each recommendation. When alternatives matter, explain
the difference in meaning, register or usage that changes the choice. Show the term in a short
phrase or sentence when that makes the distinction clearer.

Use a table when it clarifies how the choice varies by audience or locale. Include only the
distinctions relevant to their decision. Discuss terminology management only when requested.

State any material uncertainty and explain why research stopped. Use `R4 Complete` when the
recommendation meets its evidence threshold, scope is clear, and freshness, conflicts and material
contradictions are accounted for. Use `R4 Unverified` when a required check or claim remains
unsupported within the permitted research budget. Preserve verified findings for other locales.

For skill evaluation only, use the [test cases](evals/evals.json).
