LESSON = {'topic': 'present_context: a decision state rendered as text by the first presentation that applies to it',
 'use_when': 'a deciding model should read some decision states as written text rather than as structured '
             'JSON, with a different rendering and instructions for different kinds of state',
 'files': ('task.py',),
 'says': 'present_context(state, instructions, presentations, lookup_results=..., text_field=name) goes '
         'through presentations, an ordered sequence of (applies, render, instructions_for), and uses the '
         'first whose applies(state) is true: it returns (instructions_for(instructions), {name: '
         "render(state, instructions, lookup_results=...)}). The order is the Episode's own precedence among "
         'its presentations. A rendering or instructions that come back empty raise ValueError; a state no '
         'presentation applies to raises LookupError, so an Episode that sends other states as structured '
         'JSON lists that as its own last presentation. The model is sent its context as one JSON input and '
         'nothing is rendered for it, which is why a rendered text travels inside the context, under the '
         'field the Episode names. No Episode of the library calls it; their decisions send structured '
         'context.',
 'shows': 'from function_library.model_exchange.presentation import present_context\n'
          '\n'
          "as_sequence = (lambda state: 'sequence' in state,\n"
          "               lambda state, instructions, lookup_results: 'Sequence: ' + state['sequence'],\n"
          "               lambda instructions: instructions + ' Read the sequence below.')\n"
          "sent = present_context({'sequence': 'ATG'}, 'Call the genes.', [as_sequence], lookup_results=(),\n"
          "                       text_field='task_text')\n"
          "assert sent == ('Call the genes. Read the sequence below.', {'task_text': 'Sequence: ATG'})\n",
 'runs': 'python',
 'leads_to': (('model_exchange/lessons/presentation/extend_context/adding_optional_inputs_to_a_decision.py',
               'how the structured context the Episodes here send instead is built: optional inputs added, '
               'one the Episode does not have left out rather than shown as null, and a clash with a field '
               'already there refused'),)}
