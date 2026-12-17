LESSON = {'topic': 'An answer holding a list of entries of one shape: one description for the entry, used inside the '
          "answer's form and check",
 'use_when': "a model's answer holds a list of records, each with named fields, such as findings with a "
             'quote, an address and a score',
 'files': ('task.py',),
 'says': "The kind 'list' says only that a piece is a list, nothing of its entries. The library's example "
         "Episode that finds evidence makes the entry's own pair once, at the top of task.py: KEPT_FORM, "
         "admit_kept = form_and_check({'requires': {...}, 'may': {...}}), and its code says why: 'the form "
         "gives it to the model as the shape of each entry, and the check admits entries by it.' Each go it "
         "makes the answer's pair with keep as a 'list', sets form['properties']['keep']['items'] = "
         "KEPT_FORM, and in then= admits every entry with admit_kept, raising Rejection at 'keep' with the "
         "entry's number and what was wrong in it. The same then= checks what no kind says (bears from 0 to "
         '1, a quote found in the text read, an address among those read) and returns the answer with the '
         'entries as admitted: a then= may hand back a changed answer, and that is what the go gets.',
 'shows': 'from function_library.model_asking.model_asking import Rejection, form_and_check\n'
          '\n'
          'ENTRY_FORM, admit_entry = form_and_check({"requires": {"quote": "text", "bears": "number"}})\n'
          '\n'
          '\n'
          'def check(answer):\n'
          '    kept = []\n'
          '    for n, entry in enumerate(answer.get("keep", []), start=1):\n'
          '        try:\n'
          '            kept.append(admit_entry(entry))\n'
          '        except Rejection as wrong:\n'
          '            raise Rejection(wrong.code, "keep", f\'entry {n} of "keep": {wrong.detail}\') from '
          'None\n'
          '    return {**answer, "keep": kept}\n'
          '\n'
          '\n'
          'form, admit = form_and_check({"requires": {"keep": "list"}}, then=check)\n'
          'form["properties"]["keep"]["items"] = ENTRY_FORM\n'
          'assert admit({"keep": [{"quote": "words", "bears": 0.5, "extra": 1}]}) == {"keep": [{"quote": '
          '"words", "bears": 0.5}]}\n'
          'try:\n'
          '    admit({"keep": [{"quote": "words"}]})\n'
          'except Rejection as refused:\n'
          '    assert refused.where == "keep" and refused.detail.startswith(\'entry 1 of "keep"\')\n'
          'else:\n'
          '    raise AssertionError("an entry without bears was admitted")',
 'runs': 'python',
 'leads_to': (('episodes/lessons/answer_question/find/quotes_checked_against_the_text.py',
               'the check the example makes in then= on each entry: a quote compared with the text read by '
               'letters and digits, and a refusal that says how much of the quote stands there'),
              ('episodes/lessons/answer_question/find/credit_by_papers_with_a_bounded_stop.py',
               'how the entries admitted become credit: each paper counted once, at the best bears of its '
               'new findings'))}
