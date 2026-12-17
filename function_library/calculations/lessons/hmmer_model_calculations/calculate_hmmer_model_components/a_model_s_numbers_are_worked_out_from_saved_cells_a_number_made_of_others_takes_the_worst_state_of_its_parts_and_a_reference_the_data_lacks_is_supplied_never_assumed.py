LESSON = {'topic': 'Working out the numbers of a saved model from its validated cells alone: each a component with '
          'value, state, unit and inputs, nothing normalised, rounded or repaired; a number made of others '
          'takes the worst state of its parts and exists only when every part is present; and a number that '
          'needs a reference the data does not hold is made only from one the caller supplies and that '
          'passes its own checks',
 'use_when': 'working out numbers (probability mass, entropy, counts, a ratio, a mean per position, a '
             'measure relative to a reference distribution) from a record extracted earlier from an outside '
             "program's file, where the numbers will be relied on later, a short or damaged list must not "
             'pass silently as the whole, and a reference that is not part of the data must be neither '
             'assumed nor quietly wrong',
 'files': ('task.py',),
 'says': 'The point: a number is worked out only from what the saved record holds and what the caller '
         'states, and when it cannot be, its state says why instead of a number standing in. '
         'calculate_hmmer_model_components(extraction, background=None, probability_tolerance=1e-4) reads no '
         'file. It takes the saved extraction of a model file and two explicit parameters and gives back '
         '{schema, parameters, rows, checks, issues}, one row per model record; run again on the same saved '
         "data and parameters it gives the same answer. The file's header says these are model quantities, "
         'not observations, annotation confidence or credit.\n'
         '\n'
         'What a row holds. For each position, the entropy of the match emissions in bits and, with a '
         'background, their relative entropy; for the match, insert and composition emissions the '
         'probability mass and its residual from 1; for the transitions the mass of each of the three '
         'populations that leave a state, M=(to match, insert, delete), I=(to match, insert), D=(to match, '
         'delete), never one mass of all seven cells, which do not form one distribution. For the record: '
         'sequence count, effective sequence count, their ratio, declared length, the number of match rows '
         'decoded (kept beside the declared length so a disagreement can be seen), and the two means over '
         'positions. Every quantity is a component {value, state, unit, inputs}; the state is present, '
         'missing, incomplete, incompatible or nonfinite, and the value is None unless present; the inputs '
         'name the record, field, position, cell indices and symbols, and for binary encodings the bytes and '
         'their range, so each number can be traced to its cells. Every cell is validated against its own '
         'retained source before it is added into anything.\n'
         '\n'
         'Nothing is normalised, rounded or repaired. A mass of 0.97 comes back as 0.97 with a residual of '
         "-0.03 and a failed 'probability_mass' check. The tolerance only decides whether a check passes; it "
         'never changes a value. A tolerance that is negative or not finite is itself reported '
         "('parameter_invalid', 'probability_tolerance_valid' fails) and the checks that need it are "
         "'unknown'. Nothing is raised for bad data: each fault is an issue from a closed list, naming "
         'record, position and field, and each test a check from a closed list with pass, fail, unknown or '
         'not_applicable. An extraction that is not of the extraction schema gives no rows and the one issue '
         "'extraction_invalid'. A record is passed over with 'record_invalid', and the others still "
         "calculated, when its key is not '<occurrence id>#model/<ordinal>' of its place, its locator does "
         "not name the file's artifact, ordinal and a span inside the file, its representation block is not "
         'exactly the closed set (the encoding is read from it, never inferred from the cells; a record with '
         'no such block counts as the newer text version only when its format tag says so), or its '
         "alphabet's symbols are not the alphabet's own letters in order, because a relabelled header must "
         'not silently redefine what the cells mean.\n'
         '\n'
         'A number made of others takes the worst state of its parts. _combined_state looks for '
         'incompatible, then nonfinite, then incomplete, then missing, and is present only when none is '
         'found; the value is computed only when present. The ratio of effective sequences to sequences '
         "keeps both counts' inputs as numerator and denominator; a sequence count of 0 is not divided, the "
         "state is nonfinite with the issue 'ratio_denominator_zero'. The counts themselves: a missing "
         "header is 'missing', or 'incompatible' with 'native_count_invalid' when the extraction recorded it "
         'duplicated, of the wrong width or not a number; a negative, non-finite or (where an integer is '
         'required) fractional value is incompatible; for the binary encodings the saved number must equal '
         'the one decoded again from the retained bytes, and the older binary format has no effective '
         "sequence count at all, which is 'missing'. The two means are the sum over match positions over the "
         "declared length, in bits per position, and exist only when 'match_population_complete' passes: "
         'every position well formed and numbered by its place, the declared length a positive whole number '
         "equal to the positions decoded, and the record closed. Otherwise the means are 'incomplete' with "
         "'match_population_incomplete', while every per-position value that could be made is still there. "
         "Completeness is the model record's, not the capture's: a whole model is calculated even when the "
         "file it came from was only partly captured, and 'population_complete' reports the capture "
         'separately. Use this where a mean over a population is read as a property of the whole thing.\n'
         '\n'
         'A variation of the same rule sits in the alignment-preparation calculation (_ratio): there a part '
         "that is nonfinite or failed makes the ratio 'incompatible', a conflicting join between the two "
         "records makes it 'incompatible' too, and a zero denominator makes it 'nonfinite' without an issue. "
         "Its ratios join two saved records that may disagree, so the join's agreement is one of the parts; "
         'here both counts come from one model record.\n'
         '\n'
         'A reference the data does not hold is supplied, never assumed. Entropy needs only the model, but '
         'relative entropy needs a background, which is not in the model file. It is made only when the '
         'caller supplies one, a map from each symbol to its probability; with none, no relative entropy is '
         "made, each is 'missing' (a position whose own match distribution is not present keeps that "
         "distribution's state, whatever the background), 'background_compatible' is not_applicable, and no "
         'uniform or other background is assumed. A supplied background is checked once per record: '
         "'background_invalid' if it is not a map of symbols to finite numbers in [0, 1], "
         "'background_alphabet_mismatch' if its symbols are not exactly the alphabet's, "
         "'background_mass_invalid' (with the mass found) if it does not sum to 1 within the tolerance, "
         "'unknown' if the tolerance itself is invalid; one that fails is not used and nothing is normalised "
         'to make it fit. The relative entropy is the sum over symbols with p above 0 of p times (log2 p '
         "minus log2 of the background), in bits; a background of 0 where the model has mass is 'nonfinite' "
         "with 'background_support_zero', not a large number. The background is given back under "
         "'parameters' and named in the inputs of each relative entropy, so what the number is relative to "
         'is part of the result. Where the reference is part of the data, as the null emissions of the older '
         'text version are, it is kept in the saved cells and validated with them, and is not a parameter.\n'
         '\n'
         'Fixed numbers. The tolerance, 1e-4 unless the caller supplies another, is a setting: a smaller one '
         'fails sets that are off only by the rounding of stored numbers, a larger one lets looser sets '
         'pass; the result records it. Logarithms are base 2. The order of the states, the three transition '
         "populations and the alphabets' letters are the model's own structure. This is automatic "
         'calculating code, and none of these takes a decision from an Episode.',
 'shows': 'import hashlib, math\n'
          'from function_library.readers.hmmer_model_data import extract_hmmer_models\n'
          'from function_library.calculations.hmmer_model_calculations import '
          'calculate_hmmer_model_components, _Calculator\n'
          "nl = lambda p: '*' if p == 0 else '%.5f' % -math.log(p)\n"
          "row = lambda ps: '          ' + ' '.join(nl(p) for p in ps)\n"
          "txt = '\\n'.join(['HMMER3/f [3.1b2 | February 2015]', 'NAME  toy', 'LENG  1', 'ALPH  DNA', 'RF    "
          "no', 'MM    no', 'CONS  yes', 'CS    no', 'MAP   yes',\n"
          "    'STATS LOCAL MSV       -4.0 0.7', 'STATS LOCAL VITERBI   -4.0 0.7', 'STATS LOCAL FORWARD   "
          "-2.0 0.7', 'NSEQ  4', 'EFFN  2.0',\n"
          "    'HMM          A        C        G        T   ', '            m->m     m->i     m->d     "
          "i->m     i->i     d->m     d->d',\n"
          "    '  COMPO   ' + ' '.join(nl(.25) for _ in range(4)), row([.25] * 4), row([.9, .05, .05, .5, "
          '.5, 1.0, 0]),\n'
          "    '      1   ' + ' '.join(nl(p) for p in (.7, .1, .1, .1)) + '      1 a - - -', row([.25] * 4), "
          "row([.9, .05, .05, .5, .5, 1.0, 0]), '//', '']).encode()\n"
          "occurrence = {'occurrence_id': 'o1', 'direction': 'output', 'role': 'model', 'ordinal': 0, "
          "'artifact_ref': 'a1',\n"
          "    'sha256': hashlib.sha256(txt).hexdigest(), 'size_bytes': len(txt), 'completeness': "
          "'complete'}\n"
          "extraction = extract_hmmer_models(txt, occurrence=occurrence, format='hmmer3_ascii')\n"
          "result = calculate_hmmer_model_components(extraction, background={s: .25 for s in 'ACGT'})\n"
          "model = result['rows'][0]\n"
          "position = model['positions'][0]\n"
          "assert result['issues'] == [] and all(c['state'] != 'fail' for c in result['checks'])\n"
          "assert set(position['transitions']) == {'M', 'I', 'D'}\n"
          "assert model['mean_match_entropy']['value'] == position['entropy']['value']\n"
          "assert model['effective_sequence_ratio']['value'] == 0.5\n"
          'assert '
          "calculate_hmmer_model_components(extraction)['rows'][0]['mean_match_relative_entropy']['state'] "
          "== 'missing'\n"
          "issues = {'issues': [], 'checks': []}\n"
          "assert _Calculator(None, 1e-4, issues).background_for('k', list('ACGT')) == 'missing'\n"
          "assert _Calculator({s: .5 for s in 'ACGT'}, 1e-4, issues).background_for('k', list('ACGT')) == "
          "'incompatible'\n"
          "assert issues['issues'][-1]['code'] == 'background_mass_invalid'\n",
 'runs': 'python',
 'seen_in': (('calculations/hmmer_model_calculations.py',
              'calculate_hmmer_model_components: the parameter check, then one _Calculator.row per record; '
              '_combined_state is the worst-state rule; _Calculator.count, the ratio and the '
              "'match_population_complete' check and means in _Calculator.row; _Calculator.background_for "
              'checks the background; _identity_valid and _representation_encoding refuse a record that is '
              'not what it says'),
             ('calculations/hmmer_alignment_preparation_calculations.py',
              '_build calls this with DEFAULT_PARAMETERS (background None, tolerance 1e-4) unless the '
              "caller's parameters say otherwise, and keeps its rows, issues and checks; _ratio is the "
              'variation of the worst-state rule for a ratio over two records whose join may conflict'),
             ('readers/hmmer_model_data.py',
              'extract_hmmer_models makes the extraction calculated from: the occurrence, the records and '
              'the population')),
 'leads_to': (('readers/lessons/hmmer_model_data/extract_hmmer_models/the_model_extraction_is_the_one_envelope_for_three_encodings_and_is_checked_against_its_bytes_before_it_is_used.py',
               "the path from a model file's bytes to the extraction this calculates from, and why a "
               'supplied extraction is checked against its bytes'),
              ('calculations/lessons/hmmer_model_calculations/validate_hmmer_probability_cell/a_saved_cell_is_accepted_only_if_rebuilding_it_from_its_own_source_gives_exactly_the_saved_cell.py',
               'what is done to every cell, in each encoding, before it enters a sum'),
              ('calculations/lessons/hmmer_model_calculations/validate_hmmer_probability_vector/a_distribution_is_checked_to_sum_to_one_only_where_the_format_really_has_that_whole_distribution.py',
               'which groups of cells are whole distributions, so that a mass check fails only where it '
               'should'),
              ('calculations/lessons/hmmer_alignment_preparation_calculations/calculate_hmmer_alignment_preparation_components/a_fraction_is_over_the_real_width_or_count_and_says_why_it_is_empty_in_six_states.py',
               'the six-state variation of this rule, where a ratio divides counts from two saved records '
               'whose join may conflict'),
              ('calculations/lessons/hmmer_alignment_preparation_calculations/calculate_hmmer_alignment_preparation_components/what_a_program_did_is_worked_out_again_from_its_saved_sheet_and_every_agreement_with_what_it_printed_is_a_check_that_may_be_unknown.py',
               "the check of a run in which these numbers are compared with the program's printed summary"))}
