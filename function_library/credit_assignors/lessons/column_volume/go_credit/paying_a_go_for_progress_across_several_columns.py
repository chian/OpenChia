LESSON = {'topic': "Credit for a go whose results fall in several columns, as the gain in the volume the columns' "
          'progress spans',
 'use_when': 'an Episode looks for results of several kinds (causes in the code, in the settings, in the '
             'data) and credit should pull it toward the kinds it has left behind',
 'files': ('credit.py',),
 'says': 'go_credit(accepted_before, accepted_in_go, totals, volume=) is the function credit.py calls. '
         "accepted_before and accepted_in_go map a column's name to the results accepted in it, and totals "
         'maps each column to the number of results it is expected to hold; totals names the columns, and '
         "those totals come from whoever knows them (a finite list the task gives, or a yield estimator's "
         'fit), never from this code. It returns a dict with credit, progress_before, progress_after and '
         "new_results, so the go's line can say what it found. A result accepted twice counts once. A result "
         'accepted in two columns raises ValueError because it would be paid twice, as does a column in the '
         'accepted results that totals does not name or a total that is negative or not finite. totals are '
         'read as they stood before the go, raised only as far as the results already accepted, so a go is '
         'never paid for moving the totals. volume is balanced_volume unless another is given; '
         'dominated_volume pays nothing on one column until every other has something. The credit is zero or '
         'more and never falls with a go that adds nothing.',
 'shows': 'from function_library.credit_assignors.column_volume import go_credit\n'
          '\n'
          'totals = {"code": 4, "settings": 4, "data": 4}\n'
          'before = {"code": ["a", "b", "c"], "settings": ["x"]}\n'
          'ahead = go_credit(before, {"code": ["d"]}, totals)\n'
          'behind = go_credit(before, {"data": ["z"]}, totals)\n'
          'assert behind["credit"] > ahead["credit"] > 0\n'
          'assert go_credit(before, {"code": ["a"]}, totals)["credit"] == 0\n'
          'assert behind["new_results"]["data"] == ["z"]',
 'runs': 'python',
 'leads_to': (('credit_assignors/lessons/column_volume/balanced_volume/when_an_offset_volume_and_when_a_pure_product.py',
               'which volume to pass: the offset default, the pure product, or a function of your own that '
               'makes one column pure'),
              ('credit_assignors/lessons/column_volume/go_credit/a_parent_pays_itself_from_what_its_children_found.py',
               'how a parent uses go_credit on what its children brought back, so a result two children '
               'found is paid once'),
              ('yield_estimators/lessons/stop_rules/finite_target/choosing_among_the_three_ready_rules.py',
               'which ready stop rule to bind for the credit these gains add up to: one toward a finish '
               'where the totals are a finite list, another where nobody knows how many there are'))}
