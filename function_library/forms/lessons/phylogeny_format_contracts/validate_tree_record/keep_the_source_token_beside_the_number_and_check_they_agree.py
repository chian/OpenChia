LESSON = {'topic': 'validate_tree_record: a stored tree keeps what the source wrote beside what was worked out of it, '
          'and the validator checks the two agree',
 'use_when': 'defining the stored form of a tree, a table or any parsed document that later calculations '
             'will read from a saved object without going back to the file: which fields are closed, which '
             'source text is kept next to each decoded value, and how a validator refuses a record whose '
             'parts disagree',
 'files': ('task.py', 'messages/final_to_parent.py'),
 'says': 'validate_tree_record(value) takes one tree record and returns a detached deep copy of it, or '
         "raises ValueError with a code beginning 'phylogeny_' that says which rule broke. It checks a "
         'record, not a file: it does not authenticate where the bytes came from and reads no source bytes '
         '(the readers check the digests of the bytes they are given). What it establishes is that the '
         'record is closed, that its native text and its values agree, and that every reference inside it '
         'points at something that is there, so that a calculation on the saved tree can trust the record '
         'without reopening the source.\n'
         '\n'
         'What to copy from how it is built:\n'
         '1. The shape is closed. The record, each node, each comment, each location and each artifact '
         'reference must have exactly the keys named, no more and no fewer, and a dict, list, str, int or '
         'float of exactly that type (a bool does not pass as an int). A record with an extra or missing key '
         'is refused, not tolerated.\n'
         '2. A value is stored together with the token it was read from. A node keeps raw_label, '
         'decoded_label and label_token, and branch_length with branch_length_token; the validator '
         'recomputes the value from the token and refuses a record in which they differ. For Newick a quoted '
         'label must be its token without the quotes, and the decoded label has the doubled quote collapsed '
         'to one; an unquoted label is the same in all three. For phyloXML the raw label is the token and '
         'the decoded label is the token read as XML text (only the predefined and numeric references and '
         "CDATA count; an element or a declared entity inside the token is refused). A Newick comment's "
         "token must be '[' + text + ']'. Whichever of the three label fields is null, all are.\n"
         '3. A number that cannot be stored is stored as null with its token kept. A branch length token '
         'that is not finite, overflows, or underflows to zero from a nonzero mantissa (for example 1e-999) '
         "must have branch_length null: the validator never accepts a zero that is not the source's zero. "
         'The other three cases are refused each with its own code: a number with no token '
         '(branch_length_token_missing), a number that is not what the token says '
         '(branch_length_token_conflict), and a readable token with a null number '
         '(branch_length_value_missing). So a reader that could not read a number must say so by null and '
         'keep the text, and cannot hide it by writing a number.\n'
         '4. Every part says where in the source it came from, and the places nest. Every node and comment '
         'carries a location (artifact, byte range, line range, xml path) of which at least one kind must be '
         "present, with the range ordered and no earlier than byte 0 or line 1. A node's location must name "
         "the same artifact as the tree's and lie inside the tree's range; a comment's inside its node's. "
         'The artifact reference is closed too: a raw_artifact_ref, a source_ref and a 64-character '
         'lowercase hex sha256.\n'
         '5. Identity is computed from the source, not chosen. document_id is the raw_artifact_ref with '
         "'#tree_document' (Newick) or '#phyloxml' added, and tree_id is the document_id with '/tree/' and "
         'the tree_index, so two trees of one file or the same tree read twice get the same names.\n'
         '6. The topology is numbered in a form that can be checked. The root is node 0 and root_node_index '
         "is 0; node_index equals the node's position in the list; a node's parent comes earlier than it and "
         'its children later; each child names the node as its parent; and walking from the root, children '
         'in order, must visit the nodes in exactly the order of the list (preorder), once each. A cycle, an '
         'orphan, a child listed under two parents or a list out of preorder is refused as '
         'tree_topology_invalid or tree_preorder_invalid.\n'
         '\n'
         "The marker of rootedness is one of 'rooted', 'unrooted', 'unspecified': it records what the file "
         'said, and the validator infers no rooting. The fixed values here (root index 0, the three markers, '
         'the two source formats, the five comment positions, the 64-digit digest) are the closed vocabulary '
         'of the stored form, not choices of an Episode, so they take no decision from one.',
 'shows': 'from function_library.forms.phylogeny_format_contracts import validate_tree_record\n'
          '\n'
          'art = {"raw_artifact_ref": "raw:t1", "source_ref": "src:t1", "sha256": "0" * 64}\n'
          'def loc(s, e):\n'
          '    return {"artifact": art, "byte_start_0based": s, "byte_end_0based_exclusive": e,\n'
          '            "line_start_1based": None, "line_end_1based_inclusive": None, "xml_path": None}\n'
          'def node(i, parent, children, label, length, token, s, e):\n'
          '    return {"node_index": i, "parent_index": parent, "child_indices": children, "raw_label": '
          'label,\n'
          '            "decoded_label": label, "label_token": label, "branch_length": length,\n'
          '            "branch_length_token": token, "comments": [], "source_location": loc(s, e)}\n'
          'tree = {"tree_id": "raw:t1#tree_document/tree/0", "document_id": "raw:t1#tree_document", '
          '"tree_index": 0,\n'
          '        "source_format": "newick", "root_node_index": 0, "native_rooted_marker": "unspecified",\n'
          '        "source_location": loc(0, 12),\n'
          '        "nodes": [node(0, None, [1, 2], None, None, None, 0, 12), node(1, 0, [], "A", 0.5, "0.5", '
          '1, 6),\n'
          '                  node(2, 0, [], "B", 1.0, "1e0", 7, 11)]}\n'
          'kept = validate_tree_record(tree)\n'
          'assert kept == tree and kept is not tree\n'
          'tree["nodes"][1]["branch_length"] = 0.6\n'
          'try:\n'
          '    validate_tree_record(tree)\n'
          'except ValueError as error:\n'
          '    assert str(error) == "phylogeny_branch_length_token_conflict"\n'
          'tree["nodes"][1]["branch_length"] = 0.5\n'
          'tree["nodes"][2]["branch_length_token"] = "1e-999"\n'
          'tree["nodes"][2]["branch_length"] = None\n'
          'validate_tree_record(tree)',
 'runs': 'python',
 'seen_in': (('readers/phylogeny_formats.py',
              'parse_newick and parse_phyloxml build every tree record from the supplied bytes and pass it '
              'through this validator before returning it, so a reader cannot hand back a record the stored '
              'form refuses; the reader keeps the token and leaves the number null when it cannot read one '
              '(phylogeny_native_number_invalid)'),
             ('forms/protein_phylogeny_result_contracts.py',
              'validate_phylogeny_sheet validates each stored tree again with this function, then checks the '
              "tree's leaf population and components against its nodes: the second check by whoever reads "
              'the saved object')),
 'leads_to': (('forms/lessons/protein_conservation_result_contracts/validate_conservation_selection/a_part_says_how_it_stands_to_the_whole_and_claims_the_whole_only_on_evidence_in_the_same_record.py',
               'how a returned alignment says what part of the whole it holds, with a null column count for '
               'an unequal or incomplete matrix so it is never taken as a complete population'),
              ('readers/lessons/phylogeny_formats/parse_newick/one_pattern_for_readers_of_supplied_bytes_and_what_each_format_adjusts.py',
               'the readers that build these records from supplied bytes: the bytes checked against their '
               'digest first, a number that does not read kept as a null beside its token, and every tree '
               'passed through this validator before it is returned'))}
