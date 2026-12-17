LESSON = {'topic': 'The unit rows a passed-back search stands for',
 'use_when': 'an Episode that takes up a search a parent already launched and must walk the same state machine as if '
             'it had made the estimate and the launch itself',
 'files': ('task.py',),
 'says': 'resumed_rows(search) turns a held search (search_view) into completed unit rows: an estimate row made from '
         'the estimate recorded with the handoff, a launch row made from its request and resource, and, when status '
         'checks are held, a monitor row showing the state of the latest. episode_state then walks them like its own '
         'units. Use it when a commission continues an outstanding search; a continuation submits nothing new.'}
