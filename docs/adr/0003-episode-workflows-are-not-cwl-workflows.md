# ADR 0003: Episode workflows are not CWL workflows

Status: Proposed

Implementation: the Episode model described here is implemented, as the folder
contract in `episode_runtime/`, the loop in `method_loop/` and GPAL's Episodes. The CWL composition in
"Consequences" is a direction, not a commitment.

Restated on 2026-12-12 in the terms of Episode folders, when OpenChia moved to
the GPAL scheme ([ADR 0012](0012-openchia-follows-the-gpal-scheme.md)). The
decision is unchanged; the machinery it was first argued over (registered
numeric functions, closed handoff records, attested isolated Runs) is gone.

## Context

OpenChia's first real workflow was the BV-BRC RAGstack `asm-next` parameter
and structure study. That places OpenChia in a domain where the Common Workflow
Language is the established standard, with several independent engines
(`cwltool`, Toil, Arvados, StreamFlow, REANA), a large corpus of tool
descriptors, and CWLProv for provenance.

Any bioinformatics collaborator will ask why OpenChia defines its own Episode
structure instead of emitting CWL. This record states the reason so it can be
argued with rather than inferred from the code.

The two models are not alternatives at the same layer, and conflating them has
a cost: it invites either reinventing what CWL already does well, or forcing a
stopping rule into a standard that cannot express it.

## Decision

OpenChia models a workflow as a nested tree of Episode folders rather than as
a CWL workflow graph, because the two answer different questions.

**A CWL workflow describes a graph of deterministic process invocations whose
shape is known before execution. An Episode describes a question pursued by
repeated goes, where the Episode's own fitted formula decides at run time
whether another go is worth it.**

Four properties of an Episode have no CWL expression. Each is load-bearing.

### 1. A stopping rule under uncertainty

A CWL workflow is an acyclic graph. `scatter` gives bounded iteration over an
array whose length may be known only at run time; `when` gives conditional
execution. Neither expresses *continue while one more go is expected to add
enough to be worth it*.

An Episode folder's `yield_estimator.py` defines `FORMULA`, `SETTINGS`,
`fit(record, settings)` and `should_stop(fit_result, settings)`. `fit` fits a
formula to how credit has been coming in, go by go and by real time, and
`should_stop` is the only thing that ends the Episode: never a model saying
"done", never a counter. The library's estimators
(`function_library/yield_estimators/`) and its ready stop rules
(`finite_target`, `bounded_quality`, `open_search`) are fitted formulas of this
kind.

Loop constructs have been discussed for CWL and exist as engine extensions,
but they are `while`-style control flow. They fit no formula to the record and
carry no notion of diminishing returns.

### 2. Credit is first-class and deliberately non-compositional

CWL has no vocabulary for partial success: a step's process exits zero or
non-zero. An Episode's `credit.py` measures, as a finite number with its
`MEANING` in words, how much of its own question is established, and finding
out that an approach fails counts.

A parent does not sum its children's credit. It reads a child's report through
its own `messages/read_from_child.py` and measures progress on its own question
with its own `credit.py`. Progress is not additive up the tree; each level
measures on its own terms.

### 3. Non-determinism is assumed, not fought

CWL's central promise is reproducibility: the same inputs in the same container
give the same outputs. An Episode asks a model at its goes, so re-execution will
not match, and the model is a swappable transport.

OpenChia promises something else: that a run is **recorded and continuable**.
Every message, tool call (when made and when it returns), go, credit, fit, stop
decision and report is a line of `record.jsonl` written as it happens; a run cut
off anywhere is continued from its record without making a finished go again;
a folder whose files have changed is a new Episode, told apart by its content
hash; and every change to a folder is kept as a version with what was learned
of it (`function_library/versions/version_tree.py`). **Reproduce versus record.**
Conformance to CWL would imply a guarantee OpenChia cannot make.

### 4. Untrusted content is a structural concern

In CWL, data flowing between steps is inert; nothing downstream reads it as an
instruction, so prompt injection is not a category that exists.

In OpenChia a model reads what came back. A child is sent one message and sends
one report, each in a checked form
(`episode_runtime/episode_folder_messages.py`): the parent receives the pieces it
asked for, and what it takes from them is its own `read_from_child`'s choice.
Text a command printed or a page held is data inside a finding; the parent's
own task and credit decide its next go. A benchmark's answers are kept from
Episodes by a sandbox around the whole run, never by instruction.

## Consequences

### What this costs

Against CWL, OpenChia gives up:

- a standard with several independent engines; OpenChia has one runner
  (`episode_runtime/folder_runner.py`);
- a mature type system for scientific data (`File` with `secondaryFiles`,
  `Directory`, records, enums); a message's `given` and a report's `found` are
  JSON values, and a path in them is relative to the run's working folder;
- a large corpus of tool descriptors, and container and resource requirements
  as standard vocabulary;
- CWLProv and portability across established HPC and cloud schedulers;
- the simplicity of interpreting declarative data. An Episode is a folder of
  Python, so OpenChia also owns what makes such folders trustworthy to run:
  the folder checks, the prebuilt folder tests, the graders and the version
  tree in GPAL.

**If a workflow is a static DAG of deterministic tools, CWL is the right choice
and an Episode is overkill.** An Episode earns its complexity only where there
is a real decision, under uncertainty, about whether another go is worth it.

### Where the two compose

They are not competitors at the same layer. The natural arrangement is
**the Episode as the adaptive outer loop, CWL as the deterministic inner tool
execution**: a go runs a CWL `CommandLineTool` or sub-workflow with the single
command tool (`function_library/commands/terminal_command.py`), as it runs any
command, and the Episode reads what came back, assigns credit, and its yield
estimator decides whether another go is worth it.

This direction may also help the library. The shelves of `function_library/`
say what each entry is for in words (`statistical_tests/library_entries.py`);
CWL tool descriptors are a better-specified way to describe a reusable tool with
typed arguments, and could describe the tools a go calls.

Nothing here commits OpenChia to that. It records that the Episode is not an
attempt to replace CWL, and that the boundary between them is the decision to
take another go.

### Open question

Whether messages and reports should carry CWL's data types (`File`,
`Directory`, `secondaryFiles`) instead of plain JSON values and relative paths.
Deferred until a run needs to carry file artifacts between Episodes in a way the
working folder does not already serve.
