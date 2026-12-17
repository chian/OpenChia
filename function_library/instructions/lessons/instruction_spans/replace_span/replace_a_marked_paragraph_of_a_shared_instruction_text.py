LESSON = {'topic': "Replacing one marked paragraph of a shared instruction text with this Episode's own wording",
 'use_when': 'several Episodes start from one long instruction text and one paragraph of it describes '
             'something this Episode does differently, so that paragraph must be swapped for its own wording '
             'and the rest kept',
 'files': ('task.py',),
 'says': 'replace_span(text, start, end, replacement) gives back text with everything from the start marker '
         '(included) up to the end marker (kept) replaced by replacement. Use it when the instruction text '
         'is shared and only a stretch of it is wrong for this Episode: the Episode names the first words of '
         'that stretch and the first words of what follows it, and supplies its own paragraph. The shared '
         'text is then edited in no copy, and each Episode that needs a different paragraph passes its own '
         'markers and its own replacement. The two Episodes that use it replace the paragraph that describes '
         'how an Episode reads its own earlier history, because what each shows of that history differs: one '
         'names the rows of earlier outcomes with their record counts and the reports of its children, the '
         'other says only that the page of earlier outcomes starts no new action. Where a whole text must '
         'change, or the Episode has no counterpart of the shared paragraph, the Episode builds its text '
         'without this call. The call is exact: the start marker must occur exactly once in the text, the '
         'end marker is searched only after the start marker (the first one that follows is the boundary, so '
         'it may occur earlier or again later), and a missing start, a start that occurs twice, an end that '
         'does not follow the start, or an empty marker raises ValueError, while an argument that is not '
         'text raises TypeError. The replacement is inserted as it is: it must carry its own closing newline '
         'where the removed span had one, since the text from the end marker on is kept untouched. There are '
         'no fixed numbers.',
 'shows': 'from function_library.instructions.instruction_spans import replace_span\n'
          '\n'
          "text = 'Intro. SECTION old paragraph. NEXT keep this.'\n"
          "assert replace_span(text, 'SECTION', 'NEXT', 'SECTION new paragraph. ') == 'Intro. SECTION new "
          "paragraph. NEXT keep this.'\n"
          'try:\n'
          "    replace_span(text, 'MISSING', 'NEXT', 'x')\n"
          'except ValueError:\n'
          '    pass\n'
          'else:\n'
          "    raise AssertionError('a missing start marker must raise')",
 'runs': 'python',
 'seen_in': (('episodes/gene_annotation/sequence_homology_evidence/task.py',
              'instructions(): the history paragraph (HISTORY_START to HISTORY_END) of the shared '
              'investigation text is replaced by HISTORY_GUIDANCE, which names own_outcomes with record '
              "counts and child_reports; the Episode's goal and body text follow"),
             ('episodes/gene_annotation/experimental_activity_evidence/task.py',
              'the same span with a shorter HISTORY_GUIDANCE (earlier outcomes create no new action and do '
              'not credit the work again); the goal text, the optional knowledge text and the child guidance '
              'are added after it')),
 'leads_to': (('literature/lessons/sequence_homology_evidence_literature_investigation_prompt/sequence_homology_evidence_literature_investigation_prompt/one_investigation_instruction_shared_by_two_heads_kept_whole_swapped_at_one_span_or_used_only_as_a_fallback.py',
               'the whole design this swap is one step of: why the shared text is kept whole, which span '
               'each of the two Episodes swaps and what each adds after it, and when an Episode lets a '
               'published instruction replace the shared text instead of swapping a span'),
              ('records/lessons/own_outcomes/outcome_page/what_a_deciding_episode_is_shown_of_its_own_record.py',
               'what the swapped-in paragraph speaks of: how the earlier outcomes an Episode is shown are '
               'built each go, as one row per go or as a page'))}
