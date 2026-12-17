LESSON = {'topic': 'Making the form of an answer and its check from one description',
 'use_when': 'a task must ask the model for a choice of step or for named pieces, and the form sent and the '
             'check on the reply must agree',
 'files': ('task.py',),
 'says': 'form_and_check(description, then=None) returns (form, admit), both made from one description, so '
         'the check admits what the form allows. The description holds requires and may (the pieces every '
         'answer gives, and may give), choices (each step with its own requires and may), and choice (the '
         "name of the piece that holds the step, 'choice' by default). Each piece is a name and its kind: "
         "'text', 'number', 'whole number', 'yes or no', 'list', 'object', or a list of the words it is one "
         'of, which the form sends as an enum. admit(value) returns the choice and the pieces named for it, '
         'leaving others out, and raises Rejection for an answer that is not an object, a step not named, a '
         'required piece missing or empty, or a piece of the wrong kind; text of only spaces counts as '
         'missing, and 2.0 is admitted as 2 for a whole number. then= is a function of the admitted answer '
         'for a rule no kind says, returning it or raising Rejection. A description that cannot be read '
         'raises ValueError when the pair is made, before anything is asked, and so does a step that names a '
         "piece every answer already holds. This lesson is the short one; ask_model's lesson tells how to "
         'ask with the pair.',
 'shows': 'from function_library.model_asking.model_asking import Rejection, form_and_check\n'
          '\n'
          'FORM, admit = form_and_check({"choices": {"measure": {"requires": {"command": "text"}}, "end": '
          '{}}})\n'
          'assert admit({"choice": "measure", "command": "wc -l data.csv", "extra": 1}) == {"choice": '
          '"measure", "command": "wc -l data.csv"}\n'
          'assert FORM["properties"]["choice"]["enum"] == ["measure", "end"]\n'
          'try:\n'
          '    admit({"choice": "measure"})\n'
          'except Rejection as refused:\n'
          '    assert refused.code == "missing_part" and refused.where == "command"\n'
          'else:\n'
          '    raise AssertionError("a missing command was admitted")',
 'runs': 'python',
 'leads_to': (('model_asking/lessons/model_asking/ask_model/asking_with_a_form_and_a_check.py',
               'how to ask the model with the pair, show each choice as a whole answer in the words, and '
               'what a go returns when admit refuses the answer'),
              ('model_asking/lessons/model_asking/form_and_check/a_form_made_each_go.py',
               'the variation where the steps depend on where the run stands: the pair made inside go, with '
               'then= built from what that go shows'),
              ('model_asking/lessons/model_asking/form_and_check/entries_of_a_list.py',
               'the variation where the answer holds a list of records: one pair for the entry, used inside '
               "the answer's form and its then="))}
