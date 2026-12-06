"""GPAL's support: the reusable tools GPAL's Episodes bind by name.

``sitting`` is one sitting of hands-on work on the repository's own agent loop,
``terminal_command`` one exact command, ``model_asking`` one ask of the run's
model, ``printed_numbers`` whether a command of the run printed a number, and
``episode_folder_checks`` the facts about an Episode folder for whoever designs
it (never a gate). One of those, whether its report holds a row for its
parent's claims, can be made only when those claims are known; another makes
one go of its task with stand-ins for its tools, so a call a tool cannot take
is seen before any run, and nothing real runs.

A command of the run is one that ``sitting`` or ``terminal_command.run_command``
ran; what an Episode's own function returns is not one, so no number from it
becomes a row. An Episode therefore binds these tools in its ``TOOLS``, each
function imported from the module that defines it (``from
gpal.episodic_workflow.episode_support.sitting import sitting``), and writes
none of its own.

Something only one Episode uses is that Episode's own and lives in its own
folder: its credit in its credit.py, its words in its task.py. It does not
belong here.
"""
