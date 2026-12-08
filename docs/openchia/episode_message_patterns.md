# What the owner's edits to Episode messages have in common

Worked out on 2026-12-07 from 52 edits with their triggers
(`message_edit_cases_openchia.md`, `message_edit_cases_gene_annotation_episode.md`,
`message_edit_cases_episodic_and_orbital.md`) and the owner's 242 prompts on the
subject (`episode_message_passing_sources.md`). Cases are cited by repository and
date; read them there, word for word.

## The one criterion

A message is right when it separates the situations that call for different next
decisions by its receiver, and only those.

- Two situations in which the receiver should choose differently must give
  different messages. (The owner's test: "could omitting it change which next
  action is valid, what work would be duplicated, or how a returned result can be
  used? If yes, include it.")
- Variation that changes no choice must not reach the message.

Every edit in the cases restores one of four things.

## 1. A fact the decision turns on was missing: add exactly that fact

The run showed the receiver choosing wrongly, or repeating itself, because two
different situations looked the same to it.

- Not looked against looked and found nothing. gene_annotation 2026-11-21: 100
  hits "carry no function" became `not_asked_hit_count` and
  `no_product_hit_count` ("unknown, not absent"). episodic 2026-10-14: reading
  coverage by examined, reviewed and unexamined ranges ("Unexamined text cannot
  support an absence claim").
- Can more be earned here. gene_annotation 2026-12-01: the root re-ran one child
  87 times until the child returned `remaining_max_potential`.
- Done against still open. gene_annotation 2026-11-29: two lists, `history` (what
  was done, with its credit) and `choices`. OpenChia 2026-10-05: the whole
  iteration history with rejection reasons, because "all 8 does is allow limit
  cycles that are 8 steps long".
- Found but not finished against not found. episodic 2026-10-14: a failure record
  that names what was extracted, where, and that it was still unreviewed.
- Which kind of failure. OpenChia 2026-10-03 and 10-06: missing against
  unexpected keys; an absent prerequisite against a failed implementation; a
  returned need with what is missing and what the parent should assign.
- What the child is for. gene_annotation 2026-11-21: a parent read papers itself
  until its child was described as where the grading happens and what comes back.
- Which work earned the credit. orbital 2026-10-19: the parent asks, before
  launch, for the observation that raised its score. The owner's invariant:
  "Actual progress, recorded state, communication to the responsible episode, and
  credit assignment must describe the same work."
- Waiting. gene_annotation 2026-11-10: a running job's status passes up through
  each parent so each can choose other work; an unfinished job makes the forecast
  unknown, never zero.

## 2. Something no option depends on was in the message: take it out

The run showed overflow, or the receiver copying or following what it should
never have seen.

- Identifiers and bookkeeping: hashes, audit references, internal keys
  (OpenChia 2026-10-04, 10-06; orbital 2026-10-18).
- Bodies in place of what changed: whole child reports, evidence records, every
  item listed (OpenChia 2026-10-03; episodic 2026-10-09; gene_annotation
  2026-12-04: "No option of the decision is about one call without a rival").
- The parent's whole scope or field list handed to a child (episodic 2026-10-13;
  OpenChia 2026-10-06: 114 rows became 15 assigned and 99 kept apart).
- Yield tables, time, cost, the parent's own yields in a child's or a model's
  context (gene_annotation 2026-11-19, 11-26).
- A field for something the receiver does not own, even empty (OpenChia, ADR
  0011: "absent, not an empty list to fill").
- The answer itself fed in from above (gene_annotation 2026-11-25: "the root
  finds the annotation, it is not handed one").

## 3. A model re-told what the record already held: copy it by code

The run showed a re-telling that was wrong, vague or uncontrolled.

- orbital 2026-10-19: a composing model reported the wrong best score though the
  right one was in its input. Facts are now copied from the saved observation;
  the child fills only interpretation fields, in its own conversation.
- episodic 2026-10-16: the findings paragraph became a closed JSON projection of
  recorded work.
- gene_annotation 2026-11-07 and 11-10: no model-written qualification; no model
  writing its child's return form ("The parent chooses the work, not the wire
  format").
- orbital 2026-10-17: every requested field has a closed type, so no free text.

## 4. The fact was there in terms the receiver could not use: say it in its terms

The run showed the receiver handed the right thing and still unable to act.

- Names it has to write back (OpenChia 2026-10-06: specification addresses, not
  host keys; orbital 2026-10-18: its own run numbers).
- Literal values it must pick from, each with its meaning (OpenChia 2026-10-04;
  gene_annotation 2026-11-19: the objective is one value of the child's own
  list).
- The offer matches what is accepted (OpenChia 2026-10-06: a template that
  invited what admission refuses; prefilled keys and one worked example).
- A refusal is part of the next decision's input, naming the field, and each
  attempt is seen by the yield estimator (gene_annotation 2026-11-23: one form
  asked 134 times out of sight; orbital 2026-10-18; OpenChia 2026-10-09).
- The state as it stands, not the last event (gene_annotation 2026-11-07:
  action, result and credit on one row; 2026-11-23: a last child that found
  nothing no longer empties the finding).

## How every one of these edits was found

Someone looked at one real decision that came out wrong, at what the receiver
was shown at that moment, and asked which two situations it could not tell
apart, or what it was shown that no choice depended on. That is the method.

## Who decides what

- The parent chooses the work and asks for what its next decision needs. It does
  not dictate how the child executes (gene_annotation 2026-11-21: "that
  rescaling should be something the agent does").
- Each Episode builds its own messages, in its messages files: code fills what
  is fixed, its own model fills the rest of a form (gene_annotation 2026-11-27).
  No form compiler shared across Episodes (2026-11-10).

## As a test of a built Episode

Give the Episode pairs of situations that call for different decisions by its
parent, and compare the reports: the subject found against a similar one found;
searched and empty against not searched; an error against nothing; more to earn
against exhausted. The reports must differ. Then give it pairs that differ only
in bulk, order or identifiers. The reports must not.
