LESSON = {'topic': 'A model is shown a smaller view of a fetched reply, made only from what the Episode can ask '
          'about, while the whole reply stays kept and unchanged',
 'use_when': "a fetched reply is large or full of content the Episode's requests cannot use (a registry or "
             'configuration of hundreds of nodes), and the deciding model should see identities and '
             'availability, and every cell of the actual data, without the rest',
 'files': ('task.py',),
 'says': 'Build the view from the kept record, check first that the record holds, and say in the view what '
         'was left out and where the whole is. ensembl_outcome_view takes an outcome whose result is a '
         'result of this tool and returns None when it is not one or when its stored text, parse and grading '
         'do not agree (it checks the schema, the artifact reference against the text, and derives the '
         'parse, the lines, the states, the row count and the issue list again from the text; it does not '
         're-check the request against the response or the discovery lineage), so a model is never shown a '
         'view of a record whose text and grading disagree. An outcome whose native state is a service error '
         "is returned whole: a provider's error is the diagnostic itself and is not discovery data.\n"
         "Otherwise the result's native text, XML tree and line list are left out (when the text could not "
         'be parsed it is kept whole as native_diagnostic_text). A registry shows each mart with its virtual '
         "schema, display name and visibility. A configuration shows the dataset's reported name, versions "
         "(marked native assembly or genebuild, not a release), the gene filter's advertisement (unique, "
         'missing or ambiguous), for both ways the source gene attributes may be named whether each is '
         'advertised once, missing or ambiguous and which have no header label, and for each homology '
         'namespace the same for gene context, identity percentages and the native confidence. A datasets '
         'listing and a homology table show every line as its cells, role, line number and ending, so each '
         'original line, blank ones, malformed rows, errors and the completion line included, is represented '
         'once and in order; the datasets view also names its columns and says that the batch sizes it lists '
         'are execution controls, not pagination or a count of what matches. native_body points at the '
         'Source holding the original, and automatic_preview states complete_result_preserved.\n'
         'Why: the module says every scientific cell stays ordered and lexical and that discovery XML is cut '
         "down to the identities and availability of this tool's finite operands, with its full unknown "
         'content left in the original Source; the view confers no receipt or file authority. Use this '
         "pattern where a reply has two kinds of content, one the Episode's requests can name (marts, "
         'datasets, attributes and the data cells) and one they cannot.\n'
         'No fixed numbers: nothing is truncated by length.',
 'seen_in': (('acquisition/ensembl_acquisition.py',
              '_configuration_model_view: what of a configuration is kept (attribute names found once, '
              'missing or ambiguous); _registry_marts: the marts of a registry'),),
 'leads_to': [('acquisition/lessons/emdb_acquisition/emdb_entry_result/a_reply_is_kept_as_it_came_beside_coded_issues_and_what_does_not_fit_the_request_is_refused.py',
               'the whole record this view is made from, with the reply kept as it came'),
              ('acquisition/lessons/ncbi_entrez_acquisition/validate_entrez_result/a_kept_record_is_trusted_as_far_as_it_can_be_derived_again_from_what_it_holds.py',
               'how a kept record is trusted by deriving its parse, states and issues again from the text it '
               'holds and comparing them, the kind of check this view makes before it shows anything')]}
