LESSON = {'topic': 'When a tool is called as one step of the go of the Episode that needs its result, and when it is '
          'put inside a child Episode of its own: the line is iteration that is ours to control, never what '
          'is inside the tool',
 'use_when': 'deciding whether a piece of work becomes a tool the Episode calls in its go or a child Episode '
             'it commissions; a call holds a model, many model calls or many steps and it is unclear whether '
             'that makes it an Episode; a method must be tried several ways or tuned before its result can '
             'be used; a job must be waited on, checked and fetched over several goes; a search must be '
             'tried in several ways and what it found summed up',
 'files': ('task.py',
           'episode.py',
           'goal.py',
           'credit.py',
           'yield_estimator.py',
           'messages/msg_to_child.py',
           'messages/final_to_parent.py'),
 'says': 'The point. The line between a tool and an Episode is iteration that is ours to control, and '
         'nothing else. A tool is anything that takes an input and gives back an output, however complicated '
         'it is inside: one function, one program run, or a workflow of many steps and model calls that we '
         'hand something and take what comes back from. An Episode is work whose iteration we control: it '
         'makes goes toward a goal, each go chosen in the light of what the earlier ones brought, it earns '
         'credit, and its own stop rule ends it. So the question is never whether a model, or many model '
         'calls, or many steps are inside: a workflow of many steps and model calls is still a tool when it '
         'is a plain input and output. Model calls inside a thing are not iteration of ours. The question is '
         'whether there is value in iterating on the thing: trying it several ways, tuning it, following it '
         'over goes, comparing what comes back, and summing that up. A tool is called as one step of the go '
         'of the Episode that needs its result. It is put inside a child Episode of its own only when its '
         'results need that iterating and summing up before the parent can use them. A child Episode is '
         'itself made of tool calls, one step a go: the child is where the iterating on them happens, and '
         'what it hands up is the summing up.\n'
         'How to tell, as a designer asks it of a task. For the call in question: is the right input or '
         'setting known before the call, or found only by trying it and comparing what comes back? Does the '
         'result arrive in the call, or must it be waited on, checked, perhaps fixed and then fetched, over '
         'several goes? Can the Episode that needs it use what comes back as it is, or must many returns be '
         "summed into a few facts before they steer that Episode's next decision? If every answer is the "
         'first, the call is a tool, called as one step of the go of the Episode that needs it, graded and '
         'kept on that go. If any is the second, that iterating is a loop of its own and belongs in a child '
         'Episode that sums it up. Calling a thing again with the same input is not iterating on it; trying '
         'it with other inputs or settings and comparing what comes back is, as the tries of a clustering '
         'are, though each tuning gives the same clustering again. Neither how long a call takes nor how '
         'many model calls it makes decides it.\n'
         'Tools called as one step of a go. The sequence homology head calls a pairwise BLAST comparison as '
         'one unit: the model fills four controlled fields (query, reference, program, local resource), and '
         'one library function writes the two sequences, launches the local job, waits for its end, fetches '
         'the report, grades it into the pairwise sheet and keeps the observations, all in that go; a '
         'comparison already held would return the same result, so its forecast is zero. Its profile scan is '
         'the same: run, fetch and grade in one unit. Feature calling runs Prodigal (under a second) and '
         'cmscan (seconds to minutes) the same way, run, graded and kept inside one go: cmscan can take '
         'minutes and is still a tool, since it answers in the call and nothing about it is tried several '
         'ways. find calls search_web and read_page, one step a go; each is one search or one part of a '
         'page, with no model inside.\n'
         'Tools inside a child Episode, and what each iterates and sums up. (1) A comparison whose settings '
         "are tuned on facts of the data: all_vs_all. The head's own pairwise BLAST is a tool, but BLAST all "
         "against all followed by MCL clustering is a child, because the clustering's right setting differs "
         'from one set of sequences to the next. Its goes are tool calls (prepare the database, run the '
         'all-against-all, cluster, commit); the iterating is the tries of the clustering, each an inflation '
         'and a contrast chosen after the model is shown the facts of the matrix and of every earlier try, '
         "until it commits one. It sums that up as one committed clustering graded into the sheet the head's "
         'credit reads, with the state of the work, the number of tries and the committed tuning; the tries '
         "earn nothing and never go up. The head's instructions say it in a line: children own their "
         'iterative choices. (2) A job at a service with a wait: bvbrc_msa, and bvbrc_metacats and '
         'bvbrc_blast beside it. The alignment is not tried several ways; the iterating is the carrying of '
         'one job across goes, each chosen in the light of the last: an estimate made with what the ledger '
         "of earlier jobs has learned, the launch, status requests after waits with the model's revised "
         'seconds still expected, a fix after a failure naming what will change, and the fetch that grades '
         "the result. It sums that up as the job's state, whether it is parked, the seconds estimated and "
         'observed, the last failure code and the graded counts, with records by reference, so the parent '
         'may launch it, take other steps and come back. (3) A search tried in several ways: find. Each go '
         'its model reads what the last step brought and chooses the next: another query, a page to read, or '
         'the next part of a long page, in the light of what earlier searches and reads found. It sums that '
         'up for its parent as findings, each a quote checked to be words of the page with how much of the '
         'need it shows, or one outcome word (nothing_there, could_not_look, not_looked) with every failure, '
         'and nothing of its goes. The web search Episode shows the same split one level down: the provider '
         'search and the measuring are steps its code runs, and the reading of a picked paper is '
         'commissioned to the page child, which examines it and sends back the sheet states and the credit.\n'
         'A workflow of many steps and model calls is a tool too, not a case in between. The stand-in judge '
         '(judge_file) makes one ask for the versions of what the judge would check, then asks every '
         'question of every version of the file, splitting the questions in halves when an ask is refused '
         'and reading a long file in windows; the order of those calls is fixed by code, and the '
         'answer_question parent calls it on the go that hands a report in, by code, asking its own model '
         "nothing. The web search Episode's assessment of its results makes one measuring-model call for "
         'each window of each hit, and runs as one step before any pick. Both hold many model calls and both '
         'are tools: what they give is taken as it comes back, and nothing about them is iterated by an '
         'Episode. What is inside does not decide it: not the number of model calls, and not whether code or '
         'a model orders the steps inside.\n'
         'When the other choice is right. Where one setting serves every case, code fixes it and the call '
         "stays a tool with no tries. Where a tool's result is needed in the same go (a short local job the "
         'next step needs at once), it is run and waited on inside the unit, as all_vs_all builds its '
         'database and as the pairwise comparison runs its job. A child that iterates on a tool returns only '
         "what its parent's next decision turns on, never its tries or goes.\n"
         'Fixed numbers. The path adds none of its own; the fixed sets of a tuning and the settings of a job '
         'are taught in the lessons this one leads to.',
 'seen_in': (('episodes/gene_annotation/sequence_homology_evidence/task.py',
              'the contrast in one choice: TOOLS holds pairwise_blast and hmmer_profile_scan, each run, '
              "fetched and graded as one unit on the go (DESCRIPTIONS: 'A request runs as one unit, with no "
              "second call'); CHILD_SLOTS holds all_vs_all and the three BV-BRC job children; "
              'CHILD_DESCRIPTIONS says what each child iterates and what comes back; INSTRUCTION_ENTRY_BODY: '
              "'Children own their iterative choices'"),
             ('tools/pairwise_blast_comparison.py',
              'a tool that is a workflow of many steps: sequences written, the local job launched and waited '
              'on (execute_on_local_resource with wait=True), the report fetched, graded and kept, all in '
              'one call'),
             ('episodes/gene_annotation/sequence_homology_evidence/all_vs_all/task.py',
              'the child for a tuning: each go one tool call (prepare_database, all_vs_all_blast, cluster, '
              'commit_clustering); cluster is a try chosen on matrix_facts and the facts of earlier tries'),
             ('tools/all_vs_all_run.py',
              'the tools the tuning child calls: the all-against-all BLAST is one unit; cluster keeps a try '
              'as a working result and grades nothing; commit_clustering grades the one committed '
              'clustering'),
             ('episodes/gene_annotation/sequence_homology_evidence/all_vs_all/goal.py',
              'what the child improves: the set, database, matrix and one committed clustering the parent '
              'did not hold'),
             ('episodes/gene_annotation/sequence_homology_evidence/all_vs_all/credit.py',
              'tries earn nothing; of the clusterings only the committed one earns, beside the database and '
              'the matrix, each once'),
             ('episodes/gene_annotation/sequence_homology_evidence/all_vs_all/messages/final_to_parent.py',
              'the summing up: the state, the try count and the committed tuning go up; the jobs it ran stay '
              'in the child'),
             ('episodes/gene_annotation/sequence_homology_evidence/bvbrc_msa/task.py',
              'the child for a job with a wait: estimate, launch, monitor, fix and extract, one a go, each '
              "chosen from the job's state and the last status"),
             ('episodes/gene_annotation/sequence_homology_evidence/bvbrc_msa/goal.py',
              'what the job child returns: the estimate, the handoff, what its status requests showed and '
              'the graded alignment'),
             ('episodes/gene_annotation/sequence_homology_evidence/bvbrc_msa/credit.py',
              'credit for the milestones of carrying one job, each once'),
             ('episodes/gene_annotation/feature_calling/task.py',
              'Prodigal and cmscan are tools run, graded and kept in one go; the database search is a child '
              'because it waits at a service and can be left running and come back to'),
             ('episodes/answer_question/find/task.py',
              'the child for a search tried in several ways: each go the model reads what the last step '
              'brought and gives the next search or read; search_web and read_page are called as one step '
              '(_made)'),
             ('episodes/answer_question/find/episode.py',
              "find's tools: search_web and read_page, bound by name"),
             ('web_reading/web_reading.py',
              'two tools with no model inside: one search, one part of one page, one step each, and nothing '
              'loops'),
             ('episodes/answer_question/find/credit.py',
              "what find's iterating earns: each paper once at its best finding"),
             ('episodes/answer_question/find/messages/final_to_parent.py',
              'the summing up: only new findings, or one outcome word, with every failure'),
             ('episodes/answer_question/task.py',
              '_hand_in: the stand-in judge called by code as one step of the go that hands a report in; the '
              'model chooses only think or find'),
             ('episodes/answer_question/episode.py',
              'judge_file bound as a tool beside write_file and ask_model'),
             ('judging/judging.py',
              'a tool that is a workflow of many model calls: judge_file makes one ask for the versions, '
              'then answers over questions and windows, halved on refusal, and what it gives is taken as it '
              'comes back'),
             ('episodes/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/task.py',
              'the provider search and assess_search_results run as steps by code with no model choice; the '
              'model picks one hit; the picked paper is commissioned to the page child'),
             ('literature/search_result_assessment.py',
              'assess_search_results: one measuring-model call for each window of each hit, run as one '
              'step')),
 'leads_to': [('episodes/lessons/gene_annotation/nest_a_narrower_loop_or_set_kinds_of_work_side_by_side.py',
               'Once a piece is a child: whether it is nested under the Episode whose decision it serves or '
               'set beside other kinds of work as a sister, and who decides, grades and credits in each '
               'shape.'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/all_vs_all/the_tuning_is_the_models_chosen_on_facts_of_the_data.py',
               'The child for a tuning in full: the method, the fixed sets its model tunes from, and the '
               'facts it is shown of the data and of each try.'),
              ('episodes/lessons/gene_annotation/sequence_homology_evidence/all_vs_all/tries_earn_nothing_and_one_commit_is_graded.py',
               'What the tuning child sums up: tries kept apart from the one committed clustering the parent '
               'reads, and why grading that waits on the commit is the part not to copy.'),
              ('episodes/lessons/gene_annotation/feature_calling/running_slow_work_launched_held_and_learned.py',
               'The child for a job with a wait in full: from the estimate before launch to the graded '
               "result, the parent's hold while the job is out, and how the job's measured duration teaches "
               'the next estimate.'),
              ('episodes/lessons/answer_question/find/search_then_read_pages_in_parts.py',
               'The child for a search tried in several ways: its one step a go, search, read a page from a '
               'given character, or read on.'),
              ('tools/lessons/pairwise_blast_comparison/pairwise_blast_comparison/one_unit_run_grade_keep.py',
               'A tool called as one step of a go in full: the pairwise comparison writes, runs, waits, '
               'grades and keeps in one call, and reports a failure once.'),
              ('judging/lessons/judging/judge_file/judging_a_file_as_the_hidden_judge.py',
               'A workflow of many model calls used as a tool: how judge_file is called and what it gives '
               'back each time the file changes.')]}
