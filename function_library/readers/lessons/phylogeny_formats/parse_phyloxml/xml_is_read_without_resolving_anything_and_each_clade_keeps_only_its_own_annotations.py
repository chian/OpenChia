LESSON = {'topic': 'parse_phyloxml: XML from an outside source is read without resolving any DTD, entity or network '
          'reference, each node keeps only its own annotations, what is read but not stored is named, and '
          'the phylogenies closed before a failure survive it',
 'use_when': 'reading XML written by an outside program into controlled records: refusing the parts of XML '
             'that fetch or expand things, keeping the text as written beside the decoded value, attaching '
             'nested metadata to the node that owns it and not to its ancestors, saying which elements were '
             'read but not stored, and keeping the complete parts of a document that breaks or ends early',
 'files': ('task.py',),
 'says': 'Point. parse_phyloxml returns the phylogenies of a phyloXML document as the same stored tree '
         "records parse_newick returns (source_format 'phyloxml'), each with the annotations of its nodes, "
         "the tree's own properties and its native attributes, in the envelope and under the rule every "
         'reader of this file follows (see the pattern lesson). What XML adds, and what to copy for any XML '
         'reader:\n'
         '1. Nothing is resolved. Expat is set with handlers that raise on a DOCTYPE declaration, an entity '
         'declaration and an external entity reference, and parameter-entity parsing is set to never. A '
         'document holding any of them is phylogeny_phyloxml_dtd_forbidden and nothing else comes back. Only '
         "the predefined and numeric character references are decoded. The class's own note: Expat never "
         "resolves a DTD, external entity or network resource here; the file's opening: the readers acquire "
         'nothing beyond the bytes supplied.\n'
         "2. Root and namespace are checked before anything is read as a tree: the root must be 'phyloxml' "
         '(phylogeny_phyloxml_root_invalid) in no namespace or http://www.phyloxml.org '
         '(phylogeny_phyloxml_namespace_unsupported); both return no value. Every element is matched by name '
         'and namespace, so an element of another namespace is never taken for a clade. The encoding comes '
         'from a UTF-16 byte-order mark or the XML declaration, otherwise UTF-8; a failure is '
         'phylogeny_encoding_invalid.\n'
         "3. The token and the decoded text are both kept. A label's raw_label and label_token are the "
         'characters between the tags as they stand in the bytes and decoded_label is the text Expat '
         "decoded; a branch length keeps its token beside its number. The label is the clade's first direct "
         'name element, and only when that element has no children. A branch length may be an element or an '
         'attribute; two at once cannot go into the one stored cell, so that phylogeny is left out with '
         'phylogeny_phyloxml_branch_length_multiple. A phylogeny whose number of direct root clades is not '
         'one is left out with phylogeny_phyloxml_root_clade_invalid. A number that does not read is null '
         'with its token and phylogeny_native_number_invalid, for confidences as for lengths; a negative '
         'length is a qualification.\n'
         "4. A node owns its own metadata. _xml_owned walks a clade's descendants in source order without "
         'entering child clades, so a name, id, accession, confidence or property is attached to the clade '
         'it sits in and never to an ancestor. Repeated names, ids, confidences and properties stay arrays, '
         'never joined, and no id is used to join one thing to another (the docstring: never flattened or '
         'joined by a guessed ID). Each confidence keeps its type, number and raw token; each accession its '
         'source; each property its ref, datatype, applies_to and value. The taxonomy and sequence elements '
         'are passed through without a diagnostic, and a name, scientific_name, common_name, synonym, id or '
         'accession inside them is stored as if it stood directly under the clade. Properties under the '
         "phylogeny and outside its clades are the tree's own properties, and the phylogeny's attributes are "
         'kept as written in native_attributes.\n'
         "5. What is not stored is named. An element not in the reader's list, an element of another "
         'namespace, an attribute the reader does not keep, an element of the list that has no place in the '
         'annotation (code, uri, mol_seq, date and the like, inside taxonomy or sequence too), and any child '
         'of the phylogeny or of the root other than those kept, are each '
         "phylogeny_phyloxml_element_uninterpreted, a qualification: the bytes remain the caller's, so "
         'nothing is lost, only not interpreted. A scalar element (name, id, accession, confidence, '
         'property, branch_length) that holds child elements is phylogeny_phyloxml_nested_scalar, an error.\n'
         "6. Completed phylogenies survive a failure. Expat's codes for a document that ends early (no "
         'elements, an unclosed token, a partial character, an unclosed CDATA section) give '
         "phylogeny_phyloxml_truncated and completeness 'truncated'; any other XML error is "
         'phylogeny_phyloxml_syntax_invalid. Either way each phylogeny element closed before the failure is '
         'still read and one that was cut is left out. A phylogeny left out for a reason of its own keeps '
         "only its diagnostic at '/trees' (the code's note: per-node paths must not point into a skipped "
         "tree). tree_index is the phylogeny's place among the phylogeny elements of the file, so a gap "
         'shows which one is missing, while diagnostic paths count positions in the returned list. No '
         "phylogeny at all is phylogeny_phyloxml_trees_missing. The rooted attribute gives 'rooted' ('true', "
         "'1'), 'unrooted' ('false', '0') or 'unspecified' when absent; another value is "
         'phylogeny_phyloxml_rooted_attribute_invalid.\n'
         "7. Positions are those of the bytes: the parser's byte index for each element, the end of a tag "
         "found by scanning for '>' outside quotes in the document's own encoding, the parser's line "
         "numbers, and for each node its XML path with the element's ordinal among same-named siblings "
         "('/phyloxml[1]/phylogeny[2]/clade[1]'; in a namespaced document each name is written "
         "'{namespace}name'). XML comments directly inside a clade are kept as that node's comments.\n"
         '\n'
         'When to want this: any reader of XML that came from outside, since a DTD or external entity would '
         'make the read depend on, or fetch, something other than the bytes whose digest was checked; and '
         'any nested format where metadata sits at many depths and must reach the record of the node that '
         "owns it. The element list and the namespace are phyloXML's own and take no decision from an "
         'Episode.',
 'shows': 'import hashlib\n'
          'from function_library.readers.phylogeny_formats import parse_phyloxml\n'
          '\n'
          'data = (b\'<phyloxml xmlns="http://www.phyloxml.org"><phylogeny '
          'rooted="true"><clade><name>r</name>\'\n'
          "        b'<clade><name>A</name><branch_length>0.5</branch_length><confidence "
          'type="bootstrap">80</confidence>\'\n'
          "        b'<taxonomy><code>X</code></taxonomy></clade><clade><name>B &amp; "
          "C</name></clade></clade></phylogeny>'\n"
          "        b'<phylogeny><clade "
          'branch_length="1"><branch_length>2</branch_length></clade></phylogeny>\'\n'
          "        b'<phylogeny><clade><name>z</name></clade></phylogeny><phylogeny><clade><name>cut')\n"
          'artifact = {"raw_artifact_ref": "raw:x1", "source_ref": "src:x1", "sha256": '
          'hashlib.sha256(data).hexdigest()}\n'
          'result = parse_phyloxml(data, artifact=artifact)\n'
          'value = result["value"]\n'
          'print(result["status"], value["completeness"], [tree["tree"]["tree_index"] for tree in '
          'value["trees"]], value["trees"][0]["tree"]["native_rooted_marker"])\n'
          'print([(n["raw_label"], n["decoded_label"], n["branch_length"]) for n in '
          'value["trees"][0]["tree"]["nodes"]])\n'
          'print(value["trees"][0]["annotations"][1]["confidences"][0]["value"], [(d["code"], d["severity"]) '
          'for d in result["diagnostics"]])\n'
          'refused = b\'<!DOCTYPE x [<!ENTITY e SYSTEM "file:///nowhere">]><phyloxml/>\'\n'
          'print(parse_phyloxml(refused, artifact={**artifact, "sha256": '
          'hashlib.sha256(refused).hexdigest()})["diagnostics"][0]["code"])',
 'runs': 'python',
 'seen_in': (('readers/phylogeny_formats.py',
              '_XMLReader: the Expat handlers that forbid a DOCTYPE, entity declaration or external '
              "reference, the encoding from the byte-order mark or declaration, and each element's bytes, "
              "lines and path; _xml_owned walks a clade's descendants without entering child clades; "
              "_xml_tree builds one phylogeny's nodes, annotations and properties and names what it does not "
              'store; parse_phyloxml keeps the closed phylogenies, their source index, and takes back the '
              'node diagnostics of a phylogeny it leaves out'),
             ('forms/phylogeny_format_contracts.py',
              "validate_tree_record: for 'phyloxml' the raw label is the token and the decoded label is that "
              'token read as XML text, and an element or declared entity inside the token is refused'),
             ('forms/protein_phylogeny_result_contracts.py',
              'validate_phylogeny_sheet, which reads the stored trees again')),
 'leads_to': (('readers/lessons/phylogeny_formats/parse_newick/one_pattern_for_readers_of_supplied_bytes_and_what_each_format_adjusts.py',
               'The pattern every reader of this file follows (digest checked first, one envelope of status, '
               'value and diagnostics, a bad record costing only itself) and the same stored tree read from '
               'Newick text.'),
              ('forms/lessons/phylogeny_format_contracts/validate_tree_record/keep_the_source_token_beside_the_number_and_check_they_agree.py',
               "The checks the stored tree passes before it is returned, where a phyloXML node's raw label "
               'must be its token and its decoded label that token read as XML text, with no element or '
               'declared entity inside.'),
              ('forms/lessons/sequence_homology_evidence_blast_utility_contracts/validate_blast_utility_record/shape_first_then_the_record_checked_against_itself.py',
               'How a saved phylogeny sheet holds the stored trees to the rest of the result: as many trees '
               "as the output says it kept, each tree's source the output of its role, and leaves and "
               'branches worked out again from the nodes.'))}
