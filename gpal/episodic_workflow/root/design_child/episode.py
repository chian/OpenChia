"""The tools the Episode that designs one child Episode folder uses, bound by name.

A sitting reads and writes the files of the folder; the model chooses each go;
the checks report facts about the folder. Imports nothing from another
Episode.
"""

from function_library.episode_folder_checks import (
    asked_is_offered,
    credit_responds,
    estimator_behaviour,
    folder_loads,
    report_is_a_report,
    runs_its_own_chain,
)
from function_library.model_asking import ask_model
from function_library.sitting import sitting

TOOLS = {
    "sitting": sitting,
    "ask_model": ask_model,
    "folder_loads": folder_loads,
    "runs_its_own_chain": runs_its_own_chain,
    "credit_responds": credit_responds,
    "estimator_behaviour": estimator_behaviour,
    "asked_is_offered": asked_is_offered,
    "report_is_a_report": report_is_a_report,
}
