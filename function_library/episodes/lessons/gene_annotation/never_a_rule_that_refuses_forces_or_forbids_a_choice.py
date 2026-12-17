LESSON = {'topic': "A rule that refuses an Episode's choice until a precondition is met, forces a step, or forbids an "
          'option it could take is never built: the order of the work and what is worth doing come from '
          'credit and from what the Episode is shown',
 'use_when': 'tempted to make an Episode do the steps in a set order, to hold back an option until something '
             'else is done, to refuse a choice judged wasteful, a repeat or out of order, or to force a step '
             'the Episode keeps not taking; deciding what may be left off the list of choices and what must '
             'stay on it',
 'files': ('task.py', 'credit.py'),
 'says': 'Never built: a check in an Episode that refuses a choice the Episode could run until some '
         'precondition is met ("no annotation until the features are called"), a rule that forces a step '
         '("search first", "take this one now"), or a rule that forbids an option that could run ("no '
         'repeats", "not this tool after that one"). Each breaks steering: an Episode\'s behaviour is shaped '
         'by what earns credit and by what it is shown, and every choice offered can be taken.\n'
         '\n'
         'Why. Whether a step is worth taking now, in which order the work goes and when a step is a waste '
         'are the decisions an Episode is there to learn to make, from the credit its goes earn and what it '
         'is shown; a rule written in code makes that decision once, for every situation, and nothing the '
         'run meets can correct it. Where the Episode is shown a forecast of each step and its stop rule '
         'reads the same forecasts (the gene annotation Episodes), a step that cannot add yet is priced at '
         'zero instead of refused, so the Episode sees why and passes over it, and the moment what it '
         'depends on is held it is worth something, with no rule to lift; a step not worth its cost is '
         'simply forecast so, and the stop rule ends the Episode when nothing left is worth taking. In every '
         'Episode nothing has to be refused for it to end: its stop rule ends it.\n'
         '\n'
         'The exception: offering only the options that can run now is right, because an option that cannot '
         'run is not a choice. A tool is left off while its resource or its settings are absent, a search of '
         'a sequence longer than the service takes is not offered (and the sequence is shown as not '
         'searchable, with the limit), a step comes on once the input it needs is held, and an answer that '
         'names a goal not shown is refused with the goals that are. An answer that cannot be carried out is '
         'dealt with by its form alone, never by a judgement of the choice: it is asked again for the same '
         'command in a valid form (valid_answer), or, where the options are open text, refused with what is '
         'wrong, shown on the next go and counted as a go spent. And what must happen for credit to be '
         'earned (grading, handing in) is done by code, not offered and not forced on the Episode: it is no '
         'choice.\n'
         '\n'
         'Built instead. Each go code builds the list of choices from what is held, of steps that can run, '
         "and runs the answer as given. Where the work has an order, credit gives it: the root's credit is a "
         'product, so feature calling and the annotation heads are offered from the first go and their most '
         'possible gain is 0 until the organism (and, for the annotation heads, the features) has credit; '
         'the model is told the choices are options, not stages. A step that can still run but would add '
         'nothing (an exact repeat whose result is held) stays on offer at a forecast of 0, and the '
         'instructions say it earns nothing. Where the model knows something the forecasts cannot, it is '
         'given a choice to act on it, not a rule: the organism Episode lets its model set aside runs that '
         'what is held shows cannot change the answer. No choice ends the Episode; its stop rule does.',
 'seen_in': (('episodes/gene_annotation/task.py',
              'choices: every head offered at every decision while it has something left to make, the '
              'annotation finder on each feature record not yet done and not at work, each claim to the '
              'heads that can check it; INSTRUCTIONS: options, not a sequence of stages, take the one '
              'expected to raise the credit most for its cost, and the model cannot end the Episode; action: '
              'valid_answer with no rows of its own, so nothing is refused but a malformed answer'),
             ('episodes/gene_annotation/credit.py',
              'root_credit and max_potential: feature calling worth 0 until the organism has credit, an axis '
              'head 0 until both have; the order organism, features, annotations comes out of the credit '
              'while every step stays offered, in place of a rule that holds a step back'),
             ('episodes/gene_annotation/feature_calling/task.py',
              'search_options and tool_options: only what can run (a tool off while its resource or settings '
              'are absent, no search of a sequence longer than the service takes, a search left running '
              'offered only as its continuation), an exact repeat kept on offer; INSTRUCTIONS: the forecasts '
              'only inform the choice and nothing refuses it; action runs the answer as given after the '
              'repair of its form'),
             ('episodes/gene_annotation/organism_identification/task.py',
              'options and set_aside: a tool whose settings are absent is not offered; the model takes runs '
              'off the offer by its own choice, which earns nothing, in place of a rule that forbids them'),
             ('model_exchange/validity_fix.py',
              'valid_answer and FIX_INSTRUCTIONS: an answer that cannot be made into a command is asked '
              'again for the SAME command in a valid form; whether a valid command is worth taking, a repeat '
              'or in the wrong order is never looked at'),
             ('episodes/answer_question/task.py',
              'go: think and find offered every go, read_on only while more of the view is to come; handing '
              'in and judging done by code before anything is chosen; _admit_for refuses only an answer that '
              'cannot be carried out (find with no goal, a goal not shown, a goal named twice) and names the '
              'goals that are shown; the refused answer is shown on the next go, never asked again in the '
              'same go')),
 'leads_to': (('episodes/lessons/gene_annotation/feature_calling/the_offer_is_the_only_lever_on_a_choice.py',
               'the whole path of how choices are offered, step by step: what goes on the list, what leaves '
               'it, how a misshapen answer is repaired, and how the same offer is priced for the stop rule'),
              ('episodes/lessons/gene_annotation/credit_a_product_that_puts_the_work_in_order.py',
               'how a product credit gives the work its order: a step whose prerequisite has no credit is '
               'worth 0 while it stays offered'),
              ('model_exchange/lessons/validity_fix/valid_answer/a_validity_fix_is_not_a_gate.py',
               'where repairing an answer that cannot become a command ends and judging a choice would '
               'begin'),
              ('episodes/lessons/gene_annotation/organism_identification/one_run_a_go_or_runs_set_aside.py',
               'the choice given in place of a rule: the model takes runs off the offer itself when what is '
               'held shows they cannot change the answer'),
              ('episodes/lessons/gene_annotation/graded_or_handed_in_by_code_where_the_result_arrives.py',
               'why what must happen for credit to be earned is done by code, neither offered as a choice '
               'nor forced on the model'),
              ('episodes/lessons/answer_question/two_children_chosen_each_go.py',
               'the same where options are open text: code refuses only an answer it cannot carry out, and a '
               'refused answer is a go spent'))}
