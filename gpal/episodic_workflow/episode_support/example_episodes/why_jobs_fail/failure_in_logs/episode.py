from gpal.episodic_workflow.episode_support.clock import now
from gpal.episodic_workflow.episode_support.model_asking import ask_model
from gpal.episodic_workflow.episode_support.terminal_command import run_command

TOOLS = {"ask_model": ask_model, "run_command": run_command, "now": now}
