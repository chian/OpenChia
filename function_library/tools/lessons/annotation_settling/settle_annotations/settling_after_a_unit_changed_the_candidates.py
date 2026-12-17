LESSON = {'topic': 'Settling the joining of candidate names and the claims of the two leading annotations after a unit, by '
          'code',
 'use_when': 'a tool keeps graded results about what a sequence is, and after any unit that changed its candidates '
             'the names that mean the same thing must be joined and the leading candidates must get the claims other '
             'evidence will check, without a model deciding whether this runs',
 'files': ('task.py',),
 'says': 'settle_annotations(ctx, scope=, organism=) is the step an Episode runs inside the same unit that changed '
         'its candidates, so that no model choice decides whether it happens. It reads and writes only through '
         'ctx.store and returns the references of the records written. First, while some candidate name held is not '
         'in the list of names the latest joining sorted, one model call sorts all the names by what they indicate '
         'and the names sorted together (two or more) are kept as a new grouping record; the candidate table is read '
         'under the latest grouping from then on. Second, for each sequence, each of the two leading annotations '
         'under that grouping that has no trace of claims yet gets its claims from generate_claims, the other '
         'annotations of the sequence being its rivals; an annotation already made claims for is skipped, so running '
         'it again after a unit that changed nothing writes nothing. The two is the width of the claims offered for '
         'checking: it takes no choice from any Episode, which only gets claims for the leading annotations. '
         'organism is the leading candidate organism the commission carries, or None, and is passed on to the claim '
         'tool. Use it as the last step of every unit of an Episode that joins or changes candidates; do not call it '
         'where the unit left the candidates alone.'}
