from .support.clock import now
from .support.file_tools import write_file
from .support.model_asking import ask_model

TOOLS = {"ask_model": ask_model, "now": now, "write_file": write_file}
