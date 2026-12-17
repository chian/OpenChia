LESSON = {'topic': 'A received source is scanned for residue strings reported literally, each with the bytes it came '
          'from: markup is projected to plain text while every character keeps its byte span, numbered '
          'flat-file rows count as one sequence only while their numbers continue, each residue keeps its '
          'place as runs of bytes, and the request is a closed form whose sizes the Episode sets on each '
          'call',
 'use_when': 'an Episode must find where a known sequence (or something near it) is written in a document it '
             'received, as plain text, XML, HTML or a numbered flat file, and later records must point at '
             'the exact bytes; searching text that sits inside markup when the hit must be traced back to '
             'the stored file and not to a cleaned copy; reading a format that carries its own proof of '
             'completeness (numbered rows); writing the argument form of a reader that pages through a '
             'stored file and returns candidates',
 'files': ('task.py',),
 'with': ('scan_schema',),
 'says': 'The point. scan(registry, arguments, scope, permitted_inputs) reads one window of a received '
         'source and returns candidates: runs of letters that look like a sequence, as written, upper-cased, '
         'and nothing inferred. Each candidate keeps everything needed to check it: start and end (byte '
         'offsets in the chosen form of the whole stored file, not of the window), original_text (the exact '
         'bytes from first residue to last, markup and numbering included), normalized_sequence, '
         'position_map, removed_formatting (each removed piece with its byte span and kind: '
         'layout_whitespace, soft_hyphen, declared_formatting_hyphen, line_number), '
         'unresolved_hyphen_offsets, and a comparison with the query. The reply says which bytes were '
         'examined (start, examined_end, total_bytes), what was normalised, and a qualification that '
         "candidates and their correspondence need the Episode's own reading of the source. The module's own "
         'words give the reason: candidates are literal residue strings, never an inferred biological '
         'identity, and no substitution, tag, unknown residue or gap is silently corrected. A match to the '
         'query says where the same letters are written, not that this is the molecule an experiment used.\n'
         '\n'
         "The path. The query is the subject's residue string (protein_operand refuses a subject that is not "
         'a protein of plain letters). Then the custody gate received_source runs before any byte is opened, '
         "and the artifact it returns is read: offset .. offset + window_bytes. This reader's own refusals: "
         'an offset beyond the file (source_sequence_offset_out_of_bounds); a stored size that disagrees '
         'with the bytes, or, when the window read the whole file from 0, a digest that disagrees with the '
         'sha256 (source_sequence_artifact_size_conflict, source_sequence_artifact_identity_conflict); '
         "invalid UTF-8, a NUL, an offset inside a character, or an unfinished character at the file's end "
         '(source_sequence_requires_utf8_text). A window that ends inside a character elsewhere is cut back '
         'to the last whole one.\n'
         '- Markup keeps its bytes (_visible). One lexer pattern walks the window (comment, tag, entity, or '
         'one character) and builds two lists of the same length: the plain character and the byte span of '
         'the token it came from. A comment or a block-level tag (p, div, td, th, tr, li, section, title, '
         'caption, table, pre) becomes a NUL, which no sequence pattern matches, so a candidate never runs '
         'across two blocks; <br> becomes a newline; any other tag (italics, subscripts, links) vanishes, so '
         'residues broken by inline markup stay one run; an entity becomes the character it names, keeping '
         "the entity's span. Then a FASTA description line becomes NUL, a leading or trailing line number "
         'becomes spaces (each returned as a removal), and the newline before a blank line becomes NUL. '
         'Everything is overwritten in place, so every index into the text is an index into the spans. A '
         'reader that strips markup and then searches has lost where its hit is; this one keeps it. Which '
         'tags count as blocks is how the reading separates one block from the next, and no decision of an '
         'Episode turns on it.\n'
         '- Numbered rows (_origin_blocks), found before the numbers are removed, since the numbers identify '
         'them. They need their own recognition because the generic pattern takes lower-case letters only in '
         'a run of 20, and such rows print lower-case groups of ten. A row counts only when the line before '
         'the block is a line that is only the word ORIGIN, the row is a number and groups of letters and '
         'nothing else, the number is above zero and, after the first row, equals the previous number plus '
         'the letters of the previous row. Any other line (a gap in the numbering, another kind of line, the '
         'closing //) ends the block; a break is never bridged, and the rows after it belong to no block '
         "(only the generic pattern can still pick them up). The module's words: ORIGIN supplies the format "
         'boundary, ordinary lowercase prose keeps the conservative generic scanner, and a missing row ends '
         'a block so that separate fragments never become a complete sequence. Use this shape wherever a '
         'format carries its own proof of completeness: accept a block only while the proof holds and let a '
         'failure end it rather than repair it. The marker must lie in the window read; a window that starts '
         "after it finds no numbered block, and the reply's qualification says so.\n"
         "- Each residue's place (_position_map): a list of runs {sequence_start, sequence_end, "
         'source_start, source_end}, where residue i of a run sits at source byte source_start + i. A run '
         'breaks wherever anything was removed between two residues (a space, a tag, a line number, a '
         'hyphen) or a residue took more than one byte (an entity); a plain unbroken sequence is one entry. '
         'Spaces, soft hyphens, hard hyphens selected as layout and line numbers between residues are listed '
         'in removed_formatting (a line number twice: once as one line_number entry and once, character by '
         'character, as layout_whitespace, since it was first turned into spaces; an unresolved hard hyphen '
         'stays in the string and in the map); inline tags are in neither and show in original_text.\n'
         '- Paging. Candidates are the generic runs and the numbered blocks, in order; a candidate with '
         'fewer letters than minimum_length is passed over. When limit candidates are held the page stops, '
         'and next_query is the same request with offset set where the next candidate begins (for a numbered '
         'block, at its ORIGIN line, so the marker comes with its rows) and formatting_hyphen_offsets '
         'emptied, because a hyphen choice belongs to the page it was made on. With no candidate left, '
         "next_query points past the window's end (a window can end inside a sequence) and is None only when "
         "the file is finished. touches_window_boundary marks a candidate that begins at the window's start "
         "(not the file's) or ends at the window's end (not the file's): it may continue next door, and the "
         'Episode may ask again with an offset that overlaps; the reader makes no overlap itself. A '
         'candidate that starts a page because the last page stopped there is marked the same way.\n'
         '- The request (scan_schema) is a closed form (obj): subject_ref, source_ref and representation '
         '(original or text) are required; offset (at least 0), window_bytes (1024 to 1048576), limit (1 to '
         '50), minimum_length (at least 8) and formatting_hyphen_offsets (distinct whole numbers) are '
         'optional. The defaults are applied by scan, not the form: offset 0, window 262144, limit 10, '
         'minimum_length 20, no hyphens. The form is shaped so that next_query is itself a valid request: a '
         'model pages by sending back what it was given. The registry hands the form to the Episode as '
         'source.sequence.scan, with a description that states the same normalisations and the hyphen rule.\n'
         '\n'
         'Fixed numbers. The bounds of window_bytes and limit bound the cost of one call, never how much of '
         'a source is read, since any offset and any number of calls is allowed; the defaults are page sizes '
         'used when the Episode names none. The recognising patterns need an upper-case run of at least 8 '
         'letters (then groups of 2 or more) or a lower-case run of at least 20 (then groups of 8 or more), '
         'which is why a minimum_length under 8 would find nothing more; a run that mixes cases is split at '
         'the change. No decision of an Episode turns on these. scan returns an empty list as its second '
         'element.\n'
         '\n'
         'When to use which reader: this scan when the thing wanted is a sequence written in text, markup or '
         'a flat file; the literal search (locate) when it is a given quotation; reading the records when '
         'the source is already a set of records with a known layout.',
 'shows': 'import io, hashlib\n'
          'from function_library.records.sequence_homology_evidence_domain import identity\n'
          'from function_library.readers.source_sequences import scan, _visible, _origin_blocks, '
          '_position_map\n'
          "page = '<p>Seq: ACDEFGHIK<i>L</i>MNPQRS-TVWY</p>\\nORIGIN\\n        1 acdefghikl "
          "mnpqrstvwy\\n       21 acdefghikl\\n//\\n'.encode()\n"
          'sha = hashlib.sha256(page).hexdigest()\n'
          "origin = {'kind': 'received'}\n"
          "body = {'artifact_ref': 'artifact_' + sha, 'text_ref': None}\n"
          "source = {'origin': origin, **body}\n"
          "source['id'] = identity('source', {'origin': origin, 'record': body})\n"
          "artifact = {'id': 'artifact_' + sha, 'sha256': sha, 'size': len(page)}\n"
          'class Store:\n'
          '    def validate_scope(self, scope): return scope\n'
          "    def require(self, ref, kinds): return source if ref == source['id'] else artifact\n"
          '    def reference_subset(self, refs, scope): return refs\n'
          "    def subject_molecule(self, ref): return 'protein'\n"
          '    def open_artifact(self, ref): return io.BytesIO(page)\n'
          'class Registry:\n'
          '    store = Store()\n'
          '    def _check_sequence_operand(self, ref, scope): pass\n'
          "    def _sequence(self, ref): return 'ACDEFGHIKLMNPQRSTVWY'\n"
          "args = {'subject_ref': 'subject_1', 'source_ref': source['id'], 'representation': 'original'}\n"
          "result, extra = scan(Registry(), args, {}, [source['id']])\n"
          "for c in result['candidates']:\n"
          "    print(c['start'], c['end'], c['normalized_sequence'], len(c['position_map']), "
          "c['unresolved_hyphen_offsets'])\n"
          "print(result['next_query'], extra)\n"
          "text, spans, removals, blocks = _visible('<p>AC<i>DE</i></p>&#65;B', 0)\n"
          'print(repr(text), spans[:4])\n'
          "rows = 'ORIGIN\\n        1 acdefghikl mnpqrstvwy\\n       21 acdefghikl\\n//\\n'\n"
          "print(_origin_blocks(rows), _origin_blocks(rows.replace('21 acde', '31 acde')))\n"
          'print(_position_map([(0, 1), (1, 2), (5, 6), (6, 7)]))\n',
 'runs': 'python',
 'seen_in': [('readers/source_sequences.py',
              'scan and scan_schema; _visible (markup kept with its spans), _origin_blocks and '
              '_candidate_spans (numbered blocks, resumed at their ORIGIN line), _position_map'),
             ('readers/sequence_homology_evidence_source_locations.py',
              'received_source, called before any byte is opened; it returns the artifact whose bytes are '
              'read'),
             ('literature/sequence_homology_evidence_literature_sequence_discovery.py',
              'protein_operand: the subject becomes the query residue string, or is refused'),
             ('tools/sequence_homology_evidence_tools.py',
              'source.sequence.scan: its catalog description and scan_schema as its input form; the call '
              'passes permitted_record_refs and scope')],
 'leads_to': (('readers/lessons/sequence_homology_evidence_source_locations/locate/an_episode_reads_a_stored_source_by_byte_position_after_a_custody_check_and_every_position_it_is_given_can_anchor_a_record.py',
               'The byte-position design and the custody gate this reader shares with the window reader and '
               'the literal search, and which reader to take for a quote rather than a sequence.'),
              ('readers/lessons/source_sequences/scan/the_reader_states_literal_relations_to_the_query_and_keeps_a_mark_with_two_readings_for_the_episode_to_settle.py',
               'What the comparison with the query says of each candidate, and the one decision, which hard '
               'hyphens are layout, that the scan leaves to the Episode.'))}
