from gpal.episodic_workflow.episode_support.clock import now
from gpal.episodic_workflow.episode_support.model_asking import ask_model

TOOLS = {"ask_model": ask_model, "now": now}
