LESSON = {'topic': 'The four words for how what an Episode tried came out',
 'use_when': 'an Episode reports what it looked for and found nothing, did not look, or could not look',
 'files': ('messages/final_to_parent.py', 'messages/read_from_child.py'),
 'says': 'OUTCOME_WORDS holds four words with their meanings: found, nothing_there, not_looked and '
         'could_not_look, kept as FOUND, NOTHING_THERE, NOT_LOOKED and COULD_NOT_LOOK. When something was '
         'found, a report sends the thing itself and where it stands, not a count in its place, since what '
         'the parent does next turns on what was found. When it looked and found nothing, it sends the word '
         'nothing_there however many goes it made, and that is a result which tells the parent to try '
         'another way. It is never left out and never the same as not_looked, where the run ended before it '
         'got there, or could_not_look, where the step failed. Each calls for a different next choice by '
         'whoever reads it. Where a parent can choose between ways of working, one entry for each way goes '
         'up, never one for each step, as an object with the parts of ENTRY: what, outcome and holds. holds '
         'is the found thing, or what the failure said. The words are read back by outcome_of.',
 'shows': 'from function_library.outcome_words.outcome_words import ENTRY, NOTHING_THERE, OUTCOME_WORDS\n'
          'entry = {"what": "grep the logs", "outcome": NOTHING_THERE, "holds": None}\n'
          'assert sorted(entry) == sorted(ENTRY)\n'
          'assert entry["outcome"] in OUTCOME_WORDS\n'
          'assert len(OUTCOME_WORDS) == len({*OUTCOME_WORDS})',
 'runs': 'python',
 'leads_to': (('outcome_words/lessons/outcome_words/outcome_words/where_each_word_stands_in_a_report.py',
               'where each word stands in a report, under found or opening a line of not_settled, and how it '
               "is written with what was said, which this lesson leaves at 'a report sends'"),
              ('reports/lessons/report_reading/outcome_of/reading_how_a_piece_came_out.py',
               'how outcome_of reads the word back from a piece of a report (a text opening with it, the '
               'bare word, or an entry with what, outcome and holds), and that a piece with no word in it is '
               'the found thing itself'),
              ('outcome_words/lessons/outcome_words/outcome_words/every_step_kept_with_its_word.py',
               'the same words used inside an Episode, one for each search or read it made, and the rule by '
               'which each step gets its word'),
              ('outcome_words/lessons/outcome_words/outcome_words/a_parent_steers_by_the_word.py',
               'the next choice each word calls for, worked out in a parent that reads them back and keeps '
               'them per goal'),
              ('grading/lessons/blast_grading_inputs/parse_blast_json/a_search_that_found_nothing_is_a_finding_kept_apart_from_a_report_that_says_nothing.py',
               "the same line drawn by the code that reads a tool's output: a search that found nothing is a "
               'finding of zero, kept apart from a report that does not say'),
              ('episodes/lessons/gene_annotation/what_passes_up_starts_at_the_parents_decision.py',
               "the whole path of what a child sends its parent, worked from the parent's next decision, in "
               'which these words are what goes up when a run brought nothing, beside the measure and the '
               'found things that go up otherwise'))}
