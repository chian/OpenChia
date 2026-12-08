"""What the root Episode's task calls through ``tools``, bound by name.

``ask_model`` puts each choice to the model. ``run_command`` is how the root
carries out, itself, the one exact command a built Episode prepared. ``now``
reads the clock once at the start of every go, so how long the run has taken
is a recorded reading that a go made again after a cut sees as it was.
Everything else the root does (reading the task statement, admitting measures,
tracing printed numbers, filling a statistical test's sheet) is in the root's
own files, which import what they use directly. Nothing is imported from
another Episode.
"""

from __future__ import annotations

from gpal.episodic_workflow.episode_support.clock import now
from gpal.episodic_workflow.episode_support.model_asking import ask_model
from gpal.episodic_workflow.episode_support.terminal_command import run_command

TOOLS = {
    "ask_model": ask_model,
    "run_command": run_command,
    "now": now,
}
