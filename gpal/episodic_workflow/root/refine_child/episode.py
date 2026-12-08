"""The tools the refining Episode uses, bound by name: asking its model for one step a go, replaying a recorded run
under other settings, and writing the settings file. Every tool is the library's; nothing is defined here."""

from gpal.episodic_workflow.episode_support.file_tools import write_file
from gpal.episodic_workflow.episode_support.model_asking import ask_model
from gpal.episodic_workflow.episode_support.settings_replay import replay_settings

TOOLS = {
    "ask_model": ask_model,
    "replay_settings": replay_settings,
    "write_file": write_file,
}
