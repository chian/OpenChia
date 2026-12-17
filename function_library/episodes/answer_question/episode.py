from function_library.clock.clock import now
from function_library.file_tools.file_tools import write_file
from function_library.judging.judging import judge_file
from function_library.model_asking.model_asking import ask_model

TOOLS = {"ask_model": ask_model, "now": now, "write_file": write_file, "judge_file": judge_file}
