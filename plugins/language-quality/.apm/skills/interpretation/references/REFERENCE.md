# Interpretation References

The sources below motivate the approach. Only evidence from the actual exchange and its context can
establish what a particular speaker meant.

## Conceptual sources

This skill borrows *plan knowledge* from program comprehension. Listeners may know what to do
without knowing why, or know the goal without knowing which action was agreed on. The skill asks
which connections each listener needs help making. For the original programming context, see the
[full text of Pennington's paper](https://www.cs.kent.edu/~jmaletic/cs69995-PC/papers/pennington87.pdf),
pp. 307–309.

| Source | What it supports in this skill | Boundary |
| - | - | - |
| Nancy Pennington, [“Stimulus Structures and Mental Representations in Expert Comprehension of Computer Programs”](https://doi.org/10.1016/0010-0285(87)90007-7) (1987), pp. 307–309 | Defines program plan knowledge as patterns of instructions that work together to accomplish functions, in contrast with text-structure knowledge. | Cites earlier work by Rich, Shrobe, Waters, Soloway, and Ehrlich; it does not establish who coined the term or show that plan knowledge dominates initial comprehension. Its subject is programs, not AI conversation. |
| Felienne Hermans, [*The Programmer's Brain*, chapter 5](https://livebook.manning.com/book/the-programmers-brain/chapter-5/), especially “Text knowledge vs. plan knowledge” (§5.3.1 in the published book) | Later explanation of plan knowledge as understanding what a code creator planned or aimed to achieve, beyond surface details. | A later exposition, not the term's original source. Applying the concept to a speaker's remark is this skill's analogy, not a tested interpretation method from the book. |
| Herbert H. Clark and Susan E. Brennan, [“Grounding in Communication”](https://web.stanford.edu/~clark/1990s/Clark,%20H.H.%20_%20Brennan,%20S.E.%20_Grounding%20in%20communication_%201991.pdf) (1991), pp. 128–129, 132–133 | Participants seek evidence of understanding sufficient for their current purpose; a listener's relevant next turn can supply evidence, and a revealed misunderstanding calls for repair. | Sufficient understanding is contextual. The source does not require a readback or confirmation question after every relay. |
| Council of Europe, [CEFR Mediation](https://www.coe.int/en/web/common-european-framework-reference-languages/mediation) and [*CEFR Companion Volume*](https://rm.coe.int/common-european-framework-of-reference-for-languages-learning-teaching/16809ea0d4) (2020), §2.5 and pp. 114–118 | Mediation can occur within one language or across languages. The descriptors cover differences in domain knowledge, relevant background, links to prior knowledge, audience-appropriate language, clarification, and misunderstandings or disagreements. | The CEFR describes language mediation competencies; it does not prescribe this skill's output structure or access to agent memory. |

## Professional interpreting practice

- NAATI,
  [*Interpreter Certification: Knowledge, Skills and Attributes*](https://www.naati.com.au/wp-content/uploads/2020/02/Knowledge-Skills-and-Attributes_Interpreter.pdf)
  (2016), §§5.5, 5.6.1 and 5.6.2. Thematic competency covers the subject, terminology, setting,
  audience and interlocutors. Discourse analysis identifies what participants use language to
  achieve. Discourse management includes asking about unclear expressions and letting the other
  party know when this happens.
- AUSIT,
  [*Code of Ethics and Code of Conduct*](https://ausit.org/wp-content/uploads/2024/09/AUSIT-Code-of-Ethics-and-Code-of-Conduct.pdf)
  (2012), §§5.1–5.4, 6.1, 7.4, Int1 and Int8. Practitioners seek background material, preserve
  content and intent, request clarification where possible and keep interpreting distinct from
  advice. Int8 addresses requests for repetition, rephrasing or explanation in dialogue.

Both documents address professional human interpretation, principally between languages. Neither
specifies same-language mediation, an agent interpreting its own answer, or use of session memory.
AUSIT Int12 also leaves judgments about participants' understanding to the participants; its code is
not the basis for the skill's grounding check. The grounding rationale above comes from Clark and
Brennan, and the check does not certify a listener's understanding.

## Applying the ideas to an agent

This skill asks the same questions about each participant. What do they know, want and assume? What
constrains their choices? Profiles, personal recollections, session memory and project records are
possible sources of evidence. Each can be incomplete or out of date. The agent may also have to
account for its own work and correct an earlier answer.

When the agent is the listener, three questions matter. How broadly did the user phrase the request?
What work does the exchange establish? Which choices has the user delegated? A general statement can
refer to a specific agreement. A concrete example can illustrate a wider task. Sometimes the request
is already precise. A shared purpose can guide either diagnosis or repair without deciding which the
user asked for.

When the agent explains something to others, each listener's purpose guides how much of the context
to convey. These applications of plan knowledge to agent behavior are design choices for this skill.
The sources above do not define an agent's authority to act.
