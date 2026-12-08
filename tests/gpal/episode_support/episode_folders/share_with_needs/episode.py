from gpal.episodic_workflow.episode_support.file_tools import write_file
from gpal.episodic_workflow.episode_support.model_asking import ask_model
from gpal.episodic_workflow.episode_support.statistical_tests import count_out_of
from gpal.episodic_workflow.episode_support.terminal_command import run_command

TOOLS = {"ask_model": ask_model, "run_command": run_command, "write_file": write_file, "count_out_of": count_out_of}
