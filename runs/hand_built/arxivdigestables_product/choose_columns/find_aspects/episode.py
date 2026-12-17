from .support.clock import now
from .support.model_asking import ask_model
from .support.terminal_command import run_command

TOOLS = {"ask_model": ask_model, "now": now, "run_command": run_command}
