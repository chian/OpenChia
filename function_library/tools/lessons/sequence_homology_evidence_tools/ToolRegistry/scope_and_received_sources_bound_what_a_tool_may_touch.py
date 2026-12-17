LESSON = {'topic': 'scope and permitted_record_refs: what the Episode was assigned and what it was handed bound each tool call',
 'use_when': 'an Episode owns only part of the input (some sequences, some intervals, some reads) or may open only the '
             'sources it received, and the tools it runs must not measure or read beyond that',
 'files': ('task.py',),
 'says': 'scope names the subjects (and their segments or read selections) the calling Episode was assigned. A tool that '
         'measures original input material (sequence.inspect, the query side of an alignment, a BLAST search, reads.map '
         'queries, library.read, exact-ref state.query on input, feature, product or read-subject records) refuses with '
         'subject_outside_assigned_scope, or requested_measurement_outside_assigned_segments (or ..._members), when what '
         'it is asked to measure lies outside it. Registered external evidence (reference sequences, acquired '
         'sources, their derivatives) has no ownership footprint and is open to every Episode: being outside the scope '
         'is not a bar to investigating a source. The reference side of an alignment needs only a known length. '
         'permitted_record_refs is None or an explicit list of non-empty ids; when given, the byte readers '
         '(source.read, source.locate, source.sequence.scan and .references, the archive, xlsx and pdf tools, image.view, '
         'material.parse and material.read) refuse any source not among them with source_bytes_not_received, so an '
         'Episode that is to read only what was handed to it passes the ids it holds; None leaves them open. '
         'public.search.jobs lists only the jobs whose operand lies inside the scope. A refusal is an '
         'invalid outcome that the Episode reads like any other.'}
