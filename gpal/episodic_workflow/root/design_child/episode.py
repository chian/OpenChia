"""The tools the Episode that designs one child Episode folder uses, bound by name.

A sitting reads and writes the files of the folder; the model chooses each go;
the checks report facts about the folder, reports_rows only when the parent
gave claims. Every tool is the library's, imported from
``gpal.episodic_workflow.episode_support``; nothing is defined here and nothing
is imported from another Episode.
"""

from gpal.episodic_workflow.episode_support.episode_folder_checks import (
    a_go_can_adjust,
    a_go_can_be_made,
    asked_is_offered,
    binds_library_tools,
    credit_responds,
    estimator_behaviour,
    folder_loads,
    report_is_a_report,
    reports_rows,
    runs_its_own_chain,
)
from gpal.episodic_workflow.episode_support.model_asking import ask_model
from gpal.episodic_workflow.episode_support.sitting import sitting

TOOLS = {
    "sitting": sitting,
    "ask_model": ask_model,
    "folder_loads": folder_loads,
    "binds_library_tools": binds_library_tools,
    "a_go_can_adjust": a_go_can_adjust,
    "a_go_can_be_made": a_go_can_be_made,
    "runs_its_own_chain": runs_its_own_chain,
    "credit_responds": credit_responds,
    "estimator_behaviour": estimator_behaviour,
    "asked_is_offered": asked_is_offered,
    "report_is_a_report": report_is_a_report,
    "reports_rows": reports_rows,
}
