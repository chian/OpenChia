LESSON = {'files': ('credit.py', 'yield_estimator.py'),
 'says': "commission_size(reader, arguments) takes a commission's query_ref, search_ref and candidates, reads the "
         'held graded search through reader, plans the references as alignment_rows does, and gives back '
         "planned_size's {sequences, residues, longest} with the target's own length counted. It launches nothing "
         'and fetches no sequence: the lengths are the ones the search recorded for its hits. Use it where an '
         "estimate of the job is needed from what is held and not from a job that has run; the forecast of the job's "
         'seconds is then expected_job_seconds of this size.',
 'topic': 'the size of the alignment job a commission would plan, before anything is launched',
 'use_when': 'a parent Episode must size a commission to an alignment service job (how many sequences, residues, '
             'longest) before it is launched, for a forecast of its cost or time'}
