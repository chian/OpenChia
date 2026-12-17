LESSON = {'topic': 'An Episode reads a stored source by byte position: what it may open is checked before any byte is '
          "opened, the stored form is chosen from the source's row, every position handed back is a UTF-8 "
          'byte offset of the whole stored file, and a literal match comes back as a witness a later record '
          'is anchored to; the window reader and the literal search are adjusted differently in what they '
          'check, refuse and name next',
 'use_when': 'letting an Episode read a long stored document or retained program output a piece at a time, '
             'or find where an exact string is written in it, when what it finds must be a checkable '
             'position (start, end, the words) that a record can point back to; when an Episode owns only '
             'part of what is stored and must open only what it was handed; when one source is kept in '
             'several forms (original bytes, a derived text, captured output streams); when a failed read '
             'must tell the model what to do next instead of giving a bare error',
 'files': ('task.py',),
 'with': ('received_source', 'locate_schema'),
 'says': 'The point. Every reader of a stored source here counts in bytes of the chosen stored form of the '
         'whole file: never characters, never a position inside a window or inside a cleaned copy. So a '
         'number read from one reply means the same bytes in every other reply and in every record. The text '
         'handed back is always whole UTF-8 characters, each reply carries the next request ready to send, '
         'and a refusal is a ContractError with a code (and often a detail), which the tool registry hands '
         'back to the Episode as an invalid outcome it reads like any other result, not as a stop. A literal '
         'match is returned as a witness {source_ref, representation, start, end, quote}, the half-open '
         'interval [start, end). That is the shape a record names its evidence in: the input form a model '
         'fills (records/*_evidence_domain.py: source_location_inputs) asks only for source, representation, '
         'start and end, and the host reads and stores the quotation itself, so an Episode that located a '
         "quote copies the witness's numbers and cannot misquote it.\n"
         '\n'
         'The path, four steps.\n'
         '1. Custody, before a byte is opened (received_source). It returns the artifact row to open and '
         'opens nothing, so the checks are written once and every reader that opens bytes takes the artifact '
         'it returns: locate here, the sequence scan (readers/source_sequences.py), the page of native '
         'records of a downloaded database response (records/*_experimental_database_records.py: '
         'read_records) and the reading of an identity result '
         '(literature/*_literature_sequence_discovery.py: references). It refuses, in order: a permitted '
         'list that is not a list or tuple, None included (source_location_inputs_not_bound); a source not '
         'in it (source_location_source_not_received); a form other than original or text; then, after the '
         'store validates the scope, the source and every source in parent_source_refs, followed '
         'transitively, must be a stored row whose id is the one recomputed from its origin and fields (a '
         'row changed after it was stored is source_location_identity_conflict) and must lie in the scope '
         '(source_location_outside_scope). Permission is asked of the source itself; the scope is asked of '
         'its whole line of origin, so a source derived from something outside the scope is out of reach '
         "too. Last, the form must exist (a source with no derived text asked for 'text' is "
         "source_representation_unavailable) and the artifact row must be named by its digest ('artifact_' "
         'plus its sha256) with a whole-number size. Nothing is remembered between calls: the same checks '
         'run again on a replay of a call, which is the reason the docstring gives. Build such a gate where '
         'an Episode owns only part of what is stored; where every Episode may read everything stored there '
         'is nothing for it to decide. It forbids nothing the Episode could ask for inside what it was '
         "handed. Which tools are bound to the gate is set in the Episode's task.py: the experimental "
         'activity Episode passes the records it holds as permitted_record_refs only for the tools in '
         'HELD_SOURCE_TOOLS (source.locate), and None for the others.\n'
         '2. The stored form, from the row alone (source_window_selection, readers/source_bytes.py). It '
         'looks only at which references the row holds and opens nothing, so the registry runs it as a check '
         'before source.read, source.locate, source.sequence.scan (only the sequence homology registry has '
         "that tool) and source.sequence.references (for the last it asks for 'original'). On offer: always "
         "'original', plus 'text', 'stdout' and 'stderr' for each reference the row holds. 'text' is a "
         'stand-in and falls back to the original when there is no derived text, and the reply says which '
         "form was read; 'stdout' and 'stderr' are retained program streams and mean something of their own, "
         'so asking for one the source lacks is refused (source_representation_unavailable, with the form '
         'asked for and the list on offer), never answered from another form. Build a selection like this '
         'where one source has several stored forms and one stands in for another; a source with one form '
         'needs none.\n'
         '3. A window (source_window). One window of limit bytes from offset, with start, end, the whole '
         'size, the form really read, the forms on offer, and next_offset with next_query (same limit; None '
         'at the end). If the cut falls inside a character, the unfinished tail is dropped and next_offset '
         'starts exactly at it, so paging loses nothing and repeats nothing and a window may be a little '
         'short. It reads; it does not search, summarise or decide what is worth reading.\n'
         '4. A literal search (locate, its request form locate_schema). The needle is compared as UTF-8 '
         'bytes with no case folding, whitespace change or other normalisation; overlapping occurrences are '
         'all found (aa in aaa at 0 and 1). Each match carries unchanged context, cut only at its outer '
         'edges so as not to split a character (_context). limit+1 matches are looked for, so has_more is '
         'known and next_query continues at the first match not returned: pages neither repeat nor skip. '
         'Only bytes from offset to where the page filled are read, in chunks whose tail is carried over so '
         'a match across two chunks is found; memory depends on the needle, the limit, the context and one '
         'chunk, not on the size of the source. A match means the bytes are there and nothing more (the '
         'module selects no experimental meaning); no match means only no match in the bytes examined, and '
         'scanned_range and total_bytes say how much that was. The request form is closed (obj: no other '
         'property): source_ref, representation (original or text) and a needle of at least one character '
         'are required; offset, limit and context_bytes are optional whole numbers with lower bounds and no '
         "upper bound, since the size of a page is the Episode's choice and locate's chunked reading bounds "
         'the cost; locate checks the same fields again itself. The registry publishes the form as '
         'source.locate with a description of what a result does and does not mean.\n'
         '\n'
         'The variation: the window and the search share the byte design but were adjusted apart, and a '
         'designer picks the one whose adjustments fit.\n'
         '- Custody. locate (and the scan) call the gate themselves and refuse an unbound list. '
         'source_window takes no permitted list and no scope: before source.read the registry only refuses a '
         'source missing from the permitted list when a list is bound (_check_source_bytes: '
         'source_bytes_not_received), and checks no scope and no line of origin.\n'
         '- Forms. source_window takes four forms with the text fall-back; the gate, and so locate, takes '
         "original or text and refuses 'text' when there is no derived text.\n"
         '- A mid-character offset. source_window refuses it (source_offset_not_utf8_boundary) with the '
         "character's start and end found from the seven bytes around the offset (_source_character_span) "
         "and a retry_query for the window starting at the character's start, with a limit at least the "
         "character's width, so the Episode chooses whether to make it; when those bytes make no valid "
         'character the detail is empty. locate refuses the same offset with no detail.\n'
         '- What is refused as not text. locate refuses invalid UTF-8 (source_not_utf8_text) and a NUL '
         '(source_binary_text), so a binary original is never searched with replacement characters. '
         'source_window refuses invalid UTF-8 with the absolute offset of the first bad byte, the forms '
         'asked for, read and on offer, and the encoding required, but returns a NUL as text. A file whose '
         'last bytes are an unfinished character: locate refuses it when its reading reaches the end; '
         'source_window reads up to it, and the next window, which can hold only those bytes, is refused as '
         'source_window_too_small_for_character however large the limit.\n'
         '- What is checked of the stored bytes. locate refuses a stored size that does not match the bytes '
         '(source_location_artifact_size_conflict) and, when its reading ran from offset 0 to the end, a '
         "digest that is not the artifact's sha256 (artifact_digest_mismatch); a reading that starts later "
         'or stops when the page is full checks sizes only. source_window checks neither.\n'
         'Take the window where a model reads around a position, reads program output, or reads a source '
         'kept in several forms; take the search where a finding must point to exact words (search, then '
         'read around the position with the window); put the full gate in front of any reader whose Episode '
         'owns only part of what is stored.\n'
         '\n'
         'The three copies. '
         'readers/{sequence_homology,experimental_activity,evolutionary_history}_evidence_source_locations.py '
         'hold the same code and differ only in imports: each takes REF, identity and obj from its own '
         "kind's records domain, so a change to that domain reaches only its copy; the experimental activity "
         'copy takes ContractError from the older domain module, which is the same class the records domains '
         "hand on. They are kept apart so that each kind's reading can be tuned for its own task without "
         'changing the others; nothing in them is tuned apart, and each behaves the same.\n'
         '\n'
         "Fixed numbers: the window's default limit of 12000 bytes, locate's chunk of 65536 bytes, its "
         'default limit of 8 matches and default context of 120 bytes each side are page sizes that apply '
         'when the Episode names none, and the Episode may name any other; the seven bytes of the '
         'look-around are the longest span a four-byte UTF-8 character can need. No decision of an Episode '
         'turns on any of them.',
 'shows': 'import io, hashlib\n'
          'from function_library.readers.source_bytes import source_window\n'
          'from function_library.readers.sequence_homology_evidence_source_locations import locate\n'
          'from function_library.records.sequence_homology_evidence_domain import identity\n'
          'from function_library.gene_annotation_episode.domain import ContractError\n'
          "data = 'aaa caf\\u00e9 aaa'.encode('utf-8')\n"
          'sha = hashlib.sha256(data).hexdigest()\n'
          "art = {'id': 'artifact_' + sha, 'sha256': sha, 'size': len(data)}\n"
          "body = {'artifact_ref': art['id'], 'text_ref': None}\n"
          "sid = identity('source', {'origin': 'demo', 'record': body})\n"
          "src = {'id': sid, 'record_type': 'source', 'origin': 'demo', **body}\n"
          'class Store:\n'
          '    def validate_scope(self, scope): return scope\n'
          '    def require(self, ref, kinds=None): return src if ref == sid else art\n'
          '    def get(self, ref): return self.require(ref)\n'
          '    def reference_subset(self, refs, scope): return refs\n'
          '    def open_artifact(self, ref): return io.BytesIO(data)\n'
          "found = locate(Store(), sid, 'original', 'aa', limit=2, permitted_inputs=[sid], scope=None)\n"
          "print([(m['witness']['start'], m['witness']['end']) for m in found['matches']], "
          "found['next_query']['offset'])\n"
          "w = found['matches'][0]['witness']\n"
          "window = source_window(Store(), sid, offset=w['start'], limit=w['end'] - w['start'])\n"
          "print(window['text'] == w['quote'], window['representation'], window['next_query'])\n"
          'try:\n'
          '    source_window(Store(), sid, offset=8)\n'
          'except ContractError as error:\n'
          "    print(error, error.detail['retry_query'])\n"
          "for call in (lambda: locate(Store(), sid, 'original', 'a', offset=8, permitted_inputs=[sid], "
          'scope=None),\n'
          "             lambda: locate(Store(), sid, 'text', 'aa', permitted_inputs=[sid], scope=None),\n"
          "             lambda: locate(Store(), sid, 'original', 'aa', permitted_inputs=None, scope=None)):\n"
          '    try:\n'
          '        call()\n'
          '    except ContractError as error:\n'
          '        print(error, error.detail)\n',
 'runs': 'python',
 'seen_in': [('readers/sequence_homology_evidence_source_locations.py',
              'the plain copy: received_source with _immutable (the identity of each row), locate with '
              '_context, locate_schema; its received_source is the one the sequence scan imports'),
             ('readers/experimental_activity_evidence_source_locations.py',
              'the same code; ContractError is imported from the older domain module; its registry binds '
              'locate as source.locate, and its records and sequence discovery call received_source'),
             ('readers/evolutionary_history_evidence_source_locations.py',
              "the same code; only its records module's read_records calls received_source, and no registry "
              'binds its locate'),
             ('readers/source_bytes.py',
              'the window reader: source_window_selection (four forms, the text fall-back), source_window '
              '(cut at whole characters, the refusal with a retry_query, no NUL, size or digest check, no '
              'custody gate of its own), _source_character_span (the seven-byte look-around)'),
             ('readers/source_sequences.py',
              'scan: a third reader on the same gate and the same byte positions, which recognises residue '
              'strings in one window'),
             ('tools/experimental_activity_evidence_tools.py',
              'source.read (its closed form: source_ref required, offset, limit and the four forms optional) '
              'and source.locate are registered here; _check_source_bytes runs the form selection and the '
              'received check before them; source.read calls source_window, source.locate calls locate with '
              'permitted_record_refs and scope'),
             ('tools/sequence_homology_evidence_tools.py',
              'the same bindings in the other registry; its source.read calls the older copy of '
              'source_window in gene_annotation_episode/materials.py, the same code'),
             ('episodes/gene_annotation/experimental_activity_evidence/task.py',
              'HELD_SOURCE_TOOLS: the tools that get the records this Episode holds as '
              'permitted_record_refs; run_registry_tool turns a ContractError into an invalid outcome'),
             ('records/*_experimental_database_records.py',
              "read_records opens the artifact received_source returns for 'original'"),
             ('literature/*_literature_sequence_discovery.py',
              "references opens the artifact received_source returns for 'original'"),
             ('records/sequence_homology_evidence_domain.py',
              'source_location_inputs: the input form of a witness without its quote, which the host fills '
              'from start and end')],
 'leads_to': (('records/lessons/sequence_homology_evidence_domain/source_location_inputs/a_model_chooses_the_position_in_a_source_and_the_host_reads_the_exact_words_so_a_quotation_is_never_copied_by_the_model.py',
               'The other side of the witness: the form a model fills names only the source and the byte '
               'interval, and the host reads and stores the exact words.'),
              ('tools/lessons/sequence_homology_evidence_tools/ToolRegistry/scope_and_received_sources_bound_what_a_tool_may_touch.py',
               'How the tool registry hands every reader of source bytes the references the Episode was '
               'handed, and the tools that measure input material the scope it was assigned, so the gate '
               'here is given both.'),
              ('readers/lessons/source_sequences/scan/a_source_is_scanned_for_residue_strings_whose_every_residue_keeps_the_bytes_it_came_from_through_markup_layout_and_numbered_rows.py',
               'The reader that finds sequences written in a source rather than a given quote, on the same '
               'gate and the same byte positions.'),
              ('episodes/lessons/gene_annotation/experimental_activity_evidence/literature/strategy/web_search/page/chunk/told_a_window_by_reference_hands_back_counts_and_references.py',
               'An example Episode that is handed a passage as a source reference, one stored form and a '
               'byte window, so it reads exactly the chosen bytes and no text travels in its message.'))}
