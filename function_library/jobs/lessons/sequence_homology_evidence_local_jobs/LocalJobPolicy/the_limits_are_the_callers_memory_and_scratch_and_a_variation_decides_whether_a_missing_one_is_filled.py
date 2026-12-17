LESSON = {'topic': "The limits of a local job are the caller's memory and scratch; scratch is the allocated blocks of "
          "the job's own directory, checked before a copy without being reserved; the copies differ in "
          'whether a missing number is filled',
 'use_when': 'giving a tool that runs an outside program a memory and disk allowance; deciding whether such '
             'limits have defaults and who sets them; holding a disk limit without a filesystem quota; '
             "staging large inputs into a job's directory",
 'files': ('task.py',),
 'with': ('check_scratch_budget',),
 'shows': 'import tempfile\n'
          'from pathlib import Path\n'
          'from function_library.jobs.sequence_homology_evidence_local_jobs import LocalJobPolicy, '
          'check_scratch_budget\n'
          'from function_library.jobs.experimental_activity_evidence_local_jobs import LocalJobPolicy as '
          'DeclaredPolicy\n'
          'from function_library.acquisition.sequence_homology_evidence_acquisition import AcquisitionError\n'
          '\n'
          'policy = LocalJobPolicy(memory_bytes=1 << 30, scratch_bytes=4096)\n'
          "assert policy.to_dict() == {'memory_bytes': 1 << 30, 'scratch_bytes': 4096}\n"
          'with tempfile.TemporaryDirectory() as directory:\n'
          '    check_scratch_budget(Path(directory), policy, additional_bytes=100)\n'
          '    try:\n'
          '        check_scratch_budget(Path(directory), policy, additional_bytes=5000)\n'
          '    except AcquisitionError as error:\n'
          "        assert error.code == 'local_job_resource_limit'\n"
          '    else:\n'
          "        raise AssertionError('a copy that does not fit is refused before it is made')\n"
          'try:\n'
          "    DeclaredPolicy.from_config({'memory_bytes': 1 << 30})\n"
          'except ValueError as error:\n'
          "    assert str(error) == 'local_job_setting_required:scratch_bytes'\n"
          'else:\n'
          "    raise AssertionError('the declared form fills nothing')\n",
 'runs': 'python',
 'says': 'LocalJobPolicy is the whole allowance of one job: memory_bytes and scratch_bytes, each a positive '
         'int (zero, a negative number, a float or a bool is refused). It holds no time limit: how long a '
         "job is worth waiting for is the Episode's own decision through its stop rule, and the module says "
         'these limits are not a scientific continuation rule. The policy belongs to whoever configures the '
         "run, not to the Episode: the tools build it once from the run's job limits, and no tool argument "
         "an Episode fills can raise it. It is frozen, written into the handle and into every result's "
         'metadata, and rebuilt from the handle at dispatch and at collection, so what ran is what was '
         'allowed.\n'
         '\n'
         "How each number is held. memory_bytes becomes the unit's MemoryMax with swap zero, enforced by the "
         'kernel and read back before the command is released; at preparation it is checked against the '
         "whole workflow's memory bound (5 GiB unless the launch sets another, at most 10 GiB), and a larger "
         "request is refused; work that needs more than 10 GiB belongs on a cluster. The machine's shared "
         'capacity ledger admits a job by its memory and scratch bytes together with every other job on the '
         'host. scratch_bytes is held three ways: what is staged in the directory is measured before '
         "dispatch; the program the unit runs watches the directory's allocated bytes while the command runs "
         'and kills it past the limit, with possible overshoot between two looks; and the same number is the '
         "kernel's hard limit on the size of any one file, so no single file can pass the whole allowance. "
         'The metadata says all of this, and says there is no filesystem sandbox.\n'
         '\n'
         'allocated_bytes(directory) is the measure: the allocated blocks (times 512) of everything under '
         'the directory, links not followed (so a link cannot reach outside or loop), entries that vanish '
         "during the walk skipped. It counts what the disk holds, not a file's length. It is a monitored "
         'figure, not a quota, so a job needs a directory of its own.\n'
         '\n'
         'check_scratch_budget(cwd, policy, additional_bytes) is a preflight before a known copy: what the '
         'directory holds plus what is about to be added, refused with the same local_job_resource_limit the '
         'running job would give, before the time and space are spent. It is not a reservation (other '
         'writers and block rounding can change the figure afterwards), so the watch in the running job '
         'stays the authority. The homology registry calls it with the size of the database snapshot and '
         'query before copying them and again after; the read mapping calls it around a cached index and '
         'around the output it saves.\n'
         '\n'
         'The variation: whether a missing number is filled.\n'
         '- The sequence-homology and evolutionary-history copies take defaults with a ceiling. from_config '
         "puts the caller's settings over the [local_jobs] table of the packaged defaults (5 GiB of memory, "
         '4 GiB of scratch), refuses a setting it does not know, and, when the caller names no memory and '
         "runs inside a launched workflow, lowers the default memory to the workflow's bound: an inherited "
         'default is a ceiling, not a declaration that every program needs the whole allocation, while a '
         'memory the caller states is kept as stated (and refused at preparation if it is above the bound).\n'
         '- The experimental-activity copy takes no default: from_config demands both numbers, refusing a '
         'missing one (local_job_setting_required) as well as an unknown one, and the PDF tools of that copy '
         'require job_limits where the others let it default. That copy also has no check_scratch_budget and '
         'no run_local_job_async; its one caller runs each job in a fresh temporary directory.\n'
         'Take defaults with a ceiling when many callers share one set of starting limits; take the declared '
         'form when each caller must say what its work needs and no limit should ever be filled in for it.\n'
         '\n'
         'Fixed numbers: 5 GiB and 4 GiB are settings of the machine and the caller, changed in '
         'configuration; they bound what the machine gives and trade the room one job gets against how many '
         'can run at once. 512 is the unit of st_blocks. No decision of an Episode turns on them: the '
         'Episode still decides whether to launch, wait or stop.',
 'seen_in': (('jobs/sequence_homology_evidence_local_jobs.py',
              "LocalJobPolicy with defaults and the workflow's ceiling; check_scratch_budget"),
             ('jobs/evolutionary_history_evidence_local_jobs.py',
              'the same, with its defaults read from its own configuration folder'),
             ('jobs/experimental_activity_evidence_local_jobs.py',
              'the declared form: from_config fills nothing and demands both numbers; no '
              'check_scratch_budget'),
             ('jobs/*_evidence_local_job_w*.py',
              'allocated_bytes, and main, where scratch_bytes becomes the per-file limit and the limit of '
              'the watch'),
             ('jobs/sequence_homology_evidence_native_lifecycle.py',
              'prepare_job checks staged inputs and the workflow bound and records how each limit is '
              'enforced; resume_start reads the memory back'),
             ('jobs/sequence_homology_evidence_homology_jobs.py',
              '_stage checks the copy of the database and query before and after it is made'),
             ('readers/read_mapping.py',
              'check_scratch_budget around a cached index and around saved output'),
             ('tools/experimental_activity_evidence_document_tools.py',
              'pdf_native requires job_limits in the declared form')),
 'leads_to': (('jobs/lessons/sequence_homology_evidence_native_lifecycle/prepare_job/pathway_a_protected_local_run_from_its_reservation_to_its_collected_outcome.py',
               'where each limit is applied, verified and reported in the life of a job'),
              ('jobs/lessons/sequence_homology_evidence_local_jobs/run_local_job/a_step_with_no_wait_blocks_and_one_with_a_real_wait_is_handed_off_through_the_same_job.py',
               'the one call a tool makes to run a program under this policy, waiting for it or handing it '
               'off'),
              ('tools/lessons/sequence_homology_evidence_tools/ToolRegistry/local_programs_job_limits_and_the_settings_that_come_with_them.py',
               'where a registry of tools takes these limits from the settings it is built with, so no tool '
               'argument an Episode fills can change them, and shows each local tool with its limits'))}
