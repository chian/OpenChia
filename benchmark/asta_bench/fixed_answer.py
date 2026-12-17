"""A given answer as an AstaBench solver, for grading answers outside any Episode run: the answer of each sample is
read from a file and handed to the task's own scorer. No model is called, no wall is started, no tool of the task is
used and no Episode folder is run. setup.sh calls the harness with it when it is given --answers DIR:

  setup.sh sqa_dev TRIAL --answers DIR
  grade.sh TRIAL

DIR holds one file a sample, named by the sample's id and nothing more. The file's whole content goes to the scorer the
way solver.py hands over the answer file a run left: read as UTF-8 with what is not UTF-8 replaced, made the completion
of a ModelOutput of the model "gpal", and appended as the assistant's message. So the scorer is given what it would
have been given had a run ended with that file as its answer, and the task, its dataset, its setup and its scorer are
the benchmark's own, unchanged.

A sample that has no file is never scored as an empty answer: the solver raises, so the harness ends that sample in
an error and gives it no score. setup.sh selects only the samples that have a file, so none is begun.
"""

from __future__ import annotations

import hashlib
from pathlib import Path

from inspect_ai.model import ChatMessageAssistant, ModelOutput
from inspect_ai.solver import Generate, Solver, TaskState, solver


@solver
def fixed_answer(answers: str) -> Solver:
    """The file ANSWERS/<sample id> as the answer of each sample."""

    folder = Path(answers).resolve()
    if not folder.is_dir():
        raise RuntimeError(f"the folder of answers {folder} is not a folder")

    async def solve(state: TaskState, generate: Generate) -> TaskState:
        file = folder / str(state.sample_id)
        if not file.is_file():
            raise RuntimeError(f"no answer is given for this sample (no file {file}): it is not scored")
        text = file.read_text(encoding="utf-8", errors="replace")
        # Which file was graded, kept with the score in the log: its path as given, where it really is, and its hash.
        state.metadata["fixed_answer"] = {"file": str(file), "from": str(file.resolve()),
                                          "sha256": hashlib.sha256(file.read_bytes()).hexdigest()}
        state.output = ModelOutput.from_content(model="gpal", content=text)
        state.messages.append(ChatMessageAssistant(content=text))
        return state

    return solve
