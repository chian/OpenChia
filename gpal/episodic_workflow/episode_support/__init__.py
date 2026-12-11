"""GPAL's support: the reusable tools GPAL's Episodes bind by name.

``terminal_command`` is one exact command, ``file_tools`` one read, write,
change or search of a file, ``model_asking`` one ask of the run's
model, ``printed_numbers`` whether a command of the run printed a number,
``clock`` the reading of the time as a recorded call,
``statistical_tests`` the statistical tests an Episode can choose, each with
its own grader, its own sheet and its own reading of that sheet as certainty,
``library_entries`` what each of those says of itself and the condition under
which code shows it to an Episode, ``report_reading`` what a parent takes from
a child's report (the one reading both the root and the design checks use),
``judging`` the stand-in judge, which reads a file to be handed in for how much of it a hidden judge would count (its
statements backed by words a command printed, and said by answers written blind from the statement alone, each a
yes-or-no ask, tabulated in its own sheet), ``outcome_words`` the four words for how what an Episode tried came out (found, ``nothing_there``, ``not_looked``,
``could_not_look``), ``example_lookup`` one lookup of the registered example Episodes like the one being designed
(their cards, ranked by the words asked about, their files, and the text of the first one's own files), ``tells_apart`` the pairs of scripted runs that
show whether a folder's report tells apart what its parent must choose between, ``episode_folder_checks`` the code tests
that apply to every Episode folder, as facts for whoever designs it (never a
gate), with ``episode_folder_checks_commands`` reading a command as a shell and
Python would and ``episode_folder_checks_work`` the tests that a folder's
credit and stop rule follow its work and that a grader of its own fills a
sheet, ``episode_folder_checks_needs`` the tests that the message its parent's
own code builds is taken, that the report after a trial go is one a run takes,
and that its credit follows its needs, and ``episode_graders`` the graders that ask a folder basic yes-or-no
questions, element by element (``episode_graders_questions``), answered by code
where code can, each element filling its own sheet, with the scoring sheet
that combines them. Some code tests are made only when what they need is known:
whether a report holds a row for its parent's measures, whether the folder uses
what it was built around, whether its own grader behaves. Others make a go of
the folder's task with stand-ins for its tools, so a call a tool cannot take is
seen before any run. In that go only the support library's
own pure functions (the printed-number functions and the statistical tests)
are called for real; every other bound function gets a stand-in that is not
called.

A command of the run is one that ``terminal_command.run_command`` ran; what an
Episode's own function returns is not one, so no number from it becomes a row.
An Episode therefore binds these tools in its ``TOOLS``, each function imported
from the module that defines it (``from
gpal.episodic_workflow.episode_support.terminal_command import run_command``),
and writes none of its own.

Something only one Episode uses is that Episode's own and lives in its own
folder: its credit in its credit.py, its words in its task.py. It does not
belong here.
"""
