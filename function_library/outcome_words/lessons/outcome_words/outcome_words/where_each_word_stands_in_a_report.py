LESSON = {'topic': 'Where each outcome word stands in a report, and how it is written with what was said',
 'use_when': "writing an Episode's report, or reading a child's, so that found, nothing there, not looked "
             'and could not look each reach the parent as themselves',
 'files': ('messages/final_to_parent.py', 'messages/read_from_child.py'),
 'says': 'A report is {found, not_settled, needs}. An asked piece that was looked at stands under found: as '
         'the thing found itself, or as the word nothing_there, the whole value. One not settled stands '
         "under not_settled as text that opens with its word, then a colon and what was said: 'not_looked: "
         "the run ended before any page was read through', 'could_not_look: <the step>: <what its failure "
         "said>'. The repository's description of an Episode folder says the same: under not_settled, 'the "
         "word first and then what the failure said'. Every way tried that could not be done goes under "
         'needs too, with what its failure said as the why, even when every piece was found; the example '
         "Episodes open the why of a thing not reached with not_looked ('not_looked: the run ended before "
         "the rest of the text it brought was read'). Where a parent chooses between ways of working, each "
         "way goes up as an entry with the parts of ENTRY. The library's report reading (outcome_of) reads "
         'the word back from each of these shapes.',
 'shows': 'from function_library.outcome_words.outcome_words import COULD_NOT_LOOK, NOT_LOOKED, '
          'NOTHING_THERE\n'
          'from function_library.reports.report_reading import outcome_of\n'
          '\n'
          'report = {\n'
          '    "found": {"findings": NOTHING_THERE},\n'
          '    "not_settled": {"timeline": f"{COULD_NOT_LOOK}: search: the service timed out"},\n'
          '    "needs": [{"what": "search", "why": "the service timed out"}],\n'
          '}\n'
          'assert outcome_of(report["found"]["findings"]) == (NOTHING_THERE, None)\n'
          'assert outcome_of(report["not_settled"]["timeline"]) == (COULD_NOT_LOOK, "search: the service '
          'timed out")\n'
          'assert outcome_of(f"{NOT_LOOKED}: the run ended first") == (NOT_LOOKED, "the run ended first")',
 'runs': 'python',
 'leads_to': (('reports/lessons/report_reading/outcome_of/reading_how_a_piece_came_out.py',
               'the reading side of these shapes: where outcome_of looks for the word, why found_it is not '
               'found, and what it returns for each'),
              ('reports/lessons/report_reading/outcome_of/a_find_told_from_a_word_for_nothing.py',
               'how a credit that pays for what came back tells a found thing from a word for nothing, so '
               'nothing_there under found is never paid as a find'),
              ('episodes/lessons/answer_question/find/what_is_kept_and_what_goes_up.py',
               'an Episode that writes this report: when it sends the findings, nothing_there, '
               'could_not_look or not_looked, and what it puts under needs'),
              ('outcome_words/lessons/outcome_words/outcome_words/a_parent_steers_by_the_word.py',
               'what the parent does with each word once it is read back: keeps it per goal and chooses what '
               'to ask next by it'))}
