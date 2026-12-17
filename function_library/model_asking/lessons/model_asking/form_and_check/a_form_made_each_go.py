LESSON = {'topic': 'Making the form each go from the steps that go can take, with a check made from what the go shows',
 'use_when': 'the steps a model may choose depend on where the run stands, such as reading on only while '
             'more is to come, or naming only ids it was shown',
 'files': ('task.py',),
 'says': "form_and_check can be called inside go with a description built for that go. The library's example "
         'Episodes do so: a read_on step is added to the choices only while the view shown is one part of '
         "several (or a page's text goes on), with an optional notes piece in the two that carry notes from "
         'part to part; a list piece keep is offered only when there is text a quote could come from, and '
         "failed only when a part of a page is shown. A description with no 'choices' (one kind of answer) "
         'gives a form with no choice piece, and the same task makes it a choice between that answer and '
         "read_on when more is to be read. then= is made from that go's summary (then=_admit_for(summary)), "
         'so it can refuse a goal not shown, a goal named twice, or an address not read, and its Rejection '
         'names what was shown, so the next go can give an answer the check admits.',
 'shows': 'from function_library.model_asking.model_asking import Rejection, form_and_check\n'
          '\n'
          'STEPS = {"think": {}, "find": {"requires": {"goals": "list"}}}\n'
          '\n'
          '\n'
          'def admit_for(shown):\n'
          '    def check(answer):\n'
          '        if answer["choice"] == "find" and not set(answer["goals"]) <= shown:\n'
          '            raise Rejection("malformed_part", "goals", "goals are ids of goals shown: " + ", '
          '".join(sorted(shown)))\n'
          '        return answer\n'
          '    return check\n'
          '\n'
          '\n'
          'more_to_read = True\n'
          'steps = dict(STEPS, **({"read_on": {"may": {"notes": "text"}}} if more_to_read else {}))\n'
          'form, admit = form_and_check({"choices": steps}, then=admit_for({"G1", "G2"}))\n'
          'assert form["properties"]["choice"]["enum"] == ["think", "find", "read_on"]\n'
          'assert admit({"choice": "read_on"}) == {"choice": "read_on"}\n'
          'try:\n'
          '    admit({"choice": "find", "goals": ["G7"]})\n'
          'except Rejection as refused:\n'
          '    assert "G1, G2" in refused.detail\n'
          'else:\n'
          '    raise AssertionError("a goal not shown was admitted")',
 'runs': 'python',
 'leads_to': (('model_asking/lessons/windows/window_at/read_on_and_notes.py',
               'the read_on step this form offers while more is to come: what the go returns, how the '
               'summary moves on, and how the notes reach the parts after'),
              ('episodes/lessons/gene_annotation/feature_calling/the_offer_is_the_only_lever_on_a_choice.py',
               'why the form offered is the only lever on a choice: only steps that can run, no step that '
               'ends the Episode, and no check that judges a choice once made'))}
