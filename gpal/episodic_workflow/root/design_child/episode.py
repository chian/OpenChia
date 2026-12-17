"""The tools the Episode that designs one child Episode folder uses, bound by name.

The file tools read, write, change and search the files of the folder, one step a go; copy_from_library copies a
file of the library into the folder, a shared function's module into the folder's own support and an example
Episode's file to the same file of the folder, so the Episode built holds its own copy of all it uses and imports
nothing of the library or of GPAL; and look_up_examples finds
the registered example Episodes like the one being designed, bringing the files of the most alike whole, whose
files a read or search takes; the model
chooses each go;
the checks report facts about the folder, reports_rows only when the parent
gave measures, needs_come_back and credit_rises_with_needs when it gave needs,
built_around_used only when it gave what the Episode is to be built around, own_grader_behaves only when the folder holds a grader of its
own; passes_on_what_matters measures, once a check go gave made-up commands; tests_after_change makes the prebuilt
static and scripted tests a change triggers, called through tools so a go made again after a cut is answered from the
record; the graders judge the folder, one element of a proper Episode
each, and are called through tools so every ask of theirs is recorded; ``now``
is read when each go begins and when its step has finished, so the times its
yield estimator fits against are recorded readings that a go made again after a
cut sees as they were; save_version and attach_evidence keep each change as a version of the folder, beside it, with
what was learned of it, and tie_real_runs ties the folder's real runs a record holds to the versions they ran. Every
tool is GPAL's own, imported from GPAL's private support,
``gpal.episodic_workflow.episode_support``; nothing is defined here and nothing
is imported from another Episode.
"""

from gpal.episodic_workflow.episode_support.clock import now
from gpal.episodic_workflow.episode_support.episode_folder_checks import (
    a_go_can_adjust,
    a_go_can_be_made,
    asked_is_offered,
    binds_library_tools,
    built_around_used,
    credit_responds,
    estimator_behaviour,
    folder_loads,
    report_is_a_report,
    reports_rows,
    runs_its_own_chain,
)
from gpal.episodic_workflow.episode_support.episode_folder_checks_needs import credit_rises_with_needs, needs_come_back
from gpal.episodic_workflow.episode_support.episode_folder_checks_work import (
    credit_rises_with_better,
    own_grader_behaves,
    stop_holds_while_improving,
    work_of_a_command_counts,
)
from gpal.episodic_workflow.episode_support.episode_folder_checks_messages import passes_on_what_matters
from gpal.episodic_workflow.episode_support.episode_graders import grade_all
from gpal.episodic_workflow.episode_support.example_lookup import look_up_examples
from gpal.episodic_workflow.episode_support.file_tools import patch_file, read_file, search_files, write_file
from gpal.episodic_workflow.episode_support.folder_tests import tests_after_change
from gpal.episodic_workflow.episode_support.library_copies import copy_from_library
from gpal.episodic_workflow.episode_support.model_asking import ask_model
from gpal.episodic_workflow.episode_support.version_tree import attach_evidence, save_version, tie_real_runs

TOOLS = {
    "ask_model": ask_model,
    "read_file": read_file,
    "write_file": write_file,
    "patch_file": patch_file,
    "search_files": search_files,
    "copy_from_library": copy_from_library,
    "look_up_examples": look_up_examples,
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
    "built_around_used": built_around_used,
    "credit_rises_with_better": credit_rises_with_better,
    "stop_holds_while_improving": stop_holds_while_improving,
    "work_of_a_command_counts": work_of_a_command_counts,
    "own_grader_behaves": own_grader_behaves,
    "needs_come_back": needs_come_back,
    "credit_rises_with_needs": credit_rises_with_needs,
    "passes_on_what_matters": passes_on_what_matters,
    "tests_after_change": tests_after_change,
    "grade_all": grade_all,
    "now": now,
    "save_version": save_version,
    "attach_evidence": attach_evidence,
    "tie_real_runs": tie_real_runs,
}
