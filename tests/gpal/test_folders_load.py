"""The root Episode's folder and the designing Episode's folder load, and the words they show a model can be built.

A folder whose file does not parse cannot run at all, so this is checked by loading them as a run does.
"""

from pathlib import Path

import gpal.episodic_workflow.root as root_package
from episode_runtime.episode_folder import load

ROOT = Path(root_package.__file__).parent


def test_the_root_folder_and_the_designing_folder_load_as_a_run_loads_them():
    for folder in (ROOT, ROOT / "design_child"):
        assert load(folder) is not None


def test_the_words_each_shows_a_model_are_built_and_name_every_statistical_test():
    from gpal.episodic_workflow.episode_support.statistical_tests import TESTS
    from gpal.episodic_workflow.root import task_words as root_words
    from gpal.episodic_workflow.root.design_child import task as design_task

    shown_to_the_designer = design_task._library()
    for test in TESTS:
        assert test in shown_to_the_designer
    assert root_words.INSTRUCTIONS
    assert design_task._choosing()
